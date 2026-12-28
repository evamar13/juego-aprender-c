"""Ejercicios que faltaban de C05 a C07."""
from itertools import combinations

from base_fases import bloque
from f_c import NL, fn
from niveles import WM, c

C5, C6, C7 = "4 · Números", "5 · Argumentos", "6 · Memoria"


def damas(fila=()):
    """Las soluciones de las diez damas, en orden."""
    if len(fila) == 10:
        return ["".join(map(str, fila))]
    sol = []
    for y in range(10):
        if all(y != v and abs(y - v) != len(fila) - x for x, v in enumerate(fila)):
            sol += damas(fila + (y,))
    return sol


def combn(n):
    return ", ".join("".join(t) for t in combinations("0123456789", n))


# ---------------- C05 ----------------
B = bloque("n3")
fn(B, "r1", C5, "Factorial con bucle", """\
FACTORIAL de 4 = 4 × 3 × 2 × 1 = 24. El de 0 es 1. El de un negativo no existe.
Ya lo hiciste llamándose a sí misma (recursivo). Ahora con un while: un
acumulador que empieza en 1 y se va multiplicando.
Con sumas es igual:
    total = 0; i = 1;
    while (i <= n) { total = total + i; i++; }
""", "ft_iterative_factorial.c",
   "int ft_iterative_factorial(int nb);\nDevuelve nb! con un bucle. Si nb es negativo, devuelve 0.",
   ["El acumulador de una multiplicación empieza en 1, no en 0.", "Comprueba el negativo antes del bucle."],
   c('printf("%d %d %d %d", ft_iterative_factorial(0), ft_iterative_factorial(1), '
     'ft_iterative_factorial(5), ft_iterative_factorial(-3));',
     "int ft_iterative_factorial(int nb);\n"), "1 1 120 0", permitidas=[])

fn(B, "r2", C5, "Potencias con bucle", """\
2 elevado a 3 = 2 × 2 × 2 = 8: el número multiplicado por sí mismo «power» veces.
Cualquier número elevado a 0 es 1 (también 0 elevado a 0, por convenio en 42).
Potencia negativa: se devuelve 0.
""", "ft_iterative_power.c",
   "int ft_iterative_power(int nb, int power);\nDevuelve nb elevado a power, con un bucle.",
   ["Acumulador en 1.", "Repite power veces."],
   c('printf("%d %d %d %d", ft_iterative_power(2, 3), ft_iterative_power(0, 0), '
     'ft_iterative_power(5, -1), ft_iterative_power(-3, 3));',
     "int ft_iterative_power(int nb, int power);\n"), "8 1 0 -27", permitidas=[])

fn(B, "r3", C5, "Potencias recursivas", """\
La misma cuenta dicha de otra forma:
    nb elevado a p = nb × (nb elevado a p - 1)
y el caso que para la cadena: elevado a 0 es 1.
Toda función recursiva tiene esas dos partes: CASO DE PARADA y PASO.
""", "ft_recursive_power.c",
   "int ft_recursive_power(int nb, int power);\nLo mismo, sin while.",
   ["Primero los casos de parada: power < 0 y power == 0.", "El paso usa power - 1."],
   c('printf("%d %d %d %d", ft_recursive_power(2, 3), ft_recursive_power(0, 0), '
     'ft_recursive_power(5, -1), ft_recursive_power(-3, 3));',
     "int ft_recursive_power(int nb, int power);\n"), "8 1 0 -27", permitidas=[])

fn(B, "r4", C5, "Fibonacci", """\
La sucesión de Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13...
Cada número es la suma de los DOS anteriores. Las posiciones empiezan en 0:
posición 0 → 0, posición 1 → 1, posición 6 → 8.
Una función puede llamarse DOS veces a sí misma en la misma línea.
""", "ft_fibonacci.c",
   "int ft_fibonacci(int index);\nDevuelve el número en la posición index (recursivo). Si index < 0, -1.",
   ["Hay dos casos de parada: 0 y 1.", "El paso suma las posiciones index-1 e index-2."],
   c('printf("%d %d %d %d %d", ft_fibonacci(0), ft_fibonacci(1), ft_fibonacci(6), '
     'ft_fibonacci(20), ft_fibonacci(-4));', "int ft_fibonacci(int index);\n"),
   "0 1 8 6765 -1", permitidas=[])

fn(B, "r5", C5, "Raíz cuadrada", """\
La raíz cuadrada de 25 es 5 porque 5 × 5 = 25. La forma sencilla: probar
1, 2, 3... hasta que i × i alcance o pase el número.
TRAMPA: con números enormes i × i no cabe en un int. Guarda la cuenta en un
long (o compara i con nb / i).
""", "ft_sqrt.c",
   "int ft_sqrt(int nb);\nDevuelve la raíz exacta de nb, o 0 si no es exacta.",
   ["Para cuando i*i sea mayor o igual que nb.", "Los negativos y el 0 devuelven 0."],
   c('printf("%d %d %d %d %d %d", ft_sqrt(25), ft_sqrt(1), ft_sqrt(26), ft_sqrt(-4), '
     'ft_sqrt(2147395600), ft_sqrt(2147483647));', "int ft_sqrt(int nb);\n"),
   "5 1 0 0 46340 0", permitidas=[])

fn(B, "r6", C5, "El siguiente primo", """\
Ya sabes decir si un número es primo. Ahora busca el primero que sea primo
empezando en nb. Se pueden tener varias funciones en el mismo .c: copia tu
ft_is_prime (como static) y úsala desde un while.
OJO: tu ft_is_prime tiene que ser rápida: basta probar divisores hasta que
i × i pase el número.
""", "ft_find_next_prime.c",
   "int ft_find_next_prime(int nb);\nDevuelve el primer primo mayor O IGUAL que nb.",
   ["Si nb es menor que 2, la respuesta es 2.", "while (no es primo) nb++"],
   c('printf("%d %d %d %d", ft_find_next_prime(-5), ft_find_next_prime(7), '
     'ft_find_next_prime(90), ft_find_next_prime(2147483600));',
     "int ft_find_next_prime(int nb);\n"), "2 7 97 2147483629", permitidas=[])

fn(B, "r7", C5, "Todas las combinaciones (ft_print_combn)", """\
Con 2 cifras usabas dos bucles. Si el número de bucles lo decide n, no puedes
escribirlos a mano: cada llamada recursiva es UN bucle.
    rellenar(posición, primera cifra permitida):
        si ya están las n cifras → escribir
        si no → para cada cifra permitida: ponerla y rellenar la posición
                siguiente, empezando por la cifra que va después
Las cifras se guardan en un array de char.

COPIA Y PRUEBA en papel con n = 2 y solo las cifras 0, 1, 2.
""", "ft_print_combn.c",
   "void ft_print_combn(int n);\nTodas las combinaciones de n cifras distintas en orden creciente\n"
   "(0 < n < 10), separadas por «, ».",
   ["La función recursiva necesita: el array, la posición, la primera cifra y n.",
    "No pongas la coma después de la última: ¿cuál es la primera cifra de la última?"],
   c("ft_print_combn(2);\n" + NL + "ft_print_combn(1);\n" + NL + "ft_print_combn(8);",
     "void ft_print_combn(int n);\n"), f"{combn(2)}\n{combn(1)}\n{combn(8)}")

fn(B, "r8", C5, "JEFE: las diez damas", """\
En un tablero de 10×10 hay que colocar 10 damas sin que se ataquen: ni misma
fila, ni misma columna, ni misma diagonal. Se llama BACKTRACKING (vuelta atrás):
    pon una dama en la columna actual, en una fila que esté libre
    pasa a la columna siguiente (llamada recursiva)
    al volver, prueba la fila siguiente
Dos damas están en diagonal si la distancia entre sus columnas es igual a la
distancia entre sus filas.

COPIA Y PRUEBA en papel con un tablero de 4×4 antes de programar.
""", "ft_ten_queens_puzzle.c",
   "int ft_ten_queens_puzzle(void);\nEscribe todas las soluciones, una por línea: 10 cifras, donde la\n"
   "cifra i es la fila de la dama de la columna i. En orden. Devuelve cuántas hay.",
   ["Un array de 10 int: tab[columna] = fila.", "Una función dice si la fila vale mirando las columnas anteriores.",
    "Cuenta con un valor de retorno que vas sumando."],
   c('int r = ft_ten_queens_puzzle(); printf("%d", r);', "int ft_ten_queens_puzzle(void);\n"),
   "".join(s + "\n" for s in damas()) + str(len(damas())))

# ---------------- C06 ----------------
fn(B, "a2", C6, "Tu primer programa con argumentos", """\
Hasta ahora entregabas funciones. Un PROGRAMA tiene su propio main:
    int main(int argc, char **argv)
argc = cuántas palabras tiene la orden. argv = esas palabras (cadenas).
    ./a.out hola mundo   →  argc 3, argv[0] "./a.out", argv[1] "hola", argv[2] "mundo"
Se compila igual:  cc -Wall -Wextra -Werror fichero.c   y se prueba: ./a.out hola
""", "ft_print_program_name.c",
   "PROGRAMA (con main): escribe su propio nombre (argv[0]) y un salto de línea.",
   ["argv[0] es una cadena: escríbela letra a letra."],
   "", "./prueba\n", ejecuta="./prueba")

fn(B, "a3", C6, "Todos los argumentos", """\
Los argumentos de verdad van de argv[1] a argv[argc - 1].
Un while con un índice que empieza en 1 los recorre todos.
argv[i] es una cadena; argv[i][j] es una letra de esa cadena.
""", "ft_print_params.c",
   "PROGRAMA (con main): escribe sus argumentos, uno por línea, sin el nombre del programa.",
   ["while (i < argc)", "Una función auxiliar que escriba una cadena y el salto de línea."],
   "", "uno\ndos tres\n42\n", args=["uno", "dos tres", "42"])

B = bloque("a1")
fn(B, "a4", C6, "JEFE: argumentos ordenados", """\
Ordenar cadenas = lo que hiciste con números (ft_sort_int_tab), pero:
  - para comparar dos cadenas usas tu ft_strcmp;
  - para intercambiarlas NO copias letras: cambias los punteros
        char *tmp = argv[i]; argv[i] = argv[j]; argv[j] = tmp;
El orden es el de la tabla ASCII: primero cifras, luego MAYÚSCULAS, luego minúsculas.
""", "ft_sort_params.c",
   "PROGRAMA (con main): escribe sus argumentos ordenados en orden ASCII, uno por línea.",
   ["Copia tu ft_strcmp como función static.", "Ordena desde el índice 1; el 0 es el nombre."],
   "", "1\nZeta\nalfa\nalfa2\nbeta\n", args=["beta", "alfa2", "Zeta", "1", "alfa"])

# ---------------- C07 ----------------
B = bloque("m2")
fn(B, "m4", C7, "Devolver un array por un puntero", """\
ft_range DEVOLVÍA la dirección del array. Ahora la función la guarda en una
variable de quien llama, y devuelve cuántos elementos hay.
Para cambiar un int desde una función pasas int *. Para cambiar un int * pasas
int ** :
    void crea(char **donde) { *donde = malloc(10); }
    ...
    char *p;  crea(&p);
Si malloc falla se devuelve -1.
""", "ft_ultimate_range.c",
   "int ft_ultimate_range(int **range, int min, int max);\nRellena *range con los números de min "
   "(incluido) a max (excluido).\nDevuelve cuántos son. Si min >= max: *range = 0 y devuelve 0.",
   ["El tamaño es max - min.", "Lo que se rellena es (*range)[i], con paréntesis."],
   c('int *t = 0; int n = ft_ultimate_range(&t, -2, 3); int i = 0; printf("%d:", n);\n'
     'while (i < n) printf(" %d", t[i++]); free(t);\n'
     'printf(" | %d", ft_ultimate_range(&t, 5, 5)); printf(" %d", t == 0);',
     "int ft_ultimate_range(int **range, int min, int max);\n"),
   "5: -2 -1 0 1 2 | 0 1", permitidas=WM)

fn(B, "m5", C7, "Unir cadenas (ft_strjoin)", """\
Juntar varias cadenas con un separador: {"a", "b", "c"} con ", " → "a, b, c".
Con malloc SIEMPRE en dos pasadas: 1) contar cuántas letras harán falta
(todas las cadenas + los separadores, que son uno MENOS que las cadenas, + 1
para el '\\0'); 2) reservar y copiar.
""", "ft_strjoin.c",
   "char *ft_strjoin(int size, char **strs, char *sep);\nUne las size cadenas con sep. Si size es 0,\n"
   "devuelve una cadena vacía que se pueda liberar con free.",
   ["Caso size == 0 aparte: reserva 1 char.", "Una función para medir y otra para copiar al final."],
   c('char *t[] = {"uno", "dos", "tres"}; char *r = ft_strjoin(3, t, ", "); printf("[%s]", r); free(r);\n'
     'r = ft_strjoin(1, t, "--"); printf("[%s]", r); free(r);\n'
     'r = ft_strjoin(0, t, ","); printf("[%s]", r); free(r);',
     "char *ft_strjoin(int size, char **strs, char *sep);\n"),
   "[uno, dos, tres][uno][]", permitidas=WM)

fn(B, "m6", C7, "Cambiar de base (ft_convert_base)", """\
Junta dos cosas que ya sabes: ft_atoi_base (texto en una base → número) y
ft_putnbr_base (número → cifras en otra base). La diferencia: en vez de
escribir las cifras, las guardas en una cadena reservada con malloc.
Primero cuenta cuántas cifras saldrán (divide entre la base hasta llegar a 0),
reserva y rellena DE DERECHA A IZQUIERDA.
""", "ft_convert_base.c",
   "char *ft_convert_base(char *nbr, char *base_from, char *base_to);\nConvierte nbr de una base a "
   "otra. Si una base no vale, devuelve 0.\nnbr admite espacios y signos delante como ft_atoi_base.",
   ["Valida las dos bases antes de nada.", "Usa long para que -2147483648 no dé problemas.",
    "No olvides el caso del número 0: es una cifra, no ninguna."],
   c('char *r = ft_convert_base("  --+-2a", "0123456789abcdef", "01"); printf("%s", r); free(r);\n'
     'r = ft_convert_base("0", "01", "0123456789"); printf(" %s", r); free(r);\n'
     'r = ft_convert_base("-2147483648", "0123456789", "0123456789abcdef"); printf(" %s", r); free(r);\n'
     'printf(" %d", ft_convert_base("1", "0", "01") == 0);',
     "char *ft_convert_base(char *nbr, char *base_from, char *base_to);\n"),
   "-101010 0 -80000000 1", permitidas=WM)
