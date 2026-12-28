"""Ejercicios que faltaban de C00 a C04."""
from base_fases import bloque, nivel
from niveles import WM, c  # noqa: F401

C0, C2, C3, C4 = "1 · Escribir (C00)", "2 · Punteros", "3 · Cadenas", "4 · Números"
NL = 'write(1, "\\n", 1);\n'


def fn(lista, id, mundo, titulo, leccion, archivo, reto, pistas, main, salida, **extra):
    nivel(lista, id, mundo, titulo, leccion, reto, pistas, archivo=archivo,
          main=main, salida=salida, **extra)


# ---------------- C00 ----------------
B = bloque("c4")
COMB2 = ", ".join(f"{a:02} {b:02}" for a in range(100) for b in range(a + 1, 100))
fn(B, "c6", C0, "ft_print_comb2: dos números", """\
Para escribir un número de dos cifras, sepáralo:
    n / 10  →  las decenas       (47 / 10 = 4)
    n % 10  →  las unidades      (47 % 10 = 7)
y suma '0' a cada cifra para convertirla en carácter.
Dos bucles uno dentro de otro recorren parejas; si el de dentro empieza en
a + 1, nunca se repite una pareja.

COPIA Y PRUEBA: escribe las parejas de 0 a 3 en un papel antes de programar.
""", "ft_print_comb2.c",
   "void ft_print_comb2(void);\nEscribe todas las parejas de números de 00 a 99, el primero menor:\n00 01, 00 02, ..., 98 99",
   ["Primero haz una función aparte que escriba un número de dos cifras.",
    "Bucle a de 0 a 98; dentro, b de a+1 a 99.", "La coma y el espacio van en todas menos en la última."],
   c("ft_print_comb2();", "void ft_print_comb2(void);\n"), COMB2)

# ---------------- C01 ----------------
B = bloque("p5")
fn(B, "p6", C2, "Punteros a punteros: ft_ultimate_ft", """\
Un puntero es una variable, así que también tiene dirección.
    int n;          el número
    int *p = &n;    dirección de n
    int **pp = &p;  dirección de p
Cada * al usarlo da un salto:  **pp = 5;  cambia n.
Más asteriscos = más saltos.
""", "ft_ultimate_ft.c",
   "void ft_ultimate_ft(int *********nbr);\nPon 42 en el número del final de la cadena de punteros.",
   ["Cuenta los asteriscos.", "Necesitas los mismos para llegar al int.", "Una sola línea dentro."],
   c("int n = 0; int *a = &n; int **b = &a; int ***c3 = &b; int ****d = &c3;\n"
     "int *****e = &d; int ******f = &e; int *******g = &f; int ********h = &g;\n"
     'ft_ultimate_ft(&h); printf("%d", n);', "void ft_ultimate_ft(int *********nbr);\n"), "42")

fn(B, "p7", C2, "ft_ultimate_div_mod", """\
Ya hiciste ft_div_mod. Ahora los mismos dos punteros sirven de ENTRADA y de
SALIDA. Si machacas *a antes de usar su valor para la segunda cuenta, lo pierdes.
La solución de siempre: una variable temporal que guarde el valor original.
""", "ft_ultimate_div_mod.c",
   "void ft_ultimate_div_mod(int *a, int *b);\nDeja en *a la división y en *b el resto.",
   ["¿Qué valor se pierde primero?", "Guarda *a en una variable.", "Usa la copia para calcular el resto."],
   c('int a = 47; int b = 5; ft_ultimate_div_mod(&a, &b); printf("%d %d", a, b);',
     "void ft_ultimate_div_mod(int *a, int *b);\n"), "9 2")

fn(B, "p8", C2, "ft_putstr", """\
Una cadena es una fila de char que acaba en '\\0'. Recibes un puntero al
primero; str[i] mira la casilla i. El bucle típico:
    mientras str[i] no sea '\\0': haz algo y avanza i.
""", "ft_putstr.c",
   "void ft_putstr(char *str);\nEscribe la cadena con write.",
   ["write necesita una dirección y cuántos bytes.", "&str[i] es la dirección de la letra i.", "Para en '\\0'."],
   c('ft_putstr("piscina 42"); ft_putstr("");', "void ft_putstr(char *str);\n"), "piscina 42")

fn(B, "p9", C2, "ft_rev_int_tab", """\
Para dar la vuelta a una fila, intercambia los extremos y avanza hacia el
centro:  casilla 0 con size-1, casilla 1 con size-2...
Solo hay que llegar a la MITAD: si sigues, la vuelves a dejar como estaba.
Recuerda el intercambio con variable temporal (ft_swap).
""", "ft_rev_int_tab.c",
   "void ft_rev_int_tab(int *tab, int size);\nInvierte el orden de los números.",
   ["La pareja de i es size - 1 - i.", "Recorre mientras i < size / 2.", "Prueba a mano con 5 números."],
   c("int t[] = {1,2,3,4,5}; int i = 0; ft_rev_int_tab(t, 5);\n"
     'while (i < 5) printf("%d", t[i++]);', "void ft_rev_int_tab(int *tab, int size);\n"), "54321")

# ---------------- C02 ----------------
B = bloque("s1")
fn(B, "cad4", C3, "ft_strncpy", """\
strncpy copia como strcpy, pero nunca más de n caracteres.
Lee «man strncpy» con atención, tiene dos detalles:
  - si la fuente es más corta que n, rellena con '\\0' hasta llegar a n;
  - si es más larga, NO añade '\\0'.
unsigned int es un entero que no puede ser negativo.
""", "ft_strncpy.c",
   "char *ft_strncpy(char *dest, char *src, unsigned int n);\nComo strncpy. Devuelve dest.",
   ["Dos bucles: copiar y rellenar.", "Los dos paran en n.", "El segundo continúa con el mismo i."],
   c('char d[8] = "#######"; int i = 0; ft_strncpy(d, "ab", 5);\n'
     'while (i < 7) { if (d[i]) printf("%c", d[i]); else printf("0"); i++; }\n'
     'ft_strncpy(d, "xyz", 2); printf(" %c%c%d", d[0], d[1], d[2]);',
     "char *ft_strncpy(char *dest, char *src, unsigned int n);\n"), "ab000## xy0")

for _id, _nom, _rango, _desc, _casos, _sal in (
        ("cad5", "ft_str_is_alpha", "Las letras van seguidas: de 'a' a 'z' y de 'A' a 'Z'.",
         "solo letras", ['"abcXYZ"', '""', '"ab1"', '"["'], "1100"),
        ("cad6", "ft_str_is_numeric", "Las cifras van seguidas: de '0' a '9'.",
         "solo cifras", ['"0429"', '""', '"4a"', '"-1"'], "1100"),
        ("cad7", "ft_str_is_lowercase", "Las minúsculas van de 'a' a 'z'.",
         "solo minúsculas", ['"abz"', '""', '"aB"', '"a b"'], "1100")):
    _p = f"int {_nom}(char *str);\n"
    fn(B, _id, C3, _nom, f"""\
Comprueba cada letra de la cadena. {_rango}
    (x >= 'a' && x <= 'z')   es verdadero si x está en ese tramo.  && = «y», || = «o»
En cuanto UNA falle ya puedes devolver 0. Si llegas al final, devuelve 1.
(Por eso la cadena vacía da 1.)  man ascii enseña el orden de los caracteres.
""", _nom + ".c", f"{_p}Devuelve 1 si la cadena tiene {_desc} (o está vacía), si no 0.",
       ["Recorre hasta '\\0'.", "Si el carácter está fuera del tramo, return (0).", "return (1) va fuera del bucle."],
       c("".join(f'printf("%d", {_nom}({x}));\n' for x in _casos), _p), _sal)

fn(B, "cad8", C3, "ft_strupcase", """\
En la tabla ASCII, cada minúscula está 32 posiciones después de su mayúscula:
'a' - 'A' vale 32. Restando esa distancia a una minúscula obtienes la mayúscula.
Esta vez MODIFICAS la cadena que te dan y devuelves el mismo puntero.
""", "ft_strupcase.c", "char *ft_strupcase(char *str);\nPasa las letras minúsculas a mayúsculas.",
   ["Solo cambia si está entre 'a' y 'z'.", "str[i] = str[i] - ...", "Devuelve str."],
   c('char s[] = "Hola 42 z!"; printf("%s", ft_strupcase(s));', "char *ft_strupcase(char *str);\n"),
   "HOLA 42 Z!")

fn(B, "cad9", C3, "ft_strlowcase", """\
Lo contrario del anterior: de mayúscula a minúscula se SUMA la distancia.
No toques lo que no sea una mayúscula.
""", "ft_strlowcase.c", "char *ft_strlowcase(char *str);\nPasa las mayúsculas a minúsculas.",
   ["El tramo es 'A' a 'Z'.", "Suma 'a' - 'A'.", "Devuelve str."],
   c('char s[] = "HoLa 42 Z!"; printf("%s", ft_strlowcase(s));', "char *ft_strlowcase(char *str);\n"),
   "hola 42 z!")

fn(B, "cad10", C3, "ft_strcapitalize", """\
Una PALABRA aquí es una tira de letras y cifras. Todo lo demás la separa.
La primera letra de cada palabra va en mayúscula y el resto en minúscula.
En «42mots» la palabra empieza por 4, así que la m se queda minúscula.
Truco: lleva una variable que diga «¿estoy al principio de una palabra?».
Norma: máximo 25 líneas, así que saca las comprobaciones a funciones pequeñas.
""", "ft_strcapitalize.c", "char *ft_strcapitalize(char *str);\nPon en mayúscula la inicial de cada palabra.",
   ["Primero pasa todo a minúsculas.", "Mira si el carácter anterior es letra o cifra.",
    "Si no lo es (o es el primero) y el actual es minúscula, pásalo a mayúscula."],
   c('char s[] = "salut, coMMent tu vas ? 42mots quarante-deux; cinquante+et+un";\n'
     'printf("%s", ft_strcapitalize(s));', "char *ft_strcapitalize(char *str);\n"),
   "Salut, Comment Tu Vas ? 42mots Quarante-Deux; Cinquante+Et+Un")

fn(B, "cad11", C3, "ft_strlcpy", """\
strlcpy es la copia segura: recibe el TAMAÑO total del destino.
  - copia como mucho size - 1 letras y SIEMPRE pone '\\0' (si size > 0);
  - devuelve la longitud de src (no de lo copiado).
Así se sabe si se ha cortado: si devuelve >= size, no cabía.
""", "ft_strlcpy.c",
   "unsigned int ft_strlcpy(char *dest, char *src, unsigned int size);\nComo strlcpy (man strlcpy).",
   ["Primero mide src.", "Si size es 0 no escribas nada.", "El '\\0' va después de lo último copiado."],
   c('char d[4] = "zzz"; unsigned int r = ft_strlcpy(d, "abcdef", 4); printf("%s %u", d, r);\n'
     'r = ft_strlcpy(d, "x", 0); printf(" %s %u", d, r);',
     "unsigned int ft_strlcpy(char *dest, char *src, unsigned int size);\n"), "abc 6 abc 1")

fn(B, "cad12", C3, "Hexadecimal: ft_putstr_non_printable", """\
Hexadecimal es contar en base 16: 0 1 2 ... 9 a b c d e f.
    31 en base 16 es «1f»:   31 / 16 = 1     31 % 16 = 15 = f
Truco: la cadena "0123456789abcdef"[15] es 'f'.
Los caracteres imprimibles van del 32 (espacio) al 126 (~). Los demás
(salto de línea, tabulador...) se enseñan como \\ y DOS cifras hexadecimales.
Usa unsigned char para que ningún valor salga negativo.
""", "ft_putstr_non_printable.c",
   "void ft_putstr_non_printable(char *str);\nEscribe la cadena; lo no imprimible como \\hh (ejemplo: \\0a).",
   ["Mira si el valor es < 32 o > 126.", "Las dos cifras son x / 16 y x % 16.", "Escribe la barra con '\\\\'."],
   c('ft_putstr_non_printable("Hola\\ntu\\x7f!");', "void ft_putstr_non_printable(char *str);\n"),
   "Hola\\0atu\\7f!")

# ---------------- C03 ----------------
B = bloque("s3")
fn(B, "cad13", C3, "ft_strncmp", """\
Como ft_strcmp, pero mirando como mucho n caracteres.
Cuidado con dos casos: n = 0 (no se compara nada, resultado 0) y cadenas que
acaban antes de n. Se comparan como unsigned char.
""", "ft_strncmp.c",
   "int ft_strncmp(char *s1, char *s2, unsigned int n);\nComo strncmp: 0, negativo o positivo.",
   ["Avanza mientras sean iguales, no acaben y quede n.", "Si has gastado n, devuelve 0.", "Si no, la resta de los dos."],
   c('int a = ft_strncmp("abc", "abd", 2); int b = ft_strncmp("abc", "abd", 3);\n'
     'int d = ft_strncmp("b", "a", 9); int e = ft_strncmp("x", "y", 0);\n'
     'printf("%d%d%d%d%d", a == 0, b < 0, d > 0, e == 0, ft_strncmp("a", "a", 5) == 0);',
     "int ft_strncmp(char *s1, char *s2, unsigned int n);\n"), "11111")

fn(B, "cad14", C3, "ft_strncat", """\
strncat pega como mucho nb caracteres de src al final de dest, y después
SIEMPRE pone '\\0'. Dos pasos: encontrar el final de dest y copiar desde ahí.
""", "ft_strncat.c", "char *ft_strncat(char *dest, char *src, unsigned int nb);\nComo strncat.",
   ["Usa dos índices, uno para cada cadena.", "El de src no pasa de nb.", "No olvides el '\\0'."],
   c('char d[20] = "ab"; ft_strncat(d, "cdef", 2); printf("%s ", d); printf("%s", ft_strncat(d, "z", 9));',
     "char *ft_strncat(char *dest, char *src, unsigned int nb);\n"), "abcd abcdz")

fn(B, "cad15", C3, "ft_strstr: buscar dentro", """\
strstr busca la cadena to_find dentro de str. Devuelve un PUNTERO al sitio
donde empieza la primera vez que aparece, o 0 (NULL) si no está.
Si to_find está vacía, devuelve str.
Idea: prueba cada posición de str como comienzo y compara desde ahí.
""", "ft_strstr.c", "char *ft_strstr(char *str, char *to_find);\nComo strstr.",
   ["Dos bucles: posiciones de str y letras de to_find.", "Si llegas al '\\0' de to_find, encontrado.",
    "str + i es el puntero a la posición i."],
   c('char s[] = "la piscipiscina"; printf("%s|", ft_strstr(s, "piscina"));\n'
     'printf("%d|%d", ft_strstr(s, "mar") == 0, ft_strstr(s, "") == s);',
     "char *ft_strstr(char *str, char *to_find);\n"), "piscina|1|1")

fn(B, "cad16", C3, "ft_strlcat", """\
La pega segura: size es el tamaño TOTAL de dest.
  - añade letras sin pasar de size - 1 en total y cierra con '\\0';
  - devuelve longitud inicial de dest + longitud de src;
  - si size es menor o igual que lo que dest ya mide, no escribe nada y
    devuelve size + longitud de src.
Haz los tres casos en papel con «man strlcat» delante.
""", "ft_strlcat.c",
   "unsigned int ft_strlcat(char *dest, char *src, unsigned int size);\nComo strlcat.",
   ["Mide las dos cadenas primero.", "Trata aparte el caso size pequeño.", "Copia mientras quepa dejando sitio al '\\0'."],
   c('char d[10] = "ab"; unsigned int r = ft_strlcat(d, "cdef", 5); printf("%s %u", d, r);\n'
     'r = ft_strlcat(d, "xy", 1); printf(" %s %u", d, r);',
     "unsigned int ft_strlcat(char *dest, char *src, unsigned int size);\n"), "abcd 6 abcd 3")

# ---------------- C04 ----------------
B = bloque("n1")
fn(B, "n4", C4, "ft_putnbr_base", """\
Una BASE es la lista de cifras con las que se cuenta. "01" es binario,
"0123456789abcdef" hexadecimal, "poney" es base 5 (p=0, o=1...).
La base es su longitud. Para escribir un número: igual que ft_putnbr, pero
dividiendo por la base, y la cifra r es base[r].
No vale (no se escribe nada): base de menos de 2, con letras repetidas, o con + o -.
Cuidado con -2147483648: usa una variable long.
""", "ft_putnbr_base.c", "void ft_putnbr_base(int nbr, char *base);\nEscribe nbr en esa base.",
   ["Haz una función que valide la base y devuelva su longitud o 0.", "Recursividad como en ft_putnbr.",
    "Signo primero, con long para el número."],
   c("ft_putnbr_base(10, \"01\"); " + NL + 'ft_putnbr_base(-255, "0123456789abcdef");' + NL
     + 'ft_putnbr_base(-2147483648, "0123456789");' + NL + 'ft_putnbr_base(7, "poney");' + NL
     + 'ft_putnbr_base(7, "0"); ft_putnbr_base(7, "aa"); ft_putnbr_base(7, "+-");',
     "void ft_putnbr_base(int nbr, char *base);\n"), "1010\n-ff\n-2147483648\non\n")

fn(B, "n5", C4, "ft_atoi_base", """\
El camino contrario: de texto a número. Como ft_atoi, pero cada cifra vale la
posición que ocupa en la base, y se multiplica por la longitud de la base:
    resultado = resultado * base + valor
Antes del número puede haber espacios y varios + y -.
Base no válida (como antes, o con espacios): devuelve 0.
""", "ft_atoi_base.c",
   "int ft_atoi_base(char *str, char *base);\nConvierte str (en esa base) a int.",
   ["Una función busca un carácter en la base y devuelve su posición o -1.",
    "Para en el primer carácter que no esté en la base.", "Reparte en varias funciones por la Norma."],
   c('printf("%d %d", ft_atoi_base("1010", "01"), ft_atoi_base("  --+-ff!", "0123456789abcdef"));\n'
     'printf(" %d %d", ft_atoi_base("5", "0"), ft_atoi_base("1", "0 1"));',
     "int ft_atoi_base(char *str, char *base);\n"), "10 -255 0 0")
