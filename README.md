# AI-Assisted Box Selection System

A Django-based system that recommends the most suitable shipping box for an ecommerce order based on product dimensions, product weight, box dimensions, maximum weight capacity, and box cost.

## Project Overview

In an ecommerce warehouse, different products may require different shipping boxes. This application evaluates the products in an order and identifies suitable boxes based on their dimensions and total weight.

Among the boxes that can accommodate the order, the application recommends the lowest-cost suitable box.

## Features

- Product management
- Shipping box management
- Order and order-item management
- Product dimension and weight validation
- Box dimension and weight-capacity validation
- Automatic box recommendation
- Lowest-cost suitable box selection
- REST-style API endpoint for box recommendation
- Automated Django test cases

## Technology Stack

- Python 3.10
- Django 5.2.17
- SQLite
- Django Test Framework
- JSON API response

## Project Structure

tradexa_assignment/
│
├── box_selector/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── shipping/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── venv/
├── db.sqlite3
├── manage.py
├── README.md
├── AI_USAGE.md
└── TEST_OUTPUT.md