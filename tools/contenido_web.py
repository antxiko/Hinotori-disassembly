#!/usr/bin/env python3
"""EL CONTENIDO de la web de este cartucho: lo unico que es de este juego.

md2html.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui. Asi no se puede colar el texto de otro
cartucho al copiar la maquinaria.

Todas las cifras de aqui estan medidas sobre este cartucho, con las
herramientas de tools/: CODIGO y DATOS los imprime tools/presupuesto.py
(make sanity) y RUTINAS, INSTRUCCIONES y COMENTARIOS son la suma de los
bancos con codigo en tools/densidad.py (make densidad). Un test lo comprueba.
"""

NOMBRE = "Hinotori"
CATALOGO = "RC-747"
ANIO = 1987
REPOSITORIO = "https://github.com/antxiko/Hinotori-disassembly"

CODIGO = 32229
DATOS = 98843
RUTINAS = 1944
INSTRUCCIONES = 15938
COMENTARIOS = 6445


def densidad(idioma):
    """El porcentaje comentado, con la coma o el punto de cada idioma."""
    d = "%.1f" % (100.0 * COMENTARIOS / INSTRUCCIONES)
    return d.replace(".", ",") if idioma == "es" else d


PIE_LEGAL = {
    "es": "<em>Hinotori: H&#333;&#333;hen &ndash; Ga&#333; no B&#333;ken</em> "
          "(<em>El p&aacute;jaro de fuego</em>) lo public&oacute; Konami para "
          "MSX2 en 1987, sobre la obra de Osamu Tezuka (&copy; Kadokawa Shoten, "
          "&copy; Tezuka Production); su n&uacute;mero de cat&aacute;logo es "
          "RC-747 y son 128 KB. Todos los derechos sobre el juego siguen siendo "
          "de sus titulares. Este trabajo es de preservaci&oacute;n, estudio y "
          "documentaci&oacute;n, y la imagen del cartucho no se distribuye.",
    "en": "<em>Hinotori: H&#333;&#333;hen &ndash; Ga&#333; no B&#333;ken</em> "
          "(<em>Firebird</em>) was published by Konami for the MSX2 in 1987, "
          "based on Osamu Tezuka's work (&copy; Kadokawa Shoten, &copy; Tezuka "
          "Production); its catalogue number is RC-747 and it is 128 KB. All "
          "rights in the game remain with their holders. This is preservation, "
          "study and documentation work, and the cartridge image is not "
          "distributed.",
}

PORTADA = {
    "es": dict(
        titulo="Hinotori - desensamblado comentado",
        claim="Seis fases que dan la vuelta por los lados y por arriba, 18 "
              "puertas que las unen, 17 contrase&ntilde;as de truco y un "
              "cartucho que, con King Kong 2 al lado, arranca King Kong 2 para "
              "grabarle la partida.",
        ficha=["Konami - <b>(c) Konami 1987</b>",
               "Cartucho <b>RC-747</b>, MegaROM de 128 KB (Konami4)",
               "<b>MSX2</b>", "Volcado <b>d4d443c1...</b>"],
        aviso="<b>Aqu&iacute; no hay ninguna captura.</b> Todas las "
              "im&aacute;genes est&aacute;n <b>dibujadas desde los bytes de la "
              "ROM</b> con las tablas del propio cartucho: el logotipo, el "
              "t&iacute;tulo, el men&uacute; secreto, las seis fases con sus "
              "salas y sus puertas, Gao, los sprites de los enemigos y los "
              "objetos. Est&aacute;n <b>cotejadas contra openMSX</b> en una "
              "m&aacute;quina MSX2: el logotipo, el t&iacute;tulo y el "
              "men&uacute;, 0 bytes distintos; la hoja de dibujos y la paleta de "
              "las &aacute;reas volcadas, 0. El listado y las cifras se "
              "reproducen con <code>make</code>, y el reensamblado devuelve la "
              "ROM <b>byte a byte</b>.",
    ),
    "en": dict(
        titulo="Hinotori - a commented disassembly",
        claim="Six stages that wrap round at the sides and at the top, 18 "
              "gates joining them, 17 cheat passwords and a cartridge that, "
              "with King Kong 2 next to it, boots King Kong 2 to save its "
              "game.",
        ficha=["Konami - <b>(c) Konami 1987</b>",
               "An <b>RC-747</b> cartridge, a 128 KB MegaROM (Konami4)",
               "<b>MSX2</b>", "Dump <b>d4d443c1...</b>"],
        aviso="<b>Not one capture here.</b> Every picture is <b>drawn from "
              "the bytes of the ROM</b> with the cartridge's own tables: the "
              "logo, the title, the secret menu, the six stages with their "
              "rooms and gates, Gao, the enemy sprites and the items. They are "
              "<b>checked against openMSX</b> on an MSX2 machine: the logo, the "
              "title and the menu, 0 bytes different; the tile sheet and the "
              "palette of the dumped areas, 0. The listing and the numbers are "
              "reproducible with <code>make</code>, and reassembling gives back "
              "the ROM <b>byte for byte</b>.",
    ),
}


# La cabecera: el rotulo del titulo, dibujado desde la ROM (tools/titulo.py)
LOGOTIPO = "rotulo.png"
GALERIA = [
    ("titulo.png",
     "El t&iacute;tulo: la hoja de las listas de <code>p04:6443</code>, "
     "<code>6458</code> y <code>6468</code> y los mapas de dibujos de "
     "<code>p13:7640</code>, <code>79A0</code>, <code>7D00</code> y "
     "<code>7D30</code>. Cotejado contra openMSX: 0 bytes distintos.",
     "The title: the sheet from the lists at <code>p04:6443</code>, "
     "<code>6458</code> and <code>6468</code> and the tile maps at "
     "<code>p13:7640</code>, <code>79A0</code>, <code>7D00</code> and "
     "<code>7D30</code>. Checked against openMSX: 0 bytes different."),
    ("mapa.png",
     "Las seis fases, cada una con sus tres columnas y su sala, y debajo el "
     "camino entre ellas. En amarillo, las puertas con su destino "
     "(<code>p09:A269</code>); en azul, por d&oacute;nde se entra a la fase.",
     "The six stages, each with its three columns and its room, and the "
     "route between them underneath. In yellow, the gates with where they "
     "lead (<code>p09:A269</code>); in blue, where you come into the stage."),
    ("fase1.png",
     "La fase 1 entera: superfilas de <code>p11:7FC0</code>, bloques de "
     "<code>p10:6000</code>, la hoja de las listas del banco 4 y la paleta de "
     "<code>p05:9E2C</code>.",
     "Stage 1 in full: superrows at <code>p11:7FC0</code>, blocks at "
     "<code>p10:6000</code>, the sheet from the bank-4 lists and the palette "
     "at <code>p05:9E2C</code>."),
    ("gao.png",
     "Gao en sus 20 poses: dos sprites de 16 &times; 16 a dos capas cada una "
     "(<code>p06:A0BB</code>), andando, saltando, lanzando y ardiendo.",
     "Gao in his 20 poses: two 16 &times; 16 sprites of two layers each "
     "(<code>p06:A0BB</code>), walking, jumping, throwing and burning."),
    ("cosas.png",
     "Los 132 sprites de las 41 cosas que las &aacute;reas cargan "
     "(<code>p07:6173</code>): enemigos, jefes a trozos y lo que lanzan. En "
     "dos tonos: el color lo pone cada bicho al moverse.",
     "The 132 sprites of the 41 sets the areas load (<code>p07:6173</code>): "
     "enemies, bosses in pieces and what they throw. In two tones: the colour "
     "is set by each enemy as it moves."),
    ("jefes.png",
     "En cada fila, una figura que no carga nadie (<code>p07:7457</code>, "
     "<code>p08:82B3</code>) y, tras un hueco, el jefe que s&iacute; cargan "
     "las salas: cinco son el mismo jefe dibujado de otra manera; las dos sin "
     "pareja no salen en el juego.",
     "On each row, a figure nothing loads (<code>p07:7457</code>, "
     "<code>p08:82B3</code>) and, after a gap, the boss the rooms do load: "
     "five are the same boss drawn another way; the two without a pair never "
     "appear in the game."),
    ("objetos.png",
     "Los 41 objetos como los pinta la ventana ITEM INFORMATION "
     "(<code>p01:7B60</code>): del 16 en adelante, un icono encima de un "
     "fondo.",
     "The 41 items as the ITEM INFORMATION window draws them "
     "(<code>p01:7B60</code>): from 16 on, an icon over a background."),
    ("menu.png",
     "El men&uacute; que sale con Q*bert o el Game Master al lado "
     "(<code>p00:5E89</code>). Cotejado: 0 bytes distintos.",
     "The menu shown with Q*bert or the Game Master next to it "
     "(<code>p00:5E89</code>). Checked: 0 bytes different."),
    ("konami.png",
     "El logotipo de Konami: letras de 1 bit de <code>p09:AB3C</code> "
     "compuestas por <code>p01:6710</code>. 0 bytes distintos.",
     "The Konami logo: 1-bit letters at <code>p09:AB3C</code> put together "
     "by <code>p01:6710</code>. 0 bytes different."),
]
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

EDITOR = 'Konami'

# La portada: las cifras y el pie tal como estaban
for _i, _c in {'es': ([('100 %', 'del binario explicado'), ('1.944', 'rutinas con nombre'), ('40,4 %', 'del listado comentado'), ('32.229', 'bytes de código'), ('98.843', 'bytes de datos'), ('0', 'bytes sin identificar')], 'El cartucho en cifras', 'Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.'), 'en': ([('100%', 'of the binary explained'), ('1,944', 'named routines'), ('40.4%', 'of the listing commented'), ('32,229', 'bytes of code'), ('98,843', 'bytes of data'), ('0', 'bytes unidentified')], 'The cartridge in numbers', 'This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.')}.items():
    PORTADA[_i]["cifras"] = _c[0]
    PORTADA[_i]["h_num"] = _c[1]
    PORTADA[_i]["pie_leg"] = _c[2]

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
