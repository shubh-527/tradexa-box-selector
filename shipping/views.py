from django.http import JsonResponse
from .models import Order
from .services import find_best_box


def recommend_box(request, order_id):
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return JsonResponse({"error": "Order not found"}, status=404)

    box = find_best_box(order)

    if box is None:
        return JsonResponse({"message": "No suitable box found"})

    return JsonResponse({
        "recommended_box": box.name,
        "cost": float(box.cost)
    })