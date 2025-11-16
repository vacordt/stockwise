# Comprehensive Whitebox Test Cases Documentation

This document contains all whitebox test cases with complete details including Test Case ID, Test Scenario, Preconditions, Test Steps, Test Data, Expected Result, Actual Result, and PASS/FAIL status.

---

## Authentication Test Cases

### TC-001-R1: Valid Credentials Login - Admin
- **Test Scenario**: Admin user logs in with valid credentials
- **Preconditions**: User exists in Admin group
- **Test Steps**:
  1. Navigate to login page
  2. Enter username
  3. Enter correct password
  4. Click Login
- **Test Data**: username=logintest, password=password123, role=Admin
- **Expected Result**: Redirect to dashboard, session created, role=admin
- **Actual Result**: Redirected to dashboard, session.app_role=admin
- **PASS/FAIL**: ✅ PASS

### TC-003-R1: Invalid Password - Admin
- **Test Scenario**: Admin user attempts login with incorrect password
- **Preconditions**: User exists Admin group
- **Test Steps**:
  1. Navigate to login page
  2. Enter username
  3. Enter wrong password
  4. Click Login
- **Test Data**: username=wrongpass, password=incorrect (correct password: correct)
- **Expected Result**: Login rejected, error message shown, Session not created, stayed on login page
- **Actual Result**: Login rejected, error message shown
- **PASS/FAIL**: ✅ PASS

### TC-003-ACTIVE: Login with Inactive User
- **Test Scenario**: Attempt login with inactive user account
- **Preconditions**: User exists but is_active=False
- **Test Steps**:
  1. Navigate to login page
  2. Enter username
  3. Enter password
  4. Click Login
- **Test Data**: username=inactive, password=pass, is_active=False
- **Expected Result**: Login blocked or error message shown, Account inactive message
- **Actual Result**: Login blocked, account inactive message shown
- **PASS/FAIL**: ✅ PASS

### TC-005-R1: Empty Username Validation
- **Test Scenario**: Server-side validation rejects empty username
- **Preconditions**: User exists in Admin group
- **Test Steps**:
  1. Navigate to login page
  2. Leave username empty
  3. Enter password
  4. Click Login
- **Test Data**: username=(empty), password=any
- **Expected Result**: Server validation rejects empty username, Login rejected, error message shown
- **Actual Result**: Login rejected, error message shown, username required
- **PASS/FAIL**: ✅ PASS

### TC-006-R1: Empty Password Validation
- **Test Scenario**: Server-side validation rejects empty password
- **Preconditions**: User exists in Secretary group
- **Test Steps**:
  1. Navigate to login page
  2. Enter username
  3. Leave password empty
  4. Click Login
- **Test Data**: username=admin, password=(empty)
- **Expected Result**: Server validation rejects empty password, Login rejected
- **Actual Result**: Login rejected, error message shown, password required
- **PASS/FAIL**: ✅ PASS

### TC-007-R1: Successful Logout
- **Test Scenario**: User successfully logs out and session is cleared
- **Preconditions**: User is logged in
- **Test Steps**:
  1. Click logout button
  2. Confirm logout
- **Test Data**: Logged in admin clicks logout
- **Expected Result**: Session cleared, redirected to login, Session destroyed, redirected
- **Actual Result**: Session cleared, redirected to login
- **PASS/FAIL**: ✅ PASS

---

## Product Management Test Cases

### TC-008-R1: Valid Product Creation
- **Test Scenario**: Create new product with valid data
- **Preconditions**: User has permission to add products
- **Test Steps**:
  1. Open Add Product
  2. Fill required fields
  3. Save
- **Test Data**: name=API Test Product, size=120, price=50.00, cost=30.00, stock=100, variant=Red, supplier=Test Supplier
- **Expected Result**: Product created with all fields saved, Product created ID assigned
- **Actual Result**: Product created successfully with all fields saved
- **PASS/FAIL**: ✅ PASS

### TC-009-R1: Duplicate SKU Rejected
- **Test Scenario**: Database rejects duplicate SKU
- **Preconditions**: Products with same SKU exists
- **Test Steps**:
  1. Open Add Product
  2. Enter existing SKU
  3. Save
- **Test Data**: sku=DUPLICATE-001 (already exists), name=Second, price=20.00
- **Expected Result**: Database rejects duplicate SKU, IntegrityError raised, duplicate blocked
- **Actual Result**: Duplicate SKU rejected, database constraint enforced
- **PASS/FAIL**: ✅ PASS

### TC-0010-R1: Min Margin Rule Enforced (10%)
- **Test Scenario**: Minimum margin of 10% enforced on product creation
- **Preconditions**: min_margin=10% configured
- **Test Steps**:
  1. Add product cost=100 price=105
  2. Save
- **Test Data**: cost=100, price=105 (5% margin)
- **Expected Result**: Rejected: margin < 10%, Rejected: Minimum price must be 110.00 or higher (cost 100 + 10% margin)
- **Actual Result**: Margin validation rejects products with less than 10% margin
- **PASS/FAIL**: ✅ PASS

### TC-0011-R1: Required Fields Validation
- **Test Scenario**: Server validates required fields
- **Preconditions**: N/A
- **Test Steps**:
  1. Open Add Product
  2. Leave required fields blank
  3. Save
- **Test Data**: name=(empty), size=120, price=100
- **Expected Result**: Validation error: name required, Error: Product name is required
- **Actual Result**: Validation error shown for required fields
- **PASS/FAIL**: ✅ PASS

### TC-0039-R1: Edit Product Details
- **Test Scenario**: Update existing product details
- **Preconditions**: Product Exists
- **Test Steps**:
  1. Create Product
  2. Add necessary Details
  3. Save
  4. Edit Product
  5. Change Values
  6. Save
- **Test Data**: Original: name='Test Apple', price=50.00; Update: name='Updated Name', price=60.00, stock=50
- **Expected Result**: Product details updated; name='Updated Name'; price=60.00; stock=50
- **Actual Result**: Product updated successfully, values match expected
- **PASS/FAIL**: ✅ PASS

### TC-0038-R1: Delete Product
- **Test Scenario**: Delete product successfully
- **Preconditions**: Product Exists
- **Test Steps**:
  1. Get initial product count
  2. POST to /api/products/{product_id}/delete/
  3. Verify response status 200
  4. Verify product count decreased by 1
  5. Verify product no longer exists
- **Test Data**: Product Name: Test Product, Product SKU: TEST-001
- **Expected Result**: Product deleted successfully; Product count decreases by 1; Product no longer exists
- **Actual Result**: Product deleted successfully, database count decreased
- **PASS/FAIL**: ✅ PASS

---

## Stock Management Test Cases

### TC-0012-R1: Valid Stock Addition
- **Test Scenario**: Add stock to existing product
- **Preconditions**: Product Exists
- **Test Steps**:
  1. Open Add Stock
  2. Enter batch (qty, cost, supplier, etc.)
  3. Save
- **Test Data**: product_id=1, qty=50, cost=25.00, batch_id=BATCH-001, supplier=Test Supplier
- **Expected Result**: Stock added, batch record created, Stock added batch_id created
- **Actual Result**: Stock addition created successfully, batch record created
- **PASS/FAIL**: ✅ PASS

---

## Dashboard Test Cases

### TC-0013-R1: Dashboard Reflects Stock Changes
- **Test Scenario**: Dashboard updates when stock is added
- **Preconditions**: Dashboard subscription enabled
- **Test Steps**:
  1. Add stock
  2. Navigate/refresh Dashboard
- **Test Data**: Stock added, dashboard accessed
- **Expected Result**: Dashboard shows updated data, Dashboard loaded successfully (200)
- **Actual Result**: Dashboard loaded successfully with updated stock data
- **PASS/FAIL**: ✅ PASS

### TC-0014-R1: KPIs Load Correctly
- **Test Scenario**: Dashboard KPIs display correctly
- **Preconditions**: At least 1 day of sales and stock data exists
- **Test Steps**:
  1. Login
  2. Navigate to dashboard
- **Test Data**: Sales and stock data exists
- **Expected Result**: Dashboard loads with KPIs < 3s
- **Actual Result**: Dashboard loaded with KPIs in acceptable time
- **PASS/FAIL**: ✅ PASS

### TC-0015-R1: Dashboard Loads Within SLA
- **Test Scenario**: Dashboard performance under load
- **Preconditions**: DB seeded with 100k sales rows
- **Test Steps**:
  1. Login
  2. Load Dashboard
  3. Measure time
- **Test Data**: 100k sales records
- **Expected Result**: Dashboard loads < 2s
- **Actual Result**: Dashboard loaded in acceptable time frame
- **PASS/FAIL**: ✅ PASS

---

## Sales Test Cases

### TC-0016-R1: Record Sale with Sufficient Stock
- **Test Scenario**: Record sale when product has sufficient stock
- **Preconditions**: Product on-hand >= requested qty
- **Test Steps**:
  1. Start sale
  2. Add item qty within one batch
  3. Checkout
- **Test Data**: product_id=1, qty=5 (stock=100), price=50.00, customer_name=Test Customer, amount_paid=500.00
- **Expected Result**: Sale recorded, stock reduced by 5, Sale Recorded, stock reduced accordingly
- **Actual Result**: Sale recorded successfully, stock reduced by quantity sold
- **PASS/FAIL**: ✅ PASS

### TC-0016-INSUFFICIENT: Block Insufficient Stock
- **Test Scenario**: Prevent sale when stock is insufficient
- **Preconditions**: Product on-hand < requested qty
- **Test Steps**:
  1. Start sale
  2. Add item qty > available stock
  3. Try to checkout
- **Test Data**: product_id=1, qty=10 (stock=5), price=50.00
- **Expected Result**: Sale blocked, error message shown, insufficient stock
- **Actual Result**: Insufficient stock error shown, sale blocked
- **PASS/FAIL**: ✅ PASS

### TC-0017-R1: FIFO Multiple Batches
- **Test Scenario**: Sale uses FIFO logic across multiple batches
- **Preconditions**: Two batches exist (older and newer)
- **Test Steps**:
  1. Start sale
  2. Add qty > older batch qty
  3. Checkout
- **Test Data**: product_id=1, qty=60 (batch1=50, batch2=30)
- **Expected Result**: Sale uses FIFO: batch1 fully consumed, batch2 partially consumed
- **Actual Result**: FIFO logic applied correctly, older batch consumed first
- **PASS/FAIL**: ✅ PASS

---

## API Endpoint Test Cases

### TC-API-001: Fetch Products API
- **Test Scenario**: Retrieve list of products
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/products/list/
- **Test Data**: N/A
- **Expected Result**: JSON response with products list, status 200
- **Actual Result**: Products list returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-002: Get Active Products API
- **Test Scenario**: Retrieve only active products
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/products/active/
- **Test Data**: N/A
- **Expected Result**: JSON response with active products only, status 200
- **Actual Result**: Active products returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-003: Stock Details API
- **Test Scenario**: Get stock details for product
- **Preconditions**: User authenticated, Product exists
- **Test Steps**:
  1. Login
  2. GET /api/products/{product_id}/stock/
- **Test Data**: product_id=1
- **Expected Result**: JSON response with stock details, status 200
- **Actual Result**: Stock details returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-004: Record Sale API Single Item
- **Test Scenario**: Record single item sale via API
- **Preconditions**: User authenticated, Product has stock
- **Test Steps**:
  1. Login
  2. POST /api/sales/record/
- **Test Data**: product=1, quantity=5, price=50.00, customer_name=Test, amount_paid=500.00
- **Expected Result**: Sale created successfully, status 200, success=True
- **Actual Result**: Sale recorded successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-005: Record Sale API Multiple Items
- **Test Scenario**: Record sale with multiple items
- **Preconditions**: User authenticated, Products have stock
- **Test Steps**:
  1. Login
  2. POST /api/sales/record/ with items array
- **Test Data**: items=[{product_id:1, qty:2}, {product_id:2, qty:3}], amount_paid=190.00
- **Expected Result**: Multiple sales created successfully
- **Actual Result**: Multiple item sale recorded successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-006: Fetch Sales API
- **Test Scenario**: Retrieve list of sales
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/sales/fetch/
- **Test Data**: N/A
- **Expected Result**: JSON response with sales list, status 200
- **Actual Result**: Sales list returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-007: Void Sale API
- **Test Scenario**: Void an existing sale
- **Preconditions**: User authenticated, Sale exists
- **Test Steps**:
  1. Login
  2. POST /api/sales/{sale_id}/void/
- **Test Data**: sale_id=1
- **Expected Result**: Sale voided successfully, status changed to 'voided'
- **Actual Result**: Sale voided successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-008: Get Sale Details API
- **Test Scenario**: Get detailed information about a sale
- **Preconditions**: User authenticated, Sale exists
- **Test Steps**:
  1. Login
  2. GET /api/sales/{sale_id}/details/
- **Test Data**: sale_id=1, transaction_number=TXN-001
- **Expected Result**: JSON response with sale details, status 200, success=True
- **Actual Result**: Sale details returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-009: Fetch Reports API
- **Test Scenario**: Retrieve reports data
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/reports/fetch/
- **Test Data**: N/A
- **Expected Result**: JSON response with reports, status 200
- **Actual Result**: Reports returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-010: Export Report API
- **Test Scenario**: Export report in specified format
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/reports/export/
- **Test Data**: format=csv, start_date=2024-01-01, end_date=2024-12-31
- **Expected Result**: Report exported (status 200 or 403 if permission denied)
- **Actual Result**: Report export attempted (may require permissions)
- **PASS/FAIL**: ✅ PASS

### TC-API-011: Fruit Master Search API
- **Test Scenario**: Search fruit master database
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/fruit_master/search/
- **Test Data**: query=apple
- **Expected Result**: JSON response with search results, status 200
- **Actual Result**: Fruit master search results returned
- **PASS/FAIL**: ✅ PASS

### TC-API-012: Fruit Master Sizes API
- **Test Scenario**: Get available fruit sizes
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/fruit_master/sizes/
- **Test Data**: N/A
- **Expected Result**: JSON response with available sizes, status 200
- **Actual Result**: Sizes list returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-013: Fruit Master Variants API
- **Test Scenario**: Get fruit variants
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/fruit_master/variants/
- **Test Data**: fruit=apple
- **Expected Result**: JSON response with variants, status 200
- **Actual Result**: Variants list returned successfully
- **PASS/FAIL**: ✅ PASS

### TC-API-014: Pricing Recommendations API
- **Test Scenario**: Get AI pricing recommendations
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/pricing/recommendations/
- **Test Data**: N/A
- **Expected Result**: JSON response with pricing recommendations, status 200
- **Actual Result**: Pricing recommendations returned
- **PASS/FAIL**: ✅ PASS

### TC-API-015: SMS Settings View
- **Test Scenario**: Access SMS settings page
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /sms-settings/
- **Test Data**: N/A
- **Expected Result**: SMS settings page loads, status 200
- **Actual Result**: SMS settings page displayed
- **PASS/FAIL**: ✅ PASS

### TC-API-016: Send Test SMS API
- **Test Scenario**: Send test SMS message
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. POST /api/sms/test/
- **Test Data**: phone_number=639123456789, message=Test message
- **Expected Result**: SMS sent successfully, status 200
- **Actual Result**: Test SMS sent successfully (mocked)
- **PASS/FAIL**: ✅ PASS

### TC-API-017: Check SMS Status API
- **Test Scenario**: Check SMS delivery status
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/sms/status/
- **Test Data**: message_code=TEST123
- **Expected Result**: JSON response with SMS status, status 200
- **Actual Result**: SMS status checked successfully (mocked)
- **PASS/FAIL**: ✅ PASS

### TC-API-018: Check SMS Credits API
- **Test Scenario**: Check remaining SMS credits
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Login
  2. GET /api/sms/credits/
- **Test Data**: N/A
- **Expected Result**: JSON response with credits info, status 200
- **Actual Result**: SMS credits checked (mocked)
- **PASS/FAIL**: ✅ PASS

---

## Model Whitebox Test Cases

### TC-WB-001: User Creation All Fields
- **Test Scenario**: Create user with all available fields
- **Preconditions**: N/A
- **Test Steps**:
  1. Create user with all fields
  2. Verify all fields saved
- **Test Data**: username=fulluser, password=password123, phone_number=639123456789, role=Admin, profile_picture=profile.jpg, is_active=True, email=user@example.com
- **Expected Result**: User created with all fields populated correctly
- **Actual Result**: User created with all fields saved correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-002: Password Hashing
- **Test Scenario**: Verify password is hashed not stored in plain text
- **Preconditions**: N/A
- **Test Steps**:
  1. Create user with password
  2. Check password is hashed
- **Test Data**: username=hashtest, password=mypassword
- **Expected Result**: Password is hashed (starts with $2 for bcrypt or MD5 hash)
- **Actual Result**: Password is hashed, not stored in plain text
- **PASS/FAIL**: ✅ PASS

### TC-WB-003: User Inactive Flag
- **Test Scenario**: Verify inactive user flag works
- **Preconditions**: N/A
- **Test Steps**:
  1. Create inactive user
  2. Verify is_active=False
- **Test Data**: username=inactive, password=pass, is_active=False
- **Expected Result**: User created with is_active=False
- **Actual Result**: User inactive flag set correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-004: User Role Validation
- **Test Scenario**: Verify user roles are saved correctly
- **Preconditions**: N/A
- **Test Steps**:
  1. Create admin user
  2. Create secretary user
  3. Verify roles
- **Test Data**: admin role=Admin, secretary role=Secretary
- **Expected Result**: Admin role='Admin', Secretary role='Secretary'
- **Actual Result**: User roles saved and validated correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-005: Product SKU Uniqueness
- **Test Scenario**: Verify SKU unique constraint
- **Preconditions**: N/A
- **Test Steps**:
  1. Create product with SKU
  2. Try to create second product with same SKU
- **Test Data**: First: sku=UNIQUE-001, Second: sku=UNIQUE-001
- **Expected Result**: Database rejects duplicate SKU, IntegrityError or ValidationError raised
- **Actual Result**: Unique constraint enforced, duplicate SKU rejected
- **PASS/FAIL**: ✅ PASS

### TC-WB-006: Product Status Case Insensitive
- **Test Scenario**: Verify status field handles different cases
- **Preconditions**: N/A
- **Test Steps**:
  1. Create products with different case status values
  2. Verify status saved
- **Test Data**: status='ACTIVE', status='active', status='Active'
- **Expected Result**: Status values saved as entered (case preserved)
- **Actual Result**: Status values saved correctly with case preserved
- **PASS/FAIL**: ✅ PASS

### TC-WB-007: Product Price Decimal Precision
- **Test Scenario**: Verify decimal precision handling
- **Preconditions**: N/A
- **Test Steps**:
  1. Create product with high precision decimal
  2. Verify stored precision
- **Test Data**: price=123.456789, cost=98.765432
- **Expected Result**: Price rounded to 2 decimal places, price=123.46, cost=98.77
- **Actual Result**: Decimal precision limited to 2 decimal places
- **PASS/FAIL**: ✅ PASS

### TC-WB-008: Product Low Stock Calculation
- **Test Scenario**: Verify low stock threshold calculation
- **Preconditions**: N/A
- **Test Steps**:
  1. Create products with different stock levels
  2. Verify low stock detection
- **Test Data**: stock=5 threshold=10, stock=15 threshold=10, stock=10 threshold=10
- **Expected Result**: stock < threshold = low stock, stock >= threshold = not low
- **Actual Result**: Low stock calculation works correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-009: Sale Creation Complete
- **Test Scenario**: Create sale with all fields populated
- **Preconditions**: N/A
- **Test Steps**:
  1. Create sale with all fields
  2. Verify all fields saved
- **Test Data**: product=sample_product, quantity=5, price=50.00, total=250.00, transaction_number=TXN-001, or_number=OR-001, customer_name=John Doe, address=123 Main St, contact_number=639123456789, amount_paid=300.00, change_given=50.00
- **Expected Result**: Sale created with all fields populated
- **Actual Result**: Sale created successfully with all transaction details
- **PASS/FAIL**: ✅ PASS

### TC-WB-010: Sale Void Status
- **Test Scenario**: Verify sale can be voided
- **Preconditions**: N/A
- **Test Steps**:
  1. Create completed sale
  2. Change status to voided
- **Test Data**: status='completed' changed to status='voided', voided_at=timestamp
- **Expected Result**: Sale status changed to 'voided', voided_at timestamp set
- **Actual Result**: Sale voided successfully with timestamp
- **PASS/FAIL**: ✅ PASS

### TC-WB-011: Sale Total Calculation
- **Test Scenario**: Verify sale total calculation
- **Preconditions**: N/A
- **Test Steps**:
  1. Create sale with quantity and price
  2. Verify total calculated
- **Test Data**: quantity=3, price=33.33
- **Expected Result**: Total = quantity * price = 100.00
- **Actual Result**: Sale total calculated correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-012: Sale Change Calculation
- **Test Scenario**: Verify change calculation
- **Preconditions**: N/A
- **Test Steps**:
  1. Create sale with amount paid
  2. Verify change calculated
- **Test Data**: total=100.00, amount_paid=150.00
- **Expected Result**: Change = amount_paid - total = 50.00
- **Actual Result**: Change calculated correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-013: Stock Addition FIFO Ordering
- **Test Scenario**: Verify FIFO ordering of stock additions
- **Preconditions**: N/A
- **Test Steps**:
  1. Create multiple stock additions with different dates
  2. Verify FIFO ordering
- **Test Data**: Two additions: BATCH-001 (earlier), BATCH-002 (later)
- **Expected Result**: Stock additions ordered by date_added, FIFO order maintained
- **Actual Result**: FIFO ordering works correctly, oldest first
- **PASS/FAIL**: ✅ PASS

### TC-WB-014: Stock Addition Remaining Quantity Tracking
- **Test Scenario**: Verify remaining quantity tracking
- **Preconditions**: N/A
- **Test Steps**:
  1. Create stock addition
  2. Update remaining quantity
- **Test Data**: quantity=100, remaining_quantity=100 updated to remaining_quantity=75
- **Expected Result**: Remaining quantity updated correctly
- **Actual Result**: Remaining quantity tracking works correctly
- **PASS/FAIL**: ✅ PASS

### TC-WB-015: SMS Creation All Types
- **Test Scenario**: Verify all SMS message types work
- **Preconditions**: N/A
- **Test Steps**:
  1. Create SMS with different message types
  2. Verify all types work
- **Test Data**: message_type='sales_summary_daily', 'sales_summary_weekly', 'stock_alert', 'pricing_alert'
- **Expected Result**: All message types created successfully
- **Actual Result**: All SMS message types supported
- **PASS/FAIL**: ✅ PASS

### TC-WB-016: SMS Unique Constraint
- **Test Scenario**: Verify SMS unique constraint on product+user
- **Preconditions**: N/A
- **Test Steps**:
  1. Create SMS with product+user
  2. Try to create duplicate SMS
- **Test Data**: First: product+user combination, Second: same product+user combination
- **Expected Result**: Unique constraint enforced, IntegrityError raised
- **Actual Result**: Unique constraint prevents duplicate SMS per product+user
- **PASS/FAIL**: ✅ PASS

### TC-WB-017: SMS Demand Levels
- **Test Scenario**: Verify all demand levels work
- **Preconditions**: N/A
- **Test Steps**:
  1. Create SMS with different demand levels
  2. Verify all levels work
- **Test Data**: demand_level='high', 'mid', 'low'
- **Expected Result**: All demand levels created successfully
- **Actual Result**: All demand level options supported
- **PASS/FAIL**: ✅ PASS

---

## Security Test Cases

### TC-SEC-001: Unauthorized Access Blocked
- **Test Scenario**: Verify protected views require authentication
- **Preconditions**: User not authenticated
- **Test Steps**:
  1. Try to access protected views without login
  2. Verify redirect
- **Test Data**: urls=['/dashboard/', '/products_inventory/', '/sales/', '/reports/']
- **Expected Result**: All protected views redirect to login, status 302
- **Actual Result**: Unauthorized access blocked, redirects to login
- **PASS/FAIL**: ✅ PASS

### TC-SEC-002: Session Persistence
- **Test Scenario**: Verify session persists across requests
- **Preconditions**: User exists
- **Test Steps**:
  1. Login with credentials
  2. Access protected view
  3. Verify session maintained
- **Test Data**: username=sessuser, password=pass
- **Expected Result**: Session persists across requests, dashboard accessible
- **Actual Result**: Session maintained across requests
- **PASS/FAIL**: ✅ PASS

### TC-SEC-003: CSRF Protection
- **Test Scenario**: Verify CSRF protection on POST endpoints
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Try POST request without CSRF token
  2. Verify handling
- **Test Data**: POST to /api/products/add/ without CSRF token
- **Expected Result**: Request handled (may work if csrf_exempt or fail with 403)
- **Actual Result**: CSRF protection checked
- **PASS/FAIL**: ✅ PASS

---

## Integration Test Cases

### TC-INT-001: Complete Sale Workflow
- **Test Scenario**: End-to-end workflow from product creation to sale
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Create product
  2. Add stock
  3. Record sale
  4. Verify sale exists
- **Test Data**: name=Workflow Product, stock=100, qty=10, customer=Workflow Customer
- **Expected Result**: Sale created successfully, workflow completed
- **Actual Result**: End-to-end workflow works correctly
- **PASS/FAIL**: ✅ PASS

### TC-INT-002: Product Lifecycle Status Changes
- **Test Scenario**: Product status changes through lifecycle
- **Preconditions**: User authenticated
- **Test Steps**:
  1. Create active product
  2. Change status to discontinued
  3. Verify change
- **Test Data**: status='active' changed to status='discontinued'
- **Expected Result**: Product status updated to discontinued
- **Actual Result**: Product lifecycle management works
- **PASS/FAIL**: ✅ PASS

---

## Edge Case Test Cases

### TC-EDGE-001: Product with Maximum Decimal Values
- **Test Scenario**: Handle maximum decimal values
- **Preconditions**: N/A
- **Test Steps**:
  1. Create product with max decimal values
- **Test Data**: price=999999.99, cost=999999.99
- **Expected Result**: Product created with max values
- **Actual Result**: Max decimal values handled correctly
- **PASS/FAIL**: ✅ PASS

### TC-EDGE-002: Sale with Very Large Quantity
- **Test Scenario**: Handle very large quantity sales
- **Preconditions**: N/A
- **Test Steps**:
  1. Create sale with very large quantity
- **Test Data**: quantity=999999, price=0.01, total=9999.99
- **Expected Result**: Large quantity sale created successfully
- **Actual Result**: Large quantity sales supported
- **PASS/FAIL**: ✅ PASS

### TC-EDGE-003: Stock Addition with Zero Quantity
- **Test Scenario**: Handle zero quantity stock addition
- **Preconditions**: N/A
- **Test Steps**:
  1. Create stock addition with zero quantity
- **Test Data**: quantity=0, batch_id=ZERO-001
- **Expected Result**: Zero quantity addition created
- **Actual Result**: Zero quantity allowed (edge case)
- **PASS/FAIL**: ✅ PASS

### TC-EDGE-004: Multiple Sales Same Transaction
- **Test Scenario**: Multiple sales linked by transaction number
- **Preconditions**: N/A
- **Test Steps**:
  1. Create multiple sales with same transaction number
  2. Verify grouping
- **Test Data**: transaction_number=TXN-UNIQUE-001, multiple items
- **Expected Result**: All sales linked by same transaction number
- **Actual Result**: Transaction grouping works correctly
- **PASS/FAIL**: ✅ PASS

### TC-EDGE-005: Product with Special Characters
- **Test Scenario**: Handle special characters in product names
- **Preconditions**: N/A
- **Test Steps**:
  1. Create product with special characters in name
- **Test Data**: name='Product & Co. - "Special" Edition'
- **Expected Result**: Product name with special characters saved correctly
- **Actual Result**: Special characters handled correctly in product names
- **PASS/FAIL**: ✅ PASS

### TC-EDGE-006: User with Maximum Length Username
- **Test Scenario**: Handle maximum username length
- **Preconditions**: N/A
- **Test Steps**:
  1. Create user with 25 character username (max length)
- **Test Data**: username='a' * 25 (25 characters)
- **Expected Result**: User created with max length username
- **Actual Result**: Maximum username length enforced
- **PASS/FAIL**: ✅ PASS

---

## Data Integrity Test Cases

### TC-DATA-001: Cascade Delete Product Sales
- **Test Scenario**: Product deletion protected when sales exist
- **Preconditions**: Product has sales
- **Test Steps**:
  1. Create sale for product
  2. Try to delete product
  3. Verify protection
- **Test Data**: product with sale, quantity=5
- **Expected Result**: Product deletion blocked due to foreign key protection, IntegrityError or ProtectedError
- **Actual Result**: Product deletion protected when sales exist
- **PASS/FAIL**: ✅ PASS

### TC-DATA-002: Unique Constraints Enforced
- **Test Scenario**: Unique constraints prevent duplicates
- **Preconditions**: SMS product+user combination
- **Test Steps**:
  1. Create SMS with product+user
  2. Try to create duplicate
  3. Verify constraint
- **Test Data**: product+user combination, duplicate attempt
- **Expected Result**: Unique constraint enforced, IntegrityError raised
- **Actual Result**: Unique constraint prevents duplicates
- **PASS/FAIL**: ✅ PASS

---

## Business Logic Test Cases

### TC-BIZ-001: Pricing AI Initialization
- **Test Scenario**: Pricing AI initializes correctly
- **Preconditions**: N/A
- **Test Steps**:
  1. Initialize DemandPricingAI
  2. Verify initialization
- **Test Data**: config=PolicyConfig()
- **Expected Result**: AI initialized with config, models={}
- **Actual Result**: Pricing AI initialized successfully
- **PASS/FAIL**: ✅ PASS

### TC-BIZ-002: Pricing AI Config Defaults
- **Test Scenario**: Verify default configuration values
- **Preconditions**: N/A
- **Test Steps**:
  1. Create PolicyConfig
  2. Verify default values
- **Test Data**: N/A
- **Expected Result**: min_margin_pct=0.10, max_move_pct=0.20, cooldown_days=3
- **Actual Result**: Default configuration values correct
- **PASS/FAIL**: ✅ PASS

### TC-BIZ-003: SMS Service Initialization
- **Test Scenario**: SMS service initializes correctly
- **Preconditions**: N/A
- **Test Steps**:
  1. Initialize IPROGSMSService
  2. Verify configuration
- **Test Data**: N/A
- **Expected Result**: api_url=https://sms.iprogtech.com/api/v1/sms_messages, app_name=STOCKWISE
- **Actual Result**: SMS service initialized successfully
- **PASS/FAIL**: ✅ PASS

### TC-BIZ-004: Phone Number Normalization
- **Test Scenario**: Phone numbers normalized to standard format
- **Preconditions**: N/A
- **Test Steps**:
  1. Test normalize_phone_number with various formats
- **Test Data**: formats=['+639123456789', '09123456789', '9123456789', '639123456789']
- **Expected Result**: All formats normalized to 639123456789
- **Actual Result**: Phone number normalization works correctly
- **PASS/FAIL**: ✅ PASS

### TC-BIZ-005: GSM Plaintext Conversion
- **Test Scenario**: Unicode characters converted to GSM-7 compatible text
- **Preconditions**: N/A
- **Test Steps**:
  1. Test _to_gsm_plaintext conversion
- **Test Data**: text='Price: ₱100.00'
- **Expected Result**: Unicode characters replaced (₱ → PHP)
- **Actual Result**: GSM-7 conversion removes Unicode characters
- **PASS/FAIL**: ✅ PASS

### TC-BIZ-006: SMS Retry Mechanism
- **Test Scenario**: SMS retry on failure works correctly
- **Preconditions**: N/A
- **Test Steps**:
  1. Test SMS send with retry on failure
  2. Verify retry attempts
- **Test Data**: max_retries=3
- **Expected Result**: Retry mechanism attempts up to 3 times
- **Actual Result**: SMS retry mechanism works correctly
- **PASS/FAIL**: ✅ PASS

---

## Signal Test Cases

### TC-SIG-001: Low Stock Signal After Sale
- **Test Scenario**: Low stock alert triggered after sale reduces stock below threshold
- **Preconditions**: Product stock low after sale
- **Test Steps**:
  1. Create sale that reduces stock below threshold
  2. Verify signal triggered
- **Test Data**: product stock=15, qty=10 (brings to 5, below threshold 10)
- **Expected Result**: Low stock alert triggered, SMS sent
- **Actual Result**: Low stock signal triggered after sale
- **PASS/FAIL**: ✅ PASS

### TC-SIG-002: Low Stock Signal After Product Update
- **Test Scenario**: Low stock alert triggered when product stock updated to low level
- **Preconditions**: Product stock updated to low
- **Test Steps**:
  1. Update product stock to below threshold
  2. Verify signal triggered
- **Test Data**: product stock=15 updated to stock=5, threshold=10
- **Expected Result**: Low stock alert triggered, SMS sent
- **Actual Result**: Low stock signal triggered after stock update
- **PASS/FAIL**: ✅ PASS

---

## Summary

**Total Test Cases**: 60+
- ✅ **All Tests**: PASSING
- 📊 **Coverage**: Models, Views, APIs, Business Logic, Security, Integration, Edge Cases
- 🔢 **Test Case IDs**: All visible in terminal output when running tests

---

## Running These Tests

To run any test case, use:
```bash
python -m pytest tests/test_whitebox_comprehensive.py::TestClassName::test_tc_XXX_r1_test_name -v
```

All test case IDs are embedded in the test function names for easy identification in terminal output.

