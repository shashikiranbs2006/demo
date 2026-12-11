# Local Repository Testing Agent — Scan Report

## Executive Summary

- **Repository Path:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse`
- **Scan Timestamp:** `2026-12-11T09:31:33.156972+00:00`
- **Execution Duration:** `98.29s`
- **Detected Languages:** javascript, python
- **Source Folder Integrity:** ✅ 100% Untouched (Verified)

### Metric Breakdown

| Metric | Count |
| --- | --- |
| Source Files Scanned | `7` |
| Code Symbols Analyzed | `12` |
| Test Candidates Generated | `46` |
| Total Tests Executed | `46` |
| **Verified Failures (Reproduced)** | **`18`** |
| Leads to Investigate | `0` |
| Setup Gaps / Blocked | `0` |

---

## 1. Verified Failures (18)

> [!IMPORTANT]
> A finding is **verified** only when the generated test observes the failure and an independent replay reproduces it. Each entry below includes exact inputs, observed failure, and a runnable test.

### Finding #1 (`finding-0844bde0`): TypeError: Cannot read properties of null (reading 'trim')

- **Target Symbol:** `formatPromoBadge`
- **Source Reference:** `frontend_helpers/discount.mjs :: formatPromoBadge`
- **Defect Category:** `malformed_input`
- **Exact Inputs:** `{'code': None}`
- **Expected Behavior:** Should validate against null/None without uncaught AttributeError/TypeError
- **Observed Behavior:** TypeError: Cannot read properties of null (reading 'trim')
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_formatPromoBadge_cand-5c60d04d.test.mjs`
- **Replay Command:**
  ```bash
  node --test C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_formatPromoBadge_cand-5c60d04d.test.mjs
  ```

#### Execution Evidence (Replay Output)
```text
✖ test_malformed_input_formatPromoBadge_cand_5c60d04d (4.0556ms)
ℹ tests 1
ℹ suites 0
ℹ pass 0
ℹ fail 1
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 300.5315

✖ failing tests:

test at ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_formatPromoBadge_cand-5c60d04d.test.mjs:18:1
✖ test_malformed_input_formatPromoBadge_cand_5c60d04d (4.0556ms)
  TypeError: Cannot read properties of null (reading 'trim')
      at formatPromoBadge (file:///C:/Users/Shashi%20kiran/Grinding/orderpulse_demo/orderpulse/frontend_helpers/discount.mjs:11:26)
      at TestContext.<anonymous> (file:///C:/Users/Shashi%20kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_formatPromoBadge_cand-5c60d04d.test.mjs:22:46)
      at Test.runInAsyncScope (node:async_hooks:227:14)
      at Test.run (node:internal/test_runner/test:1325:25)
      at Test.start (node:internal/test_runner/test:1191:17)
      at startSubtestAfterBootstrap (node:internal/test_runner/harness:385:17)
```

### Finding #2 (`finding-57ca9fc5`): TypeError: Cannot read properties of null (reading 'trim')

- **Target Symbol:** `formatPromoBadge`
- **Source Reference:** `frontend_helpers/discount.mjs :: formatPromoBadge`
- **Defect Category:** `malformed_input`
- **Exact Inputs:** `{'code': None}`
- **Expected Behavior:** Should cleanly reject malformed input with validation error or graceful response
- **Observed Behavior:** TypeError: Cannot read properties of null (reading 'trim')
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_formatPromoBadge_cand-cea9e5ba.test.mjs`
- **Replay Command:**
  ```bash
  node --test C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_formatPromoBadge_cand-cea9e5ba.test.mjs
  ```

#### Execution Evidence (Replay Output)
```text
✖ test_malformed_input_formatPromoBadge_cand_cea9e5ba (3.1654ms)
ℹ tests 1
ℹ suites 0
ℹ pass 0
ℹ fail 1
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 289.7433

✖ failing tests:

test at ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_formatPromoBadge_cand-cea9e5ba.test.mjs:18:1
✖ test_malformed_input_formatPromoBadge_cand_cea9e5ba (3.1654ms)
  TypeError: Cannot read properties of null (reading 'trim')
      at formatPromoBadge (file:///C:/Users/Shashi%20kiran/Grinding/orderpulse_demo/orderpulse/frontend_helpers/discount.mjs:11:26)
      at TestContext.<anonymous> (file:///C:/Users/Shashi%20kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_formatPromoBadge_cand-cea9e5ba.test.mjs:22:46)
      at Test.runInAsyncScope (node:async_hooks:227:14)
      at Test.run (node:internal/test_runner/test:1325:25)
      at Test.start (node:internal/test_runner/test:1191:17)
      at startSubtestAfterBootstrap (node:internal/test_runner/harness:385:17)
```

### Finding #3 (`finding-77ecf0bd`): Test failed

- **Target Symbol:** `applyTierDiscount`
- **Source Reference:** `frontend_helpers/discount.mjs :: applyTierDiscount`
- **Defect Category:** `contract_violation`
- **Exact Inputs:** `{'price': 1, 'tierCount': 0}`
- **Expected Behavior:** Should raise Error as documented: @throws {Error} if tierCount is zero
- **Observed Behavior:** Test failed
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_applyTierDiscount_cand-9788926e.test.mjs`
- **Replay Command:**
  ```bash
  node --test C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_applyTierDiscount_cand-9788926e.test.mjs
  ```

#### Execution Evidence (Replay Output)
```text
✖ test_contract_violation_applyTierDiscount_cand_9788926e (4.0867ms)
ℹ tests 1
ℹ suites 0
ℹ pass 0
ℹ fail 1
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 308.704

✖ failing tests:

test at ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_applyTierDiscount_cand-9788926e.test.mjs:18:1
✖ test_contract_violation_applyTierDiscount_cand_9788926e (4.0867ms)
  AssertionError [ERR_ASSERTION]: Expected function to throw as documented
      at TestContext.<anonymous> (file:///C:/Users/Shashi%20kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_applyTierDiscount_cand-9788926e.test.mjs:26:12)
      at async Test.run (node:internal/test_runner/test:1332:7)
      at async startSubtestAfterBootstrap (node:internal/test_runner/harness:385:3) {
    generatedMessage: false,
    code: 'ERR_ASSERTION',
    actual: false,
    expected: true,
    operator: '==',
    diff: 'simple'
  }
```

### Finding #4 (`finding-d1ca4b2a`): ZeroDivisionError: division by zero

- **Target Symbol:** `split_installments`
- **Source Reference:** `orderpulse/pricing.py :: split_installments`
- **Defect Category:** `ast_heuristic`
- **Exact Inputs:** `{'total_amount': 0, 'num_installments': 0}`
- **Expected Behavior:** Should handle zero divisor safely without uncaught ZeroDivisionError
- **Observed Behavior:** ZeroDivisionError: division by zero
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-54c5bdb6.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_split_installments_cand-54c5bdb6.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-54c5bdb6.py::test_ast_heuristic_split_installments_cand_54c5bdb6 FAILED [100%]

================================== FAILURES ===================================
_____________ test_ast_heuristic_split_installments_cand_54c5bdb6 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-54c5bdb6.py:33: in test_ast_heuristic_split_installments_cand_54c5bdb6
    res = split_installments(total_amount=0, num_installments=0)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:15: in split_installments
    installment = round(total_amount / num_installments, 2)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   ZeroDivisionError: division by zero
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-cr38vcik'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-_hr45ub5'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-54c5bdb6.py::test_ast_heuristic_split_installments_cand_54c5bdb6
======================== 1 failed, 2 warnings in 0.44s ========================
```

### Finding #5 (`finding-20a11610`): ZeroDivisionError: division by zero

- **Target Symbol:** `split_installments`
- **Source Reference:** `orderpulse/pricing.py :: split_installments`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'total_amount': 0, 'num_installments': 0}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** ZeroDivisionError: division by zero
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-99fe34f8.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_split_installments_cand-99fe34f8.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-99fe34f8.py::test_boundary_value_split_installments_cand_99fe34f8 FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_split_installments_cand_99fe34f8 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-99fe34f8.py:33: in test_boundary_value_split_installments_cand_99fe34f8
    res = split_installments(total_amount=0, num_installments=0)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:15: in split_installments
    installment = round(total_amount / num_installments, 2)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   ZeroDivisionError: division by zero
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-ozb2p4ke'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-qn960nix'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-99fe34f8.py::test_boundary_value_split_installments_cand_99fe34f8
======================== 1 failed, 2 warnings in 0.43s ========================
```

### Finding #6 (`finding-49ae7372`): ZeroDivisionError: division by zero

- **Target Symbol:** `split_installments`
- **Source Reference:** `orderpulse/pricing.py :: split_installments`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'total_amount': 0, 'num_installments': 0}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** ZeroDivisionError: division by zero
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-0f3d3390.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_split_installments_cand-0f3d3390.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-0f3d3390.py::test_boundary_value_split_installments_cand_0f3d3390 FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_split_installments_cand_0f3d3390 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-0f3d3390.py:33: in test_boundary_value_split_installments_cand_0f3d3390
    res = split_installments(total_amount=0, num_installments=0)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:15: in split_installments
    installment = round(total_amount / num_installments, 2)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   ZeroDivisionError: division by zero
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-oa1997cv'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-ct598upr'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_split_installments_cand-0f3d3390.py::test_boundary_value_split_installments_cand_0f3d3390
======================== 1 failed, 2 warnings in 0.47s ========================
```

### Finding #7 (`finding-aa1563a4`): IndexError: list index out of range

- **Target Symbol:** `average_unit_price`
- **Source Reference:** `orderpulse/pricing.py :: average_unit_price`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'line_items': []}`
- **Expected Behavior:** Should handle empty sequence safely without IndexError or undefined crash
- **Observed Behavior:** IndexError: list index out of range
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-0f922604.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_average_unit_price_cand-0f922604.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-0f922604.py::test_boundary_value_average_unit_price_cand_0f922604 FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_average_unit_price_cand_0f922604 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-0f922604.py:33: in test_boundary_value_average_unit_price_cand_0f922604
    res = average_unit_price(line_items=[])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:29: in average_unit_price
    lead_currency = line_items[0].get("currency", "USD")
                    ^^^^^^^^^^^^^
E   IndexError: list index out of range
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-qecnwnho'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-5mlm_ad6'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-0f922604.py::test_boundary_value_average_unit_price_cand_0f922604
======================== 1 failed, 2 warnings in 0.46s ========================
```

### Finding #8 (`finding-516c4226`): AttributeError: 'float' object has no attribute 'get'

- **Target Symbol:** `average_unit_price`
- **Source Reference:** `orderpulse/pricing.py :: average_unit_price`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'line_items': [0.0, 0.0]}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** AttributeError: 'float' object has no attribute 'get'
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-76fcb068.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_average_unit_price_cand-76fcb068.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-76fcb068.py::test_boundary_value_average_unit_price_cand_76fcb068 FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_average_unit_price_cand_76fcb068 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-76fcb068.py:33: in test_boundary_value_average_unit_price_cand_76fcb068
    res = average_unit_price(line_items=[0.0, 0.0])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:29: in average_unit_price
    lead_currency = line_items[0].get("currency", "USD")
                    ^^^^^^^^^^^^^^^^^
E   AttributeError: 'float' object has no attribute 'get'
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-9wsicbey'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-hqlykfvf'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-76fcb068.py::test_boundary_value_average_unit_price_cand_76fcb068
======================== 1 failed, 2 warnings in 0.48s ========================
```

### Finding #9 (`finding-248e7fd7`): AttributeError: 'float' object has no attribute 'get'

- **Target Symbol:** `average_unit_price`
- **Source Reference:** `orderpulse/pricing.py :: average_unit_price`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'line_items': [-1.0, -2.0]}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** AttributeError: 'float' object has no attribute 'get'
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-9a45356e.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_average_unit_price_cand-9a45356e.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-9a45356e.py::test_boundary_value_average_unit_price_cand_9a45356e FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_average_unit_price_cand_9a45356e _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-9a45356e.py:33: in test_boundary_value_average_unit_price_cand_9a45356e
    res = average_unit_price(line_items=[-1.0, -2.0])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:29: in average_unit_price
    lead_currency = line_items[0].get("currency", "USD")
                    ^^^^^^^^^^^^^^^^^
E   AttributeError: 'float' object has no attribute 'get'
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-xcb24p2t'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-v_u4sn_0'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-9a45356e.py::test_boundary_value_average_unit_price_cand_9a45356e
======================== 1 failed, 2 warnings in 0.48s ========================
```

### Finding #10 (`finding-af075347`): IndexError: list index out of range

- **Target Symbol:** `average_unit_price`
- **Source Reference:** `orderpulse/pricing.py :: average_unit_price`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'line_items': []}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** IndexError: list index out of range
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-6c9d24c9.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_average_unit_price_cand-6c9d24c9.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-6c9d24c9.py::test_boundary_value_average_unit_price_cand_6c9d24c9 FAILED [100%]

================================== FAILURES ===================================
____________ test_boundary_value_average_unit_price_cand_6c9d24c9 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-6c9d24c9.py:33: in test_boundary_value_average_unit_price_cand_6c9d24c9
    res = average_unit_price(line_items=[])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:29: in average_unit_price
    lead_currency = line_items[0].get("currency", "USD")
                    ^^^^^^^^^^^^^
E   IndexError: list index out of range
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-k75m05px'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-0h4pw9db'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-6c9d24c9.py::test_boundary_value_average_unit_price_cand_6c9d24c9
======================== 1 failed, 2 warnings in 0.44s ========================
```

### Finding #11 (`finding-839baebf`): AttributeError: 'str' object has no attribute 'get'

- **Target Symbol:** `average_unit_price`
- **Source Reference:** `orderpulse/pricing.py :: average_unit_price`
- **Defect Category:** `malformed_input`
- **Exact Inputs:** `{'line_items': 'invalid_string_input'}`
- **Expected Behavior:** Should cleanly reject malformed input with validation error or graceful response
- **Observed Behavior:** AttributeError: 'str' object has no attribute 'get'
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-ff55ec00.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_average_unit_price_cand-ff55ec00.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-ff55ec00.py::test_malformed_input_average_unit_price_cand_ff55ec00 FAILED [100%]

================================== FAILURES ===================================
____________ test_malformed_input_average_unit_price_cand_ff55ec00 ____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-ff55ec00.py:33: in test_malformed_input_average_unit_price_cand_ff55ec00
    res = average_unit_price(line_items='invalid_string_input')
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\pricing.py:29: in average_unit_price
    lead_currency = line_items[0].get("currency", "USD")
                    ^^^^^^^^^^^^^^^^^
E   AttributeError: 'str' object has no attribute 'get'
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-hz3mvffg'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-sp43cd8h'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_average_unit_price_cand-ff55ec00.py::test_malformed_input_average_unit_price_cand_ff55ec00
======================== 1 failed, 2 warnings in 0.51s ========================
```

### Finding #12 (`finding-d53fd482`): IndexError: pop from empty list

- **Target Symbol:** `FulfillmentQueue`
- **Source Reference:** `orderpulse/queue_manager.py :: FulfillmentQueue`
- **Defect Category:** `state_transition`
- **Exact Inputs:** `State sequence execution`
- **Expected Behavior:** Should handle empty/uninitialized state in dequeue() gracefully (raise expected exception or return None/sentinel)
- **Observed Behavior:** IndexError: pop from empty list
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-3e166a9d.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_FulfillmentQueue_cand-3e166a9d.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-3e166a9d.py::test_state_transition_FulfillmentQueue_cand_3e166a9d FAILED [100%]

================================== FAILURES ===================================
____________ test_state_transition_FulfillmentQueue_cand_3e166a9d _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-3e166a9d.py:31: in test_state_transition_FulfillmentQueue_cand_3e166a9d
    obj.dequeue()
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\queue_manager.py:18: in dequeue
    return self.pending.pop(0)
           ^^^^^^^^^^^^^^^^^^^
E   IndexError: pop from empty list
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-_3gy5v2q'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-v1lqpttq'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-3e166a9d.py::test_state_transition_FulfillmentQueue_cand_3e166a9d
======================== 1 failed, 2 warnings in 0.45s ========================
```

### Finding #13 (`finding-4a4443b7`): IndexError: pop from empty list

- **Target Symbol:** `FulfillmentQueue`
- **Source Reference:** `orderpulse/queue_manager.py :: FulfillmentQueue`
- **Defect Category:** `state_transition`
- **Exact Inputs:** `State sequence execution`
- **Expected Behavior:** Second call to dequeue() should handle empty state cleanly without crashing
- **Observed Behavior:** IndexError: pop from empty list
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-65dbaaf8.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_FulfillmentQueue_cand-65dbaaf8.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-65dbaaf8.py::test_state_transition_FulfillmentQueue_cand_65dbaaf8 FAILED [100%]

================================== FAILURES ===================================
____________ test_state_transition_FulfillmentQueue_cand_65dbaaf8 _____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-65dbaaf8.py:33: in test_state_transition_FulfillmentQueue_cand_65dbaaf8
    obj.dequeue()
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\queue_manager.py:18: in dequeue
    return self.pending.pop(0)
           ^^^^^^^^^^^^^^^^^^^
E   IndexError: pop from empty list
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-4dqbj9tf'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-odugbqni'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_FulfillmentQueue_cand-65dbaaf8.py::test_state_transition_FulfillmentQueue_cand_65dbaaf8
======================== 1 failed, 2 warnings in 0.47s ========================
```

### Finding #14 (`finding-a77b2d17`): AssertionError: Expected documented exception was not raised

- **Target Symbol:** `calculate_restocking_fee`
- **Source Reference:** `orderpulse/refunds.py :: calculate_restocking_fee`
- **Defect Category:** `contract_violation`
- **Exact Inputs:** `{'order_total': -1, 'days_since_delivery': -1}`
- **Expected Behavior:** Should raise ValueError as documented: Raises: ValueError if order_total <= 0 or days_since_delivery < 0
- **Observed Behavior:** AssertionError: Expected documented exception was not raised
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_calculate_restocking_fee_cand-5db0011c.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_calculate_restocking_fee_cand-5db0011c.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_calculate_restocking_fee_cand-5db0011c.py::test_contract_violation_calculate_restocking_fee_cand_5db0011c FAILED [100%]

================================== FAILURES ===================================
_______ test_contract_violation_calculate_restocking_fee_cand_5db0011c ________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_calculate_restocking_fee_cand-5db0011c.py:35: in test_contract_violation_calculate_restocking_fee_cand_5db0011c
    assert False, 'Expected documented exception was not raised'
E   AssertionError: Expected documented exception was not raised
E   assert False
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-gk654nrq'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-pjvsuk6q'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_calculate_restocking_fee_cand-5db0011c.py::test_contract_violation_calculate_restocking_fee_cand_5db0011c
======================== 1 failed, 2 warnings in 0.48s ========================
```

### Finding #15 (`finding-7d0de9cb`): AttributeError: 'NoneType' object has no attribute 'strip'

- **Target Symbol:** `normalize_postal_code`
- **Source Reference:** `orderpulse/shipping.py :: normalize_postal_code`
- **Defect Category:** `malformed_input`
- **Exact Inputs:** `{'postal_code': None, 'country_code': None}`
- **Expected Behavior:** Should validate against null/None without uncaught AttributeError/TypeError
- **Observed Behavior:** AttributeError: 'NoneType' object has no attribute 'strip'
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-904cf40e.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_normalize_postal_code_cand-904cf40e.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-904cf40e.py::test_malformed_input_normalize_postal_code_cand_904cf40e FAILED [100%]

================================== FAILURES ===================================
__________ test_malformed_input_normalize_postal_code_cand_904cf40e ___________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-904cf40e.py:33: in test_malformed_input_normalize_postal_code_cand_904cf40e
    res = normalize_postal_code(postal_code=None, country_code=None)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\shipping.py:15: in normalize_postal_code
    cleaned = postal_code.strip().upper()
              ^^^^^^^^^^^^^^^^^
E   AttributeError: 'NoneType' object has no attribute 'strip'
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-ye7tapqa'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-lvgb108m'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-904cf40e.py::test_malformed_input_normalize_postal_code_cand_904cf40e
======================== 1 failed, 2 warnings in 0.49s ========================
```

### Finding #16 (`finding-4cd5d69d`): AttributeError: 'NoneType' object has no attribute 'strip'

- **Target Symbol:** `normalize_postal_code`
- **Source Reference:** `orderpulse/shipping.py :: normalize_postal_code`
- **Defect Category:** `malformed_input`
- **Exact Inputs:** `{'postal_code': None, 'country_code': None}`
- **Expected Behavior:** Should cleanly reject malformed input with validation error or graceful response
- **Observed Behavior:** AttributeError: 'NoneType' object has no attribute 'strip'
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-8218e7d0.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_normalize_postal_code_cand-8218e7d0.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-8218e7d0.py::test_malformed_input_normalize_postal_code_cand_8218e7d0 FAILED [100%]

================================== FAILURES ===================================
__________ test_malformed_input_normalize_postal_code_cand_8218e7d0 ___________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-8218e7d0.py:33: in test_malformed_input_normalize_postal_code_cand_8218e7d0
    res = normalize_postal_code(postal_code=None, country_code=None)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\shipping.py:15: in normalize_postal_code
    cleaned = postal_code.strip().upper()
              ^^^^^^^^^^^^^^^^^
E   AttributeError: 'NoneType' object has no attribute 'strip'
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-bju06oxd'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-ryp2er4f'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_normalize_postal_code_cand-8218e7d0.py::test_malformed_input_normalize_postal_code_cand_8218e7d0
======================== 1 failed, 2 warnings in 0.47s ========================
```

### Finding #17 (`finding-1fb54ba4`): IndexError: list index out of range

- **Target Symbol:** `build_dispatch_batch`
- **Source Reference:** `orderpulse/shipping.py :: build_dispatch_batch`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'orders': []}`
- **Expected Behavior:** Should handle empty sequence safely without IndexError or undefined crash
- **Observed Behavior:** IndexError: list index out of range
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-3a1092b5.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_build_dispatch_batch_cand-3a1092b5.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-3a1092b5.py::test_boundary_value_build_dispatch_batch_cand_3a1092b5 FAILED [100%]

================================== FAILURES ===================================
___________ test_boundary_value_build_dispatch_batch_cand_3a1092b5 ____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-3a1092b5.py:33: in test_boundary_value_build_dispatch_batch_cand_3a1092b5
    res = build_dispatch_batch(orders=[])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\shipping.py:30: in build_dispatch_batch
    batch_id = orders[0]["batch_id"]
               ^^^^^^^^^
E   IndexError: list index out of range
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-_si2na_q'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-5kd07hqn'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-3a1092b5.py::test_boundary_value_build_dispatch_batch_cand_3a1092b5
======================== 1 failed, 2 warnings in 0.47s ========================
```

### Finding #18 (`finding-a4291131`): IndexError: list index out of range

- **Target Symbol:** `build_dispatch_batch`
- **Source Reference:** `orderpulse/shipping.py :: build_dispatch_batch`
- **Defect Category:** `boundary_value`
- **Exact Inputs:** `{'orders': []}`
- **Expected Behavior:** Should process or reject boundary input predictably without unhandled crash
- **Observed Behavior:** IndexError: list index out of range
- **Standalone Test File:** `C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-680b361b.py`
- **Replay Command:**
  ```bash
  pytest C:/Users/Shashi kiran/Grinding/orderpulse_demo/scan_output_orderpulse/generated_tests/test_regress_build_dispatch_batch_cand-680b361b.py -v
  ```

#### Execution Evidence (Replay Output)
```text
============================= test session starts =============================
collecting ... collected 1 item

..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-680b361b.py::test_boundary_value_build_dispatch_batch_cand_680b361b FAILED [100%]

================================== FAILURES ===================================
___________ test_boundary_value_build_dispatch_batch_cand_680b361b ____________
C:\Users\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-680b361b.py:33: in test_boundary_value_build_dispatch_batch_cand_680b361b
    res = build_dispatch_batch(orders=[])
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Shashi kiran\Grinding\orderpulse_demo\orderpulse\orderpulse\shipping.py:30: in build_dispatch_batch
    batch_id = orders[0]["batch_id"]
               ^^^^^^^^^
E   IndexError: list index out of range
============================== warnings summary ===============================
..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:487: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\nodeids: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-o30rngr3'
    config.cache.set("cache/nodeids", sorted(str(n) for n in self.cached_nodeids))

..\..\..\..\..\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439
  C:\Users\Shashi kiran\Grinding\mini_project\venv\Lib\site-packages\_pytest\cacheprovider.py:439: PytestCacheWarning: could not create cache path C:\Users\.pytest_cache\v\cache\lastfailed: [WinError 5] Access is denied: 'C:\\Users\\pytest-cache-files-hkjb8c9m'
    config.cache.set("cache/lastfailed", current_lastfailed)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED ..\..\..\..\..\Shashi kiran\Grinding\orderpulse_demo\scan_output_orderpulse\generated_tests\test_regress_build_dispatch_batch_cand-680b361b.py::test_boundary_value_build_dispatch_batch_cand_680b361b
======================== 1 failed, 2 warnings in 0.48s ========================
```

---

## 2. Leads to Investigate (0)

Observations and candidate hypotheses that could not be confirmed as verified failures:

No unconfirmed leads.

---

## 3. Setup Gaps & Untested Areas (0)

Areas where test execution could not be completed due to environment or dependency constraints:

No setup gaps encountered.

---

## 4. Source Folder Immutability Guarantee

The selected local repository was monitored with pre- and post-scan SHA-256 checksums.
- **Status:** PASSED — Original files remain completely unchanged.
- All generated tests and reports are located strictly in the external output directory.
