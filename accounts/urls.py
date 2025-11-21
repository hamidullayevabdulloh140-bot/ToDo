from django.urls import path

from .views import home_view, create_view, delete_view, detail_view

urlpatterns = [
    path('', home_view, name='home'),
    path('create/', create_view, name='create'),
    path('delete/<int:id>', delete_view, name='delete'),
    path('detail/', detail_view, name='detail'),
]