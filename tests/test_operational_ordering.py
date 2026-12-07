import importlib.util,unittest,tempfile,xml.etree.ElementTree as E
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def module(name):
 spec=importlib.util.spec_from_file_location(name,ROOT/'services/inventory-service'/f'{name}.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
w=module('worker');pay=module('payment_service')
class PaymentFlowTests(unittest.TestCase):
 def test_service_lifecycle_and_conflicting_replays(self):
  with tempfile.TemporaryDirectory() as d:
   p=pay.Payments(str(Path(d)/'payments.db'));v={'orderId':'A','productId':'P1','purchasedQuantity':3,'demoPaymentOutcome':'approve','action':'authorize'}
   self.assertEqual('authorized',p.apply(v)['paymentStatus']);self.assertEqual('authorized',p.apply(v)['paymentStatus'])
   self.assertEqual('captured',p.apply({**v,'action':'capture'})['paymentStatus']);self.assertEqual('captured',p.apply({**v,'action':'capture'})['paymentStatus'])
   with self.assertRaises(ValueError):p.apply({**v,'action':'void'})
   with self.assertRaises(ValueError):p.apply({**v,'purchasedQuantity':4})
   self.assertEqual('declined',p.apply({**v,'orderId':'B','demoPaymentOutcome':'decline'})['paymentStatus'])
   p.db.close()
 def test_stock_race_voids_authorization_and_preserves_stock(self):
  with tempfile.TemporaryDirectory() as d:
   p=pay.Payments(str(Path(d)/'payments.db'));c=w.Catalogue(':memory:')
   c.seed({'productId':'P1','quantity':4,'availableFrom':'2026-01-01','availableUntil':'2099-12-31'})
   v={'orderId':'A','productId':'P1','purchasedQuantity':3,'customerName':'Test','customerEmail':'test@example.com','demoPaymentOutcome':'approve'}
   self.assertTrue(c.handle('validate','validate-order',v)['orderValid'])
   receipt=p.apply({**v,'action':'authorize'});c.handle('other','reduce-stock',{'productId':'P1','orderId':'other','purchasedQuantity':2})
   result=c.handle('commit','reserve-order',{**v,**receipt});self.assertFalse(result['orderAccepted'])
   self.assertEqual('voided',p.apply({**v,'action':'void'})['paymentStatus']);self.assertEqual(2,c.get('P1')['quantity']);p.db.close();c.db.close()
 def test_captured_order_is_deducted_only_by_inventory(self):
  c=w.Catalogue(':memory:')
  self.addCleanup(c.db.close)
  c.seed({'productId':'P1','quantity':4,'availableFrom':'2026-01-01','availableUntil':'2099-12-31','lowStockThreshold':2})
  v={'orderId':'A','productId':'P1','purchasedQuantity':3,'customerName':'Test','customerEmail':'test@example.com','paymentAuthorized':True}
  self.assertTrue(c.handle('reserve','reserve-order',v)['orderAccepted'])
  self.assertFalse(c.handle('competitor','reserve-order',{**v,'orderId':'B','purchasedQuantity':2})['orderAccepted'])
  with self.assertRaises(ValueError):
   c.handle('premature','queue-paid-order',{**v,'paymentStatus':'authorized'})
  with self.assertRaises(ValueError):
   c.handle('overwrite','save-update',{**v,'quantity':1,'availableFrom':'2026-01-01','availableUntil':'2099-12-31'})
  for key in ('handoff','handoff-retry'):
   c.handle(key,'queue-paid-order',{**v,'paymentStatus':'captured'})
  messages=[]
  c.dispatch_outbox(lambda m: messages.append(m) or {'messageKey':'123'},lambda _:None)
  self.assertEqual(['f2-order-paid'],[message['name'] for message in messages])
  self.assertEqual(4,c.get('P1')['quantity'])
  for key in ('first','replay'):
   c.handle(key,'reduce-stock',messages[0]['variables'])
  self.assertEqual(1,c.get('P1')['quantity'])
  self.assertEqual(0,c.reserved('P1'))
  c.handle('notify','notify-low',v)
  self.assertEqual(1,c.db.execute('SELECT count(*) FROM notifications').fetchone()[0])
