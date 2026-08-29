from decimal import Decimal

from django.test import TestCase

from .models import Box, Order, OrderItem, Product
from .services import find_best_box


class BoxSelectionTests(TestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Laptop",
            length=Decimal("30"),
            width=Decimal("20"),
            height=Decimal("5"),
            weight=Decimal("2"),
        )

        self.small_box = Box.objects.create(
            name="Small Box",
            length=Decimal("35"),
            width=Decimal("25"),
            height=Decimal("10"),
            max_weight=Decimal("5"),
            cost=Decimal("50"),
        )

        self.medium_box = Box.objects.create(
            name="Medium Box",
            length=Decimal("40"),
            width=Decimal("30"),
            height=Decimal("20"),
            max_weight=Decimal("10"),
            cost=Decimal("80"),
        )

        self.order = Order.objects.create()

    def add_product_to_order(self, product=None, quantity=1):
        return OrderItem.objects.create(
            order=self.order,
            product=product or self.product,
            quantity=quantity,
        )

    # =========================================================
    # BASIC BOX SELECTION
    # =========================================================

    def test_returns_cheapest_suitable_box(self):
        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertEqual(box, self.small_box)

    def test_rejects_box_when_weight_exceeds_capacity(self):
        self.product.weight = Decimal("11")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    def test_rejects_box_when_dimensions_do_not_fit(self):
        self.product.length = Decimal("50")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    def test_returns_none_when_no_box_is_suitable(self):
        self.product.length = Decimal("100")
        self.product.width = Decimal("100")
        self.product.height = Decimal("100")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    # =========================================================
    # ROTATION
    # =========================================================

    def test_product_fits_after_rotation(self):
        self.small_box.delete()
        self.medium_box.delete()

        rotated_product = Product.objects.create(
            name="Rotated Product",
            length=Decimal("20"),
            width=Decimal("40"),
            height=Decimal("10"),
            weight=Decimal("2"),
        )

        rotation_box = Box.objects.create(
            name="Rotation Box",
            length=Decimal("40"),
            width=Decimal("20"),
            height=Decimal("10"),
            max_weight=Decimal("5"),
            cost=Decimal("60"),
        )

        self.add_product_to_order(product=rotated_product)

        box = find_best_box(self.order)

        self.assertEqual(box, rotation_box)

    # =========================================================
    # EMPTY ORDER
    # =========================================================

    def test_empty_order_returns_none(self):
        box = find_best_box(self.order)

        self.assertIsNone(box)

    # =========================================================
    # INVALID QUANTITY
    # =========================================================

    def test_invalid_quantity_returns_none(self):
        self.add_product_to_order(quantity=0)

        box = find_best_box(self.order)

        self.assertIsNone(box)

    # =========================================================
    # INVALID PRODUCT DIMENSIONS
    # =========================================================

    def test_invalid_product_length_returns_none(self):
        self.product.length = Decimal("0")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    def test_invalid_product_width_returns_none(self):
        self.product.width = Decimal("0")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    def test_invalid_product_height_returns_none(self):
        self.product.height = Decimal("0")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    # =========================================================
    # INVALID PRODUCT WEIGHT
    # =========================================================

    def test_invalid_product_weight_returns_none(self):
        self.product.weight = Decimal("0")
        self.product.save()

        self.add_product_to_order()

        box = find_best_box(self.order)

        self.assertIsNone(box)

    # =========================================================
    # MULTIPLE QUANTITIES
    # =========================================================

    def test_multiple_quantities_are_packed(self):
        self.small_box.delete()
        self.medium_box.delete()

        quantity_box = Box.objects.create(
            name="Quantity Box",
            length=Decimal("60"),
            width=Decimal("20"),
            height=Decimal("5"),
            max_weight=Decimal("10"),
            cost=Decimal("70"),
        )

        self.add_product_to_order(quantity=2)

        box = find_best_box(self.order)

        self.assertEqual(box, quantity_box)

    # =========================================================
    # MULTIPLE DIFFERENT PRODUCTS
    # =========================================================

    def test_multiple_different_products_are_packed(self):
        self.small_box.delete()
        self.medium_box.delete()

        keyboard = Product.objects.create(
            name="Keyboard",
            length=Decimal("30"),
            width=Decimal("20"),
            height=Decimal("5"),
            weight=Decimal("1"),
        )

        multi_product_box = Box.objects.create(
            name="Multi Product Box",
            length=Decimal("60"),
            width=Decimal("20"),
            height=Decimal("5"),
            max_weight=Decimal("10"),
            cost=Decimal("90"),
        )

        self.add_product_to_order()

        self.add_product_to_order(
            product=keyboard,
            quantity=1,
        )

        box = find_best_box(self.order)

        self.assertEqual(box, multi_product_box)

    # =========================================================
    # API TESTS
    # =========================================================

    def test_recommendation_api_returns_box(self):
        self.add_product_to_order()

        response = self.client.get(
            f"/api/recommend/{self.order.id}/"
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(
            data["recommended_box"],
            "Small Box"
        )

        self.assertEqual(
            data["cost"],
            50.0
        )

    def test_recommendation_api_returns_404_for_missing_order(self):
        response = self.client.get(
            "/api/recommend/9999/"
        )

        self.assertEqual(response.status_code, 404)

        self.assertEqual(
            response.json()["error"],
            "Order not found"
        )

    def test_recommendation_api_rejects_empty_order(self):
        response = self.client.get(
            f"/api/recommend/{self.order.id}/"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            response.json()["error"],
            "Order contains no items"
        )

    # =========================================================
    # API METHOD VALIDATION
    # =========================================================

    def test_recommendation_api_rejects_post_request(self):
        self.add_product_to_order()

        response = self.client.post(
            f"/api/recommend/{self.order.id}/"
        )

        self.assertEqual(response.status_code, 405)

        self.assertEqual(
            response.json()["error"],
            "Only GET method is allowed"
        )

