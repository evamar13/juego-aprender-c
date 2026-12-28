"""Temas sueltos: niveles nuevos y líneas para lecciones."""
from base_fases import bloque
from f_c import fn
from f_term import fs
from niveles import c

# Texto que se añade al final de lecciones que ya existían.
EXTRA = {
    "v10": """
OTRO EDITOR, emacs:  Ctrl+x Ctrl+s guarda, Ctrl+x Ctrl+c sale.
Con vim basta para empezar.

PROGRAMAS EN LA TERMINAL
    Ctrl+C    corta el programa que está corriendo
    Ctrl+Z    lo deja PARADO sin cerrarlo (no está perdido)
    fg        vuelve a traerlo

La CABECERA de 42: en vim se pone con  :Stdheader  en los ordenadores de 42.
""",
    "s1": """
OJO: un texto entre comillas es de SOLO LECTURA.
    char *a = "sol";     no puedes hacer a[0] = 'S' (el programa revienta)
    char b[] = "sol";    es una copia tuya: b[0] = 'S' sí vale
""",
    "r1": """
Cada llamada se apunta en una zona de memoria llamada PILA (stack).
Si la recursión no para, la pila se llena y el programa revienta.
""",
    "m1": """
DOS ZONAS DE MEMORIA
    pila (stack)    variables normales; desaparecen al salir de la función
    montón (heap)   lo que pides con malloc; dura hasta que haces free
Por eso nunca se devuelve la dirección de una variable normal.
""",
    "e2": """
typedef pone otro nombre a un TIPO y lo entiende el compilador.
#define solo cambia un texto por otro antes de compilar.

Con #ifdef NOMBRE ... #endif un trozo solo se compila si NOMBRE está definido.

Una variable creada dentro de unas llaves { } solo existe dentro de ellas.
""",
    "g1": """
Otra forma de usar la librería libx.a:
    cc main.c -L. -lx
-L. dice "busca en esta carpeta" y -lx significa "la librería libx.a".
""",
    "g2": """
make enseña cada orden antes de ejecutarla. Con @ delante no la enseña:
    saludo:
    <TAB>@echo hola
""",
}

# ---------------- borrar carpetas ----------------
B = bloque("b7")


def sin_basura(d):
    for nombre in ("basura", "vacia"):
        if (d / nombre).exists():
            return False, f"La carpeta {nombre} sigue ahí."
    if not (d / "guardar.txt").is_file():
        return False, "Has borrado guardar.txt, y ese había que conservarlo."
    return True, "¡Limpio!"


def nivel_b(id, titulo, leccion, reto, pistas, comprueba, prepara):
    from base_fases import nivel
    nivel(B, id, "0 · Terminal", titulo, leccion, reto, pistas, tipo="fs",
          comprueba=comprueba, prepara=prepara)


nivel_b("b11", "Borrar carpetas: rmdir y rm -r", """\
    rmdir carpeta     borra una carpeta VACÍA
    rm -r carpeta     borra una carpeta y todo lo que tiene dentro
CUIDADO: no hay papelera. Antes de usar rm -r, mira con ls qué hay dentro.

COPIA Y PRUEBA:
    mkdir prueba
    rmdir prueba
""", "Borra la carpeta 'vacia' y la carpeta 'basura'. No borres guardar.txt.\n"
     "Si no las ves, crea antes 'vacia' con:  mkdir vacia",
    ["ls te enseña lo que hay.", "'basura' tiene cosas dentro: rmdir no podrá."],
    sin_basura, {"basura/viejo.txt": "x\n", "guardar.txt": "importante\n"})

# ---------------- caminar con punteros ----------------
B = bloque("p9")
fn(B, "p10", "2 · Punteros", "Caminar con el puntero: *(tab + i)", """\
Sumar 1 a un puntero lo mueve al SIGUIENTE elemento.
    int t[3] = {5, 8, 2};
    int *p = t;       apunta al 5
    *(p + 1)          vale 8   (es lo mismo que p[1])
    p++;              ahora p apunta al 8

COPIA Y PRUEBA: dibuja tres cajas en un papel y mueve una flecha.
""", "ft_ultimo.c",
   "int ft_ultimo(int *tab, int size);\nDevuelve el último número del array. size siempre es mayor que 0.",
   ["El primero está en tab, o sea en tab + 0.", "El último está en tab + size - 1."],
   c('int t[4] = {5, 8, 2, 9};\nprintf("%d %d", ft_ultimo(t, 4), ft_ultimo(t, 1));',
     "int ft_ultimo(int *tab, int size);\n"), "9 5", permitidas=[])

# ---------------- bits ----------------
B = bloque("n3")
M = "4 · Números"
fn(B, "bi1", M, "Bits: el operador &", """\
Por dentro un número son BITS (ceros y unos). Cada posición vale el doble:
    8 4 2 1
    0 1 0 1   →  4 + 1 = 5
El operador & deja un 1 solo donde los DOS tienen un 1:
    5 & 1   da 1   (el 5 tiene encendido el bit del 1)
    5 & 2   da 0   (el bit del 2 está apagado)
""", "ft_tiene.c",
   "int ft_tiene(int n, int bit);\nbit vale 1, 2, 4, 8... Devuelve 1 si n lo tiene encendido y 0 si no.",
   ["Calcula n & bit.", "Si el resultado no es 0, devuelve 1."],
   c('printf("%d%d%d%d", ft_tiene(5, 1), ft_tiene(5, 2), ft_tiene(5, 4), ft_tiene(8, 8));',
     "int ft_tiene(int n, int bit);\n"), "1011", permitidas=[])

fn(B, "bi2", M, "Bits: recorrer los ocho", """\
Ya sabes preguntar por un bit. Para recorrerlos todos, empieza en 128
(el de más a la izquierda de un byte) y ve dividiendo entre 2:
    128 64 32 16 8 4 2 1

El operador | junta bits:  4 | 1  da 5.
Lo verás al abrir archivos: O_WRONLY | O_CREAT son dos opciones juntas.
""", "ft_bits.c",
   "void ft_bits(unsigned char n);\nEscribe los 8 bits de n, de izquierda a derecha. Ejemplo: 5 → 00000101",
   ["int bit = 128; y un while mientras bit sea mayor que 0.",
    "Si n & bit no es 0 escribe '1', si no '0'. Después bit = bit / 2."],
   c("ft_bits(5);\nwrite(1, \" \", 1);\nft_bits(255);", "void ft_bits(unsigned char n);\n"),
   "00000101 11111111")

# ---------------- enum y union ----------------
B = bloque("e7")
fn(B, "e8", "7 · Cabeceras y structs (C08)", "enum: poner nombre a números", """\
enum crea una lista de nombres que valen 0, 1, 2...
    enum e_color { ROJO, VERDE, AZUL };
    ROJO vale 0, VERDE vale 1, AZUL vale 2
Se lee mejor que escribir números sueltos.

Primo suyo es union: parece un struct, pero todos sus campos comparten
el mismo hueco de memoria, así que solo vale el último que guardaste.
""", "ft_inicial.c",
   "Arriba del archivo declara  enum e_color { ROJO, VERDE, AZUL };\n"
   "char ft_inicial(int color);\nDevuelve 'R', 'V' o 'A' según el color.",
   ["Compara color con ROJO y con VERDE usando if.", "Si no es ninguno de los dos, es 'A'."],
   c('printf("%c%c%c", ft_inicial(0), ft_inicial(1), ft_inicial(2));',
     "char ft_inicial(int color);\n"), "RVA", permitidas=[])

# ---------------- lseek ----------------
B = bloque("f3")
fn(B, "f6", "9 · Archivos (C10)", "Saltar dentro de un archivo: lseek", """\
Cada archivo abierto recuerda por dónde va leyendo. lseek mueve ese punto:
    #include <unistd.h>
    lseek(fd, 0, SEEK_SET);     vuelve al principio
    lseek(fd, -3, SEEK_END);    3 bytes antes del final

Y al abrir, O_APPEND hace que todo lo que escribas vaya al final:
    open("diario", O_WRONLY | O_APPEND);
""", "ft_final.c",
   "Programa: recibe el nombre de un archivo y escribe sus 3 últimos bytes.\n"
   "El archivo existe y tiene al menos 3 bytes.",
   ["open, lseek, read de 3 bytes, write, close.",
    "char buf[3];  lseek(fd, -3, SEEK_END);"],
   "", "", permitidas=["open", "read", "write", "close", "lseek"],
   prepara={"a.txt": "abcdefg", "b.txt": "piscina 42"},
   casos=[(["a.txt"], "efg", 0), (["b.txt"], " 42", 0)])
