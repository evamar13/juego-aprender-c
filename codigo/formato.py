"""Presenta lecciones, retos y pistas de forma legible en la terminal."""
import re
import shutil
import sys
import textwrap

MARGEN = "  "


def pintar(codigo, texto):
    return f"\033[{codigo}m{texto}\033[0m" if sys.stdout.isatty() else texto


def ancho():
    return max(40, min(shutil.get_terminal_size((80, 24)).columns - 4, 72))


def envolver(texto, primera="", resto=""):
    return textwrap.fill(texto, ancho(), initial_indent=MARGEN + primera,
                         subsequent_indent=MARGEN + resto,
                         break_long_words=False, break_on_hyphens=False)


def regla(titulo):
    linea = f"── {titulo} " if titulo else ""
    return pintar("2", MARGEN + linea + "─" * max(4, ancho() - len(linea)))


def seccion(titulo):
    """Cabecera grande: LECCIÓN, TU RETO, PISTA..."""
    barra = pintar("36", "━" * (ancho() + 2))
    return f"\n{barra}\n{MARGEN}{pintar('1;36', titulo)}\n{barra}"


def codigo(linea):
    return MARGEN + "    " + pintar("93", linea.expandtabs(4))


def es_prosa(linea):
    return bool(linea.strip()) and not linea.startswith(" ") and not re.match(
        r"---|(COPIA|PRUEBA|OJO)\b", linea)


def unir(lineas):
    """Junta las frases que venían partidas en dos líneas."""
    juntas, dentro, anterior = [], False, ""
    for linea in lineas:
        sigue = (not dentro and es_prosa(linea) and es_prosa(anterior)
                 and len(anterior) >= 55
                 and not anterior.rstrip().endswith((".", ":", "!", "?")))
        if sigue:
            juntas[-1] += " " + linea.strip()
        else:
            juntas.append(linea)
        if linea.startswith("--- "):
            dentro = True
        elif linea.strip() == "---":
            dentro = False
        anterior = linea
    return juntas


def leccion(texto):
    """El código va en color y separado; la explicación, en texto normal."""
    salida, bloque, antes = [], False, "vacio"
    for linea in unir(texto.strip("\n").splitlines()):
        cabecera = re.fullmatch(r"--- (.+) ---", linea.strip())
        if cabecera and not bloque:
            salida += ["", regla(cabecera.group(1))]
            bloque, antes = True, "codigo"
            continue
        if bloque:
            if linea.strip() == "---":
                salida += [regla(""), ""]
                bloque, antes = False, "vacio"
            else:
                salida.append(codigo(linea))
            continue
        if not linea.strip():
            tipo, hecha = "vacio", ""
        elif linea.startswith("    "):
            tipo, hecha = "codigo", codigo(linea[4:])
        elif linea.lstrip().startswith("- "):
            tipo, hecha = "lista", envolver(linea.lstrip()[2:], "• ", "  ")
        elif re.match(r"(COPIA|PRUEBA|OJO)\b.*:", linea):
            tipo, hecha = "titulo", MARGEN + pintar("1;33", linea)
        else:
            tipo, hecha = "texto", envolver(linea)
        # aire alrededor de los ejemplos, sin dobles huecos
        if "codigo" in (tipo, antes) and tipo != antes and "vacio" not in (
                tipo, antes) and antes != "titulo":
            salida.append("")
        if not (tipo == "vacio" and antes == "vacio"):
            salida.append(hecha)
        antes = tipo
    return re.sub(r"\n{3,}", "\n\n", "\n".join(salida))


def reto(texto):
    """Una frase por línea."""
    salida = []
    for linea in texto.strip("\n").splitlines():
        if linea.startswith("    "):
            salida.append(codigo(linea[4:]))
            continue
        for frase in re.split(r"(?<=[.!?]) +(?=[A-ZÁÉÍÓÚÑ¿¡])", linea.strip()):
            salida.append(envolver(frase))
    return "\n".join(salida)


def pista(numero, texto):
    return envolver(texto, f"Pista {numero}: ", "         ")
