from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu, name='menu'),
    path('add-dish/', views.add_dish),
    path('dashboard/', views.cafe_dashboard, name='cafe_dashboard'),
    path('pay/<int:dish_id>/', views.place_order),
    path('orders/', views.orders, name='orders'),
    path('complete/<int:id>/', views.complete_order),
]
