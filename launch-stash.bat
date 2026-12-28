@echo off
setlocal
cd /d "%~dp0"

echo.
echo          .-------.                  .-------.
echo         /         \                /         \
echo        /   .---.   \              /   .---.   \
echo       /   / (O) \   \            /   / (O) \   \
echo      /    \     /    \          /    \     /    \
echo     /      \___/      \        /      \___/      \
echo    /     .-------.     \      /     .-------.     \
echo   /     /  .---.  \     \____/     /  .---.  \     \
echo  :     :  ( (@) )  :              :  ( (@) )  :     :
echo  :      \  \___/  /                \  \___/  /      :
echo  :                                                  :
echo  :     .--------------------------------------.     :
echo  :    /########################################\    :
echo  :   /#####.----------.########.----------.#####\   :
echo  :  :#####/  .------.  \######/  .------.  \#####:  :
echo  :  :####(  /________\  )####(  /________\  )####:  :
echo  :  :#####\            /######\            /#####:  :
echo  :   \#####\__________/########\__________/#####/   :
echo  :    \########################################/    :
echo   \    \______________________________________/    /
echo    \                                              /
echo     \                 .--------.                 /
echo      \               /  .----.  \               /
echo       \             (  ( ____ )  )             /
echo        \             \  \____/  /             /
echo         \             \________/             /
echo          \                                  /
echo           \________________________________/
echo.
echo   === BUNNYBOT LAUNCHER ===
echo.

call :find_python
if not defined PY_CMD (
    echo.
    echo [Setup] Python 3 was not found on this PC.
    echo Attempting automatic install via winget...
    where winget >nul 2>nul
    if errorlevel 1 (
        echo [ERROR] winget is unavailable. Please install Python 3 from https://www.python.org/downloads/
        echo ^(Check "Add Python to PATH" during installation.^)
        pause
        exit /b 1
    )
    winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
    if errorlevel 1 (
        echo [ERROR] Automatic Python install failed. Please install Python 3 from https://www.python.org/downloads/
        echo ^(Check "Add Python to PATH" during installation.^)
        pause
        exit /b 1
    )
    call :find_python
    if not defined PY_CMD (
        echo.
        echo [INFO] Python 3 installed! Please close this window and double-click this .bat file again.
        pause
        exit /b 0
    )
)

echo [OK] Python ready. Starting Frontline Stash local server...
echo Your browser will open automatically once ready.
echo Keep this window open while using Frontline Stash; press Ctrl+C to stop.
echo.
%PY_CMD% dev_server.py --port 8080 --path /FrontlineStash/ --open
echo.
pause
goto :eof

:find_python
set "PY_CMD="
where py >nul 2>nul && (
    py -3 --version >nul 2>nul && set "PY_CMD=py -3"
)
if not defined PY_CMD (
    where python >nul 2>nul && (
        python --version >nul 2>nul && set "PY_CMD=python"
    )
)
if not defined PY_CMD (
    where python3 >nul 2>nul && (
        python3 --version >nul 2>nul && set "PY_CMD=python3"
    )
)
if not defined PY_CMD (
    for /d %%D in ("%LocalAppData%\Programs\Python\Python3*" "%ProgramFiles%\Python3*") do (
        if not defined PY_CMD if exist "%%~D\python.exe" set "PY_CMD="%%~D\python.exe""
    )
)
goto :eof
