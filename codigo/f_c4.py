"""C10: archivos."""
from base_fases import bloque
from f_c import fn

M = "9 · Archivos (C10)"
ES = ["open", "close", "read", "write"]
CARTA = "Hola desde un archivo.\nSegunda linea.\n"
LARGO = "".join(f"linea numero {i}\n" for i in range(3000))  # más que un buffer

B = bloque("g3")
fn(B, "f1", M, "Abrir, leer y cerrar", """\
Para leer un archivo hay tres pasos:
    #include <fcntl.h>                         (para open)
    int fd = open("notas.txt", O_RDONLY);      -1 si no se puede abrir
    int n = read(fd, buf, 10);                 copia HASTA 10 bytes en buf
    close(fd);
fd es un número que representa el archivo abierto. read devuelve cuántos bytes
ha leído: 0 = se acabó, -1 = error. buf es un array tuyo: char buf[10];
""", "ft_cabeza.c",
   "void ft_cabeza(char *ruta);\nEscribe los primeros 4 bytes del archivo (menos si es más corto).\n"
   "Si no se puede abrir, no escribas nada.",
   ["Escribe tantos bytes como haya devuelto read.", "Comprueba fd < 0 antes de leer."],
   "void ft_cabeza(char *ruta);\nint main(void) { ft_cabeza(\"a.txt\"); ft_cabeza(\"no\"); "
   "ft_cabeza(\"b.txt\"); return (0); }\n", "Hola42",
   prepara={"a.txt": CARTA, "b.txt": "42"}, permitidas=ES)

fn(B, "f2", M, "ft_display_file", """\
Un archivo grande no cabe de golpe: se lee a trozos EN BUCLE.
    mientras (n = read(fd, buf, sizeof(buf))) sea mayor que 0
        escribir n bytes
Los mensajes de error se escriben en el descriptor 2 (salida de errores):
    write(2, "Fallo.\\n", 7);
Ahora entregas un PROGRAMA entero, con su main(int argc, char **argv).
""", "ft_display_file.c",
   "./ft_display_file archivo  escribe su contenido.\n"
   "Errores (por el fd 2, con salto de línea):\n"
   "  sin argumentos:      File name missing.\n"
   "  más de uno:          Too many arguments.\n"
   "  no se puede leer:    Cannot read file.",
   ["Mira argc primero.", "El bucle termina cuando read devuelve 0 o menos."],
   "", "", prepara={"a.txt": LARGO}, permitidas=ES,
   casos=[(["a.txt"], LARGO, None, ""),
          ([], "", None, "File name missing.\n"),
          (["a.txt", "a.txt"], "", None, "Too many arguments.\n"),
          (["no"], "", None, "Cannot read file.\n")])

fn(B, "f3", M, "ft_cat", """\
errno es una variable que el sistema rellena cuando algo falla:
    #include <errno.h>
    #include <string.h>
    strerror(errno)      el texto del error: "No such file or directory"
El CÓDIGO DE SALIDA es lo que devuelve main: 0 = bien, otra cosa = hubo fallos.
cat concatena: escribe todos sus archivos, uno detrás de otro.
(El cat real sin argumentos lee del teclado; hazlo también, aunque este
corrector no lo prueba.)
""", "ft_cat.c",
   "./ft_cat a b ...  escribe todos. Si uno falla, escribe por el fd 2\n"
   "  ft_cat: nombre: texto del error\ny sigue con los demás. Sale con 1 si alguno falló, 0 si no.",
   ["El descriptor 0 es el teclado.", "Guarda en una variable si algo ha fallado."],
   "", "", prepara={"a.txt": CARTA, "b.txt": LARGO},
   permitidas=ES + ["strerror", "__error"],
   casos=[(["a.txt", "b.txt"], CARTA + LARGO, 0, ""),
          (["no", "a.txt"], CARTA, 1, "ft_cat: no: No such file or directory\n")])

fn(B, "f4", M, "ft_tail -c", """\
tail -c 5 archivo  escribe los últimos 5 bytes.
No puedes saltar al final con las funciones permitidas. Dos caminos:
  1) leer una vez para CONTAR los bytes; abrir otra vez y saltarte los que sobran;
  2) guardar en un array los últimos N según lees.
Con varios archivos, delante de cada uno va  ==> nombre <==  y entre un bloque
y el siguiente, una línea en blanco.
""", "ft_tail.c",
   "./ft_tail -c N archivo [archivo...]  (N es un número; los archivos existen).",
   ["Primero tu ft_atoi.", "La cabecera solo si hay más de un archivo."],
   "", "", prepara={"a.txt": CARTA, "b.txt": LARGO}, permitidas=ES,
   casos=[(["-c", "7", "a.txt"], CARTA[-7:], 0),
          (["-c", "5000", "b.txt"], LARGO[-5000:], 0),
          (["-c", "100", "a.txt"], CARTA, 0),
          (["-c", "3", "a.txt", "b.txt"],
           f"==> a.txt <==\n{CARTA[-3:]}\n==> b.txt <==\n{LARGO[-3:]}", 0)])


def volcado(texto):
    """Lo que escribe  hexdump -C  con este texto."""
    datos, lineas, antes, estrella = texto.encode(), [], None, False
    for i in range(0, len(datos), 16):
        t = datos[i:i + 16]
        if t == antes and len(t) == 16:
            if not estrella:
                lineas.append("*")
            estrella = True
            continue
        antes, estrella = t, False
        izq = " ".join(f"{x:02x}" for x in t[:8])
        der = " ".join(f"{x:02x}" for x in t[8:])
        vis = "".join(chr(x) if 32 <= x < 127 else "." for x in t)
        lineas.append(f"{i:08x}  {izq:<23}  {der:<23}  |{vis}|")
    if datos:
        lineas.append(f"{len(datos):08x}")
    return "".join(x + "\n" for x in lineas)


REPE = "ABCDEFGHIJKLMNOP" * 4 + "fin\n"
fn(B, "f5", M, "JEFE: ft_hexdump -C", """\
hexdump -C enseña los bytes de un archivo. Pruébalo tú: hexdump -C archivo
Cada línea: posición (8 cifras en base 16), 16 bytes en hexadecimal (dos grupos
de 8) y los mismos como texto (los no imprimibles, como punto). La última línea
es el tamaño total. Si una línea de 16 bytes es igual a la anterior, no se
repite: se escribe un solo  *.
Hazlo por partes: primero una línea; luego las cortas; al final el *.
""", "ft_hexdump.c",
   "./ft_hexdump -C archivo   igual que hexdump -C. (Un archivo, que existe.)",
   ["Tu ft_putnbr_base con ceros a la izquierda.", "Lee hasta llenar 16 bytes antes de escribir."],
   "", "", prepara={"a.txt": CARTA, "r.txt": REPE, "v.txt": ""}, permitidas=ES,
   casos=[(["-C", f], volcado(t), 0)
          for f, t in [("a.txt", CARTA), ("r.txt", REPE), ("v.txt", "")]])
