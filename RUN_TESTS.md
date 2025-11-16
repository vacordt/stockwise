# Test Case Execution Commands

## Quick Start - Run All Whitebox Tests

```bash
# Run all whitebox tests (test case numbers visible in test names)
python -m pytest tests/test_whitebox_comprehensive.py -v

# Run all tests with shorter output
python -m pytest tests/test_whitebox_comprehensive.py -v --tb=short

# Run all tests and show summary only
python -m pytest tests/test_whitebox_comprehensive.py -v -q
```

## Run Specific Test Cases by Number

### TC-001-R1: Valid Credentials Login - Admin
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_001_r1_login_valid_credentials_admin -v
```

### TC-003-R1: Invalid Password
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_003_r1_login_invalid_password -v
```

### TC-005-R1: Empty Username Validation
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_005_r1_login_empty_username -v
```

### TC-006-R1: Empty Password Validation
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_006_r1_login_empty_password -v
```

### TC-007-R1: Successful Logout
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_007_r1_logout_clears_session -v
```

### TC-008-R1: Valid Product Creation
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_008_r1_product_add_api_valid -v
```

### TC-009-R1: Duplicate SKU Rejected
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_009_r1_product_add_api_duplicate_sku -v
```

### TC-0010-R1: Min Margin Rule Enforced (10%)
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_0010_r1_product_add_api_minimum_margin -v
```

### TC-0012-R1: Valid Stock Addition
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestStockViewsWhitebox::test_tc_0012_r1_add_stock_api_valid -v
```

### TC-0013-R1: Dashboard Reflects Stock Changes
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestDashboardViewsWhitebox::test_tc_0013_r1_dashboard_reflects_changes -v
```

### TC-0014-R1: KPIs Load Correctly
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestDashboardViewsWhitebox::test_tc_0014_r1_dashboard_kpis_load -v
```

### TC-0016-R1: Record Sale with Sufficient Stock
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestSalesViewsWhitebox::test_tc_0016_r1_record_sale_sufficient_stock -v
```

### TC-0016-INSUFFICIENT: Block Insufficient Stock
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestSalesViewsWhitebox::test_tc_0016_insufficient_record_sale_insufficient_stock -v
```

### TC-WB-001: User Creation All Fields
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAppUserModelWhitebox::test_tc_wb_001_user_creation_all_fields -v
```

### TC-WB-002: Password Hashing
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAppUserModelWhitebox::test_tc_wb_002_user_password_hashing -v
```

## Run Tests by Category

### All Authentication Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox -v
```

### All Product Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox -v
```

### All Stock Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestStockViewsWhitebox -v
```

### All Sales Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestSalesViewsWhitebox -v
```

### All Dashboard Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestDashboardViewsWhitebox -v
```

### All Model Tests
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestProductModelWhitebox tests/test_whitebox_comprehensive.py::TestAppUserModelWhitebox tests/test_whitebox_comprehensive.py::TestSaleModelWhitebox -v
```

## Run Multiple Test Cases at Once

### Run All Test Cases from TESTING.docx (TC-001 to TC-0016)
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_001_r1_login_valid_credentials_admin tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_003_r1_login_invalid_password tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_005_r1_login_empty_username tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_006_r1_login_empty_password tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_007_r1_logout_clears_session tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_008_r1_product_add_api_valid tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_009_r1_product_add_api_duplicate_sku tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_0010_r1_product_add_api_minimum_margin tests/test_whitebox_comprehensive.py::TestStockViewsWhitebox::test_tc_0012_r1_add_stock_api_valid tests/test_whitebox_comprehensive.py::TestDashboardViewsWhitebox::test_tc_0013_r1_dashboard_reflects_changes tests/test_whitebox_comprehensive.py::TestDashboardViewsWhitebox::test_tc_0014_r1_dashboard_kpis_load tests/test_whitebox_comprehensive.py::TestSalesViewsWhitebox::test_tc_0016_r1_record_sale_sufficient_stock -v
```

## Run with Coverage Report

```bash
# Run all tests with coverage
python -m pytest tests/test_whitebox_comprehensive.py --cov=core --cov-report=html --cov-report=term-missing -v

# Run specific test case with coverage
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_001_r1_login_valid_credentials_admin --cov=core --cov-report=term-missing -v
```

## Run and Show Only Test Case Numbers

```bash
# Show test names (which include TC numbers)
python -m pytest tests/test_whitebox_comprehensive.py -v --tb=no | findstr "TC-"

# Or on Linux/Mac:
python -m pytest tests/test_whitebox_comprehensive.py -v --tb=no | grep "TC-"
```

## Filter Tests by Test Case Number

```bash
# Run tests matching TC-001 pattern
python -m pytest tests/test_whitebox_comprehensive.py -v -k "tc_001"

# Run tests matching TC-008 pattern
python -m pytest tests/test_whitebox_comprehensive.py -v -k "tc_008"

# Run tests matching TC-0016 pattern
python -m pytest tests/test_whitebox_comprehensive.py -v -k "tc_0016"
```

## Run All Tests (Existing + Whitebox)

```bash
# Run all test files
python -m pytest tests/ -v

# Run all tests with coverage
python -m pytest tests/ --cov=core --cov-report=html --cov-report=term-missing -v
```

## Quick Reference - Most Common Commands

```bash
# 1. Run all whitebox tests (most common)
python -m pytest tests/test_whitebox_comprehensive.py -v

# 2. Run specific test case (example: TC-001-R1)
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_001_r1_login_valid_credentials_admin -v

# 3. Run all authentication tests
python -m pytest tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox -v

# 4. Run with filter (all TC-008 related tests)
python -m pytest tests/test_whitebox_comprehensive.py -v -k "tc_008"

# 5. Run all tests with short output
python -m pytest tests/test_whitebox_comprehensive.py -v --tb=short
```

## Output Format

When you run the tests, you'll see output like:

```
tests/test_whitebox_comprehensive.py::TestAuthenticationViewsWhitebox::test_tc_001_r1_login_valid_credentials_admin PASSED [ 28%]
tests/test_whitebox_comprehensive.py::TestProductViewsWhitebox::test_tc_008_r1_product_add_api_valid PASSED [ 50%]
tests/test_whitebox_comprehensive.py::TestStockViewsWhitebox::test_tc_0012_r1_add_stock_api_valid PASSED [ 70%]
...
================ 100 passed, 2 skipped, 20 warnings in 12.14s =================
```

The test case numbers (TC-001-R1, TC-008-R1, etc.) are visible in the test function names!

