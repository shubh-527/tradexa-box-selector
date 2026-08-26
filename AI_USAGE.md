# AI Usage

## 1. AI Tool Used

The following AI tool was used during the development of this assignment:

- ChatGPT

AI assistance was used for understanding the requirements, planning the Django project structure, generating initial implementation suggestions, debugging errors, and preparing documentation.

All generated code was reviewed and tested locally before being accepted.
## 2. AI Outputs Accepted

The following AI-assisted implementations were used after reviewing and testing them:

- Django project and application structure.
- Product, Box, Order, and OrderItem model design.
- Box recommendation service.
- API endpoint for recommending a suitable box.
- Automated Django test cases.
- README.md documentation structure.
- TEST_OUTPUT.md documentation structure.

The generated implementation was not accepted blindly. The code was executed locally and modified when problems were identified.

---

## 3. AI Outputs Modified or Rejected

Some initial AI-generated code required modification after local testing.

### Issue 1: Order Items Relationship

The initial service implementation used:

```python
order.items.all()