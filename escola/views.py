from escola.models import Estudante,Curso
from escola.serializers import EstudanteSerializer,CursoSerializer
from rest_framework import viewsets

class EstudanteViewSet(viewsets.ModelViewSet):
    queryset = Estudante.objects.all()
    serializer_class = EstudanteSerializer

class CursoViewSet(viewsets.ModelViewSet):
    queryset = Curso.objects.all()
    serializer_class = CursoSerializer
"""
from django.http import JsonResponse
def estudantes(request):
    if request.method == 'GET':
        estudantes = [
            {"id": 1, "nome": "João", "idade": 20},
            {"id": 2, "nome": "Maria", "idade": 22},
            {"id": 3, "nome": "Pedro", "idade": 19},
        ]       
    return JsonResponse(estudantes, safe=False)

"""





