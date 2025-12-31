from rest_framework import serializers
from .models import Categorie, Parfum, Client, Commande

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = "__all__"

class ParfumSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parfum
        fields = "__all__"

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = "__all__"

class CommandeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Commande
        fields = "__all__"
