from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from .models import Categorie, Parfum, Client, Commande
from .serializers import (
    CategorieSerializer,
    ParfumSerializer,
    ClientSerializer,
    CommandeSerializer,
)

# 🟢 Routes accessibles à tout le monde
class ParfumListView(generics.ListAPIView):
    queryset = Parfum.objects.all()
    serializer_class = ParfumSerializer
    permission_classes = [AllowAny]

# 🔵 Routes pour clients connectés
class CommandeCreateView(generics.CreateAPIView):
    queryset = Commande.objects.all()
    serializer_class = CommandeSerializer
    permission_classes = [IsAuthenticated]

# 🛠️ Routes ADMIN
class ParfumAdminView(generics.ListCreateAPIView):
    queryset = Parfum.objects.all()
    serializer_class = ParfumSerializer
    permission_classes = [IsAdminUser]

class ParfumAdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Parfum.objects.all()
    serializer_class = ParfumSerializer
    permission_classes = [IsAdminUser]

class CategorieAdminView(generics.ListCreateAPIView):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [IsAdminUser]

class CategorieAdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [IsAdminUser]

class ClientAdminView(generics.ListCreateAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [IsAdminUser]

class ClientAdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    permission_classes = [IsAdminUser]



# def home(request):
#     return render(request, "home.html")
