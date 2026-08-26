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

    def add_product_to_order(self, quantity=1):
        return OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=quantity,
        )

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