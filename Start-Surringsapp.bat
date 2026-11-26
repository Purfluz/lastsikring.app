@echo off
title Starter Lastsikring Pro...
cd /d "%~dp0"
echo Starter Lastsikring Pro jf. DS/EN 12195-1:2010...
start msedge "%~dp0index.html"
if %errorlevel% neq 0 (
    start chrome "%~dp0index.html"
)
exit
