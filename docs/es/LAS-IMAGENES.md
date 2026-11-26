# Lo que el cartucho dibuja

Debajo de cada imagen esta de donde sale y que se esta viendo.

![La pantalla de titulo, montada paso a paso como la monta el cartucho. El rotulo grande no es una imagen guardada aparte: son tres bloques comprimidos que se descomprimen a la tabla de patrones y una tira de casillas consecutivas encima. Cotejada contra la VRAM de openMSX: cero bytes distintos en color, patrones y patrones de sprite.](../imagenes/rotulo.png)

*La pantalla de titulo, montada paso a paso como la monta el cartucho. El rotulo grande no es una imagen guardada aparte: son tres bloques comprimidos que se descomprimen a la tabla de patrones y una tira de casillas consecutivas encima. Cotejada contra la VRAM de openMSX: cero bytes distintos en color, patrones y patrones de sprite.*

![El ciclismo, la prueba 0, en el instante en que arranca la carrera. Es la unica pantalla del cartucho que cierra a cero bytes distintos en las cuatro tablas Y en los atributos de sprite: los 15.104 bytes de VRAM y los 128 de sprites, identicos a los del emulador. Los dos ciclistas son cuatro casillas cada uno mas cinco sprites; el circuito no esta en la VRAM sino en dos ventanas de la RAM.](../imagenes/ciclismo.png)

*El ciclismo, la prueba 0, en el instante en que arranca la carrera. Es la unica pantalla del cartucho que cierra a <b>cero bytes distintos en las cuatro tablas Y en los atributos de sprite</b>: los 15.104 bytes de VRAM y los 128 de sprites, identicos a los del emulador. Los dos ciclistas son cuatro casillas cada uno mas cinco sprites; el circuito no esta en la VRAM sino en dos ventanas de la RAM.*

![El triple salto, la prueba 1, con el atleta en la salida. El marcador de arriba dice la marca del mundo -17,97 m- y la del jugador. La pista se guarda dos veces, en su sitio y corrida cuatro pixeles, y el atleta son hasta siete sprites de 16x16 cuyos patrones se descomprimen a la VRAM en cada fotograma.](../imagenes/triple-salto.png)

*El triple salto, la prueba 1, con el atleta en la salida. El marcador de arriba dice la marca del mundo -17,97 m- y la del jugador. La pista se guarda dos veces, en su sitio y corrida cuatro pixeles, y el atleta son hasta siete sprites de 16x16 cuyos patrones se descomprimen a la VRAM en cada fotograma.*

![El curling, la prueba 2, recien montado. La mitad derecha del hielo no esta guardada en ninguna parte: se espeja a mano, bit a bit, al montar la pantalla. Los circulos de la casa se dibujan con una rutina de rectangulos con recorte, y en el arranque quedan fuera de la vista.](../imagenes/curling.png)

*El curling, la prueba 2, recien montado. La mitad derecha del hielo no esta guardada en ninguna parte: se <b>espeja a mano</b>, bit a bit, al montar la pantalla. Los circulos de la casa se dibujan con una rutina de rectangulos con recorte, y en el arranque quedan fuera de la vista.*

![El salto con pertiga, la prueba 3, en el primer fotograma de la carrerilla. El atleta no sale de una tabla de figuras: se compone de DOS bloques -tres piezas de 0x6E15 y las de 0x6B6A- mas el sprite de la punta y las doce casillas de la propia pertiga. Los seis sprites y sus patrones son identicos byte a byte a los del emulador.](../imagenes/pertiga.png)

*El salto con pertiga, la prueba 3, en el primer fotograma de la carrerilla. El atleta no sale de una tabla de figuras: se compone de DOS bloques -tres piezas de 0x6E15 y las de 0x6B6A- mas el sprite de la punta y las doce casillas de la propia pertiga. Los seis sprites y sus patrones son identicos byte a byte a los del emulador.*

![Las dieciseis versiones del ciclista, dibujadas desde la ROM: dos dibujos de 16x16 y, de cada uno, ocho copias corridas un pixel. No estan guardadas: las genera 0x9CC7 al arrancar la prueba, rotando los bits y metiendo unos por delante para sacar de paso la mascara. Asi el ciclista se mueve al pixel siendo casillas.](../imagenes/sprites-ciclista.png)

*Las dieciseis versiones del ciclista, dibujadas desde la ROM: dos dibujos de 16x16 y, de cada uno, <b>ocho copias corridas un pixel</b>. No estan guardadas: las genera 0x9CC7 al arrancar la prueba, rotando los bits y metiendo unos por delante para sacar de paso la mascara. Asi el ciclista se mueve al pixel siendo casillas.*

![Las catorce figuras del atleta del triple salto, sacadas de la tabla de 0x6BD9. Cada figura son de dos a siete piezas de cinco bytes -fila y columna relativas, puntero al patron y color- con un 0x80 que cierra. El patron no esta puesto de antes: se descomprime a la VRAM en el momento.](../imagenes/sprites-triple-salto.png)

*Las catorce figuras del atleta del triple salto, sacadas de la tabla de 0x6BD9. Cada figura son de dos a siete piezas de cinco bytes -fila y columna relativas, puntero al patron y color- con un 0x80 que cierra. El patron no esta puesto de antes: se descomprime a la VRAM en el momento.*

![Las ocho figuras de la tabla de 0x6E33, la del salto propiamente dicho. La carrerilla no las usa: esa se compone de otros dos bloques. Y una de ellas tiene una pieza con color 0 -transparente- fuera de la pantalla, que sigue sin explicacion.](../imagenes/sprites-pertiga.png)

*Las ocho figuras de la tabla de 0x6E33, la del salto propiamente dicho. La carrerilla no las usa: esa se compone de otros dos bloques. Y una de ellas tiene una pieza con color 0 -transparente- fuera de la pantalla, que sigue sin explicacion.*

![Las seis figuras del festejo de 0x6D5C, las que salen cuando el salto vale. Son las unicas del atleta que no se dibujan durante la prueba.](../imagenes/sprites-festejo.png)

*Las seis figuras del festejo de 0x6D5C, las que salen cuando el salto vale. Son las unicas del atleta que no se dibujan durante la prueba.*

![La fuente del cartucho, dibujada desde sus patrones. No es ASCII: el 0x00 es el espacio, los digitos van del 0x10 al 0x19 y las letras arrancan en el 0x21. Por eso los rotulos del juego se leen como una sarta de bytes raros hasta que se traducen.](../imagenes/fuente.png)

*La fuente del cartucho, dibujada desde sus patrones. No es ASCII: el 0x00 es el espacio, los digitos van del 0x10 al 0x19 y las letras arrancan en el 0x21. Por eso los rotulos del juego se leen como una sarta de bytes raros hasta que se traducen.*
