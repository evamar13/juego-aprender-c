"""Lecciones que se muestran antes de cada reto. Los ejemplos no son la solución."""

LECCIONES = {}

LECCIONES["t1"] = """
La TERMINAL es una ventana donde das órdenes escribiendo. Escribes una, pulsas
Enter y el ordenador responde.

  pwd                  en qué carpeta estoy
  ls -l                qué hay aquí (con detalles)
  cd nombre            entrar en una carpeta   (cd .. sube una)
  echo hola            repite 'hola' en pantalla
  echo hola > a.txt    lo guarda en el archivo a.txt, con un salto de línea
  cat a.txt            muestra lo que hay dentro

PERMISOS. En 'ls -l' verás algo como  -rw-r--r--
El primer signo es el tipo. Luego van tres grupos de tres letras:
  tú (dueño) | tu grupo | los demás
r = leer (vale 4), w = escribir (vale 2), x = ejecutar (vale 1), - = nada (0).
Cada grupo se suma: rwx = 7, rw- = 6, r-x = 5, --- = 0.

  chmod 755 a.txt      deja rwxr-xr-x
  chmod 600 a.txt      deja rw-------
"""

LECCIONES["t2"] = """
Una TUBERÍA  |  pasa lo que escribe una orden a la siguiente.

  ls | wc -l                   cuenta las líneas que da ls
  find . -name "*.txt"         busca desde aquí (.) también en subcarpetas
  find . -type d               solo carpetas  (-type f: solo archivos)
  echo "a b c" | tr -d ' '     tr -d borra ese carácter: sale abc

El * significa "cualquier cosa".

Un SCRIPT es un archivo de texto con órdenes dentro. Para crearlo, ábrelo en
el editor, escribe las órdenes y guarda. Se ejecuta con:  sh nombre.sh
"""

LECCIONES["t3"] = """
GIT guarda "fotos" de tu proyecto. En 42 entregas todo con git.

  git init ensayo          crea la carpeta 'ensayo' con git dentro
  cd ensayo
  echo hola > nota.txt
  git status               qué ha cambiado
  git add nota.txt         lo preparas para la foto
  git commit -m "nota"     haces la foto, con un mensaje
  git log                  ves las fotos hechas
"""

LECCIONES["c1"] = """
Aquí empieza C. Escribes texto en un archivo .c y el COMPILADOR (cc) lo
convierte en un programa.

EDITOR vim (el de la piscina):  vim archivo.c
  i      empezar a escribir        Esc    dejar de escribir
  :w     guardar                   :q     salir         :wq  las dos cosas
Si te agobia, usa de momento VS Code.

Prueba este programa: guárdalo como ejemplo.c
--- ejemplo.c ---
#include <unistd.h>

void	saluda(void)
{
	write(1, "hola\\n", 5);
}

int	main(void)
{
	saluda();
	return (0);
}
---
y ejecútalo con:   cc ejemplo.c && ./a.out

  #include <unistd.h>   permite usar write
  void saluda(void)     una FUNCIÓN: un trozo de código con nombre.
                        void = no devuelve nada / no recibe nada
  write(1, texto, 5)    escribe 5 caracteres; el 1 es la pantalla
  main                  por donde empieza el programa

Una función puede recibir un dato:  void f(char c)  recibe un carácter.
Un carácter suelto va entre comillas simples: 'x'.
write no quiere el carácter, sino DÓNDE está guardado. Eso se escribe &c
("la dirección de c").

IMPORTANTE: en los retos entregas solo la función, SIN main.
"""

LECCIONES["c2"] = """
Una VARIABLE es una caja con nombre. Primero se declara, luego se rellena.
Un char guarda un carácter, que por dentro es un número ('0' es 48,
'1' es 49...). Por eso se le puede sumar 1.

while repite mientras la condición sea verdad.

--- ejemplo.c ---
#include <unistd.h>

int	main(void)
{
	char	digito;

	digito = '0';
	while (digito <= '9')
	{
		write(1, &digito, 1);
		digito++;
	}
	return (0);
}
---
digito++ significa "súmale 1". Mira la tabla de caracteres con: man ascii
"""

LECCIONES["c3"] = """
if decide. else es "si no".

--- ejemplo.c ---
#include <unistd.h>

void	edad(int anos)
{
	if (anos >= 18)
		write(1, "adulto\\n", 7);
	else
		write(1, "menor\\n", 6);
}

int	main(void)
{
	edad(15);
	edad(30);
	return (0);
}
---
int es un número entero. Comparaciones:  <  >  <=  >=  ==  (igual)  !=
Ojo:  =  guarda un valor,  ==  compara.
"""

LECCIONES["c4"] = """
Un while dentro de otro: por cada vuelta del de fuera, el de dentro da todas
las suyas.

--- ejemplo.c ---
#include <unistd.h>

int	main(void)
{
	char	a;
	char	b;

	a = '0';
	while (a <= '2')
	{
		b = '0';
		while (b <= '2')
		{
			write(1, &a, 1);
			write(1, &b, 1);
			write(1, " ", 1);
			b++;
		}
		a++;
	}
	return (0);
}
---
Antes de ejecutarlo, intenta adivinar qué sale. Después cambia dónde empieza
b (prueba b = a;) y mira qué pasa.
"""

LECCIONES["c5"] = """
  47 / 10   es 4    (división entera, se tiran los decimales)
  47 % 10   es 7    (el resto)
  '0' + 7   es '7'  (de número a carácter)

RECURSIÓN: una función que se llama a sí misma con un caso más pequeño.
Necesita una condición para parar.

--- ejemplo.c ---
#include <unistd.h>

void	cuenta(int n)
{
	char	c;

	if (n > 0)
		cuenta(n - 1);
	c = '0' + n;
	write(1, &c, 1);
}

int	main(void)
{
	cuenta(5);
	return (0);
}
---
Sale 012345 aunque empiezas en 5: cada llamada espera a que termine la
siguiente antes de escribir. Úsalo con las cifras de un número.

Un int va de -2147483648 a 2147483647.
"""

LECCIONES["p1"] = """
Cada variable vive en una DIRECCIÓN de memoria, como una casa en una calle.
  &x     la dirección de x
  int *p      p es un PUNTERO: guarda la dirección de un int
  *p     "lo que hay en la casa que apunta p"

--- ejemplo.c ---
#include <stdio.h>

int	main(void)
{
	int	x;
	int	*p;

	x = 3;
	p = &x;
	printf("x vale %d\\n", x);
	*p = 7;
	printf("ahora x vale %d\\n", x);
	return (0);
}
---
Hemos cambiado x sin nombrarla. Si una función recibe un puntero, puede
cambiar variables de quien la llamó.
(printf sirve para practicar; en los retos está prohibido.)
"""

LECCIONES["p2"] = """
Con punteros puedes LEER y ESCRIBIR:
  n = *p;      copio en n lo que hay en la casa de p
  *p = *q;     copio lo de la casa de q en la casa de p

Piensa en dos vasos, uno con agua y otro con zumo. Para intercambiarlos no
puedes verter uno encima del otro: ¿qué más te haría falta?
"""

LECCIONES["p3"] = """
Una función devuelve un solo valor con return. Si quieres dos resultados,
quien llama te presta dos direcciones y tú escribes en ellas.

--- ejemplo.c ---
#include <stdio.h>

void	cuentas(int a, int b, int *suma, int *resta)
{
	*suma = a + b;
	*resta = a - b;
}

int	main(void)
{
	int	s;
	int	r;

	cuentas(10, 4, &s, &r);
	printf("%d %d\\n", s, r);
	return (0);
}
---
"""

LECCIONES["p4"] = """
Una CADENA son caracteres seguidos en memoria que acaban en '\\0' (un cero
que marca el final).   "sol"  es  's' 'o' 'l' '\\0'
char *str  apunta al primer carácter.  str[0] es 's', str[1] es 'o'.

--- ejemplo.c ---
#include <stdio.h>

int	cuenta_aes(char *str)
{
	int	i;
	int	total;

	i = 0;
	total = 0;
	while (str[i] != '\\0')
	{
		if (str[i] == 'a')
			total++;
		i++;
	}
	return (total);
}

int	main(void)
{
	printf("%d\\n", cuenta_aes("la casa"));
	return (0);
}
---
return devuelve el resultado a quien llamó.
"""

LECCIONES["p5"] = """
Un ARRAY es una fila de cajas del mismo tipo: tab[0], tab[1], tab[2]...
Con size cajas, la última es tab[size - 1]. Salirse es un error grave.

--- ejemplo.c ---
#include <stdio.h>

int	main(void)
{
	int	tab[4] = {3, 9, 2, 5};
	int	i;
	int	mayor;

	i = 1;
	mayor = tab[0];
	while (i < 4)
	{
		if (tab[i] > mayor)
			mayor = tab[i];
		i++;
	}
	printf("%d\\n", mayor);
	return (0);
}
---
Para ordenar, haz esto a mano con cartas: mira dos vecinas, si están al
revés cámbialas, y repite hasta que no haga falta ningún cambio.
(En tus entregas la Norma no deja dar valor en la misma línea que declaras.)
"""

LECCIONES["s1"] = r"""
char destino[10]; reserva 10 cajas vacías. Una función puede rellenarlas.

--- ejemplo.c ---
#include <stdio.h>

int	main(void)
{
	char	palabra[10];

	palabra[0] = 's';
	palabra[1] = 'i';
	palabra[2] = '\0';
	printf("%s\n", palabra);
	return (0);
}
---
Sin el '\0' final, printf seguiría leyendo basura.
char *f(...) significa que la función devuelve un puntero: return (dest);
Para copiar, piensa qué pasa en cada posición i de las dos cadenas.
"""

LECCIONES["s2"] = r"""
Comparar cadenas es como buscar en un diccionario: avanzas letra a letra
hasta la primera distinta. Como las letras son números, se pueden restar:
'a' - 'c' vale -2 (negativo: 'a' va antes).

  &&  significa "y"      ||  significa "o"

Algunos caracteres raros salen negativos como char. Para compararlos bien
se convierten:  (unsigned char)s1[i]

Antes de programar, hazlo en papel con "casa" y "caso", y con "sol" y "solo".
"""

LECCIONES["s3"] = r"""
Pegar una cadena detrás de otra:

  dest:  'h' 'o' '\0'  _   _   _
  src:   'l' 'a' '\0'
                  ^ aquí hay que empezar a escribir

Necesitas dos índices: uno para saber dónde escribes en dest y otro para
saber qué lees de src. Al terminar, dest tiene que ser "hola".
"""

LECCIONES["n1"] = r"""
Convertir texto en número. Una cifra: '7' - '0' vale 7.
Varias cifras: cada vez que llega una, lo anterior se multiplica por 10.

--- ejemplo.c ---
#include <stdio.h>

int	main(void)
{
	char	*texto;
	int		i;
	int		total;

	texto = "407";
	i = 0;
	total = 0;
	while (texto[i])
	{
		total = total * 10 + (texto[i] - '0');
		printf("%d\n", total);
		i++;
	}
	return (0);
}
---
while (texto[i]) es lo mismo que while (texto[i] != '\0').
El reto añade antes los espacios y los signos: tres partes, tres while.
"""

LECCIONES["n2"] = r"""
Recursión que DEVUELVE un resultado. La suma de 1 a 4 es 4 + (suma de 1 a 3).

--- ejemplo.c ---
#include <stdio.h>

int	suma_hasta(int n)
{
	if (n <= 0)
		return (0);
	return (n + suma_hasta(n - 1));
}

int	main(void)
{
	printf("%d\n", suma_hasta(4));
	return (0);
}
---
El factorial de 4 es 4 * 3 * 2 * 1. El de 0 es 1.
"""

LECCIONES["n3"] = r"""
Un número PRIMO solo se divide exactamente entre 1 y él mismo.
a % b == 0 significa que b divide a a.

--- ejemplo.c ---
#include <stdio.h>

int	main(void)
{
	int	i;

	i = 1;
	while (i <= 12)
	{
		if (12 % i == 0)
			printf("%d divide a 12\n", i);
		i++;
	}
	return (0);
}
---
Los divisores van en parejas (2 y 6, 3 y 4): por eso basta buscar hasta la
raíz cuadrada.
"""

LECCIONES["a1"] = r"""
Lo que escribes detrás de un programa le llega al main:
  argc   cuántas palabras hay (contando el nombre del programa)
  argv   las palabras: argv[0] es el programa, argv[1] la primera...
argv[1][0] es la primera letra de la primera palabra.

--- ejemplo.c ---
#include <unistd.h>

int	main(int argc, char **argv)
{
	int	i;

	i = 1;
	while (i < argc)
	{
		write(1, &argv[i][0], 1);
		i++;
	}
	write(1, "\n", 1);
	return (0);
}
---
Prueba:  cc ejemplo.c && ./a.out hola mundo
Este reto es un PROGRAMA: aquí sí escribes main.
"""

LECCIONES["m1"] = r"""
MEMORIA A MANO. Cuando no sabes el tamaño de antemano, la pides con malloc y
la devuelves con free.

--- ejemplo.c ---
#include <stdio.h>
#include <stdlib.h>

int	main(void)
{
	char	*s;
	int		i;

	s = malloc(sizeof(char) * (5 + 1));
	if (s == NULL)
		return (1);
	i = 0;
	while (i < 5)
		s[i++] = 'z';
	s[i] = '\0';
	printf("%s\n", s);
	free(s);
	return (0);
}
---
El +1 es para el '\0'. NULL significa "no apunta a nada": malloc lo devuelve
si no hay memoria.
"""

LECCIONES["m2"] = r"""
malloc también sirve para números. sizeof(int) dice cuánto ocupa cada uno.

--- ejemplo.c ---
#include <stdio.h>
#include <stdlib.h>

int	main(void)
{
	int	*cuadrados;
	int	i;

	cuadrados = malloc(sizeof(int) * 4);
	if (cuadrados == NULL)
		return (1);
	i = 0;
	while (i < 4)
	{
		cuadrados[i] = i * i;
		printf("%d\n", cuadrados[i]);
		i++;
	}
	free(cuadrados);
	return (0);
}
---
"""

LECCIONES["m3"] = r"""
char ** es un array de cadenas: cada caja guarda un puntero a una palabra.

--- ejemplo.c ---
#include <stdio.h>
#include <stdlib.h>

int	main(void)
{
	char	**lista;

	lista = malloc(sizeof(char *) * 3);
	if (lista == NULL)
		return (1);
	lista[0] = "rojo";
	lista[1] = "azul";
	lista[2] = NULL;
	printf("%s %s\n", lista[0], lista[1]);
	free(lista);
	return (0);
}
---
En split las palabras no existen aún: cada una necesita su propio malloc.
Divide el problema: ¿es separador?, ¿cuántas palabras?, copiar una palabra.
"""


from pasitos import LEC  # noqa: E402

LECCIONES.update(LEC)

import niveles  # noqa: E402,F401
from base_fases import LEC as LEC_FASES  # noqa: E402

LECCIONES.update(LEC_FASES)

from f_extra import EXTRA  # noqa: E402

for _i, _texto in EXTRA.items():
    LECCIONES[_i] = LECCIONES[_i].rstrip("\n") + "\n" + _texto
