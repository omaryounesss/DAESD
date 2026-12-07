"""Build the horizontal customer checkout process from its nodes and sequence flows."""
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "zeebe": "http://camunda.org/schema/zeebe/1.0",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
    "di": "http://www.omg.org/spec/DD/20100524/DI",
}
for prefix, uri in NS.items():
    ET.register_namespace(prefix, uri)

def tag(prefix, name):
    return f"{{{NS[prefix]}}}{name}"

def add(parent, local_name, prefix="bpmn", **attributes):
    return ET.SubElement(parent, tag(prefix, local_name), {k: str(v) for k, v in attributes.items()})

root = ET.Element(tag("bpmn", "definitions"), id="CustomerOrderingDefinitions",
                  targetNamespace="https://uwe.ac.uk/daesd")
process = add(root, "process", id="customer-ordering", name="Place customer order", isExecutable="true")
diagram = add(root, "BPMNDiagram", "bpmndi", id="OrderingDiagram")
plane = add(diagram, "BPMNPlane", "bpmndi", id="OrderingPlane", bpmnElement=process.get("id"))
nodes = {}
bounds = {}

def node(key, kind, label, x, y=160, binding=None):
    element = add(process, kind, id=key, name=label)
    nodes[key] = element
    if binding:
        extension = add(element, "extensionElements")
        if kind == "userTask":
            add(extension, "userTask", "zeebe")
            add(extension, "formDefinition", "zeebe", formId=binding, bindingType="deployment")
        else:
            add(extension, "taskDefinition", "zeebe", type=binding, retries="3")
    width, height = (50, 50) if kind == "exclusiveGateway" else (36, 36) if kind.endswith("Event") else (140, 80)
    shape = add(plane, "BPMNShape", "bpmndi", id=key+"_di", bpmnElement=key)
    add(shape, "Bounds", "dc", x=x, y=y-height//2, width=width, height=height)
    bounds[key] = x, y, width, height

def flow(src, dst, condition=None, default=False, bend_y=None):
    key = f"Flow_{src}_{dst}"
    seq = add(process, "sequenceFlow", id=key, sourceRef=src, targetRef=dst)
    if condition:
        add(seq, "conditionExpression").text = condition
    if default:
        nodes[src].set("default", key)
    add(nodes[src], "outgoing").text = key
    incoming = add(nodes[dst], "incoming")
    incoming.text = key
    # BPMN serializes all incoming references before outgoing references.
    target = nodes[dst]
    target.remove(incoming)
    target.insert(next((i for i, item in enumerate(target) if item.tag == tag("bpmn","outgoing")), len(target)), incoming)
    edge = add(plane, "BPMNEdge", "bpmndi", id=key+"_di", bpmnElement=key)
    x, y, w, h = bounds[src]
    tx, ty, tw, th = bounds[dst]
    points = [(x+w,y), (tx,ty)] if bend_y is None else [
        (x+w//2, y+h//2), (x+w//2, bend_y), (tx+tw//2,bend_y), (tx+tw//2,ty-th//2)]
    for px, py in points:
        add(edge, "waypoint", "di", x=px, y=py)

node("Start", "startEvent", "Start order", 50)
node("Load", "serviceTask", "Load available products", 130, binding="f2-prepare-order")
node("Order", "userTask", "Place order", 320, binding="f2-place-order")
node("Validate", "serviceTask", "Check stock and season", 510, binding="f2-validate-order")
node("Valid", "exclusiveGateway", "Order valid?", 700)
node("PayChoice", "userTask", "Choose payment outcome", 810, binding="f2-demo-payment")
node("Authorize", "serviceTask", "Authorize simulated payment", 1000, binding="f2-authorize-payment")
node("Paid", "exclusiveGateway", "Authorized?", 1190)
node("Reserve", "serviceTask", "Reserve available quantity", 1300, binding="f2-reserve-order")
node("Reserved", "exclusiveGateway", "Reserved?", 1490)
node("Capture", "serviceTask", "Capture simulated payment", 1600, binding="f2-settle-payment")
node("Handoff", "sendTask", "Queue paid order for inventory", 1790, binding="f2-queue-paid-order")
node("Result", "userTask", "View accepted order", 1980, binding="f2-order-result")
node("Done", "endEvent", "Order accepted", 2170)
node("Void", "serviceTask", "Cancel authorization", 1600, 320, "f2-settle-payment")
node("Reject", "userTask", "View rejected order", 1980, 320, "f2-order-result")
node("Declined", "endEvent", "Order rejected", 2170, 320)
for src, dst in [("Start","Load"), ("Load","Order"), ("Order","Validate"), ("Validate","Valid"),
                 ("PayChoice","Authorize"), ("Authorize","Paid"), ("Reserve","Reserved"),
                 ("Capture","Handoff"), ("Handoff","Result"), ("Result","Done"),
                 ("Void","Reject"), ("Reject","Declined")]:
    flow(src, dst)
flow("Valid","PayChoice","=orderValid")
flow("Valid","Reject",default=True,bend_y=255)
flow("Paid","Reserve","=paymentAuthorized")
flow("Paid","Reject",default=True,bend_y=235)
flow("Reserved","Capture","=orderAccepted")
flow("Reserved","Void",default=True,bend_y=215)

ET.indent(root)
output = Path(__file__).resolve().parents[1] / "camunda/f2/processes/place-order-horizontal.bpmn"
ET.ElementTree(root).write(output, encoding="utf-8", xml_declaration=True)

