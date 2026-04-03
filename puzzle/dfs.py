class Nodo:
    def __init__(self, datos, padre=None):
        self.datos = datos
        self.padre = padre
        self.hijos = []

    def get_datos(self):
        return self.datos

    def get_padre(self):
        return self.padre

    def set_hijos(self, hijos):
        for h in hijos:
            h.padre = self
        self.hijos = hijos

    def en_lista(self, lista):
        return any(self.datos == n.get_datos() for n in lista)


def buscar_solucion_DFS(estado_inicial, solucion):
    nodos_visitados = []
    nodos_frontera = []

    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)

    while nodos_frontera:
        nodo = nodos_frontera.pop()
        nodos_visitados.append(nodo)

        if nodo.get_datos() == solucion:
            return nodo

        dato_nodo = nodo.get_datos()

        hijos = [
            [dato_nodo[1], dato_nodo[0], dato_nodo[2], dato_nodo[3]],
            [dato_nodo[0], dato_nodo[2], dato_nodo[1], dato_nodo[3]],
            [dato_nodo[0], dato_nodo[1], dato_nodo[3], dato_nodo[2]],
        ]

        hijos_nodos = []

        for h in hijos:
            hijo = Nodo(h)
            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                nodos_frontera.append(hijo)
                hijos_nodos.append(hijo)

        nodo.set_hijos(hijos_nodos)

    return None


def obtener_camino(nodo):
    resultado = []
    while nodo:
        resultado.append(nodo.get_datos())
        nodo = nodo.get_padre()
    return list(reversed(resultado))