"""Niveles muy pequeños: cada uno enseña una sola cosa nueva."""

LEC = {}
PASOS = {}


def paso(id, antes_de, mundo, titulo, leccion, reto, pistas, **extra):
    """Registra un nivel pequeño que irá justo antes del nivel 'antes_de'."""
    n = dict(id=id, mundo=mundo, titulo=titulo, enunciado=reto, pistas=pistas,
             archivo=extra.pop("archivo", ""), main="", salida="",
             permitidas=["write"])
    n.update(extra)
    LEC[id] = leccion
    PASOS.setdefault(antes_de, []).append(n)


# ---------------- comprobaciones de terminal ----------------
def es(d, nombre, texto=None):
    f = d / nombre
    if not f.is_file():
        return False, f"No encuentro el archivo '{nombre}' en la carpeta del nivel."
    if texto is not None and f.read_text(errors="replace") != texto:
        return False, (f"'{nombre}' existe, pero dentro pone {f.read_text(errors='replace')[:60]!r}"
                       f" y debería poner {texto!r}.")
    return True, "¡Bien hecho!"


def chk_carpeta(d):
    if not (d / "cajon").is_dir():
        return False, "Todavía no existe la carpeta 'cajon'."
    return True, "¡Carpeta creada!"


def chk_copia(d):
    ok, msg = es(d, "receta", "harina\n")
    if not ok:
        return ok, msg
    return es(d, "copia", "harina\n")


def chk_mover(d):
    if (d / "viejo").exists():
        return False, "'viejo' sigue ahí: había que cambiarle el nombre, no copiarlo."
    return es(d, "nuevo", "soy el mismo\n")


def chk_borrar(d):
    if (d / "basura").exists():
        return False, "'basura' todavía existe."
    return es(d, "importante", "no me borres\n")


def chk_permiso(d):
    ok, msg = es(d, "programa.sh")
    if not ok:
        return ok, msg
    if not (d / "programa.sh").stat().st_mode & 0o100:
        return False, "programa.sh aún no tiene permiso de ejecución (la x)."
    return True, "¡Ya se puede ejecutar!"


# ---------------- Mundo 0: primeros pasos en la terminal ----------------
T = "0 · Terminal"

paso("b1", "t1", T, "Crear un archivo", """
La TERMINAL es una ventana donde escribes órdenes. Cada orden se escribe y se
pulsa Enter.

Siempre estás "dentro" de una carpeta. Para entrar en una carpeta:  cd
Para ver lo que hay dentro:  ls
Para crear un archivo vacío:  touch

COPIA Y PRUEBA (en la otra pestaña, después de hacer el cd que sale abajo):
    touch manzana
    ls
Verás que aparece 'manzana'.
""", "Crea un archivo que se llame  hola",
     ["Es la misma orden del ejemplo, con otro nombre.", "touch y el nombre.",
      "Escribe ls para comprobar que aparece."],
     tipo="fs", comprueba=lambda d: es(d, "hola"))

paso("b2", "t1", T, "Escribir dentro de un archivo", """
echo repite lo que le escribas:
    echo adios

El signo > hace que, en vez de salir en pantalla, se guarde en un archivo.
Para leer un archivo:  cat

COPIA Y PRUEBA:
    echo perro > animal
    cat animal
""", "Crea un archivo llamado  color  que dentro ponga:  azul",
     ["Usa echo y >.", "Primero la palabra, después >, después el nombre.",
      "Comprueba con cat color."],
     tipo="fs", comprueba=lambda d: es(d, "color", "azul\n"))

paso("b3", "t1", T, "Crear una carpeta", """
Una carpeta sirve para guardar archivos. Se crea con  mkdir
(make directory = hacer carpeta).

COPIA Y PRUEBA:
    mkdir juguetes
    ls
""", "Crea una carpeta llamada  cajon",
     ["La orden es mkdir.", "mkdir y el nombre.", "Se escribe cajon, sin acento."],
     tipo="fs", comprueba=chk_carpeta)

paso("b4", "t1", T, "Un archivo dentro de una carpeta", """
La barra / significa "dentro de".
    juguetes/pelota   =  el archivo pelota que está DENTRO de juguetes

COPIA Y PRUEBA:
    mkdir casa
    echo sofa > casa/salon
    ls casa
""", "Crea la carpeta  mochila  y, dentro de ella, el archivo  libro\n"
     "(vale vacío).",
     ["Primero la carpeta, luego el archivo.", "mkdir, y después touch.",
      "La ruta del archivo es mochila/libro."],
     tipo="fs", comprueba=lambda d: es(d, "mochila/libro"))

paso("b5", "t1", T, "Copiar", """
cp copia un archivo. Se escribe:  cp  ORIGINAL  COPIA

COPIA Y PRUEBA:
    echo uno > a
    cp a b
    cat b
""", "En tu carpeta ya hay un archivo  receta.  Haz una copia llamada  copia",
     ["La orden es cp.", "Primero el original (receta), después el nombre nuevo.",
      "Comprueba con ls."],
     tipo="fs", prepara={"receta": "harina\n"}, comprueba=chk_copia)

paso("b6", "t1", T, "Cambiar el nombre", """
mv mueve o cambia el nombre:  mv  NOMBRE_ANTIGUO  NOMBRE_NUEVO
A diferencia de cp, el antiguo desaparece.

COPIA Y PRUEBA:
    touch gato
    mv gato tigre
    ls
""", "Hay un archivo llamado  viejo.  Cámbiale el nombre a  nuevo",
     ["La orden es mv.", "Primero viejo, después nuevo.", "Comprueba con ls."],
     tipo="fs", prepara={"viejo": "soy el mismo\n"}, comprueba=chk_mover)

paso("b7", "t1", T, "Borrar", """
rm borra un archivo. CUIDADO: no hay papelera, lo borrado no vuelve.
Escribe siempre el nombre exacto.

COPIA Y PRUEBA:
    touch temporal
    rm temporal
    ls
""", "Hay dos archivos. Borra solo  basura  y deja  importante",
     ["La orden es rm.", "rm y el nombre del que sobra.", "Antes mira con ls."],
     tipo="fs", prepara={"basura": "x\n", "importante": "no me borres\n"},
     comprueba=chk_borrar)

paso("b8", "t1", T, "Permisos: la x", """
ls -l enseña los permisos de cada archivo, algo como  -rw-r--r--
    r = leer    w = escribir    x = ejecutar
chmod cambia permisos.  +x añade "ejecutar";  -x lo quita.

COPIA Y PRUEBA:
    touch prueba
    ls -l prueba
    chmod +x prueba
    ls -l prueba       (ahora aparecen x)
""", "Hay un archivo  programa.sh.  Dale permiso de ejecución.",
     ["La orden es chmod.", "chmod +x y el nombre.", "Comprueba con ls -l."],
     tipo="fs", prepara={"programa.sh": "echo hola\n"}, comprueba=chk_permiso)

paso("b9", "t2", T, "La tubería |", """
La tubería | (Alt+1 en teclado español de Mac) pasa lo que sale de una orden a
la siguiente.
    wc -l   cuenta cuántas líneas recibe

COPIA Y PRUEBA:
    touch a b c
    ls
    ls | wc -l        (cuenta los nombres que da ls)
    ls | wc -l > total
""", "Hay varios archivos en la carpeta  frutas.  Guarda en un archivo llamado\n"
     "total  cuántos son, usando ls, | y wc -l.  (total va FUERA de frutas)",
     ["ls admite el nombre de una carpeta: ls frutas.",
      "Une ls frutas con wc -l usando |.", "Al final: > total"],
     tipo="fs",
     prepara={"frutas/pera": "", "frutas/uva": "", "frutas/kiwi": "",
              "frutas/higo": ""},
     comprueba=lambda d: (True, "¡Contado!") if (d / "total").is_file()
     and (d / "total").read_text().strip() == "4"
     else (False, "Debe existir 'total' y contener el número de frutas."))

paso("b10", "t2", T, "Buscar con find", """
find busca archivos, también dentro de subcarpetas.
    find .                  todo lo que hay desde aquí (el punto = "aquí")
    find . -name "*.txt"    solo lo que acaba en .txt  (* = cualquier cosa)
    find . -type f          solo archivos (no carpetas)

COPIA Y PRUEBA:
    mkdir d && touch d/uno.txt d/dos.jpg
    find . -name "*.txt"
""", "Hay archivos escondidos en subcarpetas. Guarda en  lista  el resultado de\n"
     "buscar todos los que acaban en .txt.",
     ["Usa find con -name.", "Las comillas en \"*.txt\" importan.",
      "Guarda el resultado con > lista."],
     tipo="fs",
     prepara={"x/y/secreto.txt": "", "x/nota.txt": "", "x/foto.jpg": ""},
     comprueba=lambda d: (True, "¡Encontrados!") if (d / "lista").is_file()
     and sorted((d / "lista").read_text().split()) == ["./x/nota.txt",
                                                      "./x/y/secreto.txt"]
     else (False, "'lista' debe tener las rutas de los dos .txt, tal como las da find ."))


# ---------------- Mundo 1: primeros pasos en C ----------------
C = "1 · Escribir (C00)"


def prog(id, antes_de, titulo, archivo, leccion, reto, pistas, salida, **extra):
    paso(id, antes_de, C, titulo, leccion, reto, pistas, archivo=archivo,
         salida=salida, **extra)


def fun(id, antes_de, titulo, archivo, leccion, reto, pistas, proto, llamada,
        salida):
    main = (f"#include <unistd.h>\n{proto}\nint main(void)\n{{\n{llamada}\n"
            "return (0);\n}\n")
    paso(id, antes_de, C, titulo, leccion, reto, pistas, archivo=archivo,
         main=main, salida=salida)


prog("k1", "c1", "Tu primer programa", "nada.c", r"""
C es un idioma para dar órdenes al ordenador. Las escribes en un archivo que
acaba en .c. Después el COMPILADOR (cc) lo convierte en algo ejecutable.

Para escribir el archivo, ábrelo en VS Code (o con: vim nada.c).

COPIA Y PRUEBA en un archivo  prueba.c:
--- prueba.c ---
int	main(void)
{
	return (0);
}
---
    cc prueba.c -o prueba
    ./prueba
No sale nada: es normal. Las piezas son:
    main       es el sitio por donde EMPIEZA el programa
    { }        dentro van las órdenes
    return (0) significa "he terminado bien"
    ;          cierra cada orden
Antes de main y de cada línea de dentro se usa la tecla Tab.
""", "Escribe tú (sin copiar y pegar) el programa mínimo en  nada.c.",
     ["Son cuatro líneas, como el ejemplo.", "Revisa paréntesis y llaves.",
      "No olvides el ; después de return (0)."], "")

prog("k2", "c1", "Escribir una letra", "letra.c", r"""
Para que salga algo en pantalla usamos  write.  Tiene 3 huecos:
    write(1, "A", 1);
          |   |   |
          |   |   cuántas letras
          |   qué escribir
          1 = en la pantalla
Arriba del todo hay que poner  #include <unistd.h>  para poder usar write.

COPIA Y PRUEBA en  prueba.c:
--- prueba.c ---
#include <unistd.h>

int	main(void)
{
	write(1, "A", 1);
	return (0);
}
---
    cc prueba.c -o prueba && ./prueba
""", "Haz un programa  letra.c  que escriba la letra  Z",
     ["Es el ejemplo cambiando una cosa.", "Cambia lo que va entre comillas.",
      "Deja los dos 1 como están."], "Z")

prog("k3", "c1", "Escribir una palabra", "hola.c", r"""
El tercer hueco de write es CUÁNTAS letras salen.
    write(1, "sol", 3);     sale  sol
    write(1, "sol", 2);     sale  so

El salto de línea (bajar de renglón) se escribe  \n  y cuenta como UNA letra.
    write(1, "sol\n", 4);

COPIA Y PRUEBA: pon esas tres líneas, de una en una, en tu prueba.c y mira
qué cambia.
""", "Programa  hola.c  que escriba  hola  y baje de línea.",
     ["El texto es \"hola\\n\".", "Cuenta las letras; \\n es una.",
      "Son cinco."], "hola\n")

prog("k4", "c1", "Guardar una letra en una caja", "caja.c", r"""
Una VARIABLE es una caja con nombre donde guardas algo.
    char	c;         creo una caja llamada c, para UNA letra (char)
    c = 'm';           meto la letra m (comillas SIMPLES para una letra)
    write(1, &c, 1);   escribo lo que hay en la caja

El signo & significa "dónde está la caja". write necesita saber dónde está.
En 42 las cajas se crean al principio, y se llenan en otra línea.

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

int	main(void)
{
	char	c;

	c = 'm';
	write(1, &c, 1);
	return (0);
}
---
""", "Programa  caja.c:  guarda la letra  q  en una variable y escríbela.",
     ["Cambia la letra del ejemplo.", "Las letras sueltas van con '  '.",
      "write(1, &c, 1);"], "q")

fun("k5", "c1", "Tu primera función", "pon_a.c", r"""
Una FUNCIÓN es un grupo de órdenes con nombre. La escribes una vez y la usas
cuando quieras.
    void	saluda(void)
La primera palabra void = no devuelve nada. El void de dentro = no necesita
que le den nada.

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

void	saluda(void)
{
	write(1, "eh ", 3);
}

int	main(void)
{
	saluda();
	saluda();
	return (0);
}
---
IMPORTANTE: en los ejercicios de 42 muchas veces entregas SOLO la función,
SIN main. El corrector pone su propio main. Tú puedes usar un main para
probar, pero bórralo antes de corregir. El #include se queda.
""", "En  pon_a.c  escribe la función  void pon_a(void)  que escriba una  a.\n"
     "Entrégala sin main.",
     ["Mira saluda: es casi igual.", "Cambia el nombre y lo que escribe.",
      "Arriba #include <unistd.h>, luego la función y nada más."],
     "void pon_a(void);", "pon_a(); pon_a(); pon_a();", "aaa")


prog("k6", "c2", "De número a letra", "cifra.c", r"""
Para el ordenador cada letra es un número: 'a' es 97, 'b' es 98... Por eso se
pueden sumar.
    'a' + 1   es  'b'
    '0' + 3   es  '3'    (así se escribe un número de una cifra)

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

int	main(void)
{
	char	c;

	c = 'a' + 2;
	write(1, &c, 1);
	return (0);
}
---
Sale  c.
""", "Programa  cifra.c  que calcule 3 + 4 y escriba el resultado, usando '0'.",
     ["Guarda en c la suma.", "Empieza por '0' y súmale los números.",
      "c = '0' + 3 + 4;"], "7")

prog("k7", "c2", "Repetir con while", "equis.c", r"""
while significa MIENTRAS. Repite lo de dentro mientras la condición sea verdad.

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

int	main(void)
{
	int	i;

	i = 0;
	while (i < 3)
	{
		write(1, "o", 1);
		i++;
	}
	return (0);
}
---
int = caja para números enteros.   i++ = súmale 1 a i.
Paso a paso: i vale 0 (escribe), 1 (escribe), 2 (escribe), 3 (ya no es menor
que 3: para). Salen 3 letras. Si olvidas i++, no para nunca (Ctrl+C lo corta).
""", "Programa  equis.c  que escriba 7 equis:  xxxxxxx",
     ["Es el ejemplo con dos cambios.", "La letra y el límite.", "i < 7"],
     "xxxxxxx")

fun("k8", "c2", "Contar del 0 al 9", "ft_print_numbers.c", r"""
La variable del while puede ser una LETRA y avanzar por el abecedario:

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

int	main(void)
{
	char	c;

	c = 'A';
	while (c <= 'E')
	{
		write(1, &c, 1);
		c++;
	}
	return (0);
}
---
Sale ABCDE.   <= significa "menor o igual".
""", "Función  void ft_print_numbers(void)  que escriba  0123456789\n"
     "(sin main).",
     ["Las cifras también son letras: '0' ... '9'.", "Empieza en '0'.",
      "La condición termina en '9'."],
     "void ft_print_numbers(void);", "ft_print_numbers();", "0123456789")

fun("k9", "c3", "Contar hacia atrás", "ft_print_reverse_alphabet.c", r"""
Igual que se suma con c++, se resta con  c--.
    >=  significa "mayor o igual"

COPIA Y PRUEBA: cambia tu prueba.c del nivel anterior para que empiece en
'E', siga mientras c >= 'A' y haga c--.  Sale EDCBA.
""", "Función  void ft_print_reverse_alphabet(void)  que escriba el abecedario\n"
     "al revés, en minúsculas:  zyx...cba",
     ["Empieza en 'z'.", "Sigue mientras c >= 'a'.", "Usa c--."],
     "void ft_print_reverse_alphabet(void);", "ft_print_reverse_alphabet();",
     "zyxwvutsrqponmlkjihgfedcba")

fun("k10", "c3", "Decidir con if", "par.c", r"""
if significa SI. else significa SI NO.
    if (n > 5)        si n es mayor que 5...
    else              en caso contrario...
Comparar:  <  >  <=  >=   ==(igual)   !=(distinto)
%  es el resto de dividir:  7 % 2  vale 1,   8 % 2  vale 0.

Las funciones pueden RECIBIR un dato: entre paréntesis pones su caja.

COPIA Y PRUEBA:
--- prueba.c ---
#include <unistd.h>

void	grande(int n)
{
	if (n > 5)
		write(1, "si ", 3);
	else
		write(1, "no ", 3);
}

int	main(void)
{
	grande(9);
	grande(2);
	return (0);
}
---
""", "Función  void par(int n)  que escriba  P  si n es par e  I  si es impar\n"
     "(sin main).",
     ["Un número es par si el resto entre 2 es 0.", "Condición: n % 2 == 0",
      "Dos write, uno en el if y otro en el else."],
     "void par(int n);", "par(4); par(7); par(0); par(11);", "PIPI")
