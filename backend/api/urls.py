from django.urls import path
from .views import (
    ParfumListView, CommandeCreateView,
    ParfumAdminView, ParfumAdminDetailView,
    CategorieAdminView, CategorieAdminDetailView,
    ClientAdminView, ClientAdminDetailView,
)

urlpatterns = [
    # 📍 Public & Client
    path("parfums/", ParfumListView.as_view()),
    path("commandes/", CommandeCreateView.as_view()),

    # 🧑‍💻 Admin
    path("admin/parfums/", ParfumAdminView.as_view()),
    path("admin/parfums/<int:pk>/", ParfumAdminDetailView.as_view()),
    path("admin/categories/", CategorieAdminView.as_view()),
    path("admin/categories/<int:pk>/", CategorieAdminDetailView.as_view()),
    path("admin/clients/", ClientAdminView.as_view()),
    path("admin/clients/<int:pk>/", ClientAdminDetailView.as_view()),
]
