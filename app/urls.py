from django.urls import path 

from .views import ProductListCreateView , ProductRetrieveupdateDestroyView

urlpatterns = [
    path('product/',ProductListCreateView.as_view()),
    
    path('product/<int:id>/',ProductRetrieveupdateDestroyView.as_view())
]