@echo off
setlocal
cd /d "%~dp0" || goto fail
if not exist ".git\" goto fail
for /f "delims=" %%R in ('git remote get-url --push origin') do set "dest=%%R"
if not "%dest%"=="https://github.com/alaskevin2006-del/AI-Toolkit.git" goto fail
set "activebranch="
for /f "delims=" %%B in ('git symbolic-ref --quiet --short HEAD') do set "activebranch=%%B"
if not "%activebranch%"=="main" goto fail
git add -A -- . || goto fail
git diff --cached --quiet
if errorlevel 2 goto fail
if errorlevel 1 (
  git commit -m "Update AI-Toolkit" || goto fail
)
git push -u origin main || goto fail
echo Upload complete.
pause
exit /b 0
:fail
echo Upload stopped. Check the messages above, Git login, branch and origin. No force push was used.
pause
exit /b 1

