from django.urls import path,include
from .views import EstudanteViewSet, CursoViewSet
from rest_framework import routers

#criando o objeto
router = routers.DefaultRouter()
#registrando as rotas
router.register('estudantes', EstudanteViewSet,basename='estudante')
router.register('cursos', CursoViewSet,basename='curso')
urlpatterns = [
    path('', include(router.urls)),
]
