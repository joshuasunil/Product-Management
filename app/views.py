from django.shortcuts import render

from rest_framework.generics import ListCreateAPIView , RetrieveUpdateDestroyAPIView

from .models import Product

from .serializers import ProductSerializer

from rest_framework.authentication import TokenAuthentication

from rest_framework.permissions import IsAuthenticated

# Create your views here.

class ProductListCreateView(ListCreateAPIView):

    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]

class ProductRetrieveupdateDestroyView(RetrieveUpdateDestroyAPIView):

    lookup_field = 'id'

    queryset = Product.objects.all()

    serializer_class = ProductSerializer

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]
