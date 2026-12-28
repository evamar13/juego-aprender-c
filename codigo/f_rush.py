"""Rushes y BSQ: proyectos más largos."""
from base_fases import bloque
from f_c import fn
from niveles import WM

M = "13 · Rush y BSQ"
ARCH = WM + ["open", "read", "close"]
NOTA = ("\nEn 42 repartirías el programa en varios .c; aquí va en uno solo y\n"
        "se permiten hasta 12 funciones.")
B = bloque("ar7")


def prog(id, titulo, leccion, archivo, reto, pistas, casos, permitidas, prepara=None):
    fn(B, id, M, titulo, leccion, archivo, reto + NOTA, pistas, "", "",
       casos=casos, permitidas=permitidas, prepara=prepara or {}, max_funciones=12)


fn(B, "rk0", M, "Rush00: dibujar un rectángulo", """\
Un RUSH es un proyecto de fin de semana, en grupo. El primero suele ser
dibujar un rectángulo. Con bucles en x (columnas) e y (filas), decide qué
carácter toca en cada posición: ¿es esquina?, ¿es borde?, ¿es interior?
""", "rush.c",
   "void rush(int x, int y);\nRectángulo de x columnas e y filas: esquinas 'o', arriba y abajo '-',\n"
   "lados '|', dentro espacios. Cada fila acaba en salto de línea.\n"
   "Si x o y son 0 o negativos, no imprime nada.\n"
   "    rush(5, 3):   o---o\n                  |   |\n                  o---o",
   ["Una función que reciba columna y fila y escriba UN carácter."],
   "void rush(int x, int y);\nint main(void) { rush(5, 3); rush(1, 1); rush(4, 1); rush(1, 3); "
   "rush(0, 4); rush(-1, 2); return (0); }\n",
   "o---o\n|   |\no---o\no\no--o\no\n|\no\n")

prog("rk1", "Rush01: rascacielos 4x4", """\
Rellena una tabla 4x4 con alturas 1 a 4 sin repetir en fila ni columna. Las
pistas dicen cuántos edificios se VEN desde cada borde (uno alto tapa a los
bajos). Se resuelve probando y volviendo atrás (backtracking, como en las
reinas de C05): pon un número, sigue; si no hay salida, prueba otro.
Orden de las 16 pistas: 4 columnas desde arriba, 4 desde abajo,
4 filas desde la izquierda, 4 desde la derecha.
""", "rush01.c",
     './rush01 "4 3 2 1 1 2 2 2 4 3 2 1 1 2 2 2"\n'
     "Imprime la tabla (números separados por un espacio, una fila por línea).\n"
     "Si la entrada está mal o no hay solución: Error y salto de línea.",
     ["Primero valida la entrada.", "Comprueba las vistas cuando la fila o columna esté completa."],
     [(["4 3 2 1 1 2 2 2 4 3 2 1 1 2 2 2"], "1 2 3 4\n2 3 4 1\n3 4 1 2\n4 1 2 3\n", None),
      (["1 2 3 4 2 2 2 1 1 2 2 2 4 3 2 1"], "4 3 2 1\n1 4 3 2\n2 1 4 3\n3 2 1 4\n", None),
      (["4 4 4 4 4 4 4 4 4 4 4 4 4 4 4 4"], "Error\n", None),
      (["1 2 3"], "Error\n", None), ([], "Error\n", None)],
     ["write"])

DICC = "".join(f"{n}: {t}\n" for n, t in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve thirteen "
    "fourteen fifteen sixteen seventeen eighteen nineteen".split()))
DICC += "".join(f"{(i + 2) * 10}: {t}\n" for i, t in enumerate(
    "twenty thirty forty fifty sixty seventy eighty ninety".split())) + "100: hundred\n"

prog("rk2", "Rush02 (versión corta): número en palabras", """\
El programa lee un DICCIONARIO (archivo de texto «número: palabra») y escribe
un número con palabras. Las palabras salen SIEMPRE del archivo.
    0-19   directas          42  → forty two
    305    → three hundred five
Plan: 1) leer el archivo  2) función «buscar la palabra de N»
      3) centenas, decenas, unidades.
""", "rush02.c",
     "./rush02 numbers.dict 305   → three hundred five\n"
     "numbers.dict ya está en la carpeta. Números de 0 a 999.\n"
     "Número no válido: Error. Archivo que no se abre o falta una palabra: Dict Error.\n"
     "(Los dos mensajes por la salida normal, con salto de línea.)",
     ["Con un búfer de 4096 bytes el diccionario entra entero.",
      "Busca la línea que empieza por el número seguido de ':'."],
     [(["numbers.dict", "0"], "zero\n", None), (["numbers.dict", "7"], "seven\n", None),
      (["numbers.dict", "42"], "forty two\n", None), (["numbers.dict", "100"], "one hundred\n", None),
      (["numbers.dict", "305"], "three hundred five\n", None),
      (["numbers.dict", "919"], "nine hundred nineteen\n", None),
      (["numbers.dict", "-3"], "Error\n", None), (["numbers.dict", "1a"], "Error\n", None),
      (["no.dict", "3"], "Dict Error\n", None), (["corto.dict", "3"], "Dict Error\n", None)],
     ARCH, {"numbers.dict": DICC, "corto.dict": "1: one\n"})

fn(B, "bq0", M, "BSQ paso 1: el cuadrado más grande", """\
BSQ: en un mapa con obstáculos, encontrar el mayor cuadrado libre.
La idea clave: para cada casilla, el lado del cuadrado que TERMINA ahí es
    0 si es obstáculo
    1 + el menor de (arriba, izquierda, diagonal arriba-izquierda) si no
Rellena en papel una tabla de 4x4 antes de programar.
""", "ft_cuadrado.c",
   "int ft_cuadrado(char **mapa, int filas, int *fila, int *col);\n"
   "Devuelve el lado del mayor cuadrado sin 'o'. En *fila y *col deja la esquina\n"
   "SUPERIOR IZQUIERDA. Si hay varios, el de más arriba y luego más a la izquierda.\n"
   "Si no cabe ninguno devuelve 0. Máximo 100 filas y 100 columnas.",
   ["Puedes guardar la tabla en un int t[101][101].",
    "Solo actualices el mejor si es ESTRICTAMENTE mayor."],
   "#include <stdio.h>\nint ft_cuadrado(char **mapa, int filas, int *fila, int *col);\n"
   "static void probar(char **m, int n)\n{ int f = -1; int c = -1; int l = ft_cuadrado(m, n, &f, &c);\n"
   '  if (l) printf("%d,%d,%d ", l, f, c); else printf("0 "); }\n'
   'int main(void) {\nchar *a[] = {"....", ".o..", "....", "...."}; char *b[] = {"oo", "oo"};\n'
   'char *c[] = {"..o..", "....."}; char *d[] = {"...", "...", "..."}; char *e[] = {"o."};\n'
   "probar(a, 4); probar(b, 2); probar(c, 2); probar(d, 3); probar(e, 1); return (0); }\n",
   "2,0,2 0 2,0,0 3,0,0 1,0,1 ", permitidas=["write"])

MAL = "map error\n"
prog("bq1", "JEFE: BSQ", """\
El programa completo. La primera línea del mapa dice cuántas filas hay y qué
tres caracteres se usan: vacío, obstáculo y lleno.
    4.ox          4 filas, vacío '.', obstáculo 'o', lleno 'x'
    ....
    .o..
    ....
    ....
Plan: leer todo el archivo, validar, calcular, pintar el cuadrado, imprimir.
""", "bsq.c",
     "./bsq mapa1\nImprime las filas del mapa (sin la primera línea) con el cuadrado relleno.\n"
     "Mapa inválido (filas de distinto ancho, carácter raro, número de filas que\n"
     "no cuadra, caracteres repetidos, sin filas) o que no se puede abrir:\n"
     "escribe map error y salto de línea en la salida de ERRORES (fd 2).\n"
     "Máximo 100x100. No se pide leer de la entrada estándar ni varios mapas.",
     ["Reutiliza tu ft_cuadrado.", "Valida TODO antes de imprimir nada."],
     [(["mapa1"], "..xx\n.oxx\n....\n....\n", None, ""),
      (["mapa2"], "##*\n##.\n", None, ""), (["mapa3"], "o\n", None, ""),
      (["malo1"], "", None, MAL), (["malo2"], "", None, MAL), (["malo3"], "", None, MAL),
      (["malo4"], "", None, MAL), (["noexiste"], "", None, MAL)],
     ARCH,
     {"mapa1": "4.ox\n....\n.o..\n....\n....\n", "mapa2": "2.*#\n..*\n...\n",
      "mapa3": "1.ox\no\n", "malo1": "3.ox\n...\n...\n", "malo2": "2.ox\n...\n..\n",
      "malo3": "1.ox\n.z.\n", "malo4": "1..x\n...\n"})
