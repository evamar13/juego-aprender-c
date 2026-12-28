"""Terminal (Shell00/01): leer, filtrar y redirigir."""
from base_fases import bloque, nivel

M = "0 · Terminal"
B = bloque("t2")


def salida(pedidos, extra=None):
    """Comprueba que cada archivo tenga exactamente el texto pedido."""
    def comprueba(d):
        for nombre, texto in pedidos.items():
            f = d / nombre
            if not f.is_file():
                return False, f"Falta el archivo {nombre}."
            if f.read_text(errors="replace") != texto:
                return False, f"{nombre} no contiene lo que se pide."
        if extra:
            return extra(d)
        return True, "¡Exacto!"
    return comprueba


def fs(id, titulo, leccion, reto, pistas, comprueba, prepara=None):
    nivel(B, id, M, titulo, leccion, reto, pistas, tipo="fs",
          comprueba=comprueba, prepara=prepara or {})


LISTA = "".join(f"linea {i}\n" for i in range(1, 21))

fs("v1", "Ver archivos: cat, less, head y tail", """\
Para MIRAR un archivo sin abrirlo:
    cat archivo          (lo enseña entero)
    cat -e archivo       (además marca con $ cada final de línea)
    less archivo         (por pantallas: flechas, /palabra busca, q sale)
    head -n 5 archivo    (solo las 5 primeras líneas)
    tail -n 5 archivo    (solo las 5 últimas)

El signo > guarda en un archivo lo que iba a salir en pantalla.

COPIA Y PRUEBA en la carpeta del nivel:
    less lista.txt
    head -n 1 lista.txt
    head -n 1 lista.txt > una.txt
    cat -e una.txt

El manual de cualquier orden:  man head   (también se sale con q).
""", "Guarda en 'primeras.txt' las 3 primeras líneas de lista.txt y en 'ultimas.txt' las 2 últimas.",
   ["head es cabeza (principio), tail es cola (final).", "La opción -n dice cuántas líneas."],
   salida({"primeras.txt": "linea 1\nlinea 2\nlinea 3\n",
           "ultimas.txt": "linea 19\nlinea 20\n"}), {"lista.txt": LISTA})

fs("v2", "Buscar líneas: grep", """\
grep enseña SOLO las líneas que contienen una palabra.
    grep sol notas       (líneas con "sol")
    grep -v sol notas    (las que NO lo tienen)
    grep -i sol notas    (igual da Sol, SOL o sol)

COPIA Y PRUEBA:
    printf 'Sol\\nluna\\nsol\\n' > notas
    grep sol notas
    grep -i sol notas
    grep -v sol notas
""", "Con animales.txt: guarda en 'con.txt' las líneas con gato (tal cual, en minúsculas), en 'sin.txt' "
     "las que no tienen gato en minúsculas, y en 'todos.txt' las que tienen gato sin importar mayúsculas.",
   ["Tres órdenes grep, cada una con su >.", "-v le da la vuelta; -i ignora mayúsculas."],
   salida({"con.txt": "gato negro\ngato blanco\n",
           "sin.txt": "perro\nGato grande\nloro\n",
           "todos.txt": "gato negro\nGato grande\ngato blanco\n"}),
   {"animales.txt": "gato negro\nperro\nGato grande\nloro\ngato blanco\n"})

fs("v3", "Añadir sin borrar: > y >>", """\
    >    escribe en el archivo BORRANDO lo que había
    >>   AÑADE al final, sin borrar

COPIA Y PRUEBA:
    echo uno > p
    echo dos > p
    cat p               (solo "dos")
    echo tres >> p
    cat p               (dos y tres)
""", "diario.txt tiene la palabra lunes. Añade debajo martes y después miercoles (sin tilde), sin borrar lunes.",
   ["Si usas un solo > pierdes lo anterior.", "Si te equivocas: echo lunes > diario.txt y vuelve a empezar."],
   salida({"diario.txt": "lunes\nmartes\nmiercoles\n"}), {"diario.txt": "lunes\n"})

fs("v4", "Entrada desde un archivo: < y tr", """\
    >    cambia por dónde SALE el texto
    <    cambia por dónde ENTRA (en vez del teclado, un archivo)

tr cambia letras por otras. Solo lee de la entrada, así que necesita < o |.

COPIA Y PRUEBA:
    tr a o                (escribe  casa  y Enter; Ctrl+D para salir)
    echo casa > p
    tr a o < p
    tr a-z A-Z < p        (a mayúsculas)
""", "Guarda en 'mayus.txt' el contenido de frase.txt todo en mayúsculas.",
   ["a-z significa de la a a la z.", "Puedes usar < para leer y > para guardar en la misma orden."],
   salida({"mayus.txt": "HOLA PISCINA\n"}), {"frase.txt": "hola piscina\n"})


def chk_errores(d):
    bien, mal = d / "bien.txt", d / "mal.txt"
    if not bien.is_file() or not mal.is_file():
        return False, "Faltan bien.txt y/o mal.txt."
    if bien.read_text().strip() != "existe.txt":
        return False, "bien.txt debe tener solo lo que salió bien."
    if "fantasma" not in mal.read_text():
        return False, "mal.txt debe tener el mensaje de error."
    todo = d / "todo.txt"
    if not todo.is_file():
        return False, "Falta todo.txt."
    texto = todo.read_text()
    if "existe.txt" not in texto.splitlines() or "fantasma" not in texto:
        return False, "todo.txt debe tener las dos cosas juntas."
    return True, "¡Sabes separar y juntar los errores!"


fs("v5", "Los errores: 2>, 2>&1 y /dev/null", """\
Los programas tienen DOS salidas:
    1 = lo normal        2 = los errores
Las dos se ven en pantalla, pero > solo guarda la normal.

    orden > a            guarda lo normal
    orden 2> b           guarda los errores
    orden > c 2>&1       las dos juntas (2 va donde va 1)
    orden 2> /dev/null   tira los errores (/dev/null es la papelera sin fondo)

COPIA Y PRUEBA:
    ls . nada
    ls . nada > a
    ls . nada 2> b
    ls . nada 2> /dev/null
""", "Ejecuta  ls existe.txt fantasma  tres veces: guarda lo normal en 'bien.txt' y el error en 'mal.txt'; "
     "y guarda las dos salidas juntas en 'todo.txt'.",
   ["Puedes poner > y 2> en la misma orden.", "Para juntar: primero > todo.txt y después 2>&1."],
   chk_errores, {"existe.txt": "hola\n"})

fs("v6", "Ordenar: sort", """\
    sort archivo         ordena por letras
    sort -n archivo      ordena por NÚMERO (si no, el 10 va antes que el 2)
    sort -r archivo      al revés

COPIA Y PRUEBA:
    printf '10\\n2\\n33\\n' > n
    sort n
    sort -n n
""", "Guarda en 'menor.txt' numeros.txt de menor a mayor y en 'mayor.txt' de mayor a menor.",
   ["Son números: hace falta -n.", "Las opciones se pueden juntar, como -nr."],
   salida({"menor.txt": "3\n8\n21\n100\n", "mayor.txt": "100\n21\n8\n3\n"}),
   {"numeros.txt": "21\n3\n100\n8\n"})

USUARIOS = "eva:12:madrid\nluis:7:sevilla\nana:30:madrid\nbea:9:bilbao\n"

fs("v7", "Columnas: cut", """\
cut se queda con un trozo de cada línea.
    -d:   el separador es  :
    -f1   quiero el campo 1

COPIA Y PRUEBA:
    echo 'a:b:c' > p
    cut -d: -f2 p          (b)
    cut -d: -f1,3 p        (a:c)
""", "usuarios.txt tiene nombre:edad:ciudad. Guarda solo los nombres en 'nombres.txt' y solo las ciudades en 'ciudades.txt'.",
   ["El separador es el de tu archivo: los dos puntos.", "El nombre es el campo 1 y la ciudad el 3."],
   salida({"nombres.txt": "eva\nluis\nana\nbea\n",
           "ciudades.txt": "madrid\nsevilla\nmadrid\nbilbao\n"}),
   {"usuarios.txt": USUARIOS})

fs("v8", "Sustituir: sed", """\
sed 's/viejo/nuevo/' cambia un texto por otro. La s es de sustituir.
Con una g al final cambia TODAS las veces de cada línea, no solo la primera.

COPIA Y PRUEBA:
    echo 'la la la' > p
    sed 's/la/le/' p
    sed 's/la/le/g' p

OJO: nunca hagas  sed ... p > p   (el > vacía p antes de leerlo).
""", "Guarda en 'nueva.txt' el texto de carta.txt cambiando TODOS los perro por gato.",
   ["Falta la g si en una línea solo cambia el primero.", "La salida va a otro archivo."],
   salida({"nueva.txt": "gato y gato\nmi gato\n"}), {"carta.txt": "perro y perro\nmi perro\n"})


def chk_bc(d):
    b, t = d / "binario.txt", d / "tipo.txt"
    if not b.is_file() or b.read_text().strip() != "101010":
        return False, "binario.txt debe tener el 42 escrito en binario."
    if not t.is_file() or "PDF" not in t.read_text():
        return False, "tipo.txt debe tener lo que dice 'file' sobre el archivo misterio."
    return True, "¡Bien! file mira por dentro, no el nombre."


fs("v9", "Calculadora y detective: bc, wc y file", """\
    echo '2+3' | bc              calcula
    echo 'obase=2; 5' | bc       escribe el 5 en binario (101)
    echo 'obase=16; 255' | bc    en hexadecimal (FF)
    wc -l archivo                cuenta líneas  (-w palabras, -c bytes)
    file archivo                 dice qué tipo de archivo es de verdad
    ifconfig                     datos de red (IP y direcciones MAC)

COPIA Y PRUEBA las cuatro primeras.
""", "Guarda en 'binario.txt' el número 42 en binario. Y guarda en 'tipo.txt' lo que dice file sobre el archivo misterio.txt.",
   ["obase es la base de salida.", "No te fíes de que acabe en .txt."],
   chk_bc, {"misterio.txt": "%PDF-1.4\n"})


def chk_vim(d):
    f = d / "poema.txt"
    if not f.is_file():
        return False, "Falta poema.txt."
    if f.read_text() != "uno\ndos\ntres\n":
        return False, "poema.txt debe tener exactamente las líneas uno, dos y tres."
    return True, "¡Has sobrevivido a vim!"


fs("v10", "Escribir en la terminal: vim", """\
En el examen solo hay terminal: hay que saber usar un editor como vim.
vim tiene dos MODOS:
    modo orden (al abrir)   las teclas son órdenes
    modo escribir           pulsa i para entrar; Esc para salir

En modo orden:
    :w      guardar              :q     salir
    :wq     guardar y salir      :q!    salir SIN guardar
    dd      borrar la línea      u      deshacer

COPIA Y PRUEBA:
    vim prueba
Pulsa i, escribe algo, pulsa Esc, escribe  :wq  y Enter.

En 42, cada archivo empieza además con un comentario de cabecera que pone
el editor; lo verás allí el primer día.
""", "Con vim, crea 'poema.txt' con tres líneas: uno, dos y tres.",
   ["vim poema.txt, luego i para escribir.", "Si algo va mal: Esc, :q! y Enter."], chk_vim)

fs("v11", "JEFE: encadenar órdenes", """\
La tubería | pasa la salida de una orden a la siguiente. Puedes poner varias:
    orden1 archivo | orden2 | orden3 > resultado

Consejo: constrúyela paso a paso. Ejecuta la primera sola, mira, añade
la segunda, mira, y así hasta el final. No hace falta nada nuevo.
""", "Con usuarios.txt, guarda en 'jefe.txt' los nombres de quienes viven en madrid, en orden alfabético y en MAYÚSCULAS.",
   ["Son cuatro pasos: filtrar, cortar, ordenar y convertir.", "grep, cut, sort y tr, en ese orden."],
   salida({"jefe.txt": "ANA\nEVA\n"}), {"usuarios.txt": USUARIOS})
