"""Registro común de los niveles que completan la piscina."""
BLOQUES = []  # (id tras el que van, [niveles])
LEC = {}


def bloque(despues_de):
    niveles = []
    BLOQUES.append((despues_de, niveles))
    return niveles


def nivel(lista, id, mundo, titulo, leccion, reto, pistas, **extra):
    n = dict(id=id, mundo=mundo, titulo=titulo, enunciado=reto, pistas=pistas)
    if extra.get("tipo") != "fs":
        n.update(archivo="", main="", salida="", permitidas=["write"])
    n.update(extra)
    lista.append(n)
    LEC[id] = leccion
