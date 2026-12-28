"""C11: punteros a función."""
from base_fases import bloque
from f_c import fn
from niveles import WM

M = "10 · Punteros a función (C11)"
STD = "#include <stdio.h>\n#include <stdlib.h>\n#include <unistd.h>\n"
W = ["write"]

B = bloque("f5")
fn(B, "u1", M, "Pasar una función a otra", """\
Una función también tiene dirección, y se puede pasar como argumento.
    int doble(int x) { return (x * 2); }

    int aplica(int x, int (*f)(int))     f: puntero a función que recibe un int
    {                                    y devuelve un int
        return (f(x));                   se usa como una función normal
    }
    aplica(5, &doble);      (o sin &)    → 10
Los paréntesis de (*f) son obligatorios.
""", "ft_dos_veces.c",
   "int ft_dos_veces(int x, int (*f)(int));\nDevuelve el resultado de aplicar f a x, y f otra vez al resultado.",
   ["f(f(x))"],
   STD + "int ft_dos_veces(int x, int (*f)(int));\nint mas3(int x) { return (x + 3); }\n"
   'int por5(int x) { return (x * 5); }\nint main(void) { printf("%d %d", ft_dos_veces(1, &mas3), '
   "ft_dos_veces(2, &por5)); return (0); }\n", "7 50", permitidas=[])

fn(B, "u2", M, "ft_foreach", """\
Recorrer un array y hacer «algo» con cada número, sin saber qué es ese algo:
quien te llama lo decide pasando la función.
    void (*f)(int)     recibe un int y no devuelve nada
""", "ft_foreach.c",
   "void ft_foreach(int *tab, int length, void (*f)(int));\nLlama a f con cada elemento, en orden.",
   ["Un while de 0 a length - 1."],
   STD + "void ft_foreach(int *tab, int length, void (*f)(int));\nvoid ver(int n) { printf(\"<%d>\", n); }\n"
   "int main(void) { int t[] = {3, -1, 7}; ft_foreach(t, 3, &ver); ft_foreach(t, 0, &ver); return (0); }\n",
   "<3><-1><7>", permitidas=[])

fn(B, "u3", M, "ft_map", "map = crear un array NUEVO con el resultado de aplicar f a cada elemento.\n",
   "ft_map.c", "int *ft_map(int *tab, int length, int (*f)(int));\nDevuelve el array nuevo (con malloc).",
   ["malloc(sizeof(int) * length)"],
   STD + "int *ft_map(int *tab, int length, int (*f)(int));\nint doble(int n) { return (n * 2); }\n"
   'int main(void) { int t[] = {3, -1, 7}; int *r = ft_map(t, 3, &doble); printf("%d %d %d %d", '
   "r[0], r[1], r[2], t[0]); free(r); return (0); }\n", "6 -2 14 3", permitidas=WM)

fn(B, "u4", M, "ft_any", """\
Un array de cadenas acabado en 0:  {"uno", "dos", 0}
Se recorre con  while (tab[i])  — igual que una cadena acaba en '\\0'.
""", "ft_any.c",
   "int ft_any(char **tab, int (*f)(char *));\n1 si f devuelve algo distinto de 0 para ALGÚN elemento; si no, 0.",
   ["En cuanto uno cumple, return (1)."],
   STD + "int ft_any(char **tab, int (*f)(char *));\nint vacia(char *s) { return (s[0] == 0); }\n"
   'int main(void) { char *a[] = {"a", "", 0}; char *b[] = {"a", "b", 0}; char *n[] = {0}; '
   'printf("%d%d%d", ft_any(a, &vacia), ft_any(b, &vacia), ft_any(n, &vacia)); return (0); }\n',
   "100", permitidas=[])

fn(B, "u5", M, "ft_count_if", "Contar cuántos elementos cumplen una condición.\n", "ft_count_if.c",
   "int ft_count_if(char **tab, int length, int (*f)(char *));\n"
   "Cuántos de los length elementos hacen que f devuelva algo distinto de 0.",
   ["«Distinto de 0» no es lo mismo que 1: cuenta de uno en uno."],
   STD + "int ft_count_if(char **tab, int length, int (*f)(char *));\nint ini(char *s) { return (s[0] == 'a' ? 5 : 0); }\n"
   'int main(void) { char *a[] = {"ab", "b", "a", "a"}; printf("%d %d", ft_count_if(a, 4, &ini), '
   "ft_count_if(a, 2, &ini)); return (0); }\n", "3 1", permitidas=[])

fn(B, "u6", M, "ft_is_sort", """\
Una función de COMPARACIÓN f(a, b) devuelve negativo si a va antes que b,
0 si son iguales y positivo si va después (como ft_strcmp).
Ordenado vale en cualquiera de los dos sentidos: de menor a mayor o de mayor a
menor.
""", "ft_is_sort.c",
   "int ft_is_sort(int *tab, int length, int (*f)(int, int));\n1 si tab está ordenado según f, 0 si no.",
   ["Lleva dos marcas: ¿puede ser creciente? ¿puede ser decreciente?"],
   STD + "int ft_is_sort(int *tab, int length, int (*f)(int, int));\nint cmp(int a, int b) { return (a - b); }\n"
   "int main(void) { int a[] = {1, 2, 2, 9}; int b[] = {9, 4, 4, 1}; int c[] = {1, 3, 2}; int d[] = {5, 5, 1};\n"
   'printf("%d%d%d%d%d", ft_is_sort(a, 4, &cmp), ft_is_sort(b, 4, &cmp), ft_is_sort(c, 3, &cmp), '
   "ft_is_sort(d, 3, &cmp), ft_is_sort(a, 0, &cmp)); return (0); }\n", "11011", permitidas=[])

fn(B, "u7", M, "do-op: una calculadora", """\
Puedes guardar varias funciones en un array y elegir por posición:
    int (*ops[2])(int, int) = {&suma, &resta};
    ops[1](10, 3)      → llama a resta
Así eliges la operación sin una cadena larga de if.
""", "do_op.c",
   "./do-op 12 + 30   escribe 42 y salto de línea. Operadores: + - * / %\n"
   "Los números se leen como con ft_atoi. Operador desconocido: escribe 0.\n"
   "Dividir por cero:  Stop : division by zero     Módulo: Stop : modulo by zero\n"
   "Si no hay exactamente 3 argumentos, no escribas nada. Todo va por el fd 1.",
   ["El operador es argv[2]: argv[2][0], y argv[2][1] debe ser '\\0'.", "Máximo 5 funciones en el archivo."],
   "", "",
   casos=[(["12", "+", "30"], "42\n", 0), (["1", "-", "50"], "-49\n", 0),
          (["6", "*", "-7"], "-42\n", 0), ([" 17abc", "/", "5"], "3\n", 0),
          (["17", "%", "5"], "2\n", 0), (["1", "/", "0"], "Stop : division by zero\n", 0),
          (["1", "%", "0"], "Stop : modulo by zero\n", 0), (["1", "p", "1"], "0\n", 0),
          (["1", "++", "1"], "0\n", 0), (["1", "+"], "", 0)])

fn(B, "u8", M, "ft_sort_string_tab", """\
Ordenar cadenas es como ordenar números, pero se intercambian PUNTEROS y se
comparan con tu ft_strcmp (hazla static en el mismo archivo).
Método sencillo: compara cada par de vecinos; si están al revés, cámbialos y
vuelve a empezar.
""", "ft_sort_string_tab.c",
   "void ft_sort_string_tab(char **tab);\nOrdena por código ASCII. tab acaba en 0.",
   ["char *tmp para intercambiar."],
   STD + "void ft_sort_string_tab(char **tab);\n"
   'int main(void) { char *a[] = {"pera", "Uva", "kiwi", "pe", 0}; int i = 0; ft_sort_string_tab(a); '
   'while (a[i]) printf("%s ", a[i++]); return (0); }\n', "Uva kiwi pe pera ", permitidas=[])

fn(B, "u9", M, "JEFE: ft_advanced_sort_string_tab", """\
La misma ordenación, pero el criterio lo pone quien llama: en vez de tu
strcmp usas la función cmp que te pasan.
""", "ft_advanced_sort_string_tab.c",
   "void ft_advanced_sort_string_tab(char **tab, int (*cmp)(char *, char *));",
   ["Cambia si cmp(tab[i], tab[i + 1]) > 0."],
   STD + "void ft_advanced_sort_string_tab(char **tab, int (*cmp)(char *, char *));\n"
   "int largo(char *a, char *b) { int i = 0; while (a[i] && b[i]) i++; return ((a[i] != 0) - (b[i] != 0)); }\n"
   'int main(void) { char *a[] = {"ccc", "a", "dddd", "bb", 0}; int i = 0; '
   "ft_advanced_sort_string_tab(a, &largo); "
   'while (a[i]) printf("%s ", a[i++]); return (0); }\n', "a bb ccc dddd ", permitidas=[])
