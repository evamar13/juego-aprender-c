"""C12: listas enlazadas."""
from base_fases import bloque
from f_c import fn
from niveles import WM

M = "11 · Listas (C12)"
LISTA_H = """#ifndef FT_LIST_H
# define FT_LIST_H

typedef struct s_list
{
\tstruct s_list\t*next;
\tvoid\t\t\t*data;
}\tt_list;

#endif
"""
BASE = """#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include "ft_list.h"
__attribute__((unused)) static t_list *nodo(char *s)
{ t_list *n = malloc(sizeof(t_list)); n->data = s; n->next = 0; return (n); }
__attribute__((unused)) static t_list *hacer(char *s)
{ static char *p[] = {"a","b","c","d","e","f","g","h"}; t_list *l = 0; t_list **f = &l;
  while (*s) { *f = nodo(p[*s++ - 'a']); f = &(*f)->next; } return (l); }
__attribute__((unused)) static void ver(t_list *l)
{ while (l) { printf("%s", (char *)l->data); l = l->next; } printf(";"); }
__attribute__((unused)) static int cmp(void *a, void *b) { return (*(char *)a - *(char *)b); }
__attribute__((unused)) static void mostrar(void *d) { printf("<%s>", (char *)d); }
__attribute__((unused)) static int libres = 0;
__attribute__((unused)) static void contar(void *d) { (void)d; libres++; }
"""
CREAR = "t_list *ft_create_elem(void *data)\n{ return (nodo(data)); }\n"
CON = WM + ["ft_create_elem"]
NOTA = ("\nft_list.h ya está en la carpeta. ft_create_elem la pone el corrector:\n"
        "decláralo y úsalo, no lo definas.")

B = bloque("u9")


def lista(id, titulo, leccion, archivo, reto, pistas, cuerpo, salida,
          crear=True, permitidas=CON):
    main = (BASE + (CREAR if crear else "") + reto.split("\n")[0] +
            "\nint main(void) {\n" + cuerpo + "\nreturn (0); }\n")
    fn(B, id, M, titulo, leccion, archivo,
       '#include "ft_list.h"\n' + reto + (NOTA if crear else ""), pistas,
       main, salida, prepara={"ft_list.h": LISTA_H},
       permitidas=permitidas if crear else WM)


lista("l0", "ft_create_elem: tu primer nodo", """\
Una LISTA es una cadena de cajas (nodos). Cada una guarda un dato y la
dirección de la siguiente; la última apunta a 0.
    [data|next] → [data|next] → [data|0]
void * es un puntero «a cualquier cosa».
    t_list *n = malloc(sizeof(t_list));
    n->data = ...;   n->next = 0;
""", "ft_create_elem.c",
      "t_list *ft_create_elem(void *data);\nCrea un nodo con ese dato y next = 0. Si malloc falla, devuelve 0.",
      ["Reserva, comprueba, rellena los dos campos."],
      't_list *n = ft_create_elem("x"); printf("%s%d", (char *)n->data, n->next == 0);',
      "x1", crear=False)

lista("l1", "ft_list_push_front", """\
Para poder cambiar CUÁL es el primer nodo, te pasan la dirección del puntero
que lo guarda: t_list **begin_list.
    *begin_list            el primer nodo
    *begin_list = nuevo;   ahora empieza en nuevo
Dibuja las flechas en papel antes de programar.
""", "ft_list_push_front.c",
      "void ft_list_push_front(t_list **begin_list, void *data);\nAñade un nodo al PRINCIPIO.",
      ["Primero nuevo->next = *begin_list, después cambia *begin_list."],
      't_list *l = 0; ft_list_push_front(&l, "b"); ft_list_push_front(&l, "a"); ver(l);', "ab;")

lista("l2", "ft_list_size", """\
Recorrer una lista:
    while (nodo)
        nodo = nodo->next;
""", "ft_list_size.c", "int ft_list_size(t_list *begin_list);\nCuántos nodos hay.",
      ["Un contador dentro del while."],
      'printf("%d %d", ft_list_size(hacer("abc")), ft_list_size(0));', "3 0")

lista("l3", "ft_list_last", "El último nodo es el que tiene next igual a 0.\n",
      "ft_list_last.c", "t_list *ft_list_last(t_list *begin_list);\nDevuelve el último (0 si está vacía).",
      ["Cuidado con la lista vacía antes de mirar ->next."],
      'printf("%s%d", (char *)ft_list_last(hacer("abc"))->data, ft_list_last(0) == 0);', "c1")

lista("l4", "ft_list_push_back", """\
Añadir al final = ir al último y enganchar el nuevo. Si la lista está vacía,
el nuevo es el primero.
""", "ft_list_push_back.c",
      "void ft_list_push_back(t_list **begin_list, void *data);\nAñade un nodo al FINAL.",
      ["Dos casos: *begin_list es 0, o no."],
      't_list *l = 0; ft_list_push_back(&l, "a"); ft_list_push_back(&l, "b"); ft_list_push_back(&l, "c"); ver(l);',
      "abc;")

lista("l5", "ft_list_push_strs", "Junta lo de «push_front» con un bucle.\n", "ft_list_push_strs.c",
      "t_list *ft_list_push_strs(int size, char **strs);\n"
      "Lista con las size cadenas, en orden INVERSO (la primera queda al final).",
      ["Si siempre añades por delante, el orden sale al revés solo."],
      'char *s[] = {"1", "2", "3"}; ver(ft_list_push_strs(3, s)); ver(ft_list_push_strs(0, s));', "321;;")

lista("l6", "ft_list_clear", """\
Para liberar la lista hay que guardar el siguiente ANTES de liberar el actual:
después de free(nodo) ya no puedes mirar nodo->next.
free_fct libera el dato de cada nodo.
""", "ft_list_clear.c",
      "void ft_list_clear(t_list *begin_list, void (*free_fct)(void *));\nLibera datos y nodos.",
      ["sig = nodo->next; free_fct(nodo->data); free(nodo); nodo = sig;"],
      'ft_list_clear(hacer("abc"), &contar); ft_list_clear(0, &contar); printf("%d", libres);', "3")

lista("l7", "ft_list_at", "Avanzar n pasos, parando si la lista se acaba.\n", "ft_list_at.c",
      "t_list *ft_list_at(t_list *begin_list, unsigned int nbr);\n"
      "El nodo número nbr (el primero es el 0). Si no existe, 0.",
      ["while (begin_list && nbr > 0)"],
      't_list *l = hacer("abc"); printf("%s%s%d", (char *)ft_list_at(l, 0)->data, '
      "(char *)ft_list_at(l, 2)->data, ft_list_at(l, 3) == 0);", "ac1")

lista("l8", "ft_list_reverse", """\
Dar la vuelta cambiando las flechas. Necesitas tres punteros: el anterior, el
actual y el siguiente. Hazlo en papel con 3 nodos.
""", "ft_list_reverse.c", "void ft_list_reverse(t_list **begin_list);\nInvierte la lista (cambiando los next).",
      ["En cada paso: guarda sig, actual->next = anterior, avanza."],
      't_list *l = hacer("abcd"); t_list *v = 0; ft_list_reverse(&l); ver(l); ft_list_reverse(&v); ver(v);',
      "dcba;;")

lista("l9", "ft_list_foreach", "Aplicar una función al dato de cada nodo (C11 + listas).\n",
      "ft_list_foreach.c", "void ft_list_foreach(t_list *begin_list, void (*f)(void *));",
      ["f(nodo->data)"], 'ft_list_foreach(hacer("abc"), &mostrar);', "<a><b><c>")

lista("l10", "ft_list_foreach_if", """\
cmp(dato, referencia) devuelve 0 cuando son «iguales», como ft_strcmp.
""", "ft_list_foreach_if.c",
      "void ft_list_foreach_if(t_list *begin_list, void (*f)(void *), void *data_ref, int (*cmp)(void *, void *));\n"
      "Aplica f solo a los datos iguales a data_ref.", ["if (cmp(nodo->data, data_ref) == 0)"],
      'ft_list_foreach_if(hacer("abaca"), &mostrar, "a", &cmp);', "<a><a><a>")

lista("l11", "ft_list_find", "Buscar el primer nodo cuyo dato sea igual al de referencia.\n",
      "ft_list_find.c",
      "t_list *ft_list_find(t_list *begin_list, void *data_ref, int (*cmp)(void *, void *));",
      ["return en cuanto lo encuentres; 0 al final."],
      't_list *l = hacer("abcb"); printf("%d%d", ft_list_find(l, "b", &cmp) == l->next, '
      'ft_list_find(l, "z", &cmp) == 0);', "11")

lista("l12", "ft_list_remove_if", """\
Borrar un nodo = hacer que la flecha que apuntaba a él salte al siguiente, y
liberarlo. Truco: recorre con un t_list ** (la dirección de la flecha), así el
primer nodo no es un caso especial.
""", "ft_list_remove_if.c",
      "void ft_list_remove_if(t_list **begin_list, void *data_ref, int (*cmp)(void *, void *), void (*free_fct)(void *));\n"
      "Quita todos los nodos con dato igual a data_ref (free_fct para el dato, free para el nodo).",
      ["Si borras, NO avances: el siguiente ya está en *p."],
      't_list *l = hacer("aabacaa"); ft_list_remove_if(&l, "a", &cmp, &contar); ver(l); printf("%d", libres);',
      "bc;5")

lista("l13", "ft_list_merge", "Unir dos listas sin crear nodos: el último de la primera apunta a la segunda.\n",
      "ft_list_merge.c", "void ft_list_merge(t_list **begin_list1, t_list *begin_list2);",
      ["Si la primera está vacía, pasa a ser la segunda."],
      't_list *a = hacer("ab"); t_list *v = 0; ft_list_merge(&a, hacer("cd")); ver(a); '
      'ft_list_merge(&v, hacer("e")); ver(v);', "abcd;e;")

lista("l14", "ft_list_sort", """\
El método de los vecinos (C11) en una lista: basta intercambiar los DATOS de
dos nodos seguidos, sin tocar las flechas.
""", "ft_list_sort.c", "void ft_list_sort(t_list **begin_list, int (*cmp)(void *, void *));\nDe menor a mayor.",
      ["Tras un intercambio, vuelve al principio."],
      't_list *l = hacer("dbeac"); t_list *v = 0; ft_list_sort(&l, &cmp); ver(l); ft_list_sort(&v, &cmp); ver(v);',
      "abcde;;")

lista("l15", "ft_list_reverse_fun", """\
Invertir sin mover nodos: cambia solo los datos. Con size y «dame el nodo i»
(tu ft_list_at, como static) se intercambian el i y el size - 1 - i.
""", "ft_list_reverse_fun.c", "void ft_list_reverse_fun(t_list *begin_list);",
      ["Solo hasta la mitad."],
      't_list *l = hacer("abcde"); ft_list_reverse_fun(l); ver(l); ft_list_reverse_fun(0);', "edcba;")

lista("l16", "ft_sorted_list_insert", """\
La lista ya está ordenada: avanza mientras el siguiente dato sea menor que el
nuevo y cuélalo ahí.
""", "ft_sorted_list_insert.c",
      "void ft_sorted_list_insert(t_list **begin_list, void *data, int (*cmp)(void *, void *));",
      ["El mismo truco del t_list ** de remove_if."],
      't_list *l = hacer("bd"); ft_sorted_list_insert(&l, "c", &cmp); ft_sorted_list_insert(&l, "a", &cmp); '
      'ft_sorted_list_insert(&l, "e", &cmp); ver(l);', "abcde;")

lista("l17", "JEFE: ft_sorted_list_merge", """\
Mezclar dos listas ordenadas en una ordenada. Vale juntarlas y ordenar:
reutiliza lo que ya sabes, con funciones static.
""", "ft_sorted_list_merge.c",
      "void ft_sorted_list_merge(t_list **begin_list1, t_list *begin_list2, int (*cmp)(void *, void *));\n"
      "El resultado queda en begin_list1.", ["merge + sort"],
      't_list *a = hacer("ace"); t_list *v = 0; ft_sorted_list_merge(&a, hacer("bdf"), &cmp); ver(a); '
      'ft_sorted_list_merge(&v, hacer("ab"), &cmp); ver(v);', "abcdef;ab;")
