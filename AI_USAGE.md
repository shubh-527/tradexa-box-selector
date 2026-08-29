# AI Usage Documentation

## 1. Purpose

AI-assisted development was used during the development of the AI-Assisted Box Selection System to support problem solving, code review, debugging, test design, and documentation.

The final implementation was reviewed and verified through local execution and automated testing.

## 2. AI Tools Used

* ChatGPT

## 3. Areas Where AI Assistance Was Used

AI assistance was used for the following development activities:

* Understanding and breaking down the assignment requirements
* Reviewing Django project structure
* Debugging Python and Django errors
* Reviewing business logic for box selection
* Identifying edge cases in the packing logic
* Improving product rotation handling
* Improving multiple-product and quantity handling
* Designing additional automated test cases
* Reviewing API behavior and error handling
* Preparing project documentation

## 4. Development Approach

AI suggestions were treated as development assistance rather than as automatically trusted solutions.

The implementation was reviewed against the assignment requirements, and changes were tested locally before being considered complete.

Particular attention was given to:

* Product dimensions
* Product weight
* Product quantity
* Box dimensions
* Box maximum weight
* Product rotations
* Multiple-product orders
* Empty orders
* Invalid input values
* Cheapest suitable box selection
* API error handling

## 5. Examples of AI-Assisted Problem Solving

### Example 1 — Django Configuration

During development, Django configuration and project structure issues were reviewed with AI assistance.

The configuration was then verified using:

```text
python manage.py check
```

The final project returned:

```text
System check identified no issues (0 silenced).
```

### Example 2 — Box Selection Logic

The initial box-selection implementation used basic dimension comparisons.

AI-assisted review identified that a robust solution should consider:

* Product orientation
* Multiple product units
* Product overlap
* Box boundaries
* Backtracking when a previous placement prevents a valid arrangement

The packing service was subsequently improved to test unique product rotations and perform 3D placement with backtracking.

### Example 3 — Test Coverage

AI assistance was used to identify important edge cases that should be covered by automated tests.

Additional scenarios included:

* Empty orders
* Invalid quantities
* Invalid product dimensions
* Invalid product weight
* Invalid box values
* Product rotation
* Multiple quantities
* Multiple different products
* API error responses

The resulting test suite was executed locally.

## 6. Verification Process

AI-generated or AI-assisted suggestions were not considered verified until they were tested against the application.

Verification included:

### Django system check

```text
python manage.py check
```

Result:

```text
System check identified no issues (0 silenced).
```

### Automated tests

```text
python manage.py test shipping
```

Latest verified result:

```text
Found 17 test(s).
.................
----------------------------------------------------------------------
Ran 17 tests in 0.157s

OK
```

### API verification

The recommendation endpoint was manually tested using a real database order:

```text
GET /api/recommend/1/
```

The API returned a successful recommendation:

```json
{
    "recommended_box": "Small Box",
    "cost": 50.0
}
```

### Admin verification

The Django admin interface was also verified using a configured superuser account.

## 7. Mistakes and Corrections

During development, several implementation issues were identified and corrected through debugging and testing.

Examples included:

* Incorrect access to order items
* Incorrect box dimension field naming
* Django project/package configuration issues
* Missing root URL configuration for the recommendation API
* Insufficient handling of multiple products and quantities
* Missing edge-case test coverage

Each identified issue was corrected and subsequently verified through local execution or automated tests.

## 8. Final Responsibility

AI assistance was used as a development support tool.

The final code, project structure, tests, documentation, and verification results were reviewed as part of the development process.

The final implementation should be evaluated based on the code and documented verification results contained in this repository.
