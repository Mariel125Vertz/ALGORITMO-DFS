from django.shortcuts import render
from .dfs import buscar_solucion_DFS, obtener_camino

def index(request):
    resultado = None

    if request.method == "POST":
        estado_inicial = list(map(int, request.POST['inicial'].split()))
        estado_final = list(map(int, request.POST['final'].split()))

        nodo_solucion = buscar_solucion_DFS(estado_inicial, estado_final)

        if nodo_solucion:
            resultado = obtener_camino(nodo_solucion)
        else:
            resultado = "No hay solución"

    return render(request, "index.html", {"resultado": resultado})