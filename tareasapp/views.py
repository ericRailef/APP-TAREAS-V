from django.shortcuts import render, redirect
from .models import Tarea
from django.http import HttpResponse

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate

# def inicio(request):
#     return HttpResponse("Hola, esta es mi aplicación de tareas")


def login_pagina(request):
    return render(request, 'tareasapp/login.html')


class LoginAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        # Recibir las credenciales desde JSON
        username = request.data.get('username')
        password = request.data.get('password')

        # Validar las credenciales del usuario
        usuario = authenticate(
            username=username,
            password=password
        )

        # Si el usuario y la contraseña son correctos
        if usuario is not None:

            # Obtener o crear el token
            token, creado = Token.objects.get_or_create(
                user=usuario
            )

            # Responder con los datos de autenticación
            return Response({
                'mensaje': 'Autenticacion correcta',
                'usuario': usuario.username,
                'token': token.key
            }, status=status.HTTP_200_OK)

        # Si las credenciales son incorrectas
        return Response({
            'error': 'Usuario o contraseña incorrectos'
        }, status=status.HTTP_401_UNAUTHORIZED)

def inicio(request):
    tareas = Tarea.objects.all()

    return render(request, "tareasapp/inicio.html", {"tareas": tareas})



def crear_tarea(request):

    if request.method == 'POST':
        titulo = request.POST['titulo']
        descripcion = request.POST['descripcion']
        completada = 'completada' in request.POST

        Tarea.objects.create(
            titulo=titulo,
            descripcion=descripcion,
            completada=completada
        )

        return redirect('inicio')
    return render(request, 'tareasapp/crear.html')


def detalle_tarea(request, id):

    tarea = Tarea.objects.get(id=id)

    return render(request, 'tareasapp/detalle.html', {
        'tarea': tarea
    })

def editar_tarea(request, id):
    tarea = Tarea.objects.get(id=id)
    if request.method == "POST":
        tarea.titulo = request.POST["titulo"]
        tarea.descripcion = request.POST["descripcion"]
        tarea.completada = "completada" in request.POST
        tarea.save()
        return redirect("inicio")
    return render(request, "tareasapp/editar.html", {"tarea": tarea})

def eliminar_tarea(request, id):
    tarea = Tarea.objects.get(id=id)
    if request.method == "POST":
        tarea.delete()
        return redirect("inicio")
    return render(request, "tareasapp/eliminar.html", {"tarea": tarea})





# class LoginAPIView(APIView):

#     permission_classes = [AllowAny]

#     def post(self, request):

#         # Recibir las credenciales desde JSON
#         username = request.data.get('username')
#         password = request.data.get('password')

#         # Validar las credenciales del usuario
#         usuario = authenticate(
#             username=username,
#             password=password
#         )

#         # Si el usuario y la contraseña son correctos
#         if usuario is not None:

#             # Obtener o crear el token
#             token, creado = Token.objects.get_or_create(
#                 user=usuario
#             )

#             # Responder con los datos de autenticación
#             return Response({
#                 'mensaje': 'Autenticacion correcta',
#                 'usuario': usuario.username,
#                 'token': token.key
#             }, status=status.HTTP_200_OK)

#         # Si las credenciales son incorrectas
#         return Response({
#             'error': 'Usuario o contraseña incorrectos'
#         }, status=status.HTTP_401_UNAUTHORIZED)
