from django.urls import path
from .views import AddToCartView, CartListView

urlpatterns = [
    path("add/", AddToCartView.as_view()),
    path("", CartListView.as_view()),
]