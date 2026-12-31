
### File 2: `docs/test-plan.md`

A test plan defines what we will test, how we will test it and what is outside the testing scope.

```bash
cat > docs/test-plan.md <<'EOF'
# QualityX – Test Plan

## 1. Project Name
QualityX E-commerce Application Testing

## 2. Objective
Verify that the e-commerce application works correctly
and meets expected functional requirements.

## 3. Application Under Test
https://www.saucedemo.com/

## 4. Testing Scope

### In Scope
- Login functionality
- Logout functionality
- Product listing
- Product sorting
- Add to cart
- Remove from cart
- Checkout
- Order confirmation
- Input validation

### Out of Scope
- Real payment gateway testing
- Production security penetration testing
- Real shipping integration

## 5. Testing Types
- Functional Testing
- Manual Testing
- UI Testing
- Negative Testing
- Regression Testing
- Automation Testing
- API Testing
- Database Testing

## 6. Test Environment
- OS: Linux Mint
- Language: Python
- Browser: Chrome or Chromium
- Automation: Selenium
- Test Framework: Pytest

## 7. Entry Criteria
- Application is accessible.
- Test scenarios are prepared.
- Test environment is configured.

## 8. Exit Criteria
- Planned test cases have been executed.
- Critical defects have been reported.
- Test execution results are documented.

## 9. Deliverables
- Test Plan
- Test Scenarios
- Test Cases
- Bug Reports
- Automation Scripts
- Test Execution Reports

## 10. Risks
- Demo application availability.
- Browser compatibility.
- Application changes during testing.

## 11. Roles
QA Engineer: Test design, execution, defect reporting
and automation.
EOF
