#!/usr/bin/env python3
"""Juego por niveles para preparar la piscina de 42."""
import json
import random
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path


# El código del juego vive en codigo/; tu trabajo, en entregas/.
sys.path.insert(0, str(Path(__file__).resolve().parent / "codigo"))
sys.dont_write_bytecode = True

from lecciones import LECCIONES  # noqa: E402
import formato  # noqa: E402
from niveles import NIVELES  # noqa: E402

RAIZ = Path(__file__).resolve().parent
ENTREGAS = RAIZ / "entregas"
EXAMEN = RAIZ / "examen"
PRACTICA = RAIZ / "repaso"
PROGRESO = RAIZ / "progreso.json"
FLAGS = ["cc", "-Wall", "-Wextra", "-Werror"]
MINUTOS_EXAMEN = 20
POR_ID = {n["id"]: n for n in NIVELES}


def color(codigo, texto):
    return f"\033[{codigo}m{texto}\033[0m" if sys.stdout.isatty() else texto


def cargar():
    datos = {"hechos": [], "pistas": {}, "intentos": {}, "examenes": 0}
    if PROGRESO.exists():
        datos.update(json.loads(PROGRESO.read_text()))
    return datos


def guardar(p):
    PROGRESO.write_text(json.dumps(p, indent=1))


def xp(p):
    total = 0
    for i in p["hechos"]:
        total += max(100 - 20 * p["pistas"].get(i, 0), 40)
    return total + 150 * p["examenes"] + 10 * p.get("aciertos", 0)


def actual(p):
    return next((n for n in NIVELES if n["id"] not in p["hechos"]), None)


def carpeta(n, base=ENTREGAS):
    return base / n["id"]


def ejecutar(cmd, cwd=None, limite=5):
    """Devuelve (código, salida, errores); código None si se agota el tiempo."""
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=limite)
    except subprocess.TimeoutExpired:
        return None, "", "tiempo agotado (¿bucle infinito?)"
    return (r.returncode, r.stdout.decode("utf-8", "replace"),
            r.stderr.decode("utf-8", "replace"))


# ---------------- Norma (versión reducida) ----------------
def limpiar(codigo):
    """Quita comentarios y literales conservando los saltos de línea."""
    patron = r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\''
    return re.sub(patron, lambda m: "\n" * m.group().count("\n") or "0",
                  codigo, flags=re.S)


def norma(ruta, max_funciones=5):
    codigo = ruta.read_text(errors="replace")
    fallos = []
    for num, linea in enumerate(codigo.split("\n"), 1):
        if len(linea.expandtabs(4)) > 80:
            fallos.append(f"línea {num}: más de 80 columnas")
    sin = limpiar(codigo)
    for num, linea in enumerate(sin.split("\n"), 1):
        m = re.search(r"\b(for|do|switch|goto)\b", linea)
        if m:
            fallos.append(f"línea {num}: '{m.group()}' está prohibido")
        if "?" in linea and ruta.suffix != ".h":
            fallos.append(f"línea {num}: el operador ?: está prohibido")
    prof, inicio, funciones, num = 0, 0, 0, 1
    for car in sin:
        if car == "\n":
            num += 1
        elif car == "{":
            if prof == 0:
                inicio, funciones = num, funciones + 1
            prof += 1
        elif car == "}":
            prof -= 1
            if prof == 0 and num - inicio - 1 > 25:
                fallos.append(f"función de la línea {inicio}: más de 25 líneas")
    if funciones > max_funciones:
        fallos.append(f"más de {max_funciones} funciones en el archivo")
    if shutil.which("norminette"):
        cod, sal, _ = ejecutar(["norminette", str(ruta)], limite=20)
        if cod:
            fallos.append(sal.strip()[:600])
    return fallos


# ---------------- Corrección ----------------
def prohibidas(fuente, permitidas, tmp):
    obj = tmp / "p.o"
    cod, _, _ = ejecutar(["cc", "-c", "-O0", "-fno-builtin", "-fno-stack-protector",
                          "-w", str(fuente), "-o", str(obj)], limite=20)
    if cod != 0:
        return []
    _, sal, _ = ejecutar(["nm", "-u", str(obj)])
    usadas = set()
    for linea in sal.split():
        nombre = linea[1:] if sys.platform == "darwin" else linea
        if not nombre.startswith("_"):
            usadas.add(nombre)
    # El compilador añade estas solo (p. ej. al poner una tabla a cero)
    texto = limpiar(fuente.read_text(errors="replace"))
    for auto in ("bzero", "memset", "memcpy"):
        if not re.search(rf"\b{auto}\b", texto):
            usadas.discard(auto)
    return sorted(usadas - set(permitidas))


def corregir_c(n, fichero, tmp):
    if not fichero.exists():
        visto = fichero.relative_to(RAIZ) if fichero.is_relative_to(RAIZ) else fichero.name
        return False, f"No encuentro {visto}"
    fallos = norma(fichero, n.get("max_funciones", 5))
    if fallos:
        return False, "Norma KO:\n  " + "\n  ".join(fallos[:8])
    fuente = tmp / n["archivo"]
    shutil.copy(fichero, fuente)
    for nombre, texto in n.get("prepara", {}).items():
        (tmp / nombre).write_text(texto)  # originales, no tu copia
    cabecera = n["archivo"].endswith(".h")
    args = [] if cabecera else [str(fuente)]
    if n["main"]:
        if re.search(r"\bmain\s*\(", limpiar(fuente.read_text(errors="replace"))):
            return False, "Entrega solo la función: quita tu main (lo pone el corrector)."
        (tmp / "corrector_main.c").write_text(n["main"])
        args.append(str(tmp / "corrector_main.c"))
    cod, _, err = ejecutar(FLAGS + args + ["-o", str(tmp / "normal")], limite=30)
    if cod != 0:
        return False, "No compila:\n" + err.replace(str(tmp) + "/", "")[:1500]
    mal = [] if cabecera else prohibidas(fuente, n["permitidas"], tmp)
    if mal:
        return False, f"Función no permitida: {', '.join(mal)}  (en 42 esto es -42)"
    san = ["-g", "-fsanitize=address,undefined", "-fno-sanitize-recover=all"]
    cod, _, err = ejecutar(FLAGS + san + args + ["-o", str(tmp / "prueba")], limite=30)
    if cod != 0:
        return False, "No compila:\n" + err[:800]
    # Cada caso: (argumentos, salida esperada, código de salida esperado)
    casos = n.get("casos") or [(n.get("args", []), n["salida"], 0)]
    programa = n.get("ejecuta", str(tmp / "prueba"))
    for args_caso, esperado, codigo, *resto in casos:
        cod, sal, err = ejecutar([programa] + args_caso, cwd=tmp, limite=8)
        con = f" (argumentos: {' '.join(args_caso)})" if args_caso else ""
        if cod is None:
            return False, err + con
        if cod < 0 or (codigo is not None and cod != codigo) or "Sanitizer" in err or "runtime error:" in err:
            motivo = re.search(r"(ERROR: AddressSanitizer: [\w-]+|runtime error: [^\n]+)", err)
            detalle = motivo.group(1) if motivo else f"código de salida {cod}"
            return False, "Tu código revienta: " + detalle + con
        if resto and err != resto[0]:
            return False, (f"Mensaje de error incorrecto{con} (va por el fd 2).\n"
                           f"  esperado: {resto[0][:200]!r}\n  obtenido: {err[:200]!r}")
        if sal != esperado:
            return False, (f"Salida incorrecta{con}.\n  esperado: {esperado[:200]!r}\n"
                           f"  obtenido: {sal[:200]!r}")
    return True, "Compila, pasa la norma reducida y las pruebas."


def corregir_t1(d):
    f = d / "saludo"
    if not f.is_file():
        return False, "No existe 'saludo' en la carpeta del nivel."
    if f.read_bytes() != b"42\n":
        return False, f"Contenido incorrecto: {f.read_bytes()[:40]!r}"
    modo = stat.S_IMODE(f.stat().st_mode)
    if modo != 0o640:
        return False, f"Permisos {stat.filemode(f.stat().st_mode)}; se piden -rw-r-----"
    return True, "Contenido y permisos correctos."


def corregir_t2(d, tmp):
    script = d / "cuenta.sh"
    if not script.is_file():
        return False, "No existe cuenta.sh en la carpeta del nivel."
    prueba = tmp / "prueba"
    (prueba / "a" / "b c").mkdir(parents=True)
    (prueba / "trampa.c").mkdir()
    for nombre in ["x.c", "a/y.c", "a/b c/z.c", "a/no.h", "a/no.cpp", "cc"]:
        (prueba / nombre).write_text("")
    cod, sal, err = ejecutar(["sh", str(script.resolve())], cwd=prueba)
    if cod != 0:
        return False, "El script falla: " + err[:300]
    if sal != "3\n":
        return False, f"Esperado '3\\n' en la carpeta de prueba, obtenido {sal[:80]!r}"
    return True, "Cuenta bien."


def corregir_t3(d):
    repo = d / "repo"
    if not (repo / ".git").is_dir():
        return False, "No hay un repositorio git en 'repo'."
    cod, _, _ = ejecutar(["git", "-C", str(repo), "rev-parse", "HEAD"])
    if cod != 0:
        return False, "Todavía no hay ningún commit."
    _, sal, _ = ejecutar(["git", "-C", str(repo), "status", "--porcelain"])
    if sal:
        return False, "Hay cambios sin confirmar:\n" + sal[:300]
    _, sal, _ = ejecutar(["git", "-C", str(repo), "ls-files"])
    if not sal:
        return False, "El commit no contiene archivos."
    return True, "Repositorio limpio y con commit."


def evaluar(n, base=ENTREGAS):
    d = carpeta(n, base)
    with tempfile.TemporaryDirectory() as t:
        tipo = n.get("tipo")
        if tipo == "fs":
            return n["comprueba"](d)
        if tipo == "t1":
            return corregir_t1(d)
        if tipo == "t2":
            return corregir_t2(d, Path(t))
        if tipo == "t3":
            return corregir_t3(d)
        return corregir_c(n, d / n["archivo"], Path(t))


# ---------------- Órdenes ----------------
def elegir_repaso(p, cuantas, excluir=None):
    """Primero lo que ya toca; a igualdad, lo que peor te sabes."""
    estado = p.setdefault("repaso", {})
    turno = p.setdefault("turno", 0)
    posibles = [i for i in p["hechos"] if i != excluir and i in POR_ID]
    random.shuffle(posibles)

    def orden(i):
        e = estado.get(i, {"caja": 0, "toca": 0})
        return (e["toca"] > turno, e["caja"], e["toca"])

    return sorted(posibles, key=orden)[:cuantas]


def anotar(p, i, bien):
    """Hacerlo sin ayuda lo aleja (2, 4, 8... turnos); si no, vuelve ya."""
    e = p["repaso"].get(i, {"caja": 0, "toca": 0})
    e["caja"] = min(e["caja"] + 1, 5) if bien else 0
    e["toca"] = p["turno"] + (2 ** e["caja"] if bien else 1)
    p["repaso"][i] = e
    if bien:
        p["aciertos"] = p.get("aciertos", 0) + 1


def vaciar(d):
    """Deja la carpeta de repaso vacía sin borrarla (puede que estés dentro)."""
    d.mkdir(parents=True, exist_ok=True)
    for x in d.iterdir():
        if x.is_dir() and not x.is_symlink():
            shutil.rmtree(x)
        else:
            x.unlink()


def rehacer(p, i):
    """Un ejercicio ya superado, desde cero. False si quieres dejar el repaso."""
    n = POR_ID[i]
    d = carpeta(n, PRACTICA)
    vaciar(d)
    preparar(n, d)
    print(color("36", f"\n--- ¿TE ACUERDAS? Rehaz {i}: {n['titulo']} ---"))
    print(formato.reto(n["enunciado"]))
    print(f'\nHazlo aquí, sin mirar tus entregas:\n    cd "{d}"')
    if "tipo" not in n:
        print(f"Archivo: {n['archivo']}")
    ayuda, vistas = False, 0
    while True:
        try:
            orden = input("\nEnter corregir · p pista · e lección · s saltar > ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return False
        if orden == "p":
            ayuda = True
            vistas = min(vistas + 1, len(n["pistas"]))
            for num, texto in enumerate(n["pistas"][:vistas], 1):
                print(formato.pista(num, texto))
        elif orden == "e":
            ayuda = True
            print(formato.leccion(LECCIONES[i]))
        elif orden == "s":
            anotar(p, i, False)
            guardar(p)
            print("Vale. Volverá a salir pronto.")
            return True
        elif orden == "":
            bien, mensaje = evaluar(n, PRACTICA)
            if bien:
                anotar(p, i, not ayuda)
                guardar(p)
                print(color("32", f"OK  {mensaje} " + ("Con ayuda: volverá pronto."
                                                      if ayuda else "+10 XP")))
                return True
            ayuda = True
            print(color("31", "KO  " + mensaje))


def practicar(p, cuantas, excluir=None):
    elegidas = elegir_repaso(p, cuantas, excluir)
    if not elegidas:
        return
    p["turno"] += 1
    for i in elegidas:
        if not rehacer(p, i):
            return


def explicar():
    """Como en una evaluación entre compañeros: no se corrige solo."""
    print(color("36", "\n--- EXPLÍCALO (como en una evaluación) ---"))
    print("Abre tu código y explica en voz alta, línea a línea:")
    print(" - ¿Qué recibe y qué tiene que mostrar o devolver?")
    print(" - ¿Para qué sirve cada variable?")
    print(" - Si hay un bucle o un if: ¿cuándo entra y cuándo para?")
    print(" - ¿Qué pasaría con un valor raro (0, negativo, texto vacío)?")
    print("Si alguna línea no sabes explicarla, pruébala cambiándola.")
    try:
        input("Pulsa Enter cuando termines... ")
    except (EOFError, KeyboardInterrupt):
        print()


def repasar():
    p = cargar()
    if not p["hechos"]:
        print("Supera algún nivel y podrás repasar.")
        return
    practicar(p, 3)


def mapa():
    p = cargar()
    ahora = actual(p)
    mundo = ""
    print(color("1", "\n=== CAMINO A LA PISCINA ==="))
    for n in NIVELES:
        if n["mundo"] != mundo:
            mundo = n["mundo"]
            print(color("36", f"\nMundo {mundo}"))
        if n["id"] in p["hechos"]:
            marca = color("32", "[OK]")
        elif n is ahora:
            marca = color("33", "[>>]")
        else:
            marca = "[  ]"
        print(f"  {marca} {n['id']:<4} {n['titulo']}")
    print(f"\nXP: {xp(p)} · niveles {len(p['hechos'])}/{len(NIVELES)} · "
          f"exámenes aprobados: {p['examenes']}")


def elegir(arg, p):
    """Nivel pedido o el actual; None si está bloqueado o no existe."""
    ahora = actual(p)
    if arg is None:
        if ahora is None:
            print("Has completado todos los niveles. Prueba 'examen'.")
        return ahora
    n = POR_ID.get(arg)
    if n is None or (n is not ahora and arg not in p["hechos"]):
        print("Ese nivel no existe o está bloqueado.")
        return None
    return n


def preparar(n, d):
    """Crea la carpeta del nivel y, solo la primera vez, sus archivos."""
    nueva = not d.exists() or not any(d.iterdir())
    d.mkdir(parents=True, exist_ok=True)
    if nueva:
        for nombre, texto in n.get("prepara", {}).items():
            f = d / nombre
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(texto)


def enunciado(arg=None):
    n = elegir(arg, cargar())
    if n is None:
        return
    d = carpeta(n)
    preparar(n, d)
    print(formato.seccion(f"LECCIÓN · {n['titulo']}"))
    print(formato.leccion(LECCIONES[n["id"]]))
    print(formato.seccion(f"TU RETO ({n['id']})"))
    print(formato.reto(n["enunciado"]))
    print(f'\nEn la otra pestaña, entra en tu carpeta con:\n    cd "{d}"')
    if "tipo" not in n:
        print(f"\nArchivo: {(d / n['archivo']).relative_to(RAIZ)}")
        print("Permitido:", ", ".join(n["permitidas"]) or "ninguna función")
    print("Cuando lo tengas, vuelve a la pestaña del juego y escribe c")


def corregir(arg=None):
    p = cargar()
    n = elegir(arg, p)
    if n is None:
        return
    bien, mensaje = evaluar(n)
    p["intentos"][n["id"]] = p["intentos"].get(n["id"], 0) + 1
    if bien:
        print(color("32", f"\n OK  {n['id']} {n['titulo']}: {mensaje}"))
        if n["id"] not in p["hechos"]:
            p["hechos"].append(n["id"])
            guardar(p)
            if "tipo" not in n:
                explicar()
            practicar(p, 1, excluir=n["id"])
            sig = actual(p)
            print(f"XP: {xp(p)}. " + (f"Desbloqueado: {sig['titulo']}" if sig
                                      else "¡Juego completado!"))
            if sig:
                print("Escribe e para ver la siguiente lección.")
    else:
        print(color("31", f"\n KO  {mensaje}"))
    guardar(p)


def pista(arg=None):
    p = cargar()
    n = elegir(arg, p)
    if n is None:
        return
    vistas = p["pistas"].get(n["id"], 0)
    if n["id"] not in p["hechos"]:
        vistas = min(vistas + 1, len(n["pistas"]))
        p["pistas"][n["id"]] = vistas
        guardar(p)
    else:
        vistas = len(n["pistas"])
    for i, texto in enumerate(n["pistas"][:vistas], 1):
        print(formato.pista(i, texto))


def examen():
    """Simulacro: ejercicios de C ya superados, cada vez más difíciles,
    desde cero, con un solo reloj, sin pistas."""
    p = cargar()
    posibles = [n for n in NIVELES if n["id"] in p["hechos"] and "tipo" not in n]
    if len(posibles) < 3:
        print("El examen se abre al superar 3 niveles de C.")
        return
    cuantos = min(4, len(posibles))
    tam = len(posibles)
    # Uno de cada tramo: del más fácil que sabes al más difícil
    prueba = [random.choice(posibles[k * tam // cuantos:(k + 1) * tam // cuantos])
              for k in range(cuantos)]
    total = MINUTOS_EXAMEN * cuantos
    print(color("1", f"\n=== SIMULACRO: {cuantos} ejercicios, {total} min ==="))
    print("Sin mirar tus entregas, sin internet y sin IA. Puedes usar man.")
    inicio, aprobados = time.time(), 0
    for num, n in enumerate(prueba, 1):
        d = carpeta(n, EXAMEN)
        shutil.rmtree(d, ignore_errors=True)
        preparar(n, d)
        print(color("1", f"\n--- Ejercicio {num} de {cuantos} ---"))
        print(formato.reto(n["enunciado"]))
        print(f"\nEscribe en: {(d / n.get('archivo', '')).relative_to(RAIZ)}")
        while True:
            try:
                orden = input("\nEnter para corregir ('s' para terminar): ").strip()
            except (EOFError, KeyboardInterrupt):
                orden = "s"
            minutos = (time.time() - inicio) / 60
            if minutos > total:
                print(color("31", "Tiempo agotado."))
            if orden == "s" or minutos > total:
                print(f"Nota: {aprobados * 100 // cuantos}/100")
                return
            bien, mensaje = evaluar(n, EXAMEN)
            if bien:
                aprobados += 1
                p["examenes"] += 1
                guardar(p)
                print(color("32", f"OK ({minutos:.0f} min) +150 XP"))
                break
            print(color("31", "KO  " + mensaje))
    print(color("32", f"\nSIMULACRO COMPLETO. Nota: {aprobados * 100 // cuantos}/100"))


ORDENES = {"mapa": mapa, "enunciado": enunciado, "corregir": corregir,
           "pista": pista, "examen": examen, "repaso": repasar}


AYUDA = """
CÓMO SE JUEGA
 1. Lee la lección y prueba su ejemplo.
 2. Abre otra pestaña (Cmd+T) y resuelve el reto en la carpeta que te diga.
 3. Vuelve aquí y escribe c para corregir. Si te atascas: p (pista).
 r repaso · e repite la lección · m mapa · s salir. Sube con la rueda para leer entera."""


def menu():
    mapa()
    print(AYUDA)
    input("\nPulsa Enter para ver tu primera lección... ")
    enunciado()
    while True:
        try:
            partes = input("\n[c]orregir [p]ista [e]nunciado [m]apa [r]epaso [x]amen [s]alir > ").split()
        except (EOFError, KeyboardInterrupt):
            return
        if not partes:
            continue
        corto = {"c": "corregir", "p": "pista", "e": "enunciado", "m": "mapa",
                 "x": "examen", "r": "repaso"}
        orden = corto.get(partes[0], partes[0])
        if orden in ("s", "salir"):
            return
        if orden not in ORDENES:
            print("No conozco esa orden.")
        elif orden in ("mapa", "examen", "repaso"):
            ORDENES[orden]()
        else:
            ORDENES[orden](*partes[1:2])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        menu()
    elif sys.argv[1] in ORDENES:
        ORDENES[sys.argv[1]](*sys.argv[2:3])
    else:
        print("Uso: python3 jugar.py [mapa|enunciado|corregir|pista|examen|repaso] [nivel]")
