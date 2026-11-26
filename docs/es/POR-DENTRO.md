# Por dentro

## Empezar

Para reproducir este desensamblado hace falta Python 3 (con Pillow para el
mapa general), GNU make y [Pasmo](https://pasmo.speccy.org/). La imagen del
cartucho **no viaja en este repositorio**: cada cual pone la suya.

```
hinotori.rom     131.072 bytes
sha256           d4d443c18203f1a463b4d0b356a95c5dc578e24e47e5ea596c773b63ad20fba0
```

Con el fichero en la raíz del repositorio:

```
make            # listado, verificación, coherencia y tests
```

### Qué hace cada paso

| orden | qué hace |
|---|---|
| `make comprueba` | comprueba el sha256 de la ROM |
| `make reconoce` | mide la cabecera, el mapper y la regla banco → dirección |
| `make semillas` | traza el cartucho entero y saca las entradas de cada banco |
| `make listado` | genera los dieciséis `.asm` desde el binario, las notas y las semillas |
| `make verify` | reensambla cada banco y la ROM entera, y compara los sha256 |
| `make sanity` | comprueba que no queda un solo byte sin asignar a código o a datos |
| `make test` | los tests |
| `make densidad` | cuántas instrucciones llevan comentario, rutina a rutina |
| `make imagenes` | dibuja las imágenes de la web desde la ROM |
| `make coteja` | las compara con los volcados de openMSX |
| `make web` | genera las páginas HTML y comprueba los enlaces |

`make verify` es el que decide: tiene que acabar con
`OK: la ROM entera reproducible byte a byte`.

### Dónde está cada cosa

- `src/hinotori_pNN.asm`: el listado, uno por banco. **Se genera**: no se
  edita a mano.
- `src/pNN.notes`: las etiquetas (`L`), los comentarios de línea (`C`), los
  rangos de datos (`D`) y los encabezados de rutina (`B`). Esto **sí** se
  edita. Tiene cuatro partes: la escrita a mano, la de `tools/bloques.py`
  (los datos que lee el código, recorridos con su formato), la de
  `tools/resto.py` (lo que queda, con la prueba que lo sostiene) y la de
  `tools/anota.py` (comentarios que salen de las tablas: la RAM de
  `tools/ram.py`, los campos de las fichas, las llamadas entre bancos).
- `src/semillas.txt`: las entradas de código que el trazador no encuentra
  solo (el código de las contraseñas, una vuelta metida en la pila, lo que
  corre con King Kong 2 al lado).
- `tools/`: el trazador del cartucho entero (`bancos.py`), el generador del
  listado (`mkasm.py`), los que dibujan (`hoja.py`, `mapa.py`,
  `mapa_general.py`, `titulo.py`, `figuras.py`) y las sondas de openMSX
  (`omsx_*.tcl` con sus `lanza_*.sh`).
- `docs/`: esta web, en inglés en la raíz y en castellano en `docs/es/`.

## El cartucho

**Hinotori: Hōōhen – Gaō no Bōken** (火の鳥 鳳凰編 我王の冒険), de Konami,
1987, número de catálogo **RC-747**. Es para **MSX2**: la primera cosa que
hace (`p00:4D4D`) es esperar a que el V9938 acabe una orden mirando el bit CE
del registro de estado 2, y con un MSX1 se queda ahí.

### El mapper

Son 128 KB en dieciséis bancos de 8 KB, con el mapper de Konami **sin SCC**
(Konami4): el banco 0 está fijo en `0x4000` y los otros tres se eligen
escribiendo en `0x6000`, `0x8000` y `0xA000`. `tools/reconocimiento.py` lo
mide sobre la ROM: ni una escritura a los registros del mapper con SCC
(`0x5000`, `0x7000`, `0x9000`, `0xB000`).

Como en King Kong 2, cada banco va siempre a la misma ranura, y es el resto
de dividir entre tres: los bancos 1, 4, 7, 10 y 13 en `0x6000`; los 2, 5, 8,
11 y 14 en `0x8000`; los 3, 6, 9, 12 y 15 en `0xA000`. Se ponen **de tres en
tres** con `p00:5408` (A, A+1 y A+2, con copia en `0xF0F1`–`0xF0F3`), que
tiene cinco puertas (`5420`, `5405`, `5425`, `542A`, `542F`); `p00:53E9` pone
el 1, el 2 y en `0xA000` el que diga `0xC10C` (el 3 casi siempre, el 6 o el 9
un momento), y `p00:5434` / `543D` ponen uno suelto.

| bancos | qué hay |
|---|---|
| 0 | el armazón: arranque, interrupción, estados, VDP, hoja, mapa, textos |
| 1, 2, 3 | Gao, los bichos (58 tipos), las cosas del camino, los disparos |
| 4, 5 | las listas de dibujos de cada fase y sus fuentes; las paletas |
| 6 | los sprites de Gao, la pausa, las contraseñas, el final |
| 7, 8 | los sprites de lo que sale en cada área; 18 tiras que nadie usa |
| 9 | qué sale en cada área, las 18 puertas, grabar y cargar King Kong 2 |
| 10, 11, 12 | bloques, superfilas y mapas de las 24 áreas |
| 13 | letras y el título |
| 14, 15 | el reproductor de sonido y sus 120 pistas |

### El arranque

INIT (`0x40B8`) borra la RAM, mira las otras ranuras (`p00:5DFF`), pone la
interrupción en H.TIMI (`jp 0x4048`) y se queda en `jr $`: todo el juego
corre desde la interrupción. Cada cuadro, la interrupción toca el sonido con
los bancos 14 y 15 puestos, los devuelve y llama al juego (`p00:4200`), que
reparte por el estado `0xC100`.

Si en otra ranura hay un **King Kong 2**, no arranca Hinotori: arranca King
Kong 2 con un gancho de Hinotori (ver [Hallazgos](CURIOSIDADES.html)).

### Lo que no es de nadie

La cabecera lleva, detrás del `AB` e INIT, una segunda cabecera en `0x4010`:
`'C'`, `'D'` y una lista de direcciones de la RAM de este juego (la fase en
`0xC161`, las vidas en `0xC160`…). Ningún código de este cartucho la lee: es
para otro cartucho puesto al lado. King Kong 2 lleva la suya en el mismo
sitio, y es justo lo que Hinotori busca en él.

## El código

### Cómo se ha hecho el listado

Un MegaROM no se puede trazar banco a banco: la dirección `0x8123` no dice
nada si no se sabe qué banco hay puesto. `tools/bancos.py` traza el
**cartucho entero** llevando la cuenta de las tres ranuras y de sus copias en
la RAM (`0xF0F1`–`0xF0F5` y `0xC10C`), y modela las rutinas que cambian de
banco. De ahí salen las entradas de cada banco (`src/pNN.entries`) y las
tablas del despachador (`src/pNN.nocode`). Después, `tools/z80trace.py` traza
cada banco con esas entradas y `tools/mkasm.py` escribe el listado.

Dos reglas medidas que el trazador necesita:

- el código de los bancos 1 y 2 solo salta a `0xA000` con el **banco 3**
  puesto: las tablas de los 58 tipos de bicho (`p01:6875`, `p01:6E80`) llevan
  ahí, y en los bancos 6 y 9 esas direcciones son dibujos;
- la entrada 8 de la tabla de `p01:737D` cae en medio de una instrucción del
  banco 3: ese tipo de cosa no lo pone ninguna lista, y no se sigue.

`make verify` reensambla los dieciséis bancos con Pasmo y la ROM sale **byte
a byte**. `make sanity` comprueba que no queda ni un byte sin asignar: cada
rango de datos lleva su explicación, y la mayoría la saca
`tools/bloques.py` recorriendo el formato como lo recorre la rutina que lo lee
(listas de dibujos, paletas, mapas, superfilas, bloques, pistas de sonido,
fichas de los bichos, lo de cada área, las puertas).

### El armazón (banco 0)

| dirección | qué hace |
|---|---|
| `0x40B8` | INIT: RAM a cero, otros cartuchos, gancho, `jr $` |
| `0x4048` | la interrupción: sonido (bancos 14 y 15) y un cuadro de juego |
| `0x4200` | el cuadro: teclas y reparto por el estado `0xC100` |
| `0x40AE` | el despachador: salta a la entrada A de la tabla pegada detrás del `call` |
| `0x5408` | los bancos A, A+1 y A+2 |
| `0x54CC` | las listas de dibujos a la hoja (ocho formatos) |
| `0x5900`, `0x59E5` | el mapa: superfilas, bloques y la tabla de 32 × 32 de la pantalla |
| `0x57B8` | el avance: una fila de 8 puntos más y las órdenes del mapa |
| `0x4B7A` | los 32 sprites, repartidos en dos tandas que se alternan |
| `0x4E0B`–`0x4E8B` | las órdenes HMMV, HMMM y LMMM del V9938 |
| `0x4F87`, `0x4FBE` | los textos: `[x][y]` y letras, `0xFE` otro sitio, `0xFF` acaba |
| `0x5DFF` | busca King Kong 2, Q\*bert o el Game Master en las otras ranuras |

Los estados del juego (`0xC100`): 1 el título, 2 la demostración, 4 empieza
el área, 5 jugando, 6 se pierde una vida, 9 el menú, 0x0A la pausa y las
contraseñas, 0x0C el final, 0x0D la ventana POWER UP (F2), 0x0E y 0x0F los
mapas (F4 y F5), 0x11 ITEM INFORMATION (F3).

### Los bichos y las cosas

Las fichas de los bichos son de `0x80` bytes (seis en `0xD000`); `ix+0` es
el tipo, `ix+1` el paso (cada tipo reparte por él con el despachador),
`ix+3` y `ix+5` la y y la x, `ix+0x70`–`0x73` la caja de choque. Las rutinas
comunes de `p01` (acercarse a Gao, copiar trozos de ficha, contar cuadros)
las usan todos; lo demás es propio de cada tipo, en los bancos 2 y 3.

### Las cifras

Medidas con `make sanity` y `make densidad`: todo el cartucho asignado,
código y datos, y el porcentaje de instrucciones con comentario de línea.
Los comentarios que salen de tablas (la RAM, los campos de las fichas, los
datos a los que apunta cada instrucción) los pone `tools/anota.py`; los
nombres de las rutinas que nadie había bautizado salen de lo que hacen.

## En el emulador

Todo lo que se ha comprobado jugando se ha hecho en **openMSX** con la
máquina `C-BIOS_MSX2_JP` y `-romtype Konami`, **un emulador cada vez**, con
las sondas de `tools/`. Los volcados van a `work/`, que no viaja en el
repositorio: se rehacen con estas órdenes.

| sonda | qué hace |
|---|---|
| `lanza_vuelca.sh <dir> "<segundos>" ["<espacios>"]` | vuelca VRAM, paleta, RAM y registros en esos instantes |
| `lanza_bp.sh <dir> <dirección> [vez]` | vuelca cuando el Z80 pasa por ahí |
| `lanza_guion.sh <dir> "<guion>"` | espera a la partida (estado 5) y hace un guion: teclas, texto, volcados |
| `lanza_lecturas.sh` | quién lee cada byte del cartucho (un watchpoint de lectura) |

Los tres que admiten más argumentos se los pasan a openMSX: así se pone otro
cartucho en la ranura B (`-cartb kingkong2.rom -romtype Konami`).

### Lo que se ha comprobado

| qué | cómo | resultado |
|---|---|---|
| el logotipo | `lanza_bp.sh work/logo 0x66F9` | 0 bytes distintos |
| el título | `lanza_vuelca.sh work/v4 "23"` | 0 bytes y los 16 colores |
| el menú con Q\*bert | `lanza_bp.sh work/menu_qbert 0x4735 120 "…" 120 -cartb qbert.rom` | 0 bytes |
| la hoja y la paleta | `lanza_bp.sh work/area_1 0x5D6E 1` y `2` | áreas 0 y 1: 0 dibujos y 0 colores distintos |
| el mapa en pantalla | volcado de la demostración y `work/area_1`, `area_2` | las filas de la pantalla, seguidas y en orden en el mapa (25/25, 31/31, 31/31) |
| los jefes de las salas | `lanza_guion.sh work/salaNN` con `tools/guion_salaNN.txt`, un arranque por sala (la puerta a `0xC486` y `0xC485` = `0x80`) | cada sala, su jefe entero en la VRAM; ninguna figura sin cargar |
| las contraseñas | `lanza_guion.sh` con F1, HOME, HOME, el texto y RETURN | 15 con su cambio en la RAM |
| King Kong 2 al lado | `lanza_guion.sh … -cartb kingkong2.rom` | arranca King Kong 2; F4 → SAVE MODE |

`make coteja` repite los cotejos con los volcados que haya en `work/`.

### Lo que hay que saber

- El juego tarda: el logotipo y el título salen a partir de los 15 o 20
  segundos emulados, y no siempre en el mismo instante. Por eso las sondas
  esperan a un estado de la RAM o a una dirección, no a un tiempo fijo.
- El estado 2 es la **demostración**, no la partida: jugando es el 5.
- Las fotos que hace openMSX con `screenshot` salen con un paso de retraso
  cuando va sin freno; lo que vale son los volcados.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**41** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Vampire Killer](https://antxiko.github.io/VampireKiller-disassembly/es/) | 68 | 1.051 | `lmmm` (p00:4E8B) = `copia_con_operacion` |
| [Ganbare Goemon! Karakuri Dōchū](https://antxiko.github.io/GanbareGoemon-disassembly/es/) | 55 | 878 | `lmmm` (p00:4E8B) |
| [Metal Gear](https://antxiko.github.io/MetalGear-disassembly/es/) | 54 | 886 | `lmmm` (p00:4E8B) = `copia_logica` |
| [King Kong 2: Yomigaeru Densetsu](https://antxiko.github.io/KingKong2-disassembly/es/) | 43 | 678 | `lmmm` (p00:4E8B) |
| [The Treasure of Usas](https://antxiko.github.io/TreasureOfUsas-disassembly/es/) | 41 | 682 | `lmmm` (p00:4E8B) = `copia_con_operacion` |
| [The Pro Yakyuu Gekitotsu Pennant Race](https://antxiko.github.io/PennantRace-disassembly/es/) | 36 | 501 | `lmmm` (p00:4E8B) = `copia_logica` |
| [Konami’s Game Master 2](https://antxiko.github.io/GameMaster2-disassembly/es/) | 28 | 451 | `lmmm` (p00:4E8B) = `vdp_lmmm` |
| [Gekitotsu Pennant Race 2](https://antxiko.github.io/PennantRace2-disassembly/es/) | 25 | 311 | `hmmv` (p00:4E0B) = `borra_bloque_vram` |
| [Hai no Majutsushi - Mahjong 2](https://antxiko.github.io/Majutsushi-disassembly/es/) | 20 | 204 | `rle_con_destino` (p00:4A87) = `vuelca_lista_vram` |
| [Q\*bert](https://antxiko.github.io/Qbert-disassembly/es/) | 14 | 163 | `pon_mezclador_del_canal` (p14:993D) = `pon_el_mezclador` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
