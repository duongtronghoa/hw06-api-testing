# Bug Report

Five business defects were reproduced with ordinary accounts in the disposable EShop fixture. Each response and before/after trace comes from Newman and the independent local SQLite snapshot. This report groups 33 failed cases by the verified business rules.

Environment: Windows, Node.js v25.9.0, http://127.0.0.1:3000, EShop commit 85af3ba875c88283615e22cb108f13e2fccaf0e9.

## BUG-A-01 · Profile update accepts and persists a phone outside the documented format

Requirement: FR-04; API §2.2.

Precondition: Log in as the seeded ordinary user on a disposable local EShop. Start with a profile whose phone is valid.

Procedure: Open the profile update operation with ordinary credentials. Submit valid profile fields with the phone `091234567` and compare the persisted phone with the baseline.

Representative request: PUT http://127.0.0.1:3000/api/users/me. Case: A-001.

Expected: Reject a phone with nine digits and preserve the saved profile.

Actual: HTTP 200 and SQLite shows the exact nine-digit phone in the updated profile.

Severity Medium. Priority High. Case outcomes independently reproduced in per-API and full local runs and the hosted full run.

Related cases: A-001, A-004, A-005, A-006, A-007, A-009, A-010, A-011, A-012, A-013, A-038, A-103, A-105.

[GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/1) · [Remediation comment](https://github.com/duongtronghoa/hw06-api-testing/issues/1#issuecomment-7451268001) · [Newman trace](../evidence/bugs/BUG-A-01.json) · [Local full run row](../evidence/original-sut/full/Newman_Report.html#A-001) · [Newman screenshot](../evidence/screenshots/bug-a-01.png) · [Issue page with attachment](../evidence/screenshots/issue-1.png) · [Live attachment](https://github.com/user-attachments/assets/0096ee77-9b39-4caf-8b53-24aef28a807c)

## BUG-B-01 · Order cancellation allows the owner to cancel an order in shipping

Requirement: FR-10 owner state guard; API §4.6.

Precondition: Use an owned order in shipping on the disposable fixture server.

Procedure: As the ordinary owner, use the normal cancel operation for the fixture order and review the persisted order status.

Representative request: PUT http://127.0.0.1:3000/api/orders/3/cancel. Case: B-003.

Expected: An ordinary owner's shipping order remains in shipping and the API reports a business error.

Actual: HTTP 200 and the owner's order changes from shipping to canceled.

Severity High. Priority High. Case outcomes independently reproduced in per-API and full local runs and the hosted full run.

Related cases: B-003.

[GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/2) · [Remediation comment](https://github.com/duongtronghoa/hw06-api-testing/issues/2#issuecomment-7451268272) · [Newman trace](../evidence/bugs/BUG-B-01.json) · [Local full run row](../evidence/original-sut/full/Newman_Report.html#B-003) · [Newman screenshot](../evidence/screenshots/bug-b-01.png) · [Issue page with attachment](../evidence/screenshots/issue-2.png) · [Live attachment](https://github.com/user-attachments/assets/6b8f38f6-698c-4552-b602-16b925fd240a)

## BUG-C-01 · Product creation persists names outside the required name domain

Requirement: FR-15 name presence and length; API §3.3.

Precondition: Use the ordinary seeded administrator and an existing category in disposable EShop.

Procedure: Create a product with a 256-character name, a valid positive price, and an existing category. Check whether a row was inserted.

Representative request: POST http://127.0.0.1:3000/api/products. Case: C-003.

Expected: Reject names longer than 255 characters and missing or empty required names. No row is inserted.

Actual: HTTP 200 and the newly created row holds the submitted 256-character name. Missing, null, and empty names are also persisted in separate cases.

Severity Medium. Priority High. Case outcomes independently reproduced in per-API and full local runs and the hosted full run.

Related cases: C-003, C-005, C-007, C-008, C-102, C-103.

[GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/3) · [Remediation comment](https://github.com/duongtronghoa/hw06-api-testing/issues/3#issuecomment-7451268601) · [Newman trace](../evidence/bugs/BUG-C-01.json) · [Local full run row](../evidence/original-sut/full/Newman_Report.html#C-003) · [Newman screenshot](../evidence/screenshots/bug-c-01.png) · [Issue page with attachment](../evidence/screenshots/issue-3.png) · [Live attachment](https://github.com/user-attachments/assets/7748e202-d56a-47ad-9763-ee81f199d70c)

## BUG-C-02 · Product creation persists nonpositive, missing, or mistyped prices

Requirement: FR-15 required positive numeric price; API §3.3.

Precondition: Use the ordinary seeded administrator and an existing category in disposable EShop.

Procedure: Create a product with ordinary valid fields and numeric price `0`. Check the resulting row count and price.

Representative request: POST http://127.0.0.1:3000/api/products. Case: C-011.

Expected: Reject zero, negative, or missing/non-numeric prices and leave the product inventory unchanged.

Actual: HTTP 200 and a new product row with price zero. Other invalid price classes are recorded separately.

Severity High. Priority High. Case outcomes independently reproduced in per-API and full local runs and the hosted full run.

Related cases: C-011, C-013, C-016, C-017, C-018, C-019, C-020, C-038.

[GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/4) · [Remediation comment](https://github.com/duongtronghoa/hw06-api-testing/issues/4#issuecomment-7451268945) · [Newman trace](../evidence/bugs/BUG-C-02.json) · [Local full run row](../evidence/original-sut/full/Newman_Report.html#C-011) · [Newman screenshot](../evidence/screenshots/bug-c-02.png) · [Issue page with attachment](../evidence/screenshots/issue-4.png) · [Live attachment](https://github.com/user-attachments/assets/b3fa20d4-350b-44eb-a0e1-bd812c33b737)

## BUG-C-03 · Product creation persists absent or missing category references

Requirement: FR-15 existing category requirement; API §3.3.

Precondition: Use the ordinary seeded administrator. Verify category 999999999 is absent from disposable EShop.

Procedure: Create a product with ordinary valid name and price and category `999999999`. Check whether the resulting row references a category from the seeded list.

Representative request: POST http://127.0.0.1:3000/api/products. Case: C-022.

Expected: Reject category references absent from the current category list, with no orphan product row.

Actual: HTTP 200 and SQLite shows a new product referring to the known absent category `999999999`.

Severity Medium. Priority High. Case outcomes independently reproduced in per-API and full local runs and the hosted full run.

Related cases: C-022, C-023, C-024, C-026, C-103, C-104.

[GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/5) · [Remediation comment](https://github.com/duongtronghoa/hw06-api-testing/issues/5#issuecomment-7451269194) · [Newman trace](../evidence/bugs/BUG-C-03.json) · [Local full run row](../evidence/original-sut/full/Newman_Report.html#C-022) · [Newman screenshot](../evidence/screenshots/bug-c-03.png) · [Issue page with attachment](../evidence/screenshots/issue-5.png) · [Live attachment](https://github.com/user-attachments/assets/8c975581-88ea-4f07-9b8d-bd40d633c136)

## Reaudit notes

A-009, A-012 and A-013 joined BUG-A-01 after adding the populated-phone postcondition. A-014, A-015 and A-026 document clearing or omission without assuming exact semantics. C-016 and C-017 remain grouped under BUG-C-02 because FR-15 applies to the wire input. A coercion policy could change the numeric-string oracle if the course or API contract documents it.

Read-only control discrepancies from the selected source paths are documented in Security Review. This report and its public Issues contain the dynamically verified business defects.

## Fixed SUT verification, with Original SUT evidence preserved

The pinned Original still reproduced all 33 failing business cases. The five existing Issues remain evidence about that revision. The separately patched SUT was used to verify fixes only. [Fix ledger](Fixed_SUT_Fixes.md) · [Static Review](Static_Case_Review.md)

Representative requests from the local Original execution and complete recorded JSON envelopes are below. Tokens are redacted. Request paths use the fixture order ID allocated in that run.

### BUG-A-01 · A-001

PUT http://127.0.0.1:3000/api/users/me  
X-Student-Id: 23120127 · Authorization: redacted  
JSON body: {"name":"HW06 Fixture","phone":"091234567","shipping_address":"101 Test Street"}

HTTP 200 · `{"message": "Profile updated"}`.

Fixture: Log in as the seeded ordinary user on a disposable local EShop. Start with a profile whose phone is valid.

Severity Medium because this defect compromises stored contact details. Priority High because it violates FR-04; API §2.2.

[Local Original trace](../evidence/original-sut/full/Newman_Report.html#A-001) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#A-001) · [GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/1)

### BUG-B-01 · B-003

PUT http://127.0.0.1:3000/api/orders/3/cancel  
X-Student-Id: 23120127 · Authorization: redacted  
JSON body: (omitted)

HTTP 200 · `{"message": "Order canceled successfully"}`.

Fixture: Use an owned order in shipping on the disposable fixture server.

Severity High because this defect compromises fulfillment state. Priority High because it violates FR-10 owner state guard; API §4.6.

[Local Original trace](../evidence/original-sut/full/Newman_Report.html#B-003) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#B-003) · [GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/2)

### BUG-C-01 · C-003

POST http://127.0.0.1:3000/api/products  
X-Student-Id: 23120127 · Authorization: redacted  
JSON body: {"name":"CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC","price":100000,"description":"Fictional QA product","imageUrl":"https://example.com/product.png","category_id":1}

HTTP 200 · `{"message": "Product created", "id": 8}`.

Fixture: Use the ordinary seeded administrator and an existing category in disposable EShop.

Severity Medium because this defect compromises catalog data integrity. Priority High because it violates FR-15 name presence and length; API §3.3.

[Local Original trace](../evidence/original-sut/full/Newman_Report.html#C-003) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#C-003) · [GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/3)

### BUG-C-02 · C-011

POST http://127.0.0.1:3000/api/products  
X-Student-Id: 23120127 · Authorization: redacted  
JSON body: {"name":"Zero Price Fixture","price":0,"description":"Fictional QA product","imageUrl":"https://example.com/product.png","category_id":1}

HTTP 200 · `{"message": "Product created", "id": 16}`.

Fixture: Use the ordinary seeded administrator and an existing category in disposable EShop.

Severity High because this defect compromises catalog data integrity. Priority High because it violates FR-15 required positive numeric price; API §3.3.

[Local Original trace](../evidence/original-sut/full/Newman_Report.html#C-011) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#C-011) · [GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/4)

### BUG-C-03 · C-022

POST http://127.0.0.1:3000/api/products  
X-Student-Id: 23120127 · Authorization: redacted  
JSON body: {"name":"Absent Category Fixture","price":100000,"description":"Fictional QA product","imageUrl":"https://example.com/product.png","category_id":999999999}

HTTP 200 · `{"message": "Product created", "id": 27}`.

Fixture: Use the ordinary seeded administrator. Verify category 999999999 is absent from disposable EShop.

Severity Medium because this defect compromises catalog data integrity. Priority High because it violates FR-15 existing category requirement; API §3.3.

[Local Original trace](../evidence/original-sut/full/Newman_Report.html#C-022) · [Hosted Original case](../evidence/original-sut/hosted-47609311711/Newman_Report.html#C-022) · [GitHub Issue](https://github.com/duongtronghoa/hw06-api-testing/issues/5)

## Source-confirmed defects

Six source-confirmed groups are recorded in a separate [defect register](Source_Defect_Register.md). Three concern selected API paths and three concern adjacent surfaces. Their source evidence and patch verification are separate from the five HTTP business defects and existing GitHub Issues.
