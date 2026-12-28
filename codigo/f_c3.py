"""C08 (cabeceras y structs) y C09 (librería y Makefile)."""
import shutil
import subprocess
import tempfile
from pathlib import Path

from base_fases import bloque, nivel
from f_c import fn
from niveles import WM, c

C8, C9 = "7 · Cabeceras y structs (C08)", "8 · Librería y Makefile (C09)"
INC = '#include <stdio.h>\n#include <stdlib.h>\n#include <unistd.h>\n'

# ---------------- C08 ----------------
B = bloque("m3")
fn(B, "e1", C8, "Tu primer archivo .h", """\
Un .h (cabecera) es una LISTA DE PROMESAS: dice qué funciones existen, sin su
código. Cada línea es un PROTOTIPO, acabado en punto y coma:
    int ft_doble(int n);
Quien necesite la función escribe  #include "ft.h"  (comillas = archivo tuyo,
< > = archivo del sistema).
Para que no se copie dos veces se pone una GUARDA:
    #ifndef FT_H
    # define FT_H
    (prototipos aquí)
    #endif
""", "ft.h",
   "ft.h con guarda y los prototipos de: ft_putchar(char), ft_swap(int *, int *),\n"
   "ft_putstr(char *), ft_strlen(char *) y ft_strcmp(char *, char *).\n"
   "ft_strlen y ft_strcmp devuelven int; las otras tres, void.",
   ["Un prototipo = la primera línea de la función + ;", "La guarda envuelve todo el archivo."],
   '#include "ft.h"\n#include "ft.h"\n' + INC +
   "void ft_putchar(char c) { write(1, &c, 1); }\n"
   "void ft_swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }\n"
   "void ft_putstr(char *s) { while (*s) write(1, s++, 1); }\n"
   "int ft_strlen(char *s) { int i = 0; while (s[i]) i++; return (i); }\n"
   "int ft_strcmp(char *a, char *b) { while (*a && *a == *b) { a++; b++; } return (*a - *b); }\n"
   'int main(void) { ft_putstr("ok"); return (0); }\n', "ok", permitidas=[])

fn(B, "e2", C8, "Macros: #define", """\
#define crea un reemplazo de TEXTO que se hace antes de compilar:
    #define TAM 10              → donde pone TAM se escribe 10
    #define DOBLE(x) ((x) * 2)  → macro con argumento
Los paréntesis importan: sin ellos, DOBLE(1 + 1) sería 1 + 1 * 2 = 3.
Envuelve cada argumento Y el resultado entero.
El operador ternario  a ? b : c  significa «si a, b; si no, c». Se usa en
macros dentro de un .h; dentro de tus funciones la norma lo prohíbe.
""", "ft_abs.h",
   "ft_abs.h con guarda y una macro ABS(Value): el valor absoluto.",
   ["Si el valor es menor que 0, se cambia de signo.", "Paréntesis alrededor de Value y de todo."],
   INC + '#include "ft_abs.h"\nint main(void) { printf("%d %d %d %d", ABS(-5), ABS(7), '
   'ABS(2 - 10), 10 - ABS(-1)); return (0); }\n', "5 7 8 9", permitidas=[])

PERSONA = """#ifndef PERSONA_H
# define PERSONA_H

typedef struct s_persona
{
\tint\tedad;
\tint\taltura;
}\tt_persona;

#endif
"""
fn(B, "e3", C8, "Structs: varias cosas juntas", """\
Un STRUCT agrupa variables con un nombre. Mira persona.h en la carpeta del nivel.
    t_persona p;          una variable de ese tipo
    p.edad = 20;          con la variable, punto
    t_persona *q = &p;    un puntero a ella
    q->edad = 21;         con un puntero, flecha
typedef solo sirve para escribir t_persona en vez de struct s_persona.
""", "ft_cumple.c",
   '#include "persona.h"\nvoid ft_cumple(t_persona *p);\nSuma 1 a la edad y 3 a la altura.',
   ["Te pasan un puntero: se usa la flecha.", "Pon #include \"persona.h\" en tu archivo."],
   INC + '#include "persona.h"\nvoid ft_cumple(t_persona *p);\n'
   'int main(void) { t_persona p = {9, 130}; ft_cumple(&p); printf("%d %d", p.edad, p.altura); return (0); }\n',
   "10 133", prepara={"persona.h": PERSONA}, permitidas=[])

fn(B, "e4", C8, "Tu propio struct: ft_point.h", """\
Ahora defines tú el struct:
    typedef struct s_nombre
    {
        int     campo;
    }   t_nombre;
No olvides el punto y coma final ni la guarda (sin ella, incluir dos veces el
archivo da error de «redefinition»).
""", "ft_point.h",
   "ft_point.h con guarda y el tipo t_point, un struct s_point con dos int: x, y.",
   ["Copia la forma del ejemplo.", "Nombres exactos: s_point, t_point, x, y."],
   '#include "ft_point.h"\n#include "ft_point.h"\n' + INC +
   'static void set_point(t_point *point) { point->x = 42; point->y = 21; }\n'
   'int main(void) { t_point p; struct s_point *q = &p; set_point(&p); printf("%d %d", q->x, q->y); return (0); }\n',
   "42 21", permitidas=[])

BOOL_MAIN = INC + """#include "ft_boolean.h"
void ft_putstr(char *s) { while (*s) write(1, s++, 1); }
t_bool ft_is_even(int nbr) { return ((EVEN(nbr)) ? TRUE : FALSE); }
int main(int argc, char **argv)
{
    (void)argv;
    if (ft_is_even(argc - 1) == TRUE)
        ft_putstr(EVEN_MSG);
    else
        ft_putstr(ODD_MSG);
    return (SUCCESS);
}
"""
fn(B, "e5", C8, "Cabecera completa: ft_boolean.h", """\
Un .h puede llevar también los #include que hagan falta, typedefs y #define:
    typedef int t_edad;                  un nombre nuevo para int
    #define ES_MAYOR(n) ((n) >= 18)
    #define SALUDO "Hola.\\n"             un texto
Lee el main del enunciado y define TODO lo que usa y no está definido.
""", "ft_boolean.h",
   'ft_boolean.h para este programa: incluye unistd.h; el tipo t_bool; TRUE y FALSE;\n'
   'EVEN(nbr) (cierto si es par); EVEN_MSG "I have an even number of arguments.\\n";\n'
   'ODD_MSG "I have an odd number of arguments.\\n"; SUCCESS (0).',
   ["El resto de dividir entre 2 dice si es par.", "Los textos van entre comillas dobles."],
   BOOL_MAIN, "I have an even number of arguments.\n", permitidas=[],
   casos=[([], "I have an even number of arguments.\n", 0),
          (["a"], "I have an odd number of arguments.\n", 0)])

STOCK = """#ifndef FT_STOCK_STR_H
# define FT_STOCK_STR_H

typedef struct s_stock_str
{
\tint\t\tsize;
\tchar\t*str;
\tchar\t*copy;
}\tt_stock_str;

#endif
"""
fn(B, "e6", C8, "Un array de structs", """\
Se puede reservar un array de structs igual que uno de int:
    t_persona *t = malloc(sizeof(t_persona) * (n + 1));
    t[i].edad = 3;          (t[i] ya es un struct: punto)
Aquí el final del array se marca con un elemento cuyo campo str vale 0.
""", "ft_strs_to_tab.c",
   '#include "ft_stock_str.h"\nstruct s_stock_str *ft_strs_to_tab(int ac, char **av);\n'
   "Un elemento por cada cadena de av: size (su longitud), str (la misma cadena)\n"
   "y copy (una copia hecha con malloc). Al final, un elemento con str = 0.\nSi malloc falla, devuelve 0.",
   ["Reserva ac + 1 elementos.", "Necesitas medir y duplicar: funciones static."],
   INC + '#include "ft_stock_str.h"\nstruct s_stock_str *ft_strs_to_tab(int ac, char **av);\n'
   'int main(void) { char *av[] = {"hola", "a", ""}; t_stock_str *t = ft_strs_to_tab(3, av); int i = 0;\n'
   'while (t[i].str) { printf("%d,%s,%s,%d,%d;", t[i].size, t[i].str, t[i].copy, t[i].str == av[i], '
   't[i].copy != av[i]); i++; } printf("%d", i); return (0); }\n',
   "4,hola,hola,1,1;1,a,a,1,1;0,,,1,1;3", prepara={"ft_stock_str.h": STOCK}, permitidas=WM)

fn(B, "e7", C8, "JEFE: enseñar el array (ft_show_tab)", """\
La pareja del anterior: recorre el array hasta el elemento con str = 0 y
escribe los campos. Para el número necesitas tu ft_putnbr, como static.
""", "ft_show_tab.c",
   '#include "ft_stock_str.h"\nvoid ft_show_tab(struct s_stock_str *par);\n'
   "Por cada elemento: str, salto, size, salto, copy, salto.",
   ["while (par[i].str)", "ft_putnbr recursiva y ft_putstr, las dos static."],
   INC + '#include "ft_stock_str.h"\nvoid ft_show_tab(struct s_stock_str *par);\n'
   'int main(void) { t_stock_str t[] = {{4, "hola", "HOLA"}, {12, "b", "c"}, {0, 0, 0}}; '
   "ft_show_tab(t); return (0); }\n",
   "hola\n4\nHOLA\nb\n12\nc\n", prepara={"ft_stock_str.h": STOCK})


# ---------------- C09 ----------------
def orden(cwd, *args):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=30)
    return r.returncode, r.stdout + r.stderr


def copia(d, t):
    w = Path(t) / "w"
    shutil.copytree(d, w)
    for f in list(w.rglob("*.o")) + list(w.rglob("*.a")):
        f.unlink()
    return w


def usa_libreria(w):
    (w / "prueba.c").write_text('int ft_strlen(char *s);\nvoid ft_putchar(char c);\n'
                                'int main(void) { ft_putchar(\'0\' + ft_strlen("siete!!")); return (0); }\n')
    cod, sal = orden(w, "cc", "prueba.c", "libft.a", "-o", "prueba")
    if cod:
        return False, "No puedo enlazar con libft.a:\n" + sal[:400]
    cod, sal = orden(w, "./prueba")
    return sal == "7", "La librería funciona." if sal == "7" else f"El programa de prueba escribe {sal!r}."


FUENTES = {
    "ft_putchar.c": "#include <unistd.h>\n\nvoid\tft_putchar(char c)\n{\n\twrite(1, &c, 1);\n}\n",
    "ft_strlen.c": "int\tft_strlen(char *s)\n{\n\tint\ti;\n\n\ti = 0;\n\twhile (s[i])\n\t\ti++;\n\treturn (i);\n}\n",
}


def chk_creator(d):
    if not (d / "libft_creator.sh").is_file():
        return False, "No existe libft_creator.sh en la carpeta del nivel."
    with tempfile.TemporaryDirectory() as t:
        w = copia(d, t)
        cod, sal = orden(w, "sh", "libft_creator.sh")
        if cod:
            return False, "El script falla:\n" + sal[:400]
        if not (w / "libft.a").is_file():
            return False, "El script no crea libft.a."
        return usa_libreria(w)


def chk_make_simple(d):
    if not (d / "Makefile").is_file():
        return False, "No existe Makefile en la carpeta del nivel."
    with tempfile.TemporaryDirectory() as t:
        w = copia(d, t)
        (w / "hola").unlink(missing_ok=True)
        cod, sal = orden(w, "make")
        if cod:
            return False, "make falla:\n" + sal[:400]
        if not (w / "hola").is_file():
            return False, "make no ha creado el programa 'hola'."
        antes = (w / "hola").stat().st_mtime_ns
        orden(w, "make")
        if (w / "hola").stat().st_mtime_ns != antes:
            return False, "El segundo make vuelve a compilar: la regla 'hola' necesita dependencias."
        return True, "Compila y no repite trabajo."


def chk_make_lib(d):
    if not (d / "Makefile").is_file():
        return False, "No existe Makefile en la carpeta del nivel."
    with tempfile.TemporaryDirectory() as t:
        w = copia(d, t)
        lib = w / "libft.a"
        cod, sal = orden(w, "make")
        if cod or not lib.is_file():
            return False, "make no crea libft.a:\n" + sal[:400]
        antes = lib.stat().st_mtime_ns
        orden(w, "make")
        if lib.stat().st_mtime_ns != antes:
            return False, "El segundo make vuelve a construir la librería (relink): está prohibido."
        ok, msg = usa_libreria(w)
        if not ok:
            return ok, msg
        for regla, quedan_o, queda_lib in [("clean", False, True), ("all", None, True),
                                           ("fclean", False, False), ("re", None, True)]:
            cod, sal = orden(w, "make", regla)
            if cod:
                return False, f"make {regla} falla:\n" + sal[:300]
            if quedan_o is False and list(w.rglob("*.o")):
                return False, f"Después de make {regla} siguen quedando archivos .o."
            if lib.is_file() != queda_lib:
                return False, f"Después de make {regla}, libft.a {'falta' if queda_lib else 'sigue ahí'}."
        return True, "all, clean, fclean y re funcionan."


def fs(id, titulo, leccion, reto, pistas, comprueba, prepara):
    nivel(B, id, C9, titulo, leccion, reto, pistas, tipo="fs",
          comprueba=comprueba, prepara=prepara)


fs("g1", "Hacer una librería a mano", """\
Una LIBRERÍA es un paquete de funciones ya compiladas (.o) en un archivo .a.
    cc -Wall -Wextra -Werror -c uno.c       crea uno.o (compila sin enlazar)
    ar rcs libx.a uno.o dos.o               mete los .o en la librería
    cc main.c libx.a                        usa la librería
Un script es un archivo con esas órdenes, una por línea.
""", "En la carpeta del nivel hay dos .c. Escribe libft_creator.sh, que compile los dos\n"
     "y cree libft.a.", ["Primero cc -c, después ar rcs.", "Prueba: sh libft_creator.sh y luego ls."],
   chk_creator, FUENTES)

fs("g2", "Tu primer Makefile", """\
make lee un archivo llamado Makefile, hecho de REGLAS:
    objetivo: dependencias
    <TAB>orden
La primera es la que se ejecuta con «make» a secas. make solo repite la orden
si alguna dependencia es más nueva que el objetivo.
La sangría tiene que ser un TABULADOR de verdad, no espacios.

EJEMPLO
    carta: texto.txt firma.txt
    <TAB>cat texto.txt firma.txt > carta
""", "En la carpeta hay main.c. Escribe un Makefile que cree el programa 'hola' con cc y\n"
     "las flags -Wall -Wextra -Werror. Un segundo «make» no debe recompilar.",
   ["El objetivo se llama como el programa.", "Su dependencia es main.c."],
   chk_make_simple, {"main.c": "#include <unistd.h>\n\nint\tmain(void)\n{\n\twrite(1, \"hola\\n\", 5);\n\treturn (0);\n}\n"})

fs("g3", "JEFE: el Makefile de 42", """\
Variables y reglas con nombre:
    NAME = libx.a                 se usa como $(NAME)
    SRCS = srcs/a.c srcs/b.c      (sin comodines: en 42 se listan a mano)
    OBJS = $(SRCS:.c=.o)          la misma lista cambiando .c por .o
    %.o: %.c                      cómo hacer cualquier .o
    <TAB>$(CC) $(CFLAGS) -c $< -o $@       $< = origen, $@ = destino
Reglas que siempre piden: all (la primera), clean (borra .o), fclean (clean y
además borra $(NAME)), re (fclean y all). Añade  .PHONY: all clean fclean re
""", "Makefile que cree libft.a con los dos .c de srcs/, con NAME y las reglas\n"
     "all, clean, fclean y re. No debe hacer relink.",
   ["all: $(NAME)", "$(NAME) depende de $(OBJS) y su orden es ar rcs."],
   chk_make_lib, {f"srcs/{k}": v for k, v in FUENTES.items()})
