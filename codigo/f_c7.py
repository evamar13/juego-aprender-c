"""C13: árboles binarios."""
from base_fases import bloque
from f_c import fn
from niveles import WM

M = "12 · Árboles (C13)"
ARBOL_H = """#ifndef FT_BTREE_H
# define FT_BTREE_H

typedef struct s_btree
{
\tstruct s_btree\t*left;
\tstruct s_btree\t*right;
\tvoid\t\t\t*item;
}\tt_btree;

#endif
"""
U = "__attribute__((unused)) static "
BASE = ('#include <stdio.h>\n#include <stdlib.h>\n#include <unistd.h>\n#include "ft_btree.h"\n' +
        U + "t_btree *nodo(char *s)\n{ t_btree *n = malloc(sizeof(t_btree)); n->item = s; n->left = 0; n->right = 0; return (n); }\n" +
        U + "t_btree *arbol(void)\n{ t_btree *r = nodo(\"d\"); r->left = nodo(\"b\"); r->right = nodo(\"f\");\n"
        "  r->left->left = nodo(\"a\"); r->left->right = nodo(\"c\"); r->right->right = nodo(\"g\"); return (r); }\n" +
        U + "void ver(void *d) { printf(\"%s\", (char *)d); }\n" +
        U + "int cmp(void *a, void *b) { return (*(char *)a - *(char *)b); }\n" +
        U + "void btree_apply_infix_t(t_btree *r)\n{ if (r) { btree_apply_infix_t(r->left); ver(r->item); btree_apply_infix_t(r->right); } }\n" +
        U + "void nivel(void *d, int n, int primero)\n{ printf(\"%s%d%d \", (char *)d, n, primero); }\n")
CREAR = "t_btree *btree_create_node(void *item)\n{ return (nodo(item)); }\n"
NOTA = "\nft_btree.h ya está en la carpeta."

B = bloque("l17")


def arb(id, titulo, leccion, archivo, reto, pistas, cuerpo, salida, permitidas=WM, crear=False):
    proto = reto.split("\n")[0]
    main = BASE + (CREAR if crear else "") + proto + "\nint main(void) {\n" + cuerpo + "\nreturn (0); }\n"
    if crear:
        reto += "\nbtree_create_node la pone el corrector: decláralo y úsalo."
        permitidas = WM + ["btree_create_node"]
    fn(B, id, M, titulo, leccion, archivo, '#include "ft_btree.h"\n' + reto + NOTA, pistas,
       main, salida, prepara={"ft_btree.h": ARBOL_H}, permitidas=permitidas)


arb("ar0", "btree_create_node: la primera rama", """\
Un ÁRBOL BINARIO es como una lista, pero cada nodo tiene DOS siguientes:
        d
      /   \\
     b     f
    / \\     \\
   a   c     g
left y right valen 0 si no hay hijo. Arriba está la raíz (root).
""", "btree_create_node.c",
    "t_btree *btree_create_node(void *item);\nNodo nuevo con ese item y sin hijos (0 si malloc falla).",
    ["Como ft_create_elem, pero con dos punteros a 0."],
    't_btree *n = btree_create_node("x"); printf("%s%d%d", (char *)n->item, n->left == 0, n->right == 0);',
    "x11")

arb("ar1", "btree_apply_prefix: recorrer con recursividad", """\
Cada hijo es a su vez un árbol, así que la recursividad (C05) va perfecta:
    si root es 0, no hay nada que hacer
    si no: visito el nodo, recorro la izquierda, recorro la derecha
Ese orden se llama PREFIJO (el nodo antes que sus hijos).
En el árbol del nivel anterior: d b a c f g
""", "btree_apply_prefix.c", "void btree_apply_prefix(t_btree *root, void (*applyf)(void *));",
    ["Tres líneas dentro de un if (root)."],
    "btree_apply_prefix(arbol(), &ver); btree_apply_prefix(0, &ver);", "dbacfg")

arb("ar2", "btree_apply_infix", """\
INFIJO: izquierda, el nodo, derecha. En un árbol ordenado salen en orden.
""", "btree_apply_infix.c", "void btree_apply_infix(t_btree *root, void (*applyf)(void *));",
    ["Cambia el orden de las tres líneas."], "btree_apply_infix(arbol(), &ver);", "abcdfg")

arb("ar3", "btree_apply_suffix", """\
SUFIJO: izquierda, derecha y al final el nodo. Es el orden para liberar un
árbol: primero los hijos, después el padre.
""", "btree_apply_suffix.c", "void btree_apply_suffix(t_btree *root, void (*applyf)(void *));",
    ["El nodo, el último."], "btree_apply_suffix(arbol(), &ver);", "acbgfd")

arb("ar4", "btree_insert_data: árbol ordenado", """\
Árbol ORDENADO: lo menor va a la izquierda; lo mayor o igual, a la derecha.
Para insertar, bajas comparando hasta encontrar un hueco (un 0) y ahí cuelgas
el nodo. Como con las listas, t_btree **root deja cambiar la flecha.
    cmpf(item_nuevo, item_del_nodo) < 0  →  izquierda
""", "btree_insert_data.c",
    "void btree_insert_data(t_btree **root, void *item, int (*cmpf)(void *, void *));",
    ["Caso base: *root es 0 → ahí va. Si no, llámate con &(*root)->left o ->right."],
    't_btree *r = 0; char *s[] = {"d","b","f","a","c","g","b"}; int i = -1;\n'
    "while (++i < 7) btree_insert_data(&r, s[i], &cmp);\n"
    "btree_apply_infix_t(r); printf(\" %s%s\", (char *)r->item, (char *)r->left->right->item);",
    "abbcdfg dc", crear=True)

arb("ar5", "btree_search_item", """\
Buscar el primer elemento en orden INFIJO que sea igual (cmpf devuelve 0):
primero preguntas a la izquierda; si no lo encuentra, miras tú; si no, derecha.
""", "btree_search_item.c",
    "void *btree_search_item(t_btree *root, void *data_ref, int (*cmpf)(void *, void *));\n"
    "Devuelve el item encontrado, o 0.",
    ["Guarda lo que devuelve la llamada izquierda; si no es 0, devuélvelo."],
    't_btree *r = arbol(); printf("%s%d%d", (char *)btree_search_item(r, "g", &cmp), '
    'btree_search_item(r, "z", &cmp) == 0, btree_search_item(r, "c", &cmp) == r->left->right->item);',
    "g11")

arb("ar6", "btree_level_count: la altura", """\
Altura de un árbol = 1 (yo) + la altura del hijo más alto. Un árbol vacío: 0.
""", "btree_level_count.c", "int btree_level_count(t_btree *root);\nNúmero de niveles.",
    ["Dos llamadas recursivas y quédate con la mayor."],
    't_btree *r = arbol(); printf("%d%d%d", btree_level_count(r), btree_level_count(0), '
    "btree_level_count(r->right));", "302")

arb("ar7", "JEFE: btree_apply_by_level", """\
Recorrer por pisos: d, luego b f, luego a c g. Idea sencilla: calcula la
altura y, para cada piso n, recorre el árbol actuando solo al bajar n pasos.
applyf(item, piso, es_el_primero_del_piso): la raíz está en el piso 0.
Puedes usar funciones static y pasar un puntero a «¿ya salió el primero?».
""", "btree_apply_by_level.c",
    "void btree_apply_by_level(t_btree *root, void (*applyf)(void *item, int current_level, int is_first_elem));",
    ["static void piso(t_btree *r, int faltan, ...) que actúa cuando faltan == 0."],
    "btree_apply_by_level(arbol(), &nivel); btree_apply_by_level(0, &nivel);",
    "d01 b11 f10 a21 c20 g20 ")
