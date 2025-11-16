@echo off
REM Run specific test case by number
REM Usage: run_specific_test.bat TC-001-R1
REM Example: run_specific_test.bat TC-008-R1

if "%1"=="" (
    echo Usage: run_specific_test.bat TC-XXX-R1
    echo Example: run_specific_test.bat TC-001-R1
    echo Example: run_specific_test.bat TC-008-R1
    pause
    exit /b
)

set TEST_CASE=%1
echo Running Test Case: %TEST_CASE%
echo.

REM Convert TC-001-R1 to test_tc_001_r1 pattern for pytest
set TEST_PATTERN=%TEST_CASE:TC-%=tc_%
set TEST_PATTERN=%TEST_PATTERN:-%=_%

python -m pytest tests/test_whitebox_comprehensive.py -v -k "%TEST_PATTERN%"

pause

