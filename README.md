# Aprender C jugando

Un juego de terminal para aprender C y el manejo de la consola desde cero, en
español. Son 168 niveles muy graduales, pensados para preparar la piscina de 42.
Es un proyecto personal, no oficial ni afiliado a 42.

## Cómo jugar

Necesitas Python 3 y un compilador de C (`cc`). Probado en macOS.

```sh
git clone https://github.com/evamar13/juego-aprender-c.git
cd juego-aprender-c
python3 jugar.py
```

- Cada nivel trae su lección, un ejemplo para copiar y un reto.
- Escribe tu código en otra terminal, en `entregas/<nivel>/`.
- `c` corrige, `p` da una pista, `m` muestra el mapa, `r` repasa.
- `x` es el examen: un ejercicio ya superado, desde cero y contra reloj.
- Para empezar de cero, borra `progreso.json`, `entregas/` y `examen/`.

## Qué cubre

Terminal (Shell00 y Shell01), C00 a C13, rushes, BSQ y simulacros de examen.

## Qué comprueba y qué no

Compila con `cc -Wall -Wextra -Werror`, busca funciones prohibidas, ejecuta con
AddressSanitizer y compara la salida. No es la Moulinette:

- La Norma solo se revisa en parte. Si tienes `norminette` instalada, se usa.
- No detecta fugas de memoria.
- Los enunciados están resumidos; en la piscina manda el PDF oficial.

El juego ejecuta en tu ordenador el código y los scripts que tú escribas en los
niveles, sin aislarlos.
