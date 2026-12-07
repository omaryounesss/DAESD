@echo off
setlocal
title DaESD F2 inventory worker
if not defined DAESD_CAMUNDA_CREDENTIALS set "DAESD_CAMUNDA_CREDENTIALS=%USERPROFILE%\Downloads\daesd-omar-f2-worker-springboot.properties"
python "%~dp0connect_f2.py" --credentials "%DAESD_CAMUNDA_CREDENTIALS%"
echo.
pause

