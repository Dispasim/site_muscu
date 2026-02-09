from django.urls import path
from .views import test_api, execute_sql

urlpatterns = [
    path('test/', test_api),
    path('sql/', execute_sql),
]

