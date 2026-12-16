@echo off
setlocal
set "ROOT=%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo ERROR: Python 3 is required.
    exit /b 1
)

python -B "%ROOT%scripts\compile_manuscripts.py" --root "%ROOT%" --in-place
set "BUILD_EXIT=%ERRORLEVEL%"

if "%BUILD_EXIT%"=="0" (
    echo PDF build complete.
) else (
    echo PDF build failed. Check the errors above.
)

exit /b %BUILD_EXIT%
