from django.urls import path
from . import views

# urlpatterns = [
#     path('', views.inicio, name="inicio"),
#     path('crear/', views.crear_tarea, name='crear_tarea'),
#     path('detalle/<int:id>/', views.detalle_tarea, name='detalle_tarea'),
#     path("editar/<int:id>/", views.editar_tarea, name="editar_tarea"),
#     path("eliminar/<int:id>/", views.eliminar_tarea, name="eliminar_tarea"),
# ]

urlpatterns = [
    # Página principal: login
    path('', views.login_pagina, name='login_pagina'),

    # Lista de tareas
    path('tareas/', views.inicio, name='inicio'),

    # CRUD de tareas
    path('crear/', views.crear_tarea, name='crear_tarea'),
    path('detalle/<int:id>/', views.detalle_tarea, name='detalle_tarea'),
    path('editar/<int:id>/', views.editar_tarea, name='editar_tarea'),
    path('eliminar/<int:id>/', views.eliminar_tarea, name='eliminar_tarea'),

    # API REST para autenticación
    path('api/login/', views.LoginAPIView.as_view(), name='login_api'),
]

