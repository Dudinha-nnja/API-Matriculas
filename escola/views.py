from django.http import JsonResponse
def estudantes(request):
    if request.method == 'GET':
        estudantes = [
            {"id": 1, "nome": "João", "idade": 20},
            {"id": 2, "nome": "Maria", "idade": 22},
            {"id": 3, "nome": "Pedro", "idade": 19},
        ]       
    return JsonResponse(estudantes, safe=False)



