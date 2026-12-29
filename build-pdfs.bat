@echo off
setlocal
pushd "%~dp0."
if errorlevel 1 (
    echo ERROR: Cannot open the repository directory.
    exit /b 1
)

py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if not errorlevel 1 goto use_py
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if not errorlevel 1 goto use_python
echo ERROR: Python 3.10 or later is required.
set "BUILD_EXIT=1"
goto done

:use_py
py -3 -B "scripts\compile_manuscripts.py" --root . --in-place
set "BUILD_EXIT=%ERRORLEVEL%"
goto done

:use_python
python -B "scripts\compile_manuscripts.py" --root . --in-place
set "BUILD_EXIT=%ERRORLEVEL%"

:done
popd
if "%BUILD_EXIT%"=="0" (
    echo PDF build complete.
) else (
    echo PDF build failed. Check the errors above.
)
exit /b %BUILD_EXIT%
