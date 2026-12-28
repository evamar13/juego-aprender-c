"""Terminal que faltaba (Shell00): enlaces, permisos, fechas, tar, git y SSH."""
import os
import stat
import subprocess
import tarfile
import tempfile
import time
from pathlib import Path

from base_fases import bloque, nivel

M = "0 · Terminal"
B = bloque("t3")


def git(d, *args):
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_AUTHOR_NAME="a",
               GIT_AUTHOR_EMAIL="a@a", GIT_COMMITTER_NAME="a",
               GIT_COMMITTER_EMAIL="a@a")
    r = subprocess.run(["git", *args], cwd=d, env=env, capture_output=True,
                       text=True, timeout=10)
    return r.returncode, r.stdout


def fs(id, titulo, leccion, reto, pistas, comprueba, prepara=None):
    nivel(B, id, M, titulo, leccion, reto, pistas, tipo="fs",
          comprueba=comprueba, prepara=prepara or {})


def chk_enlaces(d):
    o, duro, blando = d / "original.txt", d / "duro", d / "blando"
    if not o.is_file():
        return False, "Falta original.txt (borra la carpeta del nivel para recuperarlo)."
    if not duro.is_file() or duro.is_symlink() or not duro.samefile(o):
        return False, "'duro' tiene que ser un enlace duro a original.txt."
    if not blando.is_symlink() or os.readlink(blando) != "original.txt":
        return False, "'blando' tiene que ser un enlace simbólico a original.txt (nombre corto)."
    return True, "¡Los dos enlaces están bien!"


fs("h1", "Enlaces: ln y ln -s", """\
Un ENLACE es otro nombre para un archivo, sin copiarlo.
  - Enlace duro:       ln foto otra        (dos nombres, el mismo contenido)
  - Enlace simbólico:  ln -s foto atajo    (un cartel que dice «ve a foto»)

COPIA Y PRUEBA en cualquier carpeta de pruebas:
    echo hola > a
    ln a b
    ln -s a c
    ls -li          (el número de la izquierda: a y b comparten el mismo)
    rm a
    cat b           (sigue ahí)
    cat c           (roto: el cartel apunta a algo que ya no existe)
""", "En la carpeta hay original.txt. Crea un enlace duro llamado 'duro' y uno simbólico llamado 'blando'.",
   ["ln crea enlaces; la opción -s lo hace simbólico.", "El orden es: ln <lo que existe> <nombre nuevo>.",
    "Usa el nombre corto original.txt, sin rutas delante."], chk_enlaces, {"original.txt": "piscina\n"})


def chk_permisos(d):
    for nombre, modo in (("secreto", 0o600), ("programa", 0o750), ("publico", 0o644)):
        f = d / nombre
        if not f.is_file():
            return False, f"Falta el archivo {nombre}."
        real = stat.S_IMODE(f.stat().st_mode)
        if real != modo:
            return False, f"{nombre} tiene permisos {real:o} y se piden {modo:o}."
    return True, "¡Permisos exactos!"


fs("h2", "Permisos con tres números", """\
Cada número de chmod es la suma de:  4 = leer (r), 2 = escribir (w), 1 = ejecutar (x).
El 1.º es para ti, el 2.º para tu grupo, el 3.º para los demás.
    7 = rwx    6 = rw-    5 = r-x    4 = r--    0 = ---

COPIA Y PRUEBA:
    touch x
    chmod 640 x
    ls -l x         (verás -rw-r-----)
""", "Deja así: secreto = -rw-------, programa = -rwxr-x---, publico = -rw-r--r--.",
   ["Traduce cada grupo de tres letras a un número.", "rw- es 4+2. r-x es 4+1.",
    "chmod NNN archivo, una vez por archivo."], chk_permisos,
   {"secreto": "x\n", "programa": "x\n", "publico": "x\n"})


def chk_fecha(d):
    f = d / "antiguo"
    if not f.is_file():
        return False, "Falta el archivo 'antiguo'."
    real = time.strftime("%Y-%m-%d %H:%M", time.localtime(f.stat().st_mtime))
    if real != "2024-03-05 10:30":
        return False, f"La fecha de 'antiguo' es {real} y se pide 2024-03-05 10:30."
    return True, "¡Has viajado en el tiempo!"


fs("h3", "Cambiar la fecha: touch -t", """\
Cada archivo guarda cuándo se modificó. Lo ves con ls -l.
touch -t permite elegir esa fecha:  touch -t AAAAMMDDhhmm archivo

COPIA Y PRUEBA:
    touch -t 200001012359 viejo
    ls -l viejo
""", "Crea 'antiguo' con fecha 5 de marzo de 2024 a las 10:30.",
   ["El formato va seguido: año, mes, día, hora, minutos.", "Marzo es 03 y el día 5 es 05.",
    "man touch explica la opción -t."], chk_fecha)


def chk_limpieza(d):
    sobran = [str(p.relative_to(d)) for p in d.rglob("*~")]
    if sobran:
        return False, f"Todavía quedan: {', '.join(sobran)}"
    for p in ("notas.txt", "src/main.c", "src/lib/util.c"):
        if not (d / p).is_file():
            return False, f"Has borrado {p}, que no terminaba en ~. Borra la carpeta y reintenta."
    return True, "¡Limpio!"


fs("h4", "Limpiar con find", """\
find busca en una carpeta y en todo lo que tiene dentro.
    find . -name "*.log"            enseña los que terminan en .log
    find . -name "*.log" -delete    además los borra
Regla de oro: primero SIN -delete, mira la lista, y después con -delete.

COPIA Y PRUEBA:
    mkdir -p p/q && touch p/a.log p/q/b.log
    find p -name "*.log"
""", "Borra con una sola orden todos los archivos que terminan en ~, estén donde estén.",
   ["El patrón va entre comillas.", "El * significa «cualquier cosa delante».",
    "Primero mira la lista; luego añade -delete."], chk_limpieza,
   {"notas.txt": "a\n", "notas.txt~": "a\n", "src/main.c": "\n", "src/main.c~": "\n",
    "src/lib/util.c": "\n", "src/lib/util.c~": "\n"})


def chk_tar(d):
    t = d / "paquete.tar"
    if not t.is_file():
        return False, "No encuentro paquete.tar."
    try:
        with tarfile.open(t) as a:
            dentro = {n.removeprefix("./") for n in a.getnames()}
    except tarfile.TarError:
        return False, "paquete.tar no es un archivo tar válido."
    if not {"proyecto/uno.c", "proyecto/dos.c"} <= dentro:
        return False, "Dentro del tar deben ir proyecto/uno.c y proyecto/dos.c."
    if not (d / "fuera" / "proyecto" / "dos.c").is_file():
        return False, "Falta sacar el contenido dentro de la carpeta 'fuera'."
    return True, "¡Empaquetado y desempaquetado!"


fs("h5", "Empaquetar con tar", """\
tar mete muchos archivos en uno solo (así se entrega el ex00 de Shell00).
    tar -cf caja.tar carpeta        c = crear, f = nombre del archivo
    tar -tf caja.tar                t = ver qué hay dentro
    tar -xf caja.tar -C destino     x = sacar, -C = en qué carpeta
""", "Crea paquete.tar con la carpeta 'proyecto'. Luego crea 'fuera' y saca ahí el contenido.",
   ["Primero -cf, después -tf para mirar.", "La carpeta 'fuera' debe existir antes de usar -C.",
    "mkdir, y luego tar -xf ... -C ..."], chk_tar,
   {"proyecto/uno.c": "/* uno */\n", "proyecto/dos.c": "/* dos */\n"})


def chk_ignore(d):
    if not (d / ".git").is_dir():
        return False, "Esta carpeta todavía no es un repositorio: git init"
    seguidos = set(git(d, "ls-files")[1].split())
    if git(d, "log", "-1")[0] != 0:
        return False, "Aún no hay ningún commit."
    if not {".gitignore", "main.c"} <= seguidos:
        return False, "El commit debe incluir .gitignore y main.c."
    if seguidos & {"main.o", "secreto.txt"}:
        return False, "main.o y secreto.txt no deben estar en git."
    if git(d, "check-ignore", "-q", "otro.o")[0] != 0:
        return False, "Ignora TODOS los .o, no solo main.o."
    return True, "¡Git ignora lo que debe!"


fs("h6", "Decirle a git qué NO guardar", """\
En la piscina no se suben ejecutables ni archivos sobrantes.
El archivo .gitignore es una lista (un patrón por línea) de lo que git ignora:
    *.log
    contraseña.txt
Recuerda el ciclo:  git init → git add . → git commit -m "mensaje"
Antes del commit mira siempre:  git status
(Si git pide nombre y correo:  git config --global user.name "Tu login"
 y lo mismo con user.email.)
""", "Haz un repositorio aquí que guarde main.c y .gitignore, pero ignore secreto.txt y todos los .o.",
   ["Escribe .gitignore ANTES de git add.", "Dos líneas: una para los .o y otra para el secreto.",
    "git status te dice qué se va a guardar."], chk_ignore,
   {"main.c": "int\tmain(void)\n{\n\treturn (0);\n}\n", "main.o": "x\n", "secreto.txt": "1234\n"})


def chk_log(d):
    s = d / "historial.sh"
    if not s.is_file():
        return False, "No encuentro historial.sh."
    with tempfile.TemporaryDirectory() as t:
        git(t, "init", "-q")
        for i in range(7):
            git(t, "commit", "-q", "--allow-empty", "-m", f"c{i}")
        esperado = git(t, "log", "-5", "--format=%H")[1]
        try:
            r = subprocess.run(["sh", str(s.resolve())], cwd=t, text=True,
                               capture_output=True, timeout=5)
        except subprocess.TimeoutExpired:
            return False, "El script no termina."
    if r.stdout != esperado:
        return False, ("Deben salir solo los identificadores largos de los 5 últimos commits, "
                       f"uno por línea. Te salen {len(r.stdout.splitlines())} líneas.")
    return True, "¡Historial perfecto!"


fs("h7", "Leer el historial: git log", """\
git log enseña los commits, del más nuevo al más viejo.
    git log -2                   solo los 2 últimos
    git log --format=%s          solo los mensajes
    git log --format=%an         solo los autores
El identificador largo de un commit se pide con %H.
Un SCRIPT es un archivo de texto con órdenes; se ejecuta con:  sh nombre.sh
""", "Crea historial.sh: debe mostrar los identificadores de los 5 últimos commits, uno por línea.",
   ["El script tiene una sola orden.", "Combina el límite de commits con --format.",
    "git log -N --format=..."], chk_log)


def chk_push(d):
    s = d / "servidor.git"
    if not (s / "HEAD").is_file():
        return False, "No existe el repositorio 'servidor.git'."
    if not (d / "copia" / ".git").is_dir():
        return False, "Falta clonarlo en una carpeta llamada 'copia'."
    ramas = git(s, "for-each-ref", "--format=%(refname)", "refs/heads")[1].split()
    for r in ramas:
        if "saludo.txt" in git(s, "ls-tree", "--name-only", r)[1].split():
            return True, "¡Tu trabajo ha llegado al servidor!"
    return False, "saludo.txt aún no está en el servidor: add, commit y push."


fs("h8", "Clonar y subir: clone y push", """\
En 42 el servidor (Vogsphere) guarda tu repositorio. Lo que no subas no existe.
    git clone <servidor> <carpeta>    traer una copia
    git add / git commit              guardar en TU copia
    git push                          enviarlo al servidor
    git pull                          traer lo nuevo del servidor
Aquí el servidor lo fabricas tú con:  git init --bare nombre.git
""", "Crea servidor.git, clónalo en 'copia', y sube un archivo saludo.txt desde 'copia'.",
   ["git init --bare servidor.git", "git clone servidor.git copia, y luego cd copia.",
    "add, commit y git push (si protesta: git push origin HEAD)."], chk_push)


def chk_ssh(d):
    priv, pub = d / "clave", d / "clave.pub"
    if not priv.is_file() or not pub.is_file():
        return False, "Deben existir 'clave' y 'clave.pub' en esta carpeta."
    if not pub.read_text(errors="replace").startswith("ssh-ed25519 "):
        return False, "La clave debe ser de tipo ed25519."
    if stat.S_IMODE(priv.stat().st_mode) & 0o077:
        return False, "La clave privada no puede ser legible por otros."
    return True, "¡Par de claves creado! La .pub se comparte; la otra, nunca."


fs("h9", "Claves SSH", """\
SSH identifica tu ordenador ante el servidor sin contraseña. Son DOS archivos:
    clave       PRIVADA: no se enseña ni se sube jamás
    clave.pub   PÚBLICA: esta se pega en la intranet de 42
Se crean con ssh-keygen:  -t tipo, -f nombre de archivo, -N contraseña.
Practica SOLO en la carpeta del nivel: no toques tus claves de ~/.ssh.
""", "Genera aquí un par de claves de tipo ed25519, archivo 'clave', sin contraseña. Después mira con cat cuál es la pública.",
   ["man ssh-keygen, opciones -t, -f y -N.", 'Contraseña vacía: -N ""',
    "Comprueba antes con pwd que estás en la carpeta del nivel."], chk_ssh)
