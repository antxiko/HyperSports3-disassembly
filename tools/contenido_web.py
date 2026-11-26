#!/usr/bin/env python3
"""El CONTENIDO de la portada: los hallazgos y los pies de la galeria.

Va aparte de make_web.py a proposito. make_web.py es el generador -la
plantilla, la maquetacion, el HTML- y no cambia de un juego al siguiente; esto
es lo unico que hay que reescribir entero en cada cartucho. Teniendolo separado
no hay que ir buscando los textos del juego anterior dentro del generador, que
es justo como se han colado los nombres equivocados otras veces.

Cada hallazgo es (titulo, html) y cada entrada de galeria
(fichero, pie en castellano, pie en ingles).

Todas las cifras de aqui estan medidas sobre este cartucho, con las
herramientas de tools/, y no copiadas de ningun otro proyecto.
"""


GALERIA = [
    ("rotulo.png",
     "La pantalla de titulo, montada paso a paso como la monta el cartucho. El "
     "rotulo grande no es una imagen guardada aparte: son tres bloques "
     "comprimidos que se descomprimen a la tabla de patrones y una tira de "
     "casillas consecutivas encima. Cotejada contra la VRAM de openMSX: cero "
     "bytes distintos en color, patrones y patrones de sprite.",
     "The title screen, built step by step the way the cartridge builds it. "
     "The big lettering is not a picture stored on its own: it is three "
     "compressed blocks decompressed into the pattern table with a strip of "
     "consecutive tiles laid over them. Checked against openMSX's VRAM: zero "
     "bytes different in colour, patterns and sprite patterns."),

    ("ciclismo.png",
     "El ciclismo, la prueba 0, en el instante en que arranca la carrera. Es "
     "la unica pantalla del cartucho que cierra a <b>cero bytes distintos en "
     "las cuatro tablas Y en los atributos de sprite</b>: los 15.104 bytes de "
     "VRAM y los 128 de sprites, identicos a los del emulador. Los dos "
     "ciclistas son cuatro casillas cada uno mas cinco sprites; el circuito no "
     "esta en la VRAM sino en dos ventanas de la RAM.",
     "Cycling, event 0, at the instant the race starts. It is the only screen "
     "in the cartridge that closes at <b>zero bytes different across all four "
     "tables AND the sprite attributes</b>: 15,104 bytes of VRAM and 128 of "
     "sprites, identical to the emulator's. Each cyclist is four tiles plus "
     "five sprites; the circuit is not in VRAM at all but in two RAM windows."),

    ("triple-salto.png",
     "El triple salto, la prueba 1, con el atleta en la salida. El marcador de "
     "arriba dice la marca del mundo -17,97 m- y la del jugador. La pista se "
     "guarda dos veces, en su sitio y corrida cuatro pixeles, y el atleta son "
     "hasta siete sprites de 16x16 cuyos patrones se descomprimen a la VRAM en "
     "cada fotograma.",
     "The triple jump, event 1, with the athlete on the mark. The scoreboard "
     "up top shows the world record -17.97 m- and the player's own. The runway "
     "is stored twice, in place and shifted four pixels, and the athlete is up "
     "to seven 16x16 sprites whose patterns are decompressed into VRAM on "
     "every single frame."),

    ("curling.png",
     "El curling, la prueba 2, recien montado. La mitad derecha del hielo no "
     "esta guardada en ninguna parte: se <b>espeja a mano</b>, bit a bit, al "
     "montar la pantalla. Los circulos de la casa se dibujan con una rutina de "
     "rectangulos con recorte, y en el arranque quedan fuera de la vista.",
     "Curling, event 2, just built. The right half of the ice is stored "
     "nowhere: it is <b>mirrored by hand</b>, bit by bit, as the screen is put "
     "together. The house rings are drawn by a clipped-rectangle routine, and "
     "at the start they fall outside the view."),

    ("pertiga.png",
     "El salto con pertiga, la prueba 3, en el primer fotograma de la "
     "carrerilla. El atleta no sale de una tabla de figuras: se compone de DOS "
     "bloques -tres piezas de 0x6E15 y las de 0x6B6A- mas el sprite de la "
     "punta y las doce casillas de la propia pertiga. Los seis sprites y sus "
     "patrones son identicos byte a byte a los del emulador.",
     "The pole vault, event 3, on the first frame of the run-up. The athlete "
     "does not come out of a figure table: he is composed from TWO blocks "
     "-three pieces from 0x6E15 and the ones at 0x6B6A- plus the sprite for "
     "the tip and the twelve tiles of the pole itself. All six sprites and "
     "their patterns are byte-for-byte identical to the emulator's."),

    ("sprites-ciclista.png",
     "Las dieciseis versiones del ciclista, dibujadas desde la ROM: dos "
     "dibujos de 16x16 y, de cada uno, <b>ocho copias corridas un pixel</b>. No "
     "estan guardadas: las genera 0x9CC7 al arrancar la prueba, rotando los "
     "bits y metiendo unos por delante para sacar de paso la mascara. Asi el "
     "ciclista se mueve al pixel siendo casillas.",
     "The sixteen versions of the cyclist, drawn from the ROM: two 16x16 "
     "drawings and, from each, <b>eight copies shifted one pixel</b>. They are "
     "not stored: 0x9CC7 generates them when the event starts, rotating the "
     "bits and feeding ones in from the left to get the mask for free. That is "
     "how a tile-based cyclist moves pixel by pixel."),

    ("sprites-triple-salto.png",
     "Las catorce figuras del atleta del triple salto, sacadas de la tabla de "
     "0x6BD9. Cada figura son de dos a siete piezas de cinco bytes -fila y "
     "columna relativas, puntero al patron y color- con un 0x80 que cierra. El "
     "patron no esta puesto de antes: se descomprime a la VRAM en el momento.",
     "The fourteen figures of the triple jump athlete, taken from the table at "
     "0x6BD9. Each figure is two to seven five-byte pieces -relative row and "
     "column, pattern pointer and colour- closed by an 0x80. The pattern is "
     "not sitting there beforehand: it is decompressed into VRAM on the "
     "spot."),

    ("sprites-pertiga.png",
     "Las ocho figuras de la tabla de 0x6E33, la del salto propiamente dicho. "
     "La carrerilla no las usa: esa se compone de otros dos bloques. Y una de "
     "ellas tiene una pieza con color 0 -transparente- fuera de la pantalla, "
     "que sigue sin explicacion.",
     "The eight figures in the table at 0x6E33, the one for the vault itself. "
     "The run-up does not use them: that one is composed from two other "
     "blocks. And one of them has a piece with colour 0 -transparent- off the "
     "screen, still unexplained."),

    ("sprites-festejo.png",
     "Las seis figuras del festejo de 0x6D5C, las que salen cuando el salto "
     "vale. Son las unicas del atleta que no se dibujan durante la prueba.",
     "The six celebration figures at 0x6D5C, the ones that come out when the "
     "jump counts. They are the only athlete figures never drawn during the "
     "event itself."),

    ("fuente.png",
     "La fuente del cartucho, dibujada desde sus patrones. No es ASCII: el "
     "0x00 es el espacio, los digitos van del 0x10 al 0x19 y las letras "
     "arrancan en el 0x21. Por eso los rotulos del juego se leen como una "
     "sarta de bytes raros hasta que se traducen.",
     "The cartridge's font, drawn from its own patterns. It is not ASCII: 0x00 "
     "is the space, the digits run from 0x10 to 0x19 and the letters start at "
     "0x21. That is why the game's labels read as a string of odd bytes until "
     "you translate them."),
]

NOMBRE = 'Hyper Sports 3'

ANIO = 1985

REPOSITORIO = 'https://github.com/antxiko/HyperSports3-disassembly'
CODIGO = 14410
COMENTARIOS = 2529
DATOS = 18358
DENSIDAD = '34,5'
DENSIDAD_EN = '34.5'
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
INSTRUCCIONES = 7328
RUTINAS = 931

EDITOR = 'Konami'

PORTADA = {
    'es': dict(
        titulo='Hyper Sports 3 - desensamblado comentado',
        claim='Cuatro pruebas y cuatro maneras distintas de mover la pantalla: un circuito que <b>no esta en la VRAM</b> sino en dos ventanas de la RAM, una pista guardada dos veces para moverse medio tile cada vez, medio campo de hielo <b>espejado a mano</b> y un ciclista que no es un sprite sino cuatro casillas con ocho copias corridas un pixel. Y una demostracion que no la juega nadie: esta grabada.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'Cartucho <b>RC-733</b>, 32 KB', 'MSX1 - <b>paginas 1 y 2</b>', 'Volcado <b>247a1476...</b>'],
        h_num='El cartucho en cifras',
        cifras=[('100 %', 'del binario explicado'), ('931', 'rutinas con nombre'), ('34,5 %', 'del listado comentado'), ('14.410', 'bytes de codigo'), ('18.358', 'bytes de datos'), ('0', 'bytes sin identificar')],
        pie_leg='Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor, el motor de figuras y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: las cinco pantallas dan cero diferencias en color, patrones y patrones de sprite. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.',
    ),
    'en': dict(
        titulo='Hyper Sports 3 - a commented disassembly',
        claim='Four events and four different ways of moving the screen: a circuit that is <b>not in VRAM</b> but in two RAM windows, a runway stored twice so it can move half a tile at a time, half a sheet of ice <b>mirrored by hand</b>, and a cyclist who is not a sprite but four tiles with eight one-pixel-shifted copies. Plus a demo nobody plays: it is a recording.',
        ficha=['Konami - <b>(c) Konami 1985</b>', 'An <b>RC-733</b> 32 KB cartridge', 'MSX1 - <b>pages 1 and 2</b>', 'Dump <b>247a1476...</b>'],
        h_num='The cartridge in numbers',
        cifras=[('100%', 'of the binary explained'), ('931', 'named routines'), ('34.5%', 'of the listing commented'), ('14,410', 'bytes of code'), ('18,358', 'bytes of data'), ('0', 'bytes unidentified')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor, figure engine and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: all five screens come out with zero differences in colour, patterns and sprite patterns. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>.",
    ),
}

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('931', 'rutinas con nombre'), ('34,5 %', 'del listado comentado'), ('14.410', 'bytes de codigo'), ('18.358', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentacion y preservacion: el codigo y los graficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('931', 'named routines'), ('34.5%', 'of the listing commented'), ('14,410', 'bytes of code'), ('18,358', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]
PORTADA['es']['aviso'] = '<b>Aqui no hay ninguna captura.</b> Todas las imagenes estan <b>dibujadas desde los bytes de la ROM</b>, ejecutando en Python el descompresor, el motor de figuras y el interprete de rotulos que corre el Z80, y <b>cotejadas byte a byte contra la VRAM de openMSX</b>: las cinco pantallas dan cero diferencias en color, patrones y patrones de sprite. El listado y las cifras se reproducen con <code>make</code>, y el reensamblado devuelve la ROM <b>byte a byte</b>.'
PORTADA['en']['aviso'] = "<b>Not one capture here.</b> Every picture is <b>drawn from the bytes of the ROM</b>, by running in Python the same decompressor, figure engine and label interpreter the Z80 runs, and then <b>checked byte for byte against openMSX's VRAM</b>: all five screens come out with zero differences in colour, patterns and sprite patterns. The listing and the numbers are reproducible with <code>make</code>, and reassembling gives back the ROM <b>byte for byte</b>."

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

PIE_LEGAL = {'es': '<em>Hyper Sports 3</em> lo publico Konami para MSX en 1985; su numero de catalogo es RC-733 y son 32 KB. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion, y la imagen del cartucho no se distribuye.', 'en': '<em>Hyper Sports 3</em> was published by Konami for the MSX in 1985; its catalogue number is RC-733 and it is 32 KB. All rights in the game remain with their holders. This is preservation, study and documentation work, and the cartridge image is not distributed.'}
