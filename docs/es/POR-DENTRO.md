# Por dentro

## Empezar

El repositorio trae el listado ya generado, pero lo que de verdad importa es
que se puede **rehacer entero desde el cartucho** y que el resultado vuelve a
ser la ROM byte a byte. Eso es lo que hace que las notas se puedan creer.

### Lo que hace falta

- **Python 3** (nada más: ni una dependencia)
- **pasmo**, el ensamblador de Z80, para la prueba del reensamblado
- **make**
- Para las comprobaciones contra la máquina, **openMSX**

### El cartucho

No viaja con el repositorio. Hay que ponerlo en la raíz como
`hypersports3.rom`, 32.768 bytes exactos:

    247a14766d3c64c88707ee0bfd1a0255182acab98006d2c2646085e00db29936

Para comprobar que es el mismo:

    make comprueba

### Rehacerlo todo

    make

Eso encadena las cuatro cosas que importan:

1. **`make listado`** traza el flujo desde los puntos de entrada declarados y
   escribe `src/hypersports3.asm`.
2. **`make verify`** lo reensambla con pasmo y compara el binario con la ROM.
   Si no salen 32.768 bytes idénticos, falla.
3. **`make sanity`** comprueba lo que el reensamblado no puede ver: que ningún
   byte declarado como datos se esté leyendo como código, que ningún punto de
   entrada caiga dentro de una zona de datos, y que **no quede un solo byte
   sin asignar**.
4. **`make test`** pasa los 33 tests del listado y de la web.

### Las cifras

    make densidad

Da las dos que se usan en toda la serie: cuántas rutinas quedan por debajo del
10 % de instrucciones comentadas, y la densidad global. Aquí son **0 de 931** y
**34,5 %**.

### Las imágenes

    make imagenes

Dibuja las pantallas desde los bytes de la ROM, ejecutando en Python el mismo
descompresor, el mismo motor de figuras y el mismo intérprete de rótulos que
corre el Z80. **No hay ni una captura de pantalla en el repositorio.**

Y para comprobar que esos dibujos son los de verdad:

    make vram

Deja correr el cartucho en openMSX, vuelca los 16 KB de VRAM en varios
instantes y `tools/coteja_vram.py` los compara **byte a byte** con lo que monta
Python. Mirar la imagen no basta; eso ya costó cuatro errores que habían pasado
el filtro del ojo.

## El cartucho

**Hyper Sports 3**, Konami, 1985. Catálogo **RC-733**. 32 KB de ROM en un
cartucho de MSX1, sin *mapper*, sin SCC y sin RAM propia.

### El mapa

    0x4000 .. 0xBFFF   los 32 KB del cartucho, páginas 1 y 2
    0xE000 .. 0xE7FF   los 2 KB de RAM de trabajo, y no usa más

La cabecera son los dieciséis bytes de `0x4000`: la firma `AB`, la dirección de
INIT (`0x405A`) y todo lo demás a cero —STATEMENT, DEVICE, TEXT y los seis
reservados—.

### Los ocho registros del VDP

El bucle de `0x4488` los escribe en orden, del 0 al 7, sacando cada valor de
una tabla. Para el juego son:

    02 E2 0E 7F 07 76 03 E4

    R2 = 0x0E -> nombres           0x3800
    R3 = 0x7F -> color             base 0x0000, máscara 0x3FF
    R4 = 0x07 -> patrones          base 0x2000
    R5 = 0x76 -> atributos sprite  0x3B00
    R6 = 0x03 -> patrones sprite   0x1800

**En SCREEN 2 los R3 y R4 no son una dirección**, son una base y una máscara.
Con estos valores la pantalla queda partida en los tres tercios de siempre,
cada uno con sus 256 patrones y sus 256 filas de color. De ahí que el cartucho
tenga una rutina (`L_4405`) que descomprime el mismo bloque en los tres a la
vez, saltando 0x0800 cada vez.

### Lo que INIT copia a la RAM

De los 2 KB de RAM de trabajo, **doce bytes** son los únicos que no arrancan a
cero. INIT los copia de `0x40CF` a `0xE053`, y son **los récords del mundo** de
las cuatro pruebas, en BCD. Están en RAM y no en ROM porque el juego los
sobrescribe en cuanto se mejoran.

### El reparto de escenas

Todo el juego lo reparten **once tablas de despacho**, y las once van pegadas
detrás de su `call L_4050`:

    pop hl / add a,a / call L_4046 / ld e,(hl) / inc hl / ld d,(hl)
    ex de,hl / jp (hl)

El `pop hl` recupera su propia dirección de retorno, o sea el principio de la
tabla. Es el despachador que comparten los cartuchos de esta familia de
Konami.

La cuenta de entradas de cada tabla no se estima: la fija el encaje de que
ninguna entrada puede apuntar dentro de la propia tabla. Las once están en
`src/hypersports3.entries` con su aritmética al byte. La más larga es la de
`0xA934`, con trece entradas; la más alta la de `0x4109`, con nueve, que es la
que reparte el logotipo, el título, las pruebas y el final.

### El sonido

El reproductor entero vive entre `0x4AD2` y `0x4DA2`, y sus datos justo detrás.
La puerta es `L_4ADD`: se le pasa en A el número de sonido. La tabla de pistas
**acaba exactamente en su entrada más baja**, `0x4E1C`, que es lo que fija su
longitud sin tener que suponerla.

La tabla de periodos tiene **doce valores, no diez**, y los dos últimos están
escondidos dentro de la tabla de punteros que viene detrás. Los doce caen a
menos de uno del semitono exacto: es una octava cromática.

### La marca oculta de Konami

Los últimos dieciséis bytes —`0xBFF0` a `0xBFFF`— llevan el título del juego en
**katakana y del revés**: ハイパースポーツ3, su longitud (0x0D), el **0x33** del
RC-733 y un 0xAA que cierra. **No lo lee nadie**: no hay una sola instrucción
del cartucho que apunte ahí.

La marca la descubrió **Manuel Pazos**, y está en muchos de los cartuchos de
Konami de estos años.

### Créditos

No hay ninguno. Ni iniciales, ni nombres, ni fechas de compilación en ninguna
parte de los 32 KB. Lo único que firma es la marca oculta, y firma la casa, no
a las personas.

## El código

**14.410 bytes de código y 18.358 de datos**, que suman los 32.768 del
cartucho. Ni uno sin asignar. **931 rutinas con nombre** y **34,5 %** del
listado comentado, con **cero rutinas por debajo del 10 %**.

Que haya más datos que código dice bastante: esto es un cartucho de gráficos
comprimidos con un motor pequeño encima.

### La máquina de escenas

El juego entero es un contador y once tablas. `(0xE003)` reparte la escena
grande —logotipo, título, prueba, final— y cada prueba lleva su propia
subescena en su propia variable: el salto en `0xE09E`, el ciclismo en `0xE120`
y el curling en `0xE230`.

`(0xE06A)` lleva en los dos bits de abajo **la prueba** y en los de arriba **la
vuelta**, o sea cuántas veces se han dado ya las cuatro. Con eso el cartucho
sube la exigencia sin tener una tabla por prueba: `L_5443` saca la vuelta, la
recorta a siete y con ella indexa la tabla que le pasen.

### Cuatro descompresores, no uno

El formato RLE es siempre el mismo —un byte de mandato, el bit 7 distingue
copiar de repetir, el 0 cierra— pero el cartucho tiene cuatro puertas distintas
según a dónde vaya:

- `L_4442` / `L_4448`, a la VRAM, con el destino en la cabecera del bloque o
  dado aparte
- `L_4405`, **el mismo bloque en los tres tercios** de la pantalla, saltando
  0x0800 cada vez
- `L_74B1` / `L_74B5`, a la **RAM**: el ciclismo, el salto y el curling
  trabajan el dibujo en RAM antes de subirlo
- `L_69AF`, el que lleva dentro el motor de figuras, que escribe seguido por el
  puerto de datos sin cabecera de destino

### Dos intérpretes de rótulos

`L_4415` es el de siempre: `0xFE` cambia de destino con una dirección entera,
`0xFF` cierra. `L_676E` es el otro, y saca los saltos **en un solo byte**
relativo al sitio donde va. Con él caben dibujos de varias filas en muy pocos
bytes; la pértiga que el atleta lleva en la mano son doce casillas en un bloque
de quince bytes.

### El motor de figuras

`L_6992`. Un atleta no es un sprite: son de dos a siete sprites de 16x16, y
cada pieza son **cinco bytes** —fila y columna relativas, puntero al bloque de
patrón y color— con un `0x80` que cierra la figura.

Lo interesante es que el patrón **no está puesto de antes**: el bloque se
descomprime a la VRAM ahí mismo, en el momento, y los sprites lo cogen en
orden. Los 2 KB de patrones de sprite se rehacen enteros en cada fotograma, y
por eso el cartucho puede tener cientos de posturas.

Las figuras salen de cinco tablas, y **cada una acaba exactamente en su entrada
más baja**: eso es lo que fija cuántas figuras tiene cada una sin suponerlo.
Los 127 bloques de patrón a los que apuntan todas van seguidos.

Y el motor tiene dos puertas: `L_65FC`, que coge una figura de una tabla, y
`L_64E3`, que compone la figura de **dos bloques seguidos** compartiendo el
contador de patrones. La segunda es la que dibuja al atleta con la pértiga en
la mano.

### La tabla de noventa

`0x7346` son **noventa grados de seno**, un byte por grado. Que sean noventa y
no otra cosa lo dicen sus dos lectores: el segundo entra con `0x5A`, que es 90,
y `0x7346 + 90 = 0x73A0`, justo donde acaba.

### Los rectángulos con recorte

`L_AF7C` dibuja un rectángulo de la tabla de nombres teniendo en cuenta el
**desplazamiento de la pantalla**, que saca de `(0xE20D)` dividido por ocho.
Con la pista de curling en su sitio de arranque, la casa cae a la derecha del
borde y el `cp 020h / ret nc` no pinta ni una casilla: por eso la pantalla del
principio es hielo liso.

### Diez bytes que no son datos

Entre las figuras y los guiones relativos hay diez bytes que ninguna
instrucción del cartucho llama, y que **no son datos**: son una rutina. Divide
HL entre 32 sin perder por arriba, llevándose a A los tres bits que se salen.
Y eso es exactamente lo que hace a mano el reparto de la dirección de la
piedra del curling. Está ahí, entera, y nadie la usa.

## En el emulador

Las imágenes de esta web están **dibujadas desde la ROM**, no capturadas. Lo
que hace el emulador aquí es otra cosa: **decidir si esos dibujos son los de
verdad**.

### El cotejo contra la VRAM

    make vram

Lanza openMSX con el cartucho y `tools/omsx_vram.tcl`, que en varios instantes
vuelca **los 16 KB de VRAM enteros**, los ocho registros del VDP y los 2 KB de
RAM de trabajo. Después:

    python3 tools/coteja_vram.py hypersports3.rom 0x4000 work/omsx

compara byte a byte lo que monta Python con lo que el VDP tiene de verdad, y lo
hace por tablas, porque no todas dicen lo mismo:

| tabla | dirección | qué es |
|---|---|---|
| color | `0x0000`–`0x17FF` | los ocho bytes de color de cada *tile* |
| patrones de sprite | `0x1800`–`0x1FFF` | los dibujos de los sprites |
| patrones | `0x2000`–`0x37FF` | los dibujos de los *tiles* |
| nombres | `0x3800`–`0x3AFF` | qué *tile* va en cada casilla |

Las tres primeras son **estáticas**: se montan una vez y no se tocan hasta que
cambia la pantalla, así que tienen que salir a cero. La tabla de nombres sí se
mueve —el atleta, los marcadores, los rótulos que parpadean—, y ahí lo que se
mira es cuántas casillas bailan y si son las que deben.

### Cómo está

| pantalla | color | patr. sprite | patrones | nombres |
|---|---|---|---|---|
| título | 0 | 0 | 0 | 14 |
| ciclismo | **0** | **0** | **0** | **0** |
| triple salto | 0 | 77 | 0 | 0 |
| curling | 0 | 0 | 0 | 34 |
| pértiga | 0 | 0 | 0 | 0 |

El **ciclismo cierra a cero en las cuatro tablas y además en los 128 bytes de
atributos de sprite**: 15.104 bytes de VRAM idénticos a los del emulador.

Los 14 del título son el cursor parpadeando y los 34 del curling son el TEMP y
el marcador, que se escriben después del montaje. Los 77 del triple salto y los
patrones de sprite de la pértiga son **la postura del atleta**: el volcado del
montaje todavía no lo tiene dibujado, y el fotograma en que sí lo dibuja tiene
la pista ya desplazada. Contra ese fotograma, la pértiga sale a **cero de 2.048
bytes de patrón** y con los seis sprites idénticos.

### No hace falta jugar

La demostración pasa sola por las cuatro pruebas, pero hay que esperar. El
truco es más rápido: la escena 4 es `call limpia_la_pantalla / call
monta_la_prueba`, y `monta_la_prueba` lee la prueba de `(0xE06A)` en `0x53CB`.
Un punto de ruptura entre las dos que escriba ahí el número de prueba deja al
cartucho montando y **jugando** esa prueba. No es una pantalla congelada.

    echo 2 > work/prueba.txt      # 0 ciclismo, 1 triple salto, 2 curling, 3 pértiga
    make vram

Y sale mejor que jugando: así la prueba hereda la VRAM del título, que es
exactamente lo que hereda en la máquina de verdad. Entre pantalla y pantalla el
cartucho **no borra los patrones ni el color** —solo esconde los sprites y
borra la tabla de nombres—, así que lo de debajo sigue ahí. Montar una prueba
desde cero mete cientos de bytes de diferencia que no son un error de lectura
sino la herencia que falta.

### Y el trazado de las llamadas de dibujo

    "openmsx" -machine Philips_VG_8020 -cart hypersports3.rom -script tools/omsx_montaje.tcl

Pone un punto de ruptura en **cada** rutina de dibujo del cartucho y apunta, en
orden y con sus argumentos, todas las llamadas que caen dentro de la ventana
del montaje. Ejecutando esa lista en Python sobre la herencia volcada, la
pantalla sale idéntica al emulador. Es lo que separa «falta un bloque» de «el
formato está mal leído» sin mirar un solo byte a ojo.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**54** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Yie Ar Kung-Fu II](https://antxiko.github.io/YieArKungFu2-disassembly/es/) | 25 | 284 | `teclado_del_jugador_1` (0x44D4) = `lee_las_filas_7_y_8_del_teclado` |
| [The Goonies](https://antxiko.github.io/Goonies-disassembly/es/) | 24 | 294 | `descomprime_a_vram` (0x4442) = `guion_rle` |
| [Knightmare](https://antxiko.github.io/Knightmare-disassembly/es/) | 24 | 256 | `manejador_de_interrupcion` (0x4019) = `cada_cuadro` |
| [Konami’s Soccer](https://antxiko.github.io/KonamisSoccer-disassembly/es/) | 23 | 232 | `pinta_guion_de_tiles` (0x4415) = `escribe_un_rotulo` |
| [Konami's Ping Pong](https://antxiko.github.io/KonamisPingPong-disassembly/es/) | 21 | 243 | `teclado_del_jugador_1` (0x44D4) = `lee_teclado_1` |
| [Pippols](https://antxiko.github.io/Pippols-disassembly/es/) | 20 | 229 | `mandato_de_pista_larga` (0x4D13) = `PISTA_MANDOS` |
| [Hyper Rally](https://antxiko.github.io/HyperRally-disassembly/es/) | 19 | 191 | `manejador_de_interrupcion` (0x4019) = `INT` |
| [Nemesis / Gradius](https://antxiko.github.io/Nemesis-disassembly/es/) | 19 | 207 | `descomprime_a_vram` (0x4442) = `descomprime_con_destino` |
| [Road Fighter](https://antxiko.github.io/RoadFighter-disassembly/es/) | 19 | 215 | `descomprime_a_vram` (0x4442) = `descomprime_con_destino_dentro` |
| [King's Valley](https://antxiko.github.io/KingsValley-disassembly/es/) | 17 | 237 | `mandato_de_pista_larga` (0x4D13) = `procesa_comando_de_control` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
