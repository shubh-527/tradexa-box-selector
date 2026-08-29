from django.urls import path

from .views import recommend_box


urlpatterns = [
    path(
        "recommend/<int:order_id>/",
        recommend_box,
        name="recommend_box"
    ),
]
