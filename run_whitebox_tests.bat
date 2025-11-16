@echo off
REM Whitebox Test Runner - Run all tests with test case numbers visible
echo ========================================
echo Running All Whitebox Tests
echo Test Case Numbers are visible in test names
echo ========================================
echo.

python -m pytest tests/test_whitebox_comprehensive.py -v

echo.
echo ========================================
echo Test run complete!
echo ========================================
pause

