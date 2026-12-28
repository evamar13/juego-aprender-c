"""Scripts de Shell01."""
import os
import subprocess
import tempfile
from pathlib import Path

from base_fases import bloque, nivel

M = "0b · Scripts (Shell01)"
B = bloque("h9")


def script(id, titulo, leccion, reto, pistas, archivo, casos):
    """casos: lista de (archivos, variables, argumentos, salida esperada)."""
    def comprueba(d):
        s = d / archivo
        if not s.is_file():
            return False, f"No encuentro {archivo} en la carpeta del nivel."
        for archivos, env, args, esperado in casos:
            with tempfile.TemporaryDirectory() as t:
                for nombre, texto in archivos.items():
                    f = Path(t) / nombre
                    f.parent.mkdir(parents=True, exist_ok=True)
                    f.write_text(texto)
                (Path(t) / archivo).write_bytes(s.read_bytes())
                try:
                    r = subprocess.run(["sh", archivo, *args], cwd=t, text=True,
                                       capture_output=True, timeout=5,
                                       env=dict(os.environ, **env))
                except subprocess.TimeoutExpired:
                    return False, "El script no termina."
            if r.stdout != esperado:
                return False, (f"Probado con argumentos {args} y variables {env}.\n"
                               f"Se esperaba {esperado!r}\ny salió      {r.stdout[:200]!r}\n"
                               f"{r.stderr[:200]}")
        return True, "¡El script funciona!"

    nivel(B, id, M, titulo, leccion, f"Escribe el script '{archivo}'. {reto}", pistas,
          tipo="fs", comprueba=comprueba, prepara={})


script("s01", "Tu primer script y variables", """\
Un script es un archivo con órdenes, una por línea. Se ejecuta:  sh nombre.sh
Una VARIABLE guarda un texto. Se crea sin espacios y se usa con $:
    animal=gato
    echo "tengo un $animal"
Comillas dobles: $animal se sustituye. Comillas simples: se queda tal cual.

COPIA Y PRUEBA: guarda esas dos líneas en p.sh y ejecuta sh p.sh
""", "Debe guardar 42 en una variable y escribir: Hola piscina 42",
       ["Sin espacios a los lados del =.", "Usa echo con comillas dobles.", "La variable se lee con $nombre."],
       "hola.sh", [({}, {}, [], "Hola piscina 42\n")])

script("s02", "Argumentos: $1 y $#", """\
Lo que escribes detrás del script llega dentro de él:
    sh p.sh rojo azul     →  $1 es rojo, $2 es azul, $# es 2 (cuántos hay)

COPIA Y PRUEBA: en p.sh pon   echo "Color: $1 (de $#)"
""", "sh saluda.sh Ana  debe escribir: Hola, Ana",
       ["$1 es el primer argumento.", "Cuida la coma y el espacio.", "echo con comillas dobles."],
       "saluda.sh", [({}, {}, ["Ana"], "Hola, Ana\n"), ({}, {}, ["Leo"], "Hola, Leo\n")])

script("s03", "Variables de entorno y tr", """\
Las variables de entorno vienen de fuera (mira las tuyas con env).
tr cambia un carácter por otro, leyendo lo que le llega por una tubería |
    echo "a-b-c" | tr '-' ' '      → a b c
    printf 'a\\n' | tr -d '\\n'       -d borra
Así se pasa una variable a un script para probarlo:  LISTA="x y" sh p.sh
""", "Debe escribir la variable LISTA cambiando los espacios por comas, SIN salto de línea al final.",
       ["echo la variable y pásala por tr.", "Puedes usar dos tr seguidos.", "El segundo tr borra el \\n."],
       "comas.sh", [({}, {"LISTA": "a b c"}, [], "a,b,c"), ({}, {"LISTA": "uno dos"}, [], "uno,dos")])

script("s04", "find, basename y sed", """\
find . -type f -name "*.txt"     busca archivos (no carpetas) acabados en .txt
basename ruta/foto.png           → foto.png (quita la ruta)
sed 's/viejo/nuevo/'             cambia texto en cada línea
    echo foto.png | sed 's/\\.png$//'     → foto      ($ = al final)
find puede ejecutar algo por cada archivo:  -exec basename {} \\;
""", "Debe listar los archivos .sh de la carpeta y subcarpetas: solo el nombre, sin ruta y sin .sh. Ordénalos con sort. (El propio script saldrá en la lista.)",
       ["Primero solo el find; mira qué sale.", "Añade -exec basename, o quita la ruta con sed.",
        "Al final: otro sed para .sh y sort."],
       "nombres.sh", [({"a.sh": "", "x/b.sh": "", "x/no.txt": ""}, {}, [], "a\nb\nnombres\n")])

script("s05", "Contar con wc", """\
wc -l cuenta líneas. Con find, cada cosa encontrada es una línea.
    ls | wc -l
En macOS wc mete espacios delante; se quitan con  tr -d ' '
El punto . (la propia carpeta) también lo cuenta find.
""", "Debe escribir cuántos archivos y carpetas hay (incluida la carpeta actual '.'), solo el número. El script cuenta también.",
       ["find . sin filtros lista todo.", "Tubería a wc -l.", "Otra tubería para quitar espacios."],
       "cuenta.sh", [({"a": "", "x/b": ""}, {}, [], "5\n"), ({}, {}, [], "2\n")])

script("s06", "cut, sort y rev", """\
cut corta columnas:   echo "a:b:c" | cut -d ':' -f 2     → b
sort ordena líneas;   sort -r ordena al revés.
rev da la vuelta a cada línea:  echo hola | rev          → aloh
grep -v '^#' quita las líneas que empiezan por #
""", "Lee el archivo 'usuarios' (campos separados por :). Ignora las líneas con #, quédate con el primer campo, dale la vuelta a cada nombre y ordénalos en orden inverso.",
       ["Encadena: grep, cut, rev, sort.", "Haz un paso cada vez y mira la salida.", "sort -r va al final."],
       "logins.sh", [({"usuarios": "# no\nana:1\nbob:2\neva:3\n"}, {}, [], "bob\nave\nana\n")])

script("s07", "Líneas salteadas y rangos", """\
sed -n 'Np' escribe solo la línea N:        sed -n '2p' f
awk también elige líneas; NR es el número de línea:
    awk 'NR % 3 == 0' f         las líneas 3, 6, 9...
    awk 'NR >= 2 && NR <= 4' f  de la 2 a la 4
% es el resto de una división.
""", "Lee la entrada del archivo 'datos' y escribe una línea sí y otra no, empezando por la primera.",
       ["Las líneas impares tienen resto 1 al dividir entre 2.", "awk 'CONDICIÓN' datos", "NR % 2 == ..."],
       "salta.sh", [({"datos": "1\n2\n3\n4\n5\n"}, {}, [], "1\n3\n5\n")])

script("s08", "Decidir: if y test", """\
    if [ -f "$1" ]; then
        echo "es un archivo"
    else
        echo "no lo es"
    fi
-f archivo, -d carpeta. Los espacios dentro de [ ] son obligatorios.
""", "Con sh que_es.sh NOMBRE escribe: archivo, carpeta o nada.",
       ["Se puede encadenar con elif.", "-d comprueba carpetas.", "Termina con fi."],
       "que_es.sh", [({"a": ""}, {}, ["a"], "archivo\n"), ({"d/x": ""}, {}, ["d"], "carpeta\n"),
                     ({}, {}, ["zz"], "nada\n")])

script("s09", "Repetir: for", """\
    for f in *.log; do
        echo "veo $f"
    done
$(orden) mete el resultado de una orden dentro de un texto:
    n=$(wc -l < notas | tr -d ' ')
""", "Por cada archivo .txt (en orden) escribe: nombre líneas. Ejemplo: a.txt 2",
       ["El bucle recorre *.txt.", 'Cuenta con wc -l < "$f".', "Guarda el número con $( ) y haz echo."],
       "lineas.sh", [({"a.txt": "x\ny\n", "b.txt": "z\n"}, {}, [], "a.txt 2\nb.txt 1\n")])

script("s10", "grep y cortar (como las MAC)", """\
grep deja solo las líneas que contienen algo:   grep 'precio' tienda
Las líneas pueden empezar con espacios o tabuladores; awk los ignora y
separa en palabras:   awk '{print $2}'   escribe la segunda palabra.
ifconfig enseña tus tarjetas de red; la línea 'ether' lleva la dirección MAC.
""", "El archivo 'red' es una salida de ifconfig. Escribe solo las direcciones MAC (las de las líneas ether).",
       ["Primero grep de la palabra ether.", "Luego la segunda palabra con awk.", "Lee del archivo 'red', no ejecutes ifconfig."],
       "mac.sh", [({"red": "en0: flags\n\tether aa:bb:cc:00:11:22\n\tinet 10.0.0.1\nen1: x\n\tether 01:02:03:04:05:06 \n"},
                    {}, [], "aa:bb:cc:00:11:22\n01:02:03:04:05:06\n")])
