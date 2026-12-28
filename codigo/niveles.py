"""Niveles del juego. Cada uno: enunciado, pruebas y tres pistas (nunca la solución)."""

W = ["write"]
WM = ["write", "malloc", "free"]


def nivel(id, mundo, titulo, archivo, enunciado, pistas, main="", salida="",
          permitidas=W, **extra):
    return dict(id=id, mundo=mundo, titulo=titulo, archivo=archivo,
                enunciado=enunciado, pistas=pistas, main=main, salida=salida,
                permitidas=permitidas, **extra)


PRE = "#include <stdio.h>\n#include <stdlib.h>\n#include <unistd.h>\n"


def c(cuerpo, antes=""):
    return PRE + antes + "int main(void)\n{\n" + cuerpo + "\nreturn (0);\n}\n"


def comb():
    t = [f"{a}{b}{d}" for a in range(10) for b in range(a + 1, 10)
         for d in range(b + 1, 10)]
    return ", ".join(t)


NIVELES = [
    # ---------------- Mundo 0: la terminal ----------------
    nivel("t1", "0 · Terminal", "Archivo y permisos", "saludo",
          "Crea el archivo 'saludo' que contenga 42 y un salto de línea,\n"
          "con permisos exactamente rw-r----- .",
          ["Para escribir texto en un archivo: redirección >.",
           "Los permisos se cambian con chmod y tres cifras (r=4, w=2, x=1).",
           "Comprueba con 'ls -l' y 'cat -e saludo': debe verse 42$."],
          tipo="t1"),
    nivel("t2", "0 · Terminal", "Contar con tuberías", "cuenta.sh",
          "Script que imprima cuántos archivos regulares acabados en .c hay en la\n"
          "carpeta actual y sus subcarpetas. Solo el número, sin espacios.",
          ["find busca en subcarpetas; mira las opciones -type y -name.",
           "Una tubería | pasa la salida a otro programa que cuenta líneas.",
           "En macOS wc añade espacios: tr puede borrarlos."],
          tipo="t2"),
    nivel("t3", "0 · Terminal", "Tu primer commit", "repo",
          "Dentro de la carpeta de este nivel crea un repositorio git llamado 'repo',\n"
          "con al menos un archivo y un commit, y sin cambios pendientes.",
          ["git init acepta el nombre de una carpeta.",
           "El ciclo es: git add, git commit -m \"...\".",
           "git status debe decir que no queda nada por confirmar."],
          tipo="t3"),

    # ---------------- Mundo 1: salida (C00) ----------------
    nivel("c1", "1 · Escribir", "ft_putchar", "ft_putchar.c",
          "void ft_putchar(char c);\nEscribe el carácter c.",
          ["man 2 write: descriptor, dirección y cantidad de bytes.",
           "La salida estándar es el descriptor 1.",
           "write necesita la DIRECCIÓN del carácter: piensa en &."],
          c("ft_putchar('4'); ft_putchar('2');", "void ft_putchar(char c);\n"), "42"),
    nivel("c2", "1 · Escribir", "El alfabeto", "ft_print_alphabet.c",
          "void ft_print_alphabet(void);\nEscribe el alfabeto en minúsculas, en una línea, "
          "sin salto final.",
          ["Los caracteres son números: mira 'man ascii'.",
           "Con while puedes avanzar desde 'a' hasta 'z'.",
           "Una variable char que aumenta de uno en uno es suficiente."],
          c("ft_print_alphabet();", "void ft_print_alphabet(void);\n"),
          "abcdefghijklmnopqrstuvwxyz"),
    nivel("c3", "1 · Escribir", "¿Negativo?", "ft_is_negative.c",
          "void ft_is_negative(int n);\nEscribe N si n es negativo y P si es positivo o cero.",
          ["Es una sola decisión: if / else.",
           "Piensa en qué lado cae el cero.",
           "Puedes guardar la letra en una variable y escribir una sola vez."],
          c("ft_is_negative(-5); ft_is_negative(0); ft_is_negative(7);",
            "void ft_is_negative(int n);\n"), "NPP"),
    nivel("c4", "1 · Escribir", "Combinaciones", "ft_print_comb.c",
          "void ft_print_comb(void);\nEscribe en orden creciente todas las combinaciones de "
          "tres cifras distintas\nen orden creciente: 012, 013, ..., 789. Separadas por \", \" "
          "y sin coma al final.",
          ["Tres contadores, uno dentro de otro.",
           "Cada contador empieza en el anterior + 1: así no hay repetidas.",
           "La coma se omite solo en la última (la que empieza por 7). "
           "Si no caben 25 líneas, usa una función auxiliar."],
          c("ft_print_comb();", "void ft_print_comb(void);\n"), comb()),
    nivel("c5", "1 · Escribir", "JEFE: ft_putnbr", "ft_putnbr.c",
          "void ft_putnbr(int nb);\nEscribe cualquier int, incluidos los negativos "
          "y el mínimo.",
          ["Las cifras salen al revés con / 10 y % 10: la recursión las ordena.",
           "'0' + cifra convierte un número de 0 a 9 en su carácter.",
           "El mínimo int no tiene opuesto en int: trátalo aparte o usa long."],
          c("ft_putnbr(0); write(1, \" \", 1); ft_putnbr(42); write(1, \" \", 1);\n"
            "ft_putnbr(-2147483648); write(1, \" \", 1); ft_putnbr(2147483647);",
            "void ft_putnbr(int nb);\n"), "0 42 -2147483648 2147483647"),

    # ---------------- Mundo 2: punteros (C01) ----------------
    nivel("p1", "2 · Punteros", "ft_ft", "ft_ft.c",
          "void ft_ft(int *nbr);\nPon 42 en el entero apuntado.",
          ["nbr es una dirección, no el número.",
           "El operador * accede a lo que hay en esa dirección.",
           "Una sola asignación."],
          c("int n = 0; ft_ft(&n); printf(\"%d\", n);", "void ft_ft(int *nbr);\n"), "42",
          permitidas=[]),
    nivel("p2", "2 · Punteros", "Intercambio", "ft_swap.c",
          "void ft_swap(int *a, int *b);\nIntercambia los dos valores.",
          ["Si escribes en *a sin guardar antes su valor, lo pierdes.",
           "Necesitas una variable temporal int.",
           "Tres asignaciones."],
          c("int a = 1; int b = 2; ft_swap(&a, &b); printf(\"%d %d\", a, b);",
            "void ft_swap(int *a, int *b);\n"), "2 1", permitidas=[]),
    nivel("p3", "2 · Punteros", "Cociente y resto", "ft_div_mod.c",
          "void ft_div_mod(int a, int b, int *div, int *mod);\n"
          "Guarda a / b en div y el resto en mod. (b nunca es 0.)",
          ["Una función devuelve un valor; con punteros puede dejar dos.",
           "Operadores / y %.",
           "Escribe en *div y en *mod."],
          c("int d; int m; ft_div_mod(17, 5, &d, &m); printf(\"%d %d\", d, m);",
            "void ft_div_mod(int a, int b, int *div, int *mod);\n"), "3 2", permitidas=[]),
    nivel("p4", "2 · Punteros", "ft_strlen", "ft_strlen.c",
          "int ft_strlen(char *str);\nDevuelve la longitud de la cadena.",
          ["Toda cadena termina en '\\0'.",
           "Un índice que avanza mientras no llegues al final.",
           "El índice en el que paras es la longitud."],
          c("printf(\"%d %d %d\", ft_strlen(\"\"), ft_strlen(\"42\"), "
            "ft_strlen(\"piscina\"));", "int ft_strlen(char *str);\n"), "0 2 7",
          permitidas=[]),
    nivel("p5", "2 · Punteros", "JEFE: ordenar", "ft_sort_int_tab.c",
          "void ft_sort_int_tab(int *tab, int size);\nOrdena el array de menor a mayor.",
          ["Compara vecinos e intercámbialos si están al revés.",
           "Si hubo un cambio, puede hacer falta otra pasada.",
           "Vigila el último índice: tab[i + 1] debe existir."],
          c("int t[] = {5, -1, 3, 3, 0}; int i = 0; ft_sort_int_tab(t, 5);\n"
            "while (i < 5) printf(\"%d \", t[i++]); ft_sort_int_tab(t, 0);",
            "void ft_sort_int_tab(int *tab, int size);\n"), "-1 0 3 3 5 ", permitidas=[]),

    # ---------------- Mundo 3: cadenas (C02 y C03) ----------------
    nivel("s1", "3 · Cadenas", "ft_strcpy", "ft_strcpy.c",
          "char *ft_strcpy(char *dest, char *src);\nCopia src en dest y devuelve dest.",
          ["man strcpy.", "El '\\0' también se copia.",
           "Usa un índice; no muevas dest si luego tienes que devolverlo."],
          c("char d[10] = \"XXXXXXXXX\"; printf(\"%s|\", ft_strcpy(d, \"hola\"));\n"
            "printf(\"%d\", d[4]);", "char *ft_strcpy(char *dest, char *src);\n"),
          "hola|0", permitidas=[]),
    nivel("s2", "3 · Cadenas", "ft_strcmp", "ft_strcmp.c",
          "int ft_strcmp(char *s1, char *s2);\nComo strcmp: negativo, cero o positivo.",
          ["man strcmp.", "Avanza mientras sean iguales y no acaben.",
           "Devuelve la diferencia, comparando como unsigned char."],
          c("printf(\"%d %d %d %d\", ft_strcmp(\"a\", \"a\") == 0, "
            "ft_strcmp(\"abc\", \"abd\") < 0,\nft_strcmp(\"ab\", \"a\") > 0, "
            "ft_strcmp(\"\\200\", \"a\") > 0);", "int ft_strcmp(char *s1, char *s2);\n"),
          "1 1 1 1", permitidas=[]),
    nivel("s3", "3 · Cadenas", "JEFE: ft_strcat", "ft_strcat.c",
          "char *ft_strcat(char *dest, char *src);\nAñade src al final de dest.",
          ["Primero encuentra el final de dest.", "Desde ahí, copia src.",
           "No olvides cerrar la cadena con '\\0'."],
          c("char d[20] = \"42 \\0XXXXXXXXX\"; printf(\"%s\", ft_strcat(d, \"Madrid\"));",
            "char *ft_strcat(char *dest, char *src);\n"), "42 Madrid", permitidas=[]),

    # ---------------- Mundo 4: números y recursión (C04 y C05) ----------------
    nivel("n1", "4 · Números", "ft_atoi", "ft_atoi.c",
          "int ft_atoi(char *str);\nSalta espacios (' ' y '\\t' a '\\r'); después puede haber "
          "varios + y -\n(un número impar de - da negativo); después lee cifras hasta la primera "
          "que no lo sea.",
          ["Tres fases, cada una con su while.", "Cuenta los signos menos.",
           "resultado = resultado * 10 + (carácter - '0')."],
          c("printf(\"%d %d %d\", ft_atoi(\"  \\t---+1234ab5\"), ft_atoi(\"42\"), "
            "ft_atoi(\"a1\"));", "int ft_atoi(char *str);\n"), "-1234 42 0", permitidas=W),
    nivel("n2", "4 · Números", "Factorial recursivo", "ft_recursive_factorial.c",
          "int ft_recursive_factorial(int nb);\nFactorial con recursión. Argumento inválido: 0.",
          ["Necesitas un caso que no se llame a sí mismo.", "¿Cuánto vale 0! ?",
           "Los negativos son inválidos: compruébalo primero."],
          c("printf(\"%d %d %d\", ft_recursive_factorial(0), ft_recursive_factorial(5), "
            "ft_recursive_factorial(-3));", "int ft_recursive_factorial(int nb);\n"),
          "1 120 0", permitidas=[]),
    nivel("n3", "4 · Números", "JEFE: ¿es primo?", "ft_is_prime.c",
          "int ft_is_prime(int nb);\nDevuelve 1 si nb es primo y 0 si no. "
          "Debe ser rápido con números grandes.",
          ["0, 1 y los negativos no son primos.", "Basta probar divisores hasta la raíz.",
           "Compara i <= nb / i para no desbordar con i * i."],
          c("printf(\"%d%d%d%d%d\", ft_is_prime(1), ft_is_prime(2), ft_is_prime(9), "
            "ft_is_prime(-7), ft_is_prime(2147483647));", "int ft_is_prime(int nb);\n"),
          "01001", permitidas=[]),

    # ---------------- Mundo 5: argumentos (C06) ----------------
    nivel("a1", "5 · Argumentos", "JEFE: al revés", "ft_rev_params.c",
          "PROGRAMA (con main): escribe sus argumentos en orden inverso, uno por línea,\n"
          "sin el nombre del programa.",
          ["int main(int argc, char **argv)", "El último es argv[argc - 1].",
           "argv[0] es el nombre del programa: para antes."],
          salida="tres\ndos\nuno\n", args=["uno", "dos", "tres"]),

    # ---------------- Mundo 6: memoria (C07) ----------------
    nivel("m1", "6 · Memoria", "ft_strdup", "ft_strdup.c",
          "char *ft_strdup(char *src);\nDevuelve una copia de src en memoria nueva.",
          ["man malloc.", "Reserva longitud + 1.",
           "Si malloc devuelve NULL, devuélvelo tú también."],
          c("char o[] = \"copia\"; char *d = ft_strdup(o); o[0] = 'X';\n"
            "printf(\"%s\", d); free(d);", "char *ft_strdup(char *src);\n"), "copia",
          permitidas=["malloc"]),
    nivel("m2", "6 · Memoria", "ft_range", "ft_range.c",
          "int *ft_range(int min, int max);\nArray con los valores de min (incluido) a max "
          "(excluido).\nSi min >= max, devuelve NULL.",
          ["¿Cuántos elementos hay entre min y max?",
           "malloc(sizeof(int) * cantidad).", "Comprueba el caso vacío antes de reservar."],
          c("int *t = ft_range(-2, 3); int i = 0; while (i < 5) printf(\"%d \", t[i++]);\n"
            "free(t); printf(\"%d\", ft_range(3, 3) == NULL);",
            "int *ft_range(int min, int max);\n"), "-2 -1 0 1 2 1", permitidas=["malloc"]),
    nivel("m3", "6 · Memoria", "JEFE: ft_split", "ft_split.c",
          "char **ft_split(char *str, char *charset);\nCorta str por cualquier carácter de "
          "charset. Sin cadenas vacías.\nEl array termina en 0.",
          ["Dos pasadas: contar palabras y después copiarlas.",
           "Una función auxiliar que diga si un carácter está en charset.",
           "Reserva palabras + 1 punteros y, en cada palabra, longitud + 1."],
          c("char **t = ft_split(\",,uno, dos;;tres,\", \",; \"); int i = 0;\n"
            "while (t[i]) { printf(\"[%s]\", t[i]); free(t[i++]); } free(t);\n"
            "t = ft_split(\"\", \",\"); printf(\"%d\", t[0] == 0); free(t);",
            "char **ft_split(char *str, char *charset);\n"), "[uno][dos][tres]1",
          permitidas=["malloc", "free"]),
]


# Intercala los pasitos justo antes del nivel que preparan.
from pasitos import PASOS  # noqa: E402

for _n in NIVELES:
    if _n["mundo"] == "1 · Escribir":
        _n["mundo"] = "1 · Escribir (C00)"
NIVELES = [x for n in NIVELES for x in PASOS.get(n["id"], []) + [n]]

# Niveles que completan el temario (terminal, C00-C13, rush y BSQ).
import f_shell  # noqa: E402,F401
import f_shell1  # noqa: E402,F401
import f_c  # noqa: E402,F401
import f_c2  # noqa: E402,F401
import f_c3  # noqa: E402,F401
import f_c4  # noqa: E402,F401
import f_c5  # noqa: E402,F401
import f_c6  # noqa: E402,F401
import f_c7  # noqa: E402,F401
import f_rush  # noqa: E402,F401
import f_term  # noqa: E402,F401
import f_extra  # noqa: E402,F401
from base_fases import BLOQUES  # noqa: E402

for _ancla, _nuevos in BLOQUES:
    _i = next(i for i, x in enumerate(NIVELES) if x["id"] == _ancla) + 1
    NIVELES[_i:_i] = _nuevos
