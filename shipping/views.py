from django.http import JsonResponse

from .models import Order
from .services import find_best_box


def recommend_box(request, order_id):

    if request.method != "GET":
        return JsonResponse(
            {"error": "Only GET method is allowed"},
            status=405
        )

    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return JsonResponse(
            {"error": "Order not found"},
            status=404
        )

    items = order.items.all()

    if not items.exists():
        return JsonResponse(
            {"error": "Order contains no items"},
            status=400
        )

    box = find_best_box(order)

    if box is None:
        return JsonResponse(
            {"message": "No suitable box found"},
            status=400
        )

    return JsonResponse({
        "recommended_box": box.name,
        "cost": float(box.cost)
    })