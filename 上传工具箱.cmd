@echo off
cd /d "%~dp0"
python tools/toolkit.py check || goto end
git status --short
git diff --cached --stat
echo Review only. Stage approved files individually before manual publication.
:end
pause
