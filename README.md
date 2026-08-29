# AI-Assisted Box Selection System

A Django-based shipping box recommendation system for ecommerce orders.

The system analyzes the products in an order and recommends the **cheapest box that can physically accommodate all product units**, considering product dimensions, product weight, box dimensions, box weight capacity, product rotations, and multiple-product packing.

## Features

* Product management
* Shipping box management
* Order and order-item management
* Product dimension and weight validation
* Box dimension and weight-capacity validation
* Empty-order handling
* Multiple product and quantity handling
* Product rotation in all possible orientations
* 3D non-overlapping product placement
* Backtracking-based packing
* Cheapest suitable box selection
* REST-style recommendation API
* Django automated test suite
* Django admin interface

## Technology Stack

* Python 3.10
* Django 5.2.17
* SQLite
* Django ORM
* Django Test Framework
* JSON API

## Project Structure

```text
tradexa_assignment/
│
├── box_selector/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── shipping/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── manage.py
├── db.sqlite3
├── README.md
├── AI_USAGE.md
├── TEST_OUTPUT.md
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd tradexa_assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

On Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell execution policy prevents activation, the project can still be run using:

```powershell
.\venv\Scripts\python.exe
```

### 4. Install Django

```bash
pip install django
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Run system checks

```bash
python manage.py check
```

### 7. Run tests

```bash
python manage.py test shipping
```

## Box Selection Logic

The recommendation process follows these steps:

1. Retrieve all items belonging to the order.
2. Reject empty orders.
3. Validate product dimensions, weight, and quantity.
4. Calculate the total order weight.
5. Expand product quantities into individual product units.
6. Check boxes in increasing cost order.
7. Reject boxes with invalid dimensions, capacity, or cost.
8. Reject boxes that cannot support the total order weight.
9. Try to physically pack every product unit into the box.
10. Test all unique rotations of each product.
11. Use candidate positions around already placed products.
12. Use backtracking when an earlier placement prevents later products from fitting.
13. Return the first successfully packed box, which is the cheapest valid box.

## Product Rotation

Each product can be oriented in all unique permutations of its:

```text
Length × Width × Height
```

For example, a product with dimensions:

```text
10 × 20 × 30
```

can be tested in different orientations such as:

```text
10 × 20 × 30
10 × 30 × 20
20 × 10 × 30
20 × 30 × 10
30 × 10 × 20
30 × 20 × 10
```

Duplicate orientations are removed automatically for products with equal dimensions.

## API

### Recommend a Box

**Endpoint**

```text
GET /api/recommend/<order_id>/
```

**Example**

```text
http://127.0.0.1:8001/api/recommend/1/
```

### Successful Response

```json
{
    "recommended_box": "Small Box",
    "cost": 50.0
}
```

### Order Not Found

```json
{
    "error": "Order not found"
}
```

HTTP status:

```text
404
```

### No Suitable Box

```json
{
    "message": "No suitable box found"
}
```

## Admin Interface

The Django admin interface can be accessed at:

```text
http://127.0.0.1:8001/admin/
```

A Django superuser is required to access the admin interface.

The admin interface can be used to manage:

* Products
* Boxes
* Orders
* Order Items

## Testing

The project contains automated tests covering:

* Cheapest suitable box selection
* Weight capacity validation
* Dimension validation
* Empty orders
* Invalid quantities
* Invalid product dimensions
* Invalid product weight
* Invalid box values
* Product rotation
* Multiple quantities
* Multiple different products
* 3D packing
* Recommendation API
* Missing orders
* Invalid API methods

Latest test run:

```text
Found 17 test(s).
.................
----------------------------------------------------------------------
Ran 17 tests in 0.157s

OK
```

Detailed terminal output is available in `TEST_OUTPUT.md`.

## AI Usage

AI assistance was used during development for:

* Understanding the assignment requirements
* Debugging Django errors
* Reviewing business logic
* Improving the box-packing algorithm
* Designing and expanding test cases
* Documentation assistance

All AI-assisted changes were manually reviewed, tested, and verified.

Detailed AI usage, prompts, corrections, and verification steps are documented in:

```text
AI_USAGE.md
```

## Verification

The project was verified using:

```bash
python manage.py check
python manage.py test shipping
```

The recommendation API was also manually tested through the browser using a real database order.

The final project passed all **17 automated shipping tests** and the Django system check without errors.
