from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .views import *

urlpatterns = [
    path('items', MenuItemsView.as_view()),
    path('items/<int:pk>', MenuItemDetailView.as_view()),
]