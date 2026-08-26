from .models import Box,OrderItem
def find_best_box(order):
    items = OrderItem.objects.filter(order=order)

    total_weight = 0
    max_length = 0
    max_width = 0
    total_height = 0


    for item in items:
        p = item.product
        qty= item.quantity

        total_weight += float(p.weight) * qty
        max_length = max(max_length,float (p.length))
        max_width = max(max_width, float(p.width))
        total_height += float(p.height) * qty

    suitable_boxes = []

    for box in Box.objects.all():
        if (
            float(box.length) >= max_length and
            float(box.width) >= max_width and
            float(box.height) >= total_height and
            float(box.max_weight) >= total_weight
        ):
            suitable_boxes.append(box)
    if not suitable_boxes:
        return None

    return min(suitable_boxes, key=lambda b: float(b.cost))        