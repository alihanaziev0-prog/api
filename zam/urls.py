from django.urls import path
from .views import zam_list, zam_detail, zam_delete

urlpatterns = [
    path('zam/', zam_list),
    path('zam/<int:pk>/', zam_detail),
    path('zam/delete/<int:pk>/', zam_delete),
]