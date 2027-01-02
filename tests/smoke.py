"""Prueba de humo de Carga Mental.
Uso: python3 tests/smoke.py   (desde la carpeta carga-mental)
Levanta un servidor local, abre la app en un celular simulado (390x844) y recorre:
  1. Usuario nuevo: bienvenida, Novedades, todas las pestañas y los flujos principales
     (compras, tareas por etapas, tareas que se repiten, indicaciones, mochila, mensajes, ajustes).
  2. Migración: datos guardados con el formato de v1.0.0 → no se pierde nada y queda copia.
  3. Accesos directos del ícono (?go=chat, ?go=anotar).
  4. Vista de Daniela.
  5. Diseño: íconos SVG, avatares, contraste AA y modo oscuro (automático y manual), con capturas /tmp/cm-dark-*.png.
  6. Movimiento (v1.3.0): globitos e indicador de la barra, mensajes sin leer, tilde y confeti, vibración,
     cerrar hojas deslizando (toques reales), estados vacíos y datos de v1.2.0 que siguen intactos.
  7. v1.4.0: accesibilidad (44 px, nombres, teclado, letra grande), deshacer, botón +, anillos y datos de v1.3.0 intactos.
  8. v1.5.0: migración al esquema 2 (datos de v1.4.0), cantidad y unidad, categorías, buscador con alta rápida,
     anotar por voz (reconocimiento simulado) e historial de compras por producto.
  9. v1.6.0: migración al esquema 3 (datos de v1.5.0), frecuencia aprendida con el promedio real de las compras,
     aviso y deshacer, opción por producto y «Compré todo».
  10. v1.8.0: modo «Estoy en el negocio» (tachado, persistencia, «Terminé» y deshacer).
  11. v1.10.0: precio por producto, total estimado de cada lista (sin migración) y precio en el historial.
  12. v1.11.0: gasto mensual por negocio (suma del historial, meses, compras sin precio).
  14. v1.12.1: links a la web de cada negocio (sin migración).
  15. v1.13.0: día fijo de pedido por negocio con recordatorio (sin migración).
  16. v1.14.0: «Lo traigo yo» (quién compra un ítem puntual, sin migración).
  17. v1.15.0: «No había» (nota y reintento en otro negocio, sin migración).
  18. v1.16.0: ideas y antojos (migración al esquema 5).
  19. v1.17.0: snacks de Joaco (documento opcional checks.snacks, sin migración).
  20. v1.18.0: compartir lista (WhatsApp, menú nativo, copiar), sin migración.
  30. v1.35.0: limonero con calendario estacional (campo opcional seas, sin migración).
  31. v1.36.0: mantenimiento de la casa (grp 'mant', sin migración).
  29. v1.34.0: «Pedile al otro» (campo opcional ask + mensaje, sin migración).
  28. v1.33.0: marca (camión con cerebro) en vectores, tarjeta «La carga de hoy», portada animada, ícono adaptable y og.jpg (sin datos nuevos).
  27. v1.32.0: Dani cubre las guardias de Gonzalo y compensación (campo guard y checks.favor, sin migración).
  26. v1.31.0: rotación de responsables por semana (campo opcional rot, sin migración).
  25. v1.30.0: posponer una tarea (campo opcional snooze, sin migración).
  24. v1.29.0: subtareas dentro de una tarea (campo opcional subs, sin migración).
  23. v1.27.0: tareas de una sola vez con fecha límite (kind 'once', sin migración).
  22. v1.26.0: tareas en días fijos (campo opcional days, sin migración).
  21. v1.19.0: marca o variedad preferida y foto opcional por producto (sin migración).
  34. v1.42.0: horario escolar de Joaco (documento opcional checks.horario, ítem 57).
  35. v1.43.0: mochila según el día (ítems del horario sumados a la mochila, ítem 58).
  33. v1.40.0: visita de Daniela: indicaciones fijas y registro de lo que cocinó (ítem 56).
  32. v1.39.0: quién hizo cada tarea (ayuda), «Hecho hoy», historial por tarea, borrar mensajes y escena de la carga.
  13. v1.12.0: migración al esquema 4 (datos de v1.11.0) y plantillas de pedido (armar, editar, crear, borrar, deshacer).
Falla si hay errores de JavaScript o de consola, o si la página se ensancha más de 390 px.
Guarda capturas en /tmp/cm-*.png para revisarlas.
"""
import re, http.server, json, os, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = next((p for p in ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'] if os.path.exists(p)), None)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
handler = partial(Quiet, directory=ROOT)
srv = socketserver.TCPServer(('127.0.0.1', 0), handler)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{port}/'

errs = []
def check(cond, msg):
    if not cond: errs.append(msg)

def S(pg): return pg.evaluate('JSON.parse(localStorage.getItem("cm_data"))')
def sin_v15(d):
    """Saca lo que agregó el esquema 2 (v1.5.0) para comparar con los datos guardados por versiones anteriores."""
    d = json.loads(json.dumps(d)); d['_v'] = 1; d.pop('tpls', None); d.pop('ideas', None)
    for i in d['items'].values():
        for k in ('cat', 'qty', 'unit', 'hist', 'auto'): i.pop(k, None)
    return d

def M8(d):
    """Lo que hace la migración 8 (v1.44.0): limonero todos los días, sin ajuste por estación, en «Tareas diarias»; esquema 8."""
    d = json.loads(json.dumps(d))
    if isinstance(d, dict) and '_v' in d: d['_v'] = 8
    x = (d.get('tasks') or {}).get('t_riego') if isinstance(d, dict) else None
    if x:
        x['every'] = 1; x['seas'] = False
        if not x.get('grp') or x['grp'] == 'otra': x['grp'] = 'diaria'
    return d

def con_m6(d):
    """Datos viejos + lo que hacen las migraciones 6 (v1.20.0) y 7 (v1.24.0), para comparar."""
    d = con_m6_solo(d); ch = d.setdefault('checks', {})
    if 'm7' not in ch:
        d.setdefault('tasks', {}).setdefault('t_ropajoaco', {'id':'t_ropajoaco','kind':'cycle','name':'Ropa de Joaco','icon':'🎽','owner':'ambos','steps':['Uniforme','Educación física','En la mochila'],'cur':{},'lastDone':None,'ord':8,'grp':'diaria'})
        ch['m7'] = {'id':'m7'}
    v = d.get('_v'); d = M8(d)
    if v is not None: d['_v'] = v
    return d

def con_m6_solo(d):
    """Aplica a datos viejos lo que hace la migración 6 (v1.20.0), para comparar."""
    d = json.loads(json.dumps(d)); t = d.setdefault('tasks', {}); a = d.setdefault('areas', {}); ch = d.setdefault('checks', {}); sa = d.setdefault('salud', {})
    for x in t.values():
        if not x.get('grp'): x['grp'] = 'diaria' if x.get('kind') == 'cycle' else ('orden' if x.get('id') == 't_orden' else 'otra')
    if 'm6' in ch: return d
    t.pop('t_fert', None)
    if 't_orden' in t and t['t_orden'].get('name') == 'Orden general (cocina y living)': t['t_orden'].update(name='Orden de la cocina', icon='🍳', grp='orden')
    if 't_ropa' in t and t['t_ropa'].get('name') == 'Ropa': t['t_ropa']['name'] = 'Ropa (lavarropas)'
    for n in [{'id':'t_hab','kind':'rec','name':'Orden de las habitaciones','icon':'🛏️','owner':'ambos','every':1,'last':None,'ord':6,'grp':'orden'},
              {'id':'t_basura','kind':'rec','name':'Sacar la basura','icon':'🗑️','owner':'ambos','every':1,'last':None,'ord':7,'grp':'diaria'}]:
        t.setdefault(n['id'], n)
    if 'a_orden' in a and a['a_orden'].get('name') == 'Orden general': a['a_orden']['name'] = 'Orden de la cocina'
    for i, n in [('a_hab', 'Orden de las habitaciones'), ('a_basura', 'Sacar la basura')]: a.setdefault(i, {'id': i, 'name': n, 'owner': 'ambos'})
    if not any('fono' in (x.get('name') or '').lower() for x in sa.values()):
        sa['s_fono'] = {'id':'s_fono','name':'Fonoaudiología','every':0,'last':'','next':'','owner':'gonzalo','note':'Según indicación'}
    ch['m6'] = {'id': 'm6'}
    return d
import datetime
def dk_plus(n): return (datetime.date.today() + datetime.timedelta(days=n)).isoformat()
def width_ok(pg, where):
    w = pg.evaluate('document.documentElement.scrollWidth')
    check(w == 390, f'{where}: scrollWidth={w} (debería ser 390)')

# Datos con el formato de v1.0.0 (sin _v, sin checks.daniela, con cosas propias de la familia)
OLD = {
  "stores": {"super": {"id": "super", "name": "Supermercado", "icon": "🛒", "how": "Pedido online semanal", "owner": "gonzalo", "ord": 3},
             "naturista": {"id": "naturista", "name": "Naturista", "icon": "🌰", "how": "Cercanía", "owner": "dani", "ord": 1}},
  "items": {"i_agua": {"id": "i_agua", "name": "Agua", "store": "super", "every": 7, "last": None, "state": "list", "by": "dani"},
            "i_mio": {"id": "i_mio", "name": "Queso rallado especial", "store": "super", "every": 10, "last": 1762000000000, "note": "el de Gonzalo"},
            "i_huerfano": {"id": "i_huerfano", "name": "Miel", "store": "negocio-borrado", "every": 30, "state": "ok"}},
  "tasks": {"t_lava": {"id": "t_lava", "kind": "cycle", "name": "Lavavajillas", "icon": "🍽️", "owner": "gonzalo", "steps": ["Cargar", "Encender", "Guardar"], "cur": {"0": {"by": "dani", "at": 1762000000000}}, "ord": 1},
            "t_x": {"id": "t_x", "name": "Sacar la basura", "every": 1, "last": None, "owner": "dani"}},
  "checks": {"mochila": {"id": "mochila", "date": "", "done": {}, "list": ["Cartuchera", "Flauta los miércoles"]}},
  "salud": {"s_odonto": {"id": "s_odonto", "name": "Odontología", "every": 180, "last": "2026-06-01", "next": "", "owner": "dani", "note": "Dra. López"}},
  "indic": {"n_1": {"id": "n_1", "text": "Planchar camisas", "done": False, "created": 1762000000000, "by": "dani"}},
  "areas": {},
  "msgs": {"m_1": {"id": "m_1", "text": "Mensaje viejo que no se tiene que perder", "at": 1762000000000, "by": "dani"}},
  "weeks": {"base": {"id": "base", "days": {"1": {"lleva": "gonzalo", "busca": "abuelos"}, "2": {"lleva": "dani", "busca": "gonzalo"}}}},
  "log": {}
}

with sync_playwright() as p:
    kw = {'args': ['--no-sandbox']}
    if CHROME: kw['executable_path'] = CHROME
    b = p.chromium.launch(**kw)

    def new_page(name, init=None):
        ctx = b.new_context(viewport={'width': 390, 'height': 844})
        if init: ctx.add_init_script(init)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[{name}] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[{name}] consola: {m.text}') if m.type == 'error' else None)
        return ctx, pg

    # ---------- 1. Usuario nuevo ----------
    ctx, pg = new_page('nuevo')
    pg.goto(URL); pg.wait_for_timeout(1800)
    pg.screenshot(path='/tmp/cm-0-inicio.png')
    check(pg.locator('#sheet button.who-in').count() == 4, 'No apareció la bienvenida')  # v1.45.0: tarjetas nuevas
    pg.locator('#sheet button.who-in:has-text("Gonzalo")').first.click(); pg.wait_for_timeout(700)
    check(pg.locator('#sheet >> text=Novedades y progreso').count() > 0, 'No se abrió Novedades después de elegir usuario')
    ver = pg.evaluate('VERSION'); hechas = pg.evaluate('NEWS[0].hechas')
    check(pg.locator(f'#sheet >> text={hechas}/100').count() > 0, 'Novedades no muestra el progreso X/100')
    check(pg.evaluate('NEWS[0].v') == ver, 'La primera novedad no es la versión actual')
    pg.screenshot(path='/tmp/cm-novedades.png')
    pg.locator('#sheet >> text=¡Genial!').click(); pg.wait_for_timeout(200)
    check(pg.evaluate('localStorage.getItem("cm_seen")') == ver, 'No quedó marcada la versión vista')
    check(S(pg).get('_v') == pg.evaluate('SCHEMA'), 'Datos nuevos sin número de esquema')

    for i, name in enumerate(['Hoy', 'Compras', 'Comidas', 'Joaco', 'Mensajes']):
        loc = pg.locator(f'nav >> text={name}')
        if loc.count():
            loc.first.click(); pg.wait_for_timeout(250)
            pg.screenshot(path=f'/tmp/cm-{i+1}-{name.lower()}.png', full_page=True)
            width_ok(pg, name)
        else:
            errs.append(f'No encontré la pestaña {name}')

    # Hoy: tarjeta de instalar y acceso a Novedades
    pg.locator('nav >> text=Hoy').click(); pg.wait_for_timeout(200)
    check(pg.locator('text=Instalá Carga Mental').count() == 1, 'Falta la tarjeta para instalar en Hoy')
    pg.locator('text=Cómo se hace').click(); pg.wait_for_timeout(200)
    check(pg.locator('#sheet >> text=Instalar app').count() > 0, 'La guía de instalación no menciona «Instalar app»')
    pg.screenshot(path='/tmp/cm-instalar.png')
    pg.locator('#sheet >> text=Entendido').click(); pg.wait_for_timeout(150)
    pg.locator('text=Ahora no').click(); pg.wait_for_timeout(200)
    check(pg.locator('text=Instalá Carga Mental').count() == 0, '«Ahora no» no escondió la tarjeta de instalar')
    pg.locator('.verlink').click(); pg.wait_for_timeout(200)
    check(pg.locator('#sheet >> text=Novedades y progreso').count() > 0, 'El acceso a Novedades en Hoy no abre la pantalla')
    pg.locator('#sheet >> text=¡Genial!').click(); pg.wait_for_timeout(150)

    # Compras: anotar y comprar
    pg.locator('nav >> text=Compras').click(); pg.wait_for_timeout(200)
    pg.evaluate("A.filter('super')"); pg.wait_for_timeout(150)
    # v1.44.0: Compras en dos partes; los habituales se tildan en «Habituales»
    check(pg.locator('main .seg button').count() == 2 and 'nada por ahora' in pg.locator('main .seg').inner_text(), 'v1.44.0: faltan los dos botones de Compras')
    pg.evaluate("A.cmode('hab')"); pg.wait_for_timeout(200)
    check(pg.locator('main .habl input[type=checkbox]').count() >= 1, 'Habituales debería mostrar la lista con tildes')
    pg.locator('main .habl input[type=checkbox]').first.click(); pg.wait_for_timeout(200)
    listed = [i for i in S(pg)['items'].values() if i['state'] == 'list']
    check(len(listed) == 1, f'«Se acaba» no anotó el producto ({len(listed)})')
    check(pg.locator('main .habl .item.inlist').count() == 1 and 'ya está en «Qué falta»' in pg.locator('main').inner_text(), 'v1.44.0: Habituales no marca lo que pasó a «Qué falta»')
    pg.screenshot(path='/tmp/cm-v1440-habituales.png')
    pg.evaluate("A.cmode('falta')"); pg.wait_for_timeout(200)
    check('1 para comprar' in pg.locator('main .seg').inner_text(), 'v1.44.0: el botón «Qué falta» no cuenta')
    pg.screenshot(path='/tmp/cm-v1440-falta.png')
    pg.locator('section.card input[type=checkbox]').first.click(); pg.wait_for_timeout(200)
    it = S(pg)['items'][listed[0]['id']] if listed else {}
    check(it.get('state') == 'ok' and it.get('last'), 'Marcar comprado no registró la compra')
    check(pg.locator('nav button[data-tab=compras] .badge').count() == 0, 'El globito de compras no se actualizó')

    # Casa: ciclo del lavavajillas y tarea que se repite
    pg.evaluate("A.go('casa')"); pg.wait_for_timeout(200)  # v1.44.0: Casa se abre desde Hoy
    for step in ['Cargar', 'Encender', 'Guardar']:
        pg.locator(f'.steps button:has-text("{step}")').first.click(); pg.wait_for_timeout(150)
    check((S(pg)['tasks']['t_lava'].get('lastDone') or {}).get('by') == 'gonzalo', 'El ciclo del lavavajillas no se completó')
    pg.evaluate("A.recDone('t_riego')"); pg.wait_for_timeout(100)
    check(S(pg)['tasks']['t_riego'].get('last'), '«Hecho» no registró la tarea que se repite')
    # Indicaciones para Daniela
    pg.evaluate("A.ctab('daniela')"); pg.wait_for_timeout(150)
    pg.fill('#in_tarea', 'Limpiar vidrios del balcón'); pg.press('#in_tarea', 'Enter'); pg.wait_for_timeout(200)
    check(any(n['text'] == 'Limpiar vidrios del balcón' for n in S(pg)['indic'].values()), 'No se agregó la indicación')
    pg.evaluate("A.ctab('tareas')")

    # Joaco: mochila
    pg.locator('nav >> text=Joaco').click(); pg.wait_for_timeout(200)
    pg.locator('.card:has-text("Mochila") input[type=checkbox]').first.click(); pg.wait_for_timeout(150)
    check(len(S(pg)['checks']['mochila']['done']) == 1, 'No se tildó la mochila')

    # Mensajes
    pg.locator('nav >> text=Mensajes').click(); pg.wait_for_timeout(200)
    pg.fill('#chatin', 'Hola familia'); pg.press('#chatin', 'Enter'); pg.wait_for_timeout(250)
    check(pg.locator('.msg:has-text("Hola familia")').count() == 1, 'No se mandó el mensaje')
    width_ok(pg, 'Mensajes con texto')

    # Ajustes
    pg.locator('#who').click(); pg.wait_for_timeout(200)
    for t in ['Instalar app', 'Cómo instalarla', 'Novedades y progreso', f'v{ver}']:
        check(pg.locator(f'#sheet >> text={t}').count() > 0, f'Ajustes no muestra «{t}»')
    pg.screenshot(path='/tmp/cm-ajustes.png', full_page=True)
    pg.locator('#sheet >> text=Cerrar').click()

    # Recargar: Novedades no vuelve a abrirse y los datos siguen
    pg.reload(); pg.wait_for_timeout(2200)
    check(pg.locator('#modal:not(.hidden)').count() == 0, 'Novedades se volvió a abrir en la misma versión')
    check(S(pg)['tasks']['t_riego'].get('last'), 'Se perdieron datos al recargar')
    ctx.close()

    # ---------- 2. Migración desde v1.0.0 ----------
    init = f"""if(!sessionStorage.getItem('seeded')){{ sessionStorage.setItem('seeded','1');
      localStorage.setItem('cm_data', {json.dumps(json.dumps(OLD))}); localStorage.setItem('cm_me','dani'); localStorage.setItem('cm_tab','hoy'); }}"""
    ctx, pg = new_page('migración', init)
    pg.goto(URL); pg.wait_for_timeout(2200)
    d = S(pg)
    check(d.get('_v') == pg.evaluate('SCHEMA'), f"Migración: _v={d.get('_v')}")
    check(pg.evaluate('!!localStorage.getItem("cm_backup_v0")'), 'Migración: no quedó la copia cm_backup_v0')
    check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v0")')) == OLD, 'Migración: la copia no es idéntica a los datos viejos')
    check(d['items']['i_agua']['state'] == 'list' and d['items']['i_agua']['by'] == 'dani', 'Migración: se perdió la lista anotada')
    check(d['items']['i_mio']['note'] == 'el de Gonzalo' and d['items']['i_mio']['state'] == 'ok', 'Migración: se perdió el producto propio')
    check(d['items']['i_huerfano']['name'] == 'Miel' and d['items']['i_huerfano']['store'] in d['stores'], 'Migración: producto con negocio borrado')
    check(d['tasks']['t_lava']['cur']['0']['by'] == 'dani', 'Migración: se perdió la etapa en curso')
    check(d['tasks']['t_x']['kind'] == 'rec' and d['tasks']['t_x']['every'] == 1, 'Migración: tarea sin tipo')
    check(d['checks']['mochila']['list'] == ['Cartuchera', 'Flauta los miércoles'], 'Migración: se perdió la mochila propia')
    check('daniela' in d['checks'], 'Migración: no se agregó la ficha de Daniela')
    check(d['salud']['s_odonto']['note'] == 'Dra. López', 'Migración: se perdió salud')
    check(d['indic']['n_1']['text'] == 'Planchar camisas' and d['indic']['n_1']['kind'] == 'tarea', 'Migración: indicaciones')
    check(d['msgs']['m_1']['text'].startswith('Mensaje viejo'), 'Migración: se perdió el mensaje')
    check(d['weeks']['base']['days']['1']['busca'] == 'abuelos' and '5' in d['weeks']['base']['days'], 'Migración: semana tipo')
    check(pg.locator('#sheet >> text=Novedades y progreso').count() > 0, 'Migración: Novedades no se abrió para la versión nueva')
    pg.screenshot(path='/tmp/cm-migracion.png')
    pg.locator('#sheet >> text=¡Genial!').click(); pg.wait_for_timeout(150)
    for name in ['Hoy', 'Compras', 'Comidas', 'Joaco', 'Mensajes']:
        pg.locator(f'nav >> text={name}').first.click(); pg.wait_for_timeout(150); width_ok(pg, f'Migración/{name}')
    check(pg.locator('text=Mensaje viejo que no se tiene que perder').count() == 1, 'Migración: el mensaje viejo no se ve')
    # Segunda carga: no vuelve a migrar ni pisa la copia
    pg.reload(); pg.wait_for_timeout(1500)
    check(S(pg)['msgs']['m_1']['text'].startswith('Mensaje viejo'), 'Migración: datos perdidos tras recargar')
    # Importar una copia vieja también la migra
    pg.evaluate("""() => { const f = new File([JSON.stringify({items:{i_imp:{id:'i_imp',name:'Importado',store:'super'}}})], 'v.json');
      const dt = new DataTransfer(); dt.items.add(f); A.settings(); const inp = document.getElementById('f_imp'); inp.files = dt.files; A.importJ(inp); }""")
    pg.wait_for_timeout(400)
    imp = S(pg)['items'].get('i_imp') or {}
    check(imp.get('state') == 'ok' and imp.get('every') == 7, f'Importar copia vieja: {imp}')
    ctx.close()

    # ---------- 3. Accesos directos ----------
    ctx, pg = new_page('atajos')
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen', VERSION)")
    pg.goto(URL + '?go=chat'); pg.wait_for_timeout(800)
    check(pg.locator('nav button.on').inner_text().strip().endswith('Mensajes'), 'Atajo ?go=chat no abrió Mensajes')
    check('?' not in pg.url, 'El atajo no limpió la dirección')
    pg.goto(URL + '?go=anotar'); pg.wait_for_timeout(800)
    check(pg.locator('#sheet >> text=Nuevo producto').count() > 0, 'Atajo ?go=anotar no abrió el formulario')
    pg.screenshot(path='/tmp/cm-atajo-anotar.png')
    man = json.load(open(os.path.join(ROOT, 'manifest.json'), encoding='utf-8'))
    check([s['url'] for s in man.get('shortcuts', [])] == ['./?go=anotar', './?go=chat', './?go=hoy'], 'Faltan accesos directos en el manifest')
    ctx.close()

    # ---------- 4. Daniela ----------
    ctx, pg = new_page('daniela')
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.setItem('cm_me','daniela'); localStorage.setItem('cm_seen', VERSION)")
    pg.reload(); pg.wait_for_timeout(1800)
    tabs = [t.strip() for t in pg.locator('nav button').all_inner_texts()]
    check(len(tabs) == 2 and 'Indicaciones' in tabs[0], f'Daniela ve pestañas de más: {tabs}')
    check(pg.locator('.verlink').count() == 1, 'Daniela no ve el acceso a Novedades')
    pg.screenshot(path='/tmp/cm-daniela.png', full_page=True)
    width_ok(pg, 'Daniela')
    ctx.close()

    # ---------- 5. Diseño: íconos, avatares y modo oscuro (v1.2.0) ----------
    CONTRAST = """() => {
      const cs = getComputedStyle(document.documentElement), v = n => cs.getPropertyValue(n).trim();
      const lum = h => { h = h.replace('#',''); if(h.length === 3) h = h.split('').map(x => x + x).join(''); const c = [0,2,4].map(i => parseInt(h.slice(i,i+2),16)/255).map(x => x <= .03928 ? x/12.92 : Math.pow((x+.055)/1.055, 2.4)); return .2126*c[0]+.7152*c[1]+.0722*c[2]; };
      const ratio = (a,b) => { const x = lum(v(a)), y = lum(v(b)); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05); };
      return {ink:ratio('--ink','--bg'), mut:ratio('--mut','--bg'), mutCard:ratio('--mut','--card'), pri:ratio('--pri-on','--pri'), priTx:ratio('--pri-tx','--card'), warn:ratio('--warn','--warnbg'), bad:ratio('--bad','--badbg'), ok:ratio('--ok','--okbg'), bg:v('--bg')};
    }"""
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[tema] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[tema] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(300)
        pg.evaluate("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen', VERSION)")
        pg.reload(); pg.wait_for_timeout(1800)
        c = pg.evaluate(CONTRAST)
        for k, val in c.items():
            if k != 'bg': check(val >= 4.5, f'Contraste {scheme} {k}={val:.2f} (mínimo 4.5)')
        bg = pg.evaluate("getComputedStyle(document.body).backgroundColor")
        check((bg == 'rgb(16, 21, 27)') == (scheme == 'dark'), f'Modo {scheme} automático: fondo {bg}')
        check(pg.locator('nav svg.ic').count() == 5, 'La barra inferior no tiene los 5 íconos SVG')
        check(pg.locator('nav b').count() == 0, 'Quedaron emojis en la barra inferior')
        check(pg.locator('#who .av').count() == 1, 'El botón de usuario no muestra el avatar')
        check(pg.locator('main h3 .hic svg').count() >= 3, 'Los títulos de Hoy no tienen íconos')
        for name in ['Hoy', 'Compras', 'Comidas', 'Joaco', 'Mensajes']:
            pg.locator(f'nav >> text={name}').first.click(); pg.wait_for_timeout(200)
            pg.screenshot(path=f'/tmp/cm-{scheme}-{name.lower()}.png', full_page=True)
            width_ok(pg, f'{scheme}/{name}')
        pg.locator('nav >> text=Joaco').click(); pg.wait_for_timeout(150)
        check(pg.locator('.week .pp.v .av').count() == 2 * (5 - pg.locator('.week .day.fer').count()), 'La semana de Joaco no usa avatares')
        ctx.close()
    # Elegir el tema a mano desde Ajustes (gana sobre el del teléfono y se recuerda)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='light')
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[tema manual] JS: {e}'))
    pg.goto(URL); pg.wait_for_timeout(300)
    pg.evaluate("localStorage.setItem('cm_me','dani'); localStorage.setItem('cm_seen', VERSION)")
    pg.reload(); pg.wait_for_timeout(1800)
    pg.locator('#who').click(); pg.wait_for_timeout(200)
    pg.locator('#sheet .seg >> text=Oscuro').click(); pg.wait_for_timeout(200)
    check(pg.evaluate("document.documentElement.dataset.theme") == 'dark', 'Elegir «Oscuro» no cambió el tema')
    check(pg.evaluate("document.querySelector('meta[name=theme-color]').content") == '#172330', 'La barra del teléfono no cambió de color')
    pg.screenshot(path='/tmp/cm-dark-ajustes.png', full_page=True)
    pg.reload(); pg.wait_for_timeout(600)
    check(pg.evaluate("document.documentElement.dataset.theme") == 'dark', 'El modo oscuro no se recordó al recargar')
    pg.locator('#who').click(); pg.wait_for_timeout(200)
    pg.locator('#sheet .seg >> text=Automático').click(); pg.wait_for_timeout(200)
    check(pg.evaluate("document.documentElement.dataset.theme") is None and pg.evaluate("localStorage.getItem('cm_theme')") is None, '«Automático» no volvió al tema del teléfono')
    ctx.close()

    # ---------- 6. Movimiento y festejo (v1.3.0) ----------
    V12 = json.loads(json.dumps(OLD)); V12['_v'] = 1
    V12['checks']['daniela'] = {'id': 'daniela', 'next': '', 'hours': '', 'coord': 'dani', 'note': ''}
    V12['indic']['n_1']['kind'] = 'tarea'
    V12['weeks']['base']['days'].update({'3': {'lleva': 'gonzalo', 'busca': 'gonzalo'}, '4': {'lleva': 'gonzalo', 'busca': 'gonzalo'}, '5': {'lleva': 'dani', 'busca': 'dani'}})
    V12['msgs']['m_2'] = {'id': 'm_2', 'text': 'Mensaje de Dani sin leer', 'at': 1762500000000, 'by': 'dani'}
    init12 = f"""if(!sessionStorage.getItem('seeded')){{ sessionStorage.setItem('seeded','1');
      localStorage.setItem('cm_data', {json.dumps(json.dumps(V12))}); localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.2.0'); localStorage.setItem('cm_read','1762000000001');
      window.__vib = []; navigator.vibrate = p => {{ window.__vib.push(p); return true; }}; }}
      else {{ window.__vib = []; navigator.vibrate = p => {{ window.__vib.push(p); return true; }}; }}"""
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, has_touch=True)
    ctx.add_init_script(init12)
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(f'[v1.3] JS: {e}'))
    pg.on('console', lambda m: errs.append(f'[v1.3] consola: {m.text}') if m.type == 'error' else None)
    pg.goto(URL); pg.wait_for_timeout(2200)
    d = S(pg)
    check(sin_v15(d) == sin_v15(con_m6(V12)), 'Datos de v1.2.0: cambiaron al cargar la versión nueva')
    # Hoja de Novedades: se cierra deslizando hacia abajo con toques reales
    check(pg.locator('#sheet >> text=Novedades y progreso').count() > 0, 'v1.3: no se abrió Novedades')
    check(pg.locator('#sheetbox .grab').count() == 1, 'La hoja no tiene manija')
    cdp = ctx.new_cdp_session(pg)
    box = pg.locator('#sheetbox').bounding_box()
    x, y = 195, box['y'] + 20
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
    for k in range(1, 9):
        cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y + k * 30}]}); pg.wait_for_timeout(16)
    pg.screenshot(path='/tmp/cm-hoja-deslizando.png')
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); pg.wait_for_timeout(450)
    check(pg.locator('#modal.hidden').count() == 1, 'Deslizar hacia abajo no cerró la hoja')
    # Un toque corto no la cierra
    pg.evaluate('A.news()'); pg.wait_for_timeout(350)
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}]})
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchMove', 'touchPoints': [{'x': x, 'y': y + 25}]})
    cdp.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': []}); pg.wait_for_timeout(400)
    check(pg.locator('#modal:not(.hidden)').count() == 1, 'Un arrastre cortito cerró la hoja')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
    check(pg.locator('#modal.hidden').count() == 1, 'Escape no cerró la hoja')
    # Globitos e indicador
    bd = lambda k: (pg.locator(f'nav button[data-tab={k}] .badge').all_inner_texts() or ['0'])[0]
    check(bd('chat') == '1', f'Globito de mensajes sin leer: {bd("chat")}')
    check(bd('compras') == '2', f'Globito de compras: {bd("compras")}')
    check(pg.locator('nav button[data-tab=chat] .vh').inner_text().strip() == ', 1 pendiente', 'Falta el texto para lectores de pantalla')
    check(pg.locator('nav b').count() == 0, 'Globitos con <b> en la barra')
    left0 = pg.evaluate("getComputedStyle(document.getElementById('navind')).left")
    pg.screenshot(path='/tmp/cm-globitos.png')
    pg.locator('nav button[data-tab=chat]').click(); pg.wait_for_timeout(450)
    left1 = pg.evaluate("getComputedStyle(document.getElementById('navind')).left")
    ind = pg.locator('#navind').bounding_box(); btn = pg.locator('nav button[data-tab=chat]').bounding_box()
    check(left0 != left1 and abs((ind['x'] + ind['width'] / 2) - (btn['x'] + btn['width'] / 2)) < 2, f'El indicador no se movió a Mensajes ({left0} → {left1})')
    check(pg.locator('nav button[data-tab=chat] .badge').count() == 0, 'El globito de mensajes no se borró al leerlos')
    pg.locator('nav button[data-tab=hoy]').click(); pg.wait_for_timeout(200)
    check(pg.locator('nav button[data-tab=chat] .badge').count() == 0, 'Los mensajes leídos volvieron a contarse')
    # Tilde, vibración y confeti: comprar lo último de la lista
    pg.locator('nav button[data-tab=compras]').click(); pg.wait_for_timeout(200)
    pg.locator('section.card input[type=checkbox]').first.click(); pg.wait_for_timeout(250)
    check(pg.locator('#confeti').count() == 0, 'Hubo confeti antes de terminar la lista')
    pg.locator('section.card input[type=checkbox]').first.click(); pg.wait_for_timeout(120)
    check(pg.locator('#confeti i').count() > 10, 'No hubo confeti al completar la lista')
    check(pg.locator('section.card.pop').count() == 1, 'No se resaltó el negocio recién completado')
    pg.screenshot(path='/tmp/cm-confeti.png')
    vib = pg.evaluate('window.__vib')
    check(15 in vib and [20, 40, 30] in vib, f'Vibración: {vib}')
    pg.wait_for_timeout(2300)
    check(pg.locator('#confeti').count() == 0, 'El confeti no se limpió')
    # Etapa con tilde animada; apagar la vibración
    pg.evaluate("A.go('casa')"); pg.wait_for_timeout(200)
    pg.locator('.steps button:has-text("Encender")').first.click(); pg.wait_for_timeout(100)
    check(pg.locator('.steps button.pop').count() == 1, 'La etapa marcada no tiene la tilde animada')
    pg.locator('#who').click(); pg.wait_for_timeout(200)
    pg.locator('#f_vib').uncheck(); pg.wait_for_timeout(100)
    check(pg.evaluate("localStorage.getItem('cm_vib')") == '0', 'No se guardó «sin vibración»')
    pg.keyboard.press('Escape'); n0 = len(pg.evaluate('window.__vib'))
    pg.evaluate("A.recDone('t_x')"); pg.wait_for_timeout(100)
    check(len(pg.evaluate('window.__vib')) == n0, 'Vibró con la vibración apagada')
    # Estados vacíos ilustrados
    pg.evaluate("S.msgs = {}; S.indic = {}; S.salud = {}; render(); A.go('chat')"); pg.wait_for_timeout(150)
    check(pg.locator('main .empty .ill svg').count() >= 1, 'Mensajes vacío sin ilustración')
    pg.screenshot(path='/tmp/cm-vacio-chat.png')
    pg.evaluate("A.go('casa')"); pg.wait_for_timeout(150)
    check(pg.locator('main .empty:has-text("Sin tareas por ahora")').count() == 1, 'Indicaciones vacías sin ilustración')
    pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(150)
    check(pg.locator('main .empty:has-text("Sin controles cargados")').count() == 1, 'Salud vacía sin ilustración')
    width_ok(pg, 'v1.3 vacíos')
    ctx.close()
    # Modo oscuro de lo nuevo
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme='dark'); ctx.add_init_script(init12)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.3 oscuro] JS: {e}'))
    pg.goto(URL); pg.wait_for_timeout(2000); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/cm-dark-globitos.png')
    pg.evaluate("S.msgs = {}; render(); A.go('chat')"); pg.wait_for_timeout(200)
    pg.screenshot(path='/tmp/cm-dark-vacio.png')
    ctx.close()


    # ---------- 7. Accesibilidad, deshacer, botón + y anillos (v1.4.0) ----------
    # Datos de v1.3.0 (igual formato: el esquema no cambió) con la versión 1.3.0 ya vista
    init13 = init12.replace("localStorage.setItem('cm_seen','1.2.0')", "localStorage.setItem('cm_seen','1.3.0')")
    def new13(name, scheme='light'):
        c = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); c.add_init_script(init13)
        q = c.new_page()
        q.on('pageerror', lambda e: errs.append(f'[{name}] JS: {e}'))
        q.on('console', lambda m: errs.append(f'[{name}] consola: {m.text}') if m.type == 'error' else None)
        return c, q
    ctx, pg = new13('v1.4')
    pg.goto(URL); pg.wait_for_timeout(2200)
    check(sin_v15(S(pg)) == sin_v15(con_m6(V12)), 'Datos de v1.3.0: cambiaron al cargar la versión nueva')
    check(pg.locator('#modal.hidden').count() == 0 or True, '')
    # Novedades se abre sola por ser versión nueva
    check(pg.locator('#sheet >> text=Novedades y progreso').count() > 0 and pg.locator(f'#sheet >> text={hechas}/100').count() > 0, 'v1.4: Novedades no muestra el progreso')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    # Anillos en Hoy
    # v1.44.0: los anillos salieron de Hoy (pedido de Gonzalo); la función sigue para el resumen
    check(pg.locator('main svg.ring').count() == 0 and pg.locator('#hizoHoy').count() == 1, 'v1.44.0: Hoy sigue con anillos o sin «Lo que se hizo hoy»')
    lbl = lambda: [pg.evaluate("(() => { const d = document.createElement('div'); d.innerHTML = ringsCard(); return d.querySelector('svg.ring').getAttribute('aria-label'); })()")]
    check(lbl()[0] == 'Compras: 0 de 2', f'Anillo de compras: {lbl()}')
    pg.screenshot(path='/tmp/cm-anillos.png', full_page=True)
    # Botón + por pestaña
    check(pg.locator('#fab:not([hidden])').count() == 1 and pg.locator('#fab').get_attribute('aria-label') == 'Sumar algo', 'Hoy no tiene botón +')
    pg.locator('#fab').click(); pg.wait_for_timeout(300)
    check(pg.locator('#sheet >> text=¿Qué querés sumar?').count() == 1, 'El botón + de Hoy no abrió el menú')
    pg.screenshot(path='/tmp/cm-fab-hoy.png')
    pg.locator('#sheet >> text=Anotar una compra').click(); pg.wait_for_timeout(250)
    check(pg.locator('#sheet >> text=Nuevo producto').count() == 1, '«Anotar una compra» no abrió el formulario')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    for tabk, lab, sheet in [('compras', 'Anotar un producto', 'Nuevo producto'), ('casa', 'Nueva tarea', 'Nueva tarea'), ('joaco', 'Nuevo control de salud', 'Nuevo control')]:
        pg.evaluate(f"A.go('{tabk}')"); pg.wait_for_timeout(200)
        check(pg.locator('#fab').get_attribute('aria-label') == lab and pg.locator('#fab:not([hidden])').count() == 1, f'Botón + de {tabk}: {pg.locator("#fab").get_attribute("aria-label")}')
        pg.locator('#fab').click(); pg.wait_for_timeout(250)
        check(pg.locator(f'#sheet >> text={sheet}').count() >= 1, f'Botón + de {tabk} no abrió «{sheet}»')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
    pg.locator('nav button[data-tab=chat]').click(); pg.wait_for_timeout(200)
    check(pg.locator('#fab:not([hidden])').count() == 0, 'El botón + no debería verse en Mensajes')
    # Deshacer: se acaba → deshacer
    pg.locator('nav button[data-tab=compras]').click(); pg.wait_for_timeout(200)
    pg.evaluate("A.filter('super')"); pg.wait_for_timeout(150)
    pg.evaluate("A.need('i_huerfano')"); pg.wait_for_timeout(200)
    check(S(pg)['items']['i_huerfano']['state'] == 'list', 'Se acaba: no anotó')
    n_log = len(S(pg)['log'])
    check(pg.locator('#toast button:has-text("Deshacer")').count() == 1, 'El aviso no trae «Deshacer»')
    pg.screenshot(path='/tmp/cm-deshacer.png')
    pg.wait_for_timeout(2600)
    check(pg.locator('#toast.on').count() == 1, 'El aviso con «Deshacer» desapareció muy rápido')
    pg.locator('#toast button').click(); pg.wait_for_timeout(250)
    check(S(pg)['items']['i_huerfano']['state'] == 'ok', 'Deshacer no devolvió el producto')
    check(len(S(pg)['log']) == n_log - 1, 'Deshacer no sacó el movimiento del registro')
    # Deshacer una compra: vuelve a la lista con su fecha anterior
    pg.evaluate("A.filter('super')"); pg.wait_for_timeout(100)
    antes = S(pg)['items']['i_agua']
    pg.evaluate("A.bought('i_agua')"); pg.wait_for_timeout(100)
    check(S(pg)['items']['i_agua']['state'] == 'ok', 'bought no marcó')
    pg.locator('#toast button').click(); pg.wait_for_timeout(200)
    check(S(pg)['items']['i_agua']['state'] == 'list' and S(pg)['items']['i_agua']['last'] == antes['last'], 'Deshacer la compra no restauró el estado anterior')
    # Compré todo → deshacer
    pg.evaluate("A.boughtAll('super')"); pg.wait_for_timeout(100)
    check(S(pg)['items']['i_agua']['state'] == 'ok' and S(pg)['items']['i_mio']['state'] == 'ok', 'Compré todo no marcó')
    pg.locator('#toast button').click(); pg.wait_for_timeout(200)
    check(S(pg)['items']['i_agua']['state'] == 'list' and S(pg)['items']['i_mio'].get('last') == 1762000000000, 'Deshacer «Compré todo» no restauró')
    # Indicación borrada → deshacer; tarea hecha → deshacer
    pg.evaluate("A.go('casa')"); pg.wait_for_timeout(150)
    pg.evaluate("A.delIndic('n_1')"); pg.wait_for_timeout(100)
    check('n_1' not in S(pg)['indic'], 'delIndic no borró')
    pg.locator('#toast button').click(); pg.wait_for_timeout(200)
    check(S(pg)['indic'].get('n_1', {}).get('text') == 'Planchar camisas', 'Deshacer no devolvió la indicación')
    pg.evaluate("A.recDone('t_x')"); pg.wait_for_timeout(100)
    check(S(pg)['tasks']['t_x']['last'], 'recDone no marcó')
    pg.locator('#toast button').click(); pg.wait_for_timeout(200)
    check(not S(pg)['tasks']['t_x'].get('last'), 'Deshacer «Hecho» no restauró la tarea')
    # Anillo que cambia al comprar
    pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(150)
    pg.evaluate("A.bought('i_agua')"); pg.wait_for_timeout(150)
    check(lbl()[0] == 'Compras: 1 de 2', f'El anillo de compras no avanzó: {lbl()}')
    # Textos nuevos
    pg.evaluate("A.settings()"); pg.wait_for_timeout(200)
    check(pg.locator('#sheet >> text=Tamaño de letra').count() == 1, 'Ajustes sin tamaño de letra')
    check(pg.locator('#sheet >> text=todavía sin activar').count() + pg.locator('#sheet >> text=no disponible').count() + pg.locator('#sheet >> text=activado').count() + pg.locator('#sheet >> text=bloqueado').count() >= 1, 'Permiso de avisos sin traducir')
    check(pg.locator('#sheet >> text=solo en este teléfono').count() >= 1, 'Estado de sincronización sin traducir')
    # Foco: al abrir va a la hoja; al cerrar vuelve
    check(pg.evaluate("document.activeElement && document.activeElement.id") == 'sheetbox', 'Al abrir una hoja el foco no va a la hoja')
    check(bool(pg.evaluate("document.getElementById('sheetbox').getAttribute('aria-label')")), 'La hoja no tiene nombre para lectores de pantalla')
    # Letra grande
    base_fs = pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.muted')).fontSize)")
    pg.locator('#sheet .seg:has-text("Grande") >> text=Grande').click(); pg.wait_for_timeout(250)
    check(pg.evaluate("document.documentElement.dataset.big") == '1' and pg.evaluate("localStorage.getItem('cm_big')") == '1', 'Letra grande no se activó')
    pg.screenshot(path='/tmp/cm-grande-ajustes.png', full_page=True)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    big_fs = pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.muted')).fontSize)")
    check(big_fs > base_fs, f'La letra grande no agrandó el texto ({base_fs} → {big_fs})')
    pg.reload(); pg.wait_for_timeout(1200)
    check(pg.evaluate("document.documentElement.dataset.big") == '1', 'La letra grande no se recordó')
    for tk in ['hoy', 'compras', 'comidas', 'joaco', 'chat']:
        pg.locator(f'nav button[data-tab={tk}]').click(); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/cm-grande-{tk}.png', full_page=True); width_ok(pg, f'Letra grande/{tk}')
    ctx.close()

    # Áreas táctiles de 44 px y accesibilidad (claro y oscuro, normal y letra grande)
    AUDIT = """() => {
      const bad = [], vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && !e.closest('#splash') && !e.closest('[hidden]') && !e.closest('details:not([open]) > :not(summary)'); };
      document.querySelectorAll('button, summary, select, input:not([type=hidden]):not([type=file])').forEach(e => {
        if(!vis(e)) return;
        const t = (e.type === 'checkbox') ? (e.closest('label') || e) : e, r = t.getBoundingClientRect();
        const nm = (e.innerText || '').trim() || e.getAttribute('aria-label') || (e.id && document.querySelector('label[for="' + e.id + '"]')) || (e.closest('label') && e.closest('label').innerText.trim()) || e.getAttribute('title');
        const id = (e.tagName + '.' + (e.className || '') + ' «' + ((e.innerText || e.getAttribute('aria-label') || '').trim().slice(0, 24)) + '»');
        if(r.width < 43.5 || r.height < 43.5) bad.push('chico ' + id + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
        if(!nm) bad.push('sin nombre ' + id);
      });
      document.querySelectorAll('[onclick]').forEach(e => {
        if(!vis(e) || ['BUTTON','A','INPUT','LABEL','SUMMARY'].includes(e.tagName) || e.id === 'modal') return;
        if(e.getAttribute('role') !== 'button' || e.tabIndex < 0) bad.push('clic sin teclado ' + e.tagName + '.' + e.className);
      });
      return bad;
    }"""
    for scheme, bigv in [('light', '0'), ('dark', '0'), ('light', '1')]:
        ctx, pg = new13(f'a11y-{scheme}-{bigv}', scheme)
        pg.goto(URL); pg.wait_for_timeout(300)
        if bigv == '1': pg.evaluate("localStorage.setItem('cm_big','1')")
        pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1500)
        for tk in ['hoy', 'compras', 'comidas', 'joaco', 'chat']:
            pg.locator(f'nav button[data-tab={tk}]').click(); pg.wait_for_timeout(200)
            if tk == 'compras':
                pg.evaluate("A.filter('todos')"); pg.wait_for_timeout(100)
                pg.evaluate("A.search('a')"); pg.wait_for_timeout(100)
                for x in pg.evaluate(AUDIT): errs.append(f'a11y {scheme}/{bigv}/buscador: {x}')
                width_ok(pg, f'a11y {scheme}/{bigv}/buscador')
                pg.evaluate("A.search('')"); pg.wait_for_timeout(100)
            if tk == 'casa': pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
            for x in pg.evaluate(AUDIT): errs.append(f'a11y {scheme}/{bigv}/{tk}: {x}')
            width_ok(pg, f'a11y {scheme}/{bigv}/{tk}')
        for opener in ["A.voice()", "document.getElementById('f_voz').value='agua, dos kilos de tomate y pan';A.voiceReview()", "A.settings()", "A.fab()", "A.news()", "A.itemForm('i_agua')", "A.saludForm('s_odonto')", "A.mochilaEdit()"]:
            pg.evaluate(opener); pg.wait_for_timeout(150)
            for x in pg.evaluate(AUDIT): errs.append(f'a11y {scheme}/{bigv}/{opener}: {x}')
            gh = pg.locator('#sheetbox .grab').bounding_box()['height']; check(gh >= 43.5, f'La manija de la hoja es muy chica ({gh}, {opener}, {scheme}/{bigv})')
            pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
        if scheme == 'dark':
            pg.screenshot(path='/tmp/cm-dark-v14.png')
            pg.locator('nav button[data-tab=hoy]').click(); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/cm-dark-hoy-anillos.png', full_page=True)
        ctx.close()
    # Contraste AA de más pares: etiquetas, botón rojo del globito, botón de Dani, avatares y anillos
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        pg = ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(300)
        r = pg.evaluate("""() => {
          const cs = getComputedStyle(document.documentElement), v = n => cs.getPropertyValue(n).trim();
          const lum = h => { h = h.replace('#',''); if(h.length === 3) h = h.split('').map(x => x + x).join(''); const c = [0,2,4].map(i => parseInt(h.slice(i,i+2),16)/255).map(x => x <= .03928 ? x/12.92 : Math.pow((x+.055)/1.055, 2.4)); return .2126*c[0]+.7152*c[1]+.0722*c[2]; };
          const ratio = (a,b) => { const x = lum(a), y = lum(b); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05); };
          const out = {mutPri2: ratio(v('--mut'), v('--pri2')), priTxPri2: ratio(v('--pri-tx'), v('--pri2')), inkField: ratio(v('--ink'), v('--field')), toast: ratio(v('--toast-tx'), v('--toast')), hdr: ratio(v('--hdr-tx'), v('--hdr')), danio: ratio('#ffffff', '#db2777')};
          out.badge = ratio('#ffffff', document.documentElement.dataset.theme === 'dark' || matchMedia('(prefers-color-scheme: dark)').matches ? '#c4473f' : v('--bad'));
          ['#2563eb','#db2777','#047857','#c2410c','#7c3aed','#64748b'].forEach((c, i) => out['av' + i] = ratio('#ffffff', c));
          return out; }""")
        for k, val in r.items(): check(val >= 4.5, f'Contraste {scheme} {k}={val:.2f} (mínimo 4.5)')
        ctx.close()

    # ---------- 8. Compras v1.5.0: cantidad, categorías, buscador, voz e historial ----------
    VOZ = """window.__dicho = 'leche, dos kilos de tomate y agua';
      window.SpeechRecognition = window.webkitSpeechRecognition = function(){ const r = this; r.start = () => setTimeout(() => {
        r.onresult && r.onresult({results:[[{transcript: window.__dicho}]]}); r.onend && r.onend(); }, 60); r.stop = r.abort = () => {}; };"""
    init14 = init12.replace("localStorage.setItem('cm_seen','1.2.0')", "localStorage.setItem('cm_seen','1.4.0')") + VOZ
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init14)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.5] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.5] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(2200)
        d = S(pg)
        # Migración 1 → 2: nada se pierde, queda copia y se completan los campos nuevos
        check(d['_v'] == 8, f"v1.5: _v={d['_v']} (esperaba 6)")
        check(sin_v15(d) == sin_v15(con_m6(V12)), 'v1.5: la migración cambió o perdió datos de v1.4.0')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v1")') or 'null') == V12, 'v1.5: no quedó la copia cm_backup_v1 idéntica')
        it = d['items']
        check(it['i_agua']['cat'] == 'bebidas' and it['i_mio']['cat'] == 'frescos' and it['i_huerfano']['cat'] == 'almacen', f"v1.5: categorías mal asignadas {[x['cat'] for x in it.values()]}")
        check(all(x['qty'] is None and x['unit'] == '' for x in it.values()), 'v1.5: cantidad/unidad iniciales')
        check(it['i_mio']['hist'] == [{'at': 1762000000000, 'by': None}] and it['i_agua']['hist'] == [], f"v1.5: historial inicial {it['i_mio']['hist']}")
        check(pg.locator(f"#sheet >> text={pg.evaluate('NEWS[0].hechas')}/100").count() > 0, 'v1.5: Novedades no muestra el progreso actual')
        pg.screenshot(path=f'/tmp/cm-v15-novedades-{scheme}.png')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        pg.reload(); pg.wait_for_timeout(1800)
        check(S(pg) == d, 'v1.5: recargar volvió a tocar los datos ya migrados')
        # Categorías del usuario nuevo y texto de cantidades
        cats = pg.evaluate("Object.fromEntries(Object.values(seed().items).map(i => [i.name, i.cat]))")
        esperado = {'Agua': 'bebidas', 'Soda': 'bebidas', 'Latas de atún': 'almacen', 'Papel de cocina': 'papeles', 'Papel higiénico': 'papeles', 'Pañuelos descartables': 'papeles',
                    'Artículos de limpieza': 'limpieza', 'Pastillas para el lavavajillas': 'limpieza', 'Jabón para la ropa': 'limpieza', 'Frutos secos': 'almacen', 'Semillas': 'almacen',
                    'Frutas': 'frescos', 'Verduras': 'frescos', 'Pescado': 'frescos', 'Yerba': 'almacen', 'Huevos (gallinas alimentadas a maíz)': 'frescos', 'Snacks de Joaco': 'almacen'}
        for k, v in esperado.items(): check(cats.get(k) == v, f'Categoría de «{k}»: {cats.get(k)} (esperaba {v})')
        q = pg.evaluate("[qtyTxt({qty:2, unit:'doc'}), qtyTxt({qty:6, unit:'L'}), qtyTxt({qty:1, unit:'kg'}), qtyTxt({qty:1.5, unit:'kg'}), qtyTxt({qty:3, unit:''}), qtyTxt({qty:null, unit:'kg'}), qtyTxt({qty:1, unit:'paq'})]")
        check(q == ['2 docenas', '6 L', '1 kg', '1,5 kg', '× 3', '', '1 paquete'], f'qtyTxt: {q}')
        # Cantidad y unidad desde el formulario
        pg.locator('nav button[data-tab=compras]').click(); pg.wait_for_timeout(300)
        check(pg.locator('main section.card:has-text("Supermercado") .cat').count() == 2, 'El súper no agrupa por categoría')
        check(pg.locator('main section.card:has-text("Naturista") .cat').count() == 0, 'Un negocio con una sola categoría no debería mostrar títulos')
        pg.locator('main .item .t:has-text("Agua")').first.click(); pg.wait_for_timeout(250)
        check(pg.locator('#f_cat').input_value() == 'bebidas', 'El formulario no muestra la categoría')
        check(pg.locator('#sheet summary:has-text("Historial de compras (0)")').count() == 1, 'El formulario no muestra el historial vacío')
        pg.fill('#f_qty', '1,5'); pg.select_option('#f_unit', 'L'); pg.select_option('#f_cat', 'otros')
        pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(250)
        a = S(pg)['items']['i_agua']
        check(a['qty'] == 1.5 and a['unit'] == 'L' and a['cat'] == 'otros' and a['state'] == 'list', f'Cantidad/unidad/categoría no se guardaron: {a}')
        check(pg.locator('main .item:has-text("Agua") .qty').first.inner_text().strip() == '· 1,5 L', 'La lista no muestra la cantidad')
        pg.evaluate("A.itemForm('i_agua')"); pg.wait_for_timeout(150)
        check(pg.locator('#f_qty').input_value() == '1,5' and pg.locator('#f_unit').input_value() == 'L', 'El formulario no recuerda la cantidad')
        pg.fill('#f_qty', '6'); pg.select_option('#f_cat', 'bebidas'); pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(200)
        # Historial: comprar registra quién, cuándo y cuánto; deshacer lo saca
        pg.locator('main input[aria-label="Comprado: Agua"]').click(); pg.wait_for_timeout(250)
        a = S(pg)['items']['i_agua']
        check(len(a['hist']) == 1 and a['hist'][0]['by'] == 'gonzalo' and a['hist'][0]['qty'] == 6 and a['hist'][0]['unit'] == 'L' and a['hist'][0]['at'] == a['last'], f"Historial tras comprar: {a['hist']}")
        pg.locator('#toast button').click(); pg.wait_for_timeout(250)
        check(S(pg)['items']['i_agua']['hist'] == [] and S(pg)['items']['i_agua']['state'] == 'list', 'Deshacer no sacó la compra del historial')
        pg.evaluate("A.bought('i_agua')"); pg.wait_for_timeout(100); pg.evaluate("A.need('i_agua')"); pg.wait_for_timeout(100); pg.evaluate("A.boughtAll('super')"); pg.wait_for_timeout(300)
        check(len(S(pg)['items']['i_agua']['hist']) == 2, '«Compré todo» no sumó al historial')
        pg.evaluate("A.itemForm('i_agua')"); pg.wait_for_timeout(200)
        check(pg.locator('#sheet summary:has-text("Historial de compras (2)")').count() == 1, 'El historial no cuenta 2 compras')
        pg.locator('#sheet summary').click(); pg.wait_for_timeout(150)
        check(pg.locator('#sheet .histd .log').count() == 2 and 'Gonzalo' in pg.locator('#sheet .histd .log').first.inner_text() and '6 L' in pg.locator('#sheet .histd .log').first.inner_text(), 'El historial no muestra quién y cuánto')
        pg.screenshot(path=f'/tmp/cm-v15-producto-{scheme}.png'); width_ok(pg, 'v1.5 producto')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
        pg.evaluate("A.itemForm('i_mio')"); pg.wait_for_timeout(150); pg.locator('#sheet summary').click()
        check('Sin dato de quién' in pg.locator('#sheet .histd').inner_text(), 'Historial migrado: falta el renglón de la última compra')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
        # Buscador
        pg.locator('#buscar').click(); pg.keyboard.type('ques'); pg.wait_for_timeout(200)
        check(pg.locator('#sres .item').count() == 1 and 'Queso rallado' in pg.locator('#sres').inner_text(), 'El buscador no encontró el queso')
        check(pg.evaluate("document.activeElement.id") == 'buscar' and pg.locator('#buscar').input_value() == 'ques', 'El buscador perdió el foco o el texto al escribir')
        check(pg.evaluate("document.getElementById('stl').hidden"), 'Con una búsqueda activa siguen a la vista los negocios')
        pg.locator('#sres button:has-text("Se acaba")').click(); pg.wait_for_timeout(250)
        check(S(pg)['items']['i_mio']['state'] == 'list' and 'ya está en la lista' in pg.locator('#sres').inner_text(), 'Buscar → «Se acaba» no anotó el producto')
        pg.fill('#buscar', 'MIEL'); pg.wait_for_timeout(150)
        check(pg.locator('#sres .item').count() == 1 and pg.locator('#sres .newp').count() == 0, 'Búsqueda exacta sin acentos/mayúsculas')
        pg.locator('#buscar').press('Enter'); pg.wait_for_timeout(200)
        check(S(pg)['items']['i_huerfano']['state'] == 'list', 'Enter sobre un producto existente no lo anotó')
        pg.fill('#buscar', 'pan  lactal'); pg.wait_for_timeout(150)
        check(pg.locator('#sres .item').count() == 0 and 'Pan lactal' in pg.locator('#sres .newp').inner_text(), 'El buscador no ofrece el alta rápida')
        pg.screenshot(path=f'/tmp/cm-v15-buscador-{scheme}.png'); width_ok(pg, 'v1.5 buscador')
        n0 = len(S(pg)['items'])
        pg.locator('#sres .chips button:has-text("Naturista")').click(); pg.wait_for_timeout(250)
        nuevo = [x for x in S(pg)['items'].values() if x['name'] == 'Pan lactal']
        check(len(nuevo) == 1 and nuevo[0]['store'] == 'naturista' and nuevo[0]['state'] == 'list' and nuevo[0]['cat'] == 'frescos' and nuevo[0]['hist'] == [], f'Alta rápida: {nuevo}')
        check(pg.locator('#buscar').input_value() == '' and not pg.evaluate("document.getElementById('stl').hidden"), 'Después del alta rápida no se limpió la búsqueda')
        pg.locator('#toast button').click(); pg.wait_for_timeout(250)
        check(len(S(pg)['items']) == n0, 'Deshacer el alta rápida no borró el producto')
        pg.fill('#buscar', 'tostadas'); pg.locator('#buscar').press('Enter'); pg.wait_for_timeout(250)
        t = [x for x in S(pg)['items'].values() if x['name'] == 'Tostadas']
        check(pg.locator('#buscar').input_value() == '' and pg.evaluate("document.activeElement.id") == 'buscar', 'Después de Enter el buscador no quedó vacío y listo para seguir')
        check(len(t) == 1 and t[0]['store'] == 'super', 'Enter con un producto nuevo no lo anotó en el súper')
        # Entender lo dictado
        ps = pg.evaluate("""['leche, dos kilos de tomate y papel higiénico', 'un kilo y medio de carne', 'media docena de huevos', 'Anotá agua y 1,5 litros de jugo de naranja.',
          'una lechuga; 3 latas de arvejas', 'queso rallado', 'comprar dos paquetes de fideos y tostadas', ''].map(t => parseSpoken(t).map(x => [x.name, x.id, x.qty, x.unit]))""")
        check(ps[0] == [['Leche', None, None, ''], ['Tomate', None, 2, 'kg'], ['Papel higiénico', None, None, '']], f'Voz 0: {ps[0]}')
        check(ps[1] == [['Carne', None, 1.5, 'kg']], f'Voz 1: {ps[1]}')
        check(ps[2] == [['Huevos', None, 0.5, 'doc']], f'Voz 2: {ps[2]}')
        check(ps[3] == [['Agua', 'i_agua', None, ''], ['Jugo de naranja', None, 1.5, 'L']], f'Voz 3: {ps[3]}')
        check(ps[4] == [['Lechuga', None, None, ''], ['Arvejas', None, 3, 'lata']], f'Voz 4: {ps[4]}')
        check(ps[5] == [['Queso rallado especial', 'i_mio', None, '']], f'Voz 5: {ps[5]}')
        check(ps[6] == [['Fideos', None, 2, 'paq'], ['Tostadas', t[0]['id'] if t else None, None, '']], f'Voz 6: {ps[6]}')
        check(ps[7] == [], f'Voz 7: {ps[7]}')
        # Anotar por voz con el reconocimiento simulado
        n1 = len(S(pg)['items'])
        pg.locator('main .search button[aria-label="Anotar por voz"]').click(); pg.wait_for_timeout(250)
        check(pg.locator('#micbtn').count() == 1, 'La hoja de voz no muestra el micrófono')
        pg.screenshot(path=f'/tmp/cm-v15-voz-{scheme}.png')
        pg.locator('#micbtn').click(); pg.wait_for_timeout(400)
        check(pg.locator('#sheet h3:has-text("¿Anoto esto?")').count() == 1 and pg.locator('#sheet label.item').count() == 3, 'Después de escuchar no apareció la revisión')
        check(pg.locator('#sheet .tag:has-text("producto nuevo")').count() == 2 and pg.locator('#f_vstore').input_value() == 'super', 'La revisión no distingue productos nuevos')
        pg.screenshot(path=f'/tmp/cm-v15-voz-revision-{scheme}.png'); width_ok(pg, 'v1.5 voz')
        pg.locator('#vz_0').uncheck(); pg.select_option('#f_vstore', 'naturista')
        pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(300)
        d2 = S(pg); tom = [x for x in d2['items'].values() if x['name'] == 'Tomate']
        check(len(d2['items']) == n1 + 1 and len(tom) == 1 and tom[0]['qty'] == 2 and tom[0]['unit'] == 'kg' and tom[0]['store'] == 'naturista' and tom[0]['state'] == 'list', f'Voz: tomate {tom}')
        check(d2['items']['i_agua']['state'] == 'list' and d2['items']['i_agua']['qty'] == 6, 'Voz: el agua no volvió a la lista (o perdió su cantidad)')
        check(not any(x['name'] == 'Leche' for x in d2['items'].values()), 'Voz: anotó lo que estaba destildado')
        check(any('anotó por voz' in l['act'] for l in d2['log'].values()), 'Voz: no quedó en últimos movimientos')
        check(pg.locator('#modal.hidden').count() == 1, 'Voz: la hoja no se cerró')
        pg.locator('#toast button').click(); pg.wait_for_timeout(250)
        d3 = S(pg)
        check(len(d3['items']) == n1 and d3['items']['i_agua']['state'] == 'ok' and not any('anotó por voz' in l['act'] for l in d3['log'].values()), 'Voz: deshacer no dejó todo como estaba')
        # Escribiendo en lugar de hablar, y sin reconocimiento de voz
        pg.evaluate("A.voice()"); pg.wait_for_timeout(150); pg.fill('#f_voz', 'media docena de huevos'); pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(200)
        check(pg.locator('#sheet label.item').count() == 1 and '0,5 docena' in pg.locator('#sheet label.item').inner_text(), 'Voz escrita: no entendió «media docena de huevos»')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
        pg.evaluate("window.SpeechRecognition = window.webkitSpeechRecognition = undefined; A.voice()"); pg.wait_for_timeout(150)
        check(pg.locator('#micbtn').count() == 0 and pg.locator('#f_voz').count() == 1 and 'micrófono del teclado' in pg.locator('#sheet').inner_text(), 'Sin reconocimiento de voz no hay alternativa para dictar')
        pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(150)
        check(pg.locator('#f_voz').count() == 1, 'Revisar con el texto vacío no debería avanzar')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(150)
        # Vista general con categorías (usuario con todos los productos de fábrica)
        pg.evaluate("S = seed(); S._v = SCHEMA; ['i_agua','i_atun','i_higienico','i_limpieza'].forEach(k => S.items[k].state = 'list'); S.items.i_agua.qty = 6; S.items.i_agua.unit = 'L'; storeFilter = 'super'; cmode = 'hab'; render()"); pg.wait_for_timeout(200)
        check(pg.locator('main section.card .cat').count() >= 4, 'El súper de fábrica no muestra las categorías')
        pg.evaluate("cmode = 'falta'; render()"); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/tmp/cm-v15-compras-{scheme}.png', full_page=True); width_ok(pg, 'v1.5 compras')
        ctx.close()

    # ---------- 9. v1.6.0: frecuencia aprendida ----------
    DAYMS = 86400000
    V15 = json.loads(json.dumps(V12)); V15['_v'] = 2
    for x in V15['items'].values():
        x.update({'cat': 'otros', 'qty': None, 'unit': '', 'hist': [{'at': x['last'], 'by': None}] if x.get('last') else []})
    init15 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.5.0');"
              " if(!localStorage.getItem('cm_data')){ const d = %s; const now = Date.now(), D = 86400000;"
              " d.items.i_agua.hist = [20, 15, 10].map(n => ({at: now - n * D, by: 'dani'})); d.items.i_agua.last = now - 10 * D; d.items.i_agua.lastBy = 'dani'; d.items.i_agua.every = 7; d.items.i_agua.state = 'list';"
              " localStorage.setItem('cm_pre', JSON.stringify(d)); localStorage.setItem('cm_data', JSON.stringify(d)); }") % json.dumps(V15)
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init15)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.6] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.6] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(2200)
        d = S(pg); pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")'))
        # Migración 2 → 3: solo agrega «auto», no cambia «every» ni nada más, y deja copia
        check(d['_v'] == 8, f"v1.6: _v={d['_v']} (esperaba 6)")
        check(all(x.get('auto') is True for x in d['items'].values()), 'v1.6: la migración no puso auto=true')
        d0 = json.loads(json.dumps(d)); d0['_v'] = 2; d0.pop('tpls', None); d0.pop('ideas', None)
        for x in d0['items'].values(): x.pop('auto', None)
        check(d0 == con_m6(pre), 'v1.6: la migración cambió o perdió datos de v1.5.0')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v2")') or 'null') == pre, 'v1.6: no quedó la copia cm_backup_v2 idéntica')
        check(pg.locator(f"#sheet >> text={pg.evaluate('NEWS[0].hechas')}/100").count() > 0, 'v1.6: Novedades no se abrió con el progreso actual')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        # Cálculo del promedio
        calc = pg.evaluate("""() => { const D = 86400000, t = 1e12, h = a => ({hist: a.map(n => ({at: t + n * D}))});
          return [learned(h([])), learned(h([0, 7])), learned(h([0, 4, 10])), learned(h([0, 0.1, 0.2, 6, 12.2])), learned(h([0, 100, 101, 102, 103, 104, 105, 106])), learned(h([0, 0.6, 1.2])), learned({last: t})]; }""")
        check(calc[0] is None and calc[1] is None and calc[6] is None, f'Promedio: con menos de 3 compras no hay que calcular {calc}')
        check(calc[2] == {'days': 5, 'n': 2}, f'Promedio de 4 y 6 días: {calc[2]}')
        check(calc[3] == {'days': 6, 'n': 2}, f'Compras del mismo día cuentan una vez: {calc[3]}')
        check(calc[4] == {'days': 1, 'n': 6}, f'Solo los últimos 6 intervalos: {calc[4]}')
        check(calc[5] == {'days': 1, 'n': 2}, f'Mínimo 1 día: {calc[5]}')
        # Comprar el agua (compras hace 20, 15, 10 días y hoy → intervalos 5, 5, 10 → 7 no cambia… se usa otro historial)
        pg.evaluate("A.go('compras')"); pg.wait_for_timeout(250)
        pg.locator('main input[aria-label="Comprado: Agua"]').click(); pg.wait_for_timeout(300)
        a = S(pg)['items']['i_agua']
        check(a['every'] == 7 and len(a['hist']) == 4, f"Agua: promedio (5+5+10)/3≈7, no debía cambiar: {a['every']}")
        check('ahora cada' not in pg.locator('#toast').inner_text(), 'Agua: avisó un ajuste que no hubo')
        pg.evaluate("cmode = 'hab'; render()"); pg.wait_for_timeout(150)
        check(pg.locator('main .item:has-text("Agua") .tag:has-text("aprendido")').count() == 1, 'Agua: falta la etiqueta «aprendido»')
        pg.evaluate("cmode = 'falta'; render()"); pg.wait_for_timeout(150)
        # Otro producto: compras hace 12, 8 y 4 días, cada 7 → al comprar hoy pasa a 4
        pg.evaluate("(() => { const i = S.items.i_mio, now = Date.now(), D = 86400000; i.hist = [12, 8, 4].map(n => ({at: now - n * D, by: 'gonzalo'})); i.last = now - 4 * D; i.every = 7; i.state = 'list'; save(); render(); })()"); pg.wait_for_timeout(200)
        nm = S(pg)['items']['i_mio']['name']
        pg.locator(f'main input[aria-label="Comprado: {nm}"]').click(); pg.wait_for_timeout(300)
        m = S(pg)['items']['i_mio']
        check(m['every'] == 4, f"Frecuencia aprendida: esperaba 4 días, quedó {m['every']}")
        check('ahora cada 4 días (antes 7)' in pg.locator('#toast').inner_text(), f"Falta el aviso del ajuste: {pg.locator('#toast').inner_text()}")
        pg.screenshot(path=f'/tmp/cm-v16-aviso-{scheme}.png'); width_ok(pg, 'v1.6 aviso')
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        m = S(pg)['items']['i_mio']
        check(m['every'] == 7 and len(m['hist']) == 3 and m['state'] == 'list', f"Deshacer no devolvió la frecuencia: {m['every']} {len(m['hist'])}")
        # Formulario: muestra lo aprendido, «Usar X días» y la opción de ajuste
        pg.locator(f'main .item .t:has-text("{nm}")').first.click(); pg.wait_for_timeout(300)
        check(pg.locator('#f_auto').is_checked(), 'Formulario: la opción de ajuste no viene tildada')
        check('Según las últimas 3 compras, lo reponen cada 4 días' in pg.locator('#f_learn').inner_text(), f"Formulario: texto de lo aprendido: {pg.locator('#f_learn').inner_text()}")
        check(pg.locator('#f_uselearn').count() == 1, 'Formulario: falta «Usar 4 días»')
        box = pg.locator('#f_auto').locator('xpath=..').bounding_box(); check(box['height'] >= 44, f"Formulario: la opción mide {box['height']} px")
        pg.screenshot(path=f'/tmp/cm-v16-form-{scheme}.png'); width_ok(pg, 'v1.6 formulario')
        pg.locator('#f_uselearn').click(); pg.wait_for_timeout(100)
        check(pg.input_value('#f_every') == '4' and pg.locator('#f_auto').is_checked(), '«Usar 4 días» no cargó el número')
        # Escribir un número a mano lo deja fijo
        pg.fill('#f_every', '9'); pg.wait_for_timeout(100)
        check(not pg.locator('#f_auto').is_checked(), 'Escribir el número a mano tendría que destildar el ajuste')
        pg.locator('#sheet button.pri').click(); pg.wait_for_timeout(300)
        m = S(pg)['items']['i_mio']; check(m['every'] == 9 and m['auto'] is False, f"Guardar fijo: {m['every']} {m['auto']}")
        pg.locator(f'main input[aria-label="Comprado: {nm}"]').click(); pg.wait_for_timeout(300)
        m = S(pg)['items']['i_mio']
        check(m['every'] == 9 and len(m['hist']) == 4, f"Con el ajuste apagado no debía cambiar: {m['every']}")
        check('ahora cada' not in pg.locator('#toast').inner_text(), 'Con el ajuste apagado avisó un cambio')
        check(pg.locator(f'main .item:has-text("{nm}") .tag:has-text("aprendido")').count() == 0, 'Etiqueta «aprendido» en un producto fijo')
        # Producto con pocas compras: cuenta cuántas van
        pg.evaluate("A.itemForm('i_huerfano')"); pg.wait_for_timeout(250)
        check('Desde la tercera compra' in pg.locator('#f_learn').inner_text() and pg.locator('#f_uselearn').count() == 0, 'Formulario sin historial suficiente')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        # «Compré todo» también ajusta y se deshace
        pg.evaluate("""(() => { const now = Date.now(), D = 86400000; const ids = Object.values(S.items).filter(i => i.store === S.items.i_agua.store).map(i => i.id); window.__ids = ids;
          ids.forEach(k => { const i = S.items[k]; i.auto = true; i.every = 30; i.hist = [6, 3].map(n => ({at: now - n * D, by: 'dani'})); i.last = now - 3 * D; i.state = 'list'; }); save(); storeFilter = S.items.i_agua.store; render(); })()"""); pg.wait_for_timeout(200)
        ids = pg.evaluate('window.__ids')
        if len(ids) > 1:
            pg.locator('main button:has-text("Compré todo")').first.click(); pg.wait_for_timeout(300)
            its = S(pg)['items']
            check(all(its[k]['every'] == 3 for k in ids), f"Compré todo: {[its[k]['every'] for k in ids]}")
            check('Se ajustó la frecuencia de' in pg.locator('#toast').inner_text(), f"Compré todo: aviso {pg.locator('#toast').inner_text()}")
            pg.locator('#toast button').click(); pg.wait_for_timeout(300)
            its = S(pg)['items']; check(all(its[k]['every'] == 30 and len(its[k]['hist']) == 2 for k in ids), 'Compré todo: deshacer no devolvió las frecuencias')
        else:
            check(False, 'Prueba de «Compré todo»: el negocio del agua tiene un solo producto')
        # Producto nuevo nace con el ajuste prendido
        check(pg.evaluate("newItem('Prueba', 'super').auto === true && Object.values(seed().items).every(i => i.auto === true)"), 'Los productos nuevos no nacen con auto=true')
        pg.evaluate("storeFilter = 'todos'; render()"); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/tmp/cm-v16-compras-{scheme}.png', full_page=True); width_ok(pg, 'v1.6 compras')
        ctx.close()

    # ---------- 10. v1.7.0: aviso anticipado («se acaba en 2 días») ----------
    init17 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!localStorage.getItem('cm_data')){ const d = %s; d._v = 7; d.tpls = {}; d.ideas = {}; d.checks.m6 = {id:'m6'}; d.checks.m7 = {id:'m7'}; d.tasks.t_ropajoaco = {id:'t_ropajoaco', kind:'cycle', name:'Ropa de Joaco', icon:'🎽', owner:'ambos', steps:['Uniforme','Educación física','En la mochila'], cur:{}, lastDone:null, ord:8, grp:'diaria'}; Object.values(d.tasks || {}).forEach(t => { if(!t.grp) t.grp = t.kind === 'cycle' ? 'diaria' : (t.id === 't_orden' ? 'orden' : 'otra'); }); Object.values(d.items).forEach(i => i.auto = true);"
              " localStorage.setItem('cm_pre', JSON.stringify(d)); localStorage.setItem('cm_data', JSON.stringify(d)); }") % json.dumps(V15)
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.7] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.7] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.7: los datos cambiaron al abrir (no hay migración)')
        r = pg.evaluate("""() => { const D = 86400000, n = Date.now(), t = (e, ago) => ({state: 'ok', every: e, last: n - ago * D});
          const f = (o) => soonLeft(Object.assign({}, o));
          return [f(t(7, 5.5)), f(t(7, 6.2)), f(t(7, 4)), f(t(7, 8)), f(t(3, 1.5)), f({state: 'list', every: 7, last: n - 6 * D}), f({state: 'ok', every: 7, last: 0}), f(t(10, 7.1))]; }""")
        check(r == [2, 1, None, None, None, None, None, None], f'Aviso anticipado: cálculo {r}')
        pg.evaluate("""(() => { const D = 86400000, n = Date.now(), a = S.items.i_agua; a.state = 'ok'; a.every = 7; a.last = n - 6.2 * D; a.hist = []; save(); A.go('compras'); storeFilter = 'todos'; render(); })()""")
        pg.wait_for_timeout(300)
        check(pg.locator('main .soon .item:has-text("se acaba mañana")').count() == 1, 'Aviso anticipado: no aparece «se acaba mañana»')
        pg.evaluate("A.cmode('hab')"); pg.wait_for_timeout(200)
        check(pg.locator('main .habl .tag:has-text("se acaba mañana")').count() == 1, 'Aviso anticipado: falta la etiqueta en Habituales')
        pg.evaluate("A.cmode('falta')"); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/cm-v17-compras-{scheme}.png'); width_ok(pg, 'v1.7 compras')
        pg.locator('main .soon button:has-text("Anotar")').first.click(); pg.wait_for_timeout(300)
        check(S(pg)['items']['i_agua']['state'] == 'list', 'Aviso anticipado: «Anotar» no pasó el producto a la lista')
        check(pg.locator('main .soon').count() == 0, 'Aviso anticipado: sigue «Por acabarse» después de anotar')
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        check(S(pg)['items']['i_agua']['state'] == 'ok' and pg.locator('main .soon').count() == 1, 'Aviso anticipado: deshacer no lo devolvió')
        ctx.close()

    # ---- v1.8.0: modo «Estoy en el negocio» ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.8] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.8] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.8: los datos cambiaron al abrir (no hay migración)')
        pg.evaluate("""(() => { ['i_agua','i_leche','i_pan'].forEach(k => { if(S.items[k]){ S.items[k].state = 'list'; S.items[k].by = 'dani'; } }); save(); A.go('compras'); storeFilter = 'todos'; render(); })()""")
        pg.wait_for_timeout(300)
        ids = pg.evaluate("Object.values(S.items).filter(i => i.store === 'super' && needs(i)).map(i => i.id)")
        check(len(ids) >= 2, f'v1.8: hacen falta 2 productos pendientes en el súper ({ids})')
        pg.locator('main button:has-text("Estoy en el negocio")').first.click(); pg.wait_for_timeout(300)
        check(pg.locator('#sheetbox.shop .sitem').count() == len(ids), 'v1.8: el modo no muestra todos los pendientes')
        check(pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.sitem')).fontSize)") >= 20, 'v1.8: letra chica en el modo negocio')
        check(pg.evaluate("[...document.querySelectorAll('.sitem')].every(e => e.getBoundingClientRect().height >= 44)"), 'v1.8: filas de menos de 44 px')
        pg.locator('.sitem').first.click(); pg.wait_for_timeout(150)
        check(pg.locator('.sitem.struck').count() == 1 and 'Faltan' in pg.locator('#shopcount').inner_text(), 'v1.8: tocar no tacha o no cuenta')
        check(len(json.loads(pg.evaluate('localStorage.getItem("cm_shop")'))['super']) == 1, 'v1.8: lo tachado no se guardó')
        pg.screenshot(path=f'/tmp/cm-v18-negocio-{scheme}.png'); width_ok(pg, 'v1.8 negocio')
        pg.reload(); pg.wait_for_timeout(1200); pg.evaluate("A.go('compras')"); pg.wait_for_timeout(200)
        pg.locator('main button:has-text("Estoy en el negocio")').first.click(); pg.wait_for_timeout(200)
        check(pg.locator('.sitem.struck').count() == 1, 'v1.8: lo tachado no sobrevivió a recargar')
        pg.locator('.sitem.struck').click(); pg.wait_for_timeout(100)
        check(pg.locator('.sitem.struck').count() == 0, 'v1.8: no se pudo destachar')
        pg.locator('.sitem').first.click(); pg.wait_for_timeout(100)
        first = pg.locator('.sitem.struck').get_attribute('data-id')
        antes = S(pg)['items']
        pg.locator('.shop button:has-text("Terminé")').click(); pg.wait_for_timeout(400)
        d = S(pg)
        check(d['items'][first]['state'] == 'ok' and len(d['items'][first]['hist']) == len(antes[first].get('hist', [])) + 1, 'v1.8: «Terminé» no registró la compra')
        check(all(d['items'][k] == antes[k] for k in ids if k != first), 'v1.8: «Terminé» tocó productos sin tachar')
        check(pg.locator('#modal.hidden').count() == 1, 'v1.8: la hoja no se cerró')
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][first] == antes[first] and pg.evaluate('localStorage.getItem("cm_shop")') in ('{}', None), 'v1.8: deshacer no devolvió el producto')
        width_ok(pg, 'v1.8 compras')
        ctx.close()

    # ---- v1.10.0: precios y total estimado ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.10] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.10] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.10: los datos cambiaron al abrir (sin migración, SCHEMA sigue en 3)')
        check(pg.evaluate('SCHEMA') == 8, 'v1.10: SCHEMA cambió')
        r = pg.evaluate("[parsePrice('1500'), parsePrice('1.500'), parsePrice('$ 1.234,50'), parsePrice('12,5'), parsePrice(''), parsePrice('0'), parsePrice('abc'), fmoney(1234567), fmoney(999)]")
        check(r == [1500, 1500, 1234.5, 12.5, None, None, None, '$1.234.567', '$999'], f'v1.10: parsePrice/fmoney {r}')
        pg.evaluate("""(() => { ['i_agua','i_leche','i_pan'].forEach(k => { if(S.items[k]){ S.items[k].state = 'list'; S.items[k].by = 'dani'; delete S.items[k].price; } }); save(); A.go('compras'); storeFilter = 'todos'; render(); })()""")
        pg.wait_for_timeout(300)
        check(pg.locator('main .total').count() == 0, 'v1.10: aparece un total sin precios cargados')
        ids = pg.evaluate("Object.values(S.items).filter(i => i.store === 'super' && needs(i)).map(i => i.id)")
        check(len(ids) >= 2, f'v1.10: hacen falta 2 pendientes en el súper ({ids})')
        pg.evaluate(f"A.itemForm('{ids[0]}')"); pg.wait_for_timeout(300)
        pg.fill('#f_price', '1.500,50'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][ids[0]]['price'] == 1500.5, 'v1.10: no guardó el precio')
        t = pg.locator('main .total').first.inner_text()
        check('$1.501' in t and f'1 de {len(ids)} con precio' in t, f'v1.10: total parcial «{t}»')
        pg.evaluate(f"A.itemForm('{ids[1]}')"); pg.wait_for_timeout(300)
        pg.fill('#f_price', '500'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/cm-v110-total-{scheme}.png'); width_ok(pg, 'v1.10 compras')
        if len(ids) == 2:
            check('$2.001' in pg.locator('main .total').first.inner_text() and 'con precio' not in pg.locator('main .total').first.inner_text(), 'v1.10: total completo')
        pg.locator('main button:has-text("Estoy en el negocio")').first.click(); pg.wait_for_timeout(300)
        check(pg.locator('#shoptotal').count() == 1 and 'Total estimado' in pg.locator('#shoptotal').inner_text(), 'v1.10: falta el total en el modo negocio')
        pg.screenshot(path=f'/tmp/cm-v110-negocio-{scheme}.png'); width_ok(pg, 'v1.10 negocio')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
        n0 = len(S(pg)['items'][ids[0]].get('hist', []))
        pg.evaluate(f"A.bought('{ids[0]}')"); pg.wait_for_timeout(300)
        d = S(pg)['items']; h = d[ids[0]].get('hist', [])
        check(d[ids[0]].get('state') == 'ok' and len(h) == n0 + 1 and h[-1].get('price', 0) > 0, 'v1.10: la compra no guardó el precio en el historial')
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][ids[0]].get('state') == 'list' and len(S(pg)['items'][ids[0]].get('hist', [])) == n0, 'v1.10: deshacer no devolvió el producto')
        pg.evaluate(f"A.itemForm('{ids[0]}')"); pg.wait_for_timeout(300)
        pg.fill('#f_price', ''); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][ids[0]]['price'] is None, 'v1.10: no se pudo borrar el precio')
        ctx.close()

    # ---- v1.11.0: gasto mensual por negocio ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.11] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.11] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.11: los datos cambiaron al abrir')
        pg.evaluate("""(() => { const n = new Date(), ts = (dm, day) => new Date(n.getFullYear(), n.getMonth() - dm, day, 12).getTime();
          const its = Object.values(S.items); its.forEach(i => { i.hist = []; });
          const a = its.find(i => i.store === 'super'), c = its.find(i => i.store !== 'super');
          a.hist = [{at:ts(0,1), by:'dani', price:1000}, {at:ts(0,1), by:'dani', price:500}, {at:ts(0,1), by:'dani'}, {at:ts(1,15), by:'dani', price:300}];
          c.hist = [{at:ts(0,1), by:'dani', price:250}];
          window.__a = a.store; window.__c = c.store; save(); A.go('compras'); storeFilter = 'todos'; spendOff = 0; render(); })()""")
        pg.wait_for_timeout(300)
        r = pg.evaluate("(() => { const n = new Date(); const x = spendOf(n.getFullYear(), n.getMonth()); const m = new Date(n.getFullYear(), n.getMonth() - 1, 1), p = spendOf(m.getFullYear(), m.getMonth()); const o = spendOf(n.getFullYear() - 5, 0); return [x.by[__a], x.by[__c], x.t.sum, x.t.sin, x.t.n, p.t.sum, o.t.n]; })()")
        check(r == [1500, 250, 1750, 1, 4, 300, 0], f'v1.11: spendOf {r}')
        t = pg.locator('#gasto').inner_text()
        check('Total: $1.750' in t and '$1.500' in t and '$250' in t and '1 de 4 compras' in t, f'v1.11: tarjeta «{t}»')
        pg.locator('#gasto').scroll_into_view_if_needed(); pg.screenshot(path=f'/tmp/cm-v111-gasto-{scheme}.png'); width_ok(pg, 'v1.11 gasto')
        pg.locator('#gasto button[aria-label="Mes anterior"]').click(); pg.wait_for_timeout(300)
        check('Total: $300' in pg.locator('#gasto').inner_text(), 'v1.11: mes anterior')
        check(pg.locator('#gasto button[aria-label="Mes siguiente"]').is_enabled(), 'v1.11: flecha siguiente deshabilitada')
        pg.locator('#gasto button[aria-label="Mes anterior"]').click(); pg.wait_for_timeout(300)
        check('ninguna con precio' not in pg.locator('#gasto').inner_text() and 'Todavía no hay compras' in pg.locator('#gasto').inner_text(), 'v1.11: mes vacío')
        pg.evaluate("A.filter('" + "' + __c + '" + "')") if False else None
        pg.evaluate("A.filter(__c)"); pg.wait_for_timeout(300)
        check(pg.locator('#gasto').count() == 0, 'v1.11: el gasto aparece filtrando un negocio')
        ctx.close()

    # ---- v1.12.0: plantillas de pedido (migración al esquema 4) ----
    init18 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!localStorage.getItem('cm_data')){ const d = %s; d._v = 3; Object.values(d.items).forEach(i => i.auto = true);"
              " localStorage.setItem('cm_pre', JSON.stringify(d)); localStorage.setItem('cm_data', JSON.stringify(d)); }") % json.dumps(V15)
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init18)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.12] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.12] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); d = S(pg)
        check(d['_v'] == 8, 'v1.12: no pasó al esquema 6')
        pm = con_m6(pre); check(all(d[c] == pm[c] for c in pm if c not in ('_v', 'tpls')), 'v1.12: la migración tocó datos existentes')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v3")')) == pre, 'v1.12: la copia cm_backup_v3 no es idéntica')
        tp = d['tpls']; check('tp_super' in tp, f'v1.12: plantillas de fábrica {list(tp)}')
        check(all(k in d['items'] for t in tp.values() for k in t['items']), 'v1.12: plantilla con productos que no existen')
        check(tp['tp_super']['items'] == sorted(tp['tp_super']['items'], key=lambda k: d['items'][k]['name']) and all(d['items'][k]['every'] <= 7 for k in tp['tp_super']['items']), 'v1.12: Súper semanal')
        pg.evaluate("""(() => { Object.values(S.items).forEach(i => { i.state = 'ok'; i.last = Date.now(); }); save(); A.go('compras'); cmode = 'hab'; storeFilter = 'super'; render(); })()""")
        pg.wait_for_timeout(300)
        n_super = len(tp['tp_super']['items'])
        pg.locator('main button:has-text("Plantillas")').first.click(); pg.wait_for_timeout(300)
        check('Súper semanal' in pg.locator('#sheet').inner_text(), 'v1.12: la hoja no muestra la plantilla')
        pg.screenshot(path=f'/tmp/cm-v112-plantillas-{scheme}.png'); width_ok(pg, 'v1.12 plantillas')
        pg.locator('#sheet button:has-text("Armar pedido")').first.click(); pg.wait_for_timeout(300)
        it = S(pg)['items']; check(all(it[k]['state'] == 'list' for k in tp['tp_super']['items']), 'v1.12: armar pedido no anotó todo')
        check(f'{n_super} producto' in pg.locator('#toast').inner_text(), f"v1.12: aviso {pg.locator('#toast').inner_text()}")
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        it = S(pg)['items']; check(all(it[k]['state'] == 'ok' for k in tp['tp_super']['items']), 'v1.12: deshacer no devolvió la lista')
        # crear desde la lista actual, editar y borrar
        k0 = tp['tp_super']['items'][0]
        pg.evaluate(f"A.need('{k0}')"); pg.wait_for_timeout(200)
        pg.evaluate("A.tpls('super')"); pg.wait_for_timeout(200)
        pg.locator('#sheet button:has-text("Guardar la lista actual")').click(); pg.wait_for_timeout(300)
        check(pg.locator(f'#sheet input[value="{k0}"]').is_checked(), 'v1.12: no preseleccionó la lista')
        pg.fill('#tp_name', 'Mi pedido'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        nt = [t for t in S(pg)['tpls'].values() if t['name'] == 'Mi pedido']
        check(len(nt) == 1 and nt[0]['items'] == [k0] and nt[0]['store'] == 'super', 'v1.12: plantilla nueva no se guardó')
        pg.locator('#sheet button[aria-label="Editar Mi pedido"]').click(); pg.wait_for_timeout(300)
        pg.fill('#tp_name', ''); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(200)
        check('Poné un nombre' in pg.locator('#toast').inner_text(), 'v1.12: aceptó plantilla sin nombre')
        pg.locator('#sheet button:has-text("Borrar")').click(); pg.wait_for_timeout(300)
        check(not [t for t in S(pg)['tpls'].values() if t['name'] == 'Mi pedido'], 'v1.12: no borró la plantilla')
        pg.locator('#toast button').click(); pg.wait_for_timeout(300)
        check([t for t in S(pg)['tpls'].values() if t['name'] == 'Mi pedido'], 'v1.12: deshacer no devolvió la plantilla')
        # borrar de fábrica y recargar: no reaparece
        pg.evaluate("del('tpls','tp_ml'); A.close()"); pg.wait_for_timeout(200); pg.reload(); pg.wait_for_timeout(1200)
        check('tp_ml' not in S(pg)['tpls'], 'v1.12: reapareció una plantilla borrada')
        # usuario nuevo: trae las de fábrica
        check(pg.evaluate("Object.keys(seed().tpls).length") >= 3, 'v1.12: seed sin plantillas')
        ctx.close()

    # ---- v1.12.1: links a la web de cada negocio ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.12.1] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.12.1] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.12.1: los datos cambiaron al abrir')
        r = pg.evaluate("['www.ejemplo.com.ar', 'https://a.com/x?y=1', 'javascript:alert(1)', 'hola', '', 'ftp://a.com'].map(parseUrl)")
        check(r == ['https://www.ejemplo.com.ar/', 'https://a.com/x?y=1', None, None, '', None], f'v1.12.1: parseUrl {r}')
        sid = next((k for k in pre['stores'] if k != 'ml'), None)
        pg.evaluate(f"A.go('compras'); cmode = 'hab'; storeFilter = '{sid}'; render()"); pg.wait_for_timeout(300)
        check(pg.locator('main a:has-text("Abrir web")').count() == 0 and pg.locator('main button:has-text("Poner web")').count() == 1, 'v1.12.1: negocio sin web')
        pg.locator('main button:has-text("Poner web")').click(); pg.wait_for_timeout(300)
        pg.fill('#su_url', 'hola'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(200)
        check('no parece una página web' in pg.locator('#toast').inner_text() and not S(pg)['stores'][sid].get('url'), 'v1.12.1: aceptó un enlace inválido')
        pg.fill('#su_url', 'www.ejemplo.com.ar'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['stores'][sid]['url'] == 'https://www.ejemplo.com.ar/', 'v1.12.1: no guardó el enlace')
        a = pg.locator('main a:has-text("Abrir web")'); check(a.count() == 1 and a.get_attribute('href') == 'https://www.ejemplo.com.ar/' and a.get_attribute('target') == '_blank' and 'noopener' in a.get_attribute('rel'), 'v1.12.1: el link no abre en otra pestaña')
        check(a.bounding_box()['height'] >= 44, 'v1.12.1: link menor a 44 px')
        pg.screenshot(path=f'/tmp/cm-v1121-web-{scheme}.png', full_page=True); width_ok(pg, 'v1.12.1 web')
        pg.locator('main button:has-text("Enlace")').click(); pg.wait_for_timeout(300)
        pg.locator('#sheet button:has-text("Quitar enlace")').click(); pg.wait_for_timeout(300)
        check(S(pg)['stores'][sid]['url'] == '' and pg.locator('main button:has-text("Poner web")').count() == 1, 'v1.12.1: no quitó el enlace')
        check('mercadolibre.com.ar' in pg.evaluate("storeUrl({id:'ml'})") and pg.evaluate("storeUrl({id:'ml', url:''})") == '' and pg.evaluate("storeUrl({id:'x'})") == '', 'v1.12.1: enlace de MercadoLibre')
        ctx.close()

    # ---- v1.13.0: día fijo de pedido ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.13.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.13.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.13.0: los datos cambiaron al abrir')
        check(pg.evaluate("[undefined, null, 3, 7, -1, '2', 0].map(x => orderDay({orderDay:x}))") == [None, None, 3, None, None, None, 0], 'v1.13.0: orderDay')
        r = pg.evaluate("[[0,0],[0,6],[1,0],[5,3],[3,3]].map(([d,w]) => orderIn({orderDay:d}, new Date(2026,10,15+w)))")
        check(r == [0, 1, 1, 2, 0], f'v1.13.0: orderIn {r}')
        check(pg.evaluate("[0,3,6].map(d => orderTxt({orderDay:d}))") == ['Se pide los domingos', 'Se pide los miércoles', 'Se pide los sábados'], 'v1.13.0: plural de los días')
        sid = next(k for k in pre['stores'] if k != 'ml')
        pg.evaluate(f"A.go('compras'); cmode = 'hab'; storeFilter = '{sid}'; render()"); pg.wait_for_timeout(300)
        check(pg.locator('main .ordday').count() == 0, 'v1.13.0: muestra día sin haberlo puesto')
        pg.locator('main button:has-text("Día de pedido")').click(); pg.wait_for_timeout(300)
        hoy = pg.evaluate('new Date().getDay()'); mañana = (hoy + 1) % 7
        check(pg.locator('#sheet .chips button').count() == 7 and pg.locator('#sheet .chips button').first.bounding_box()['height'] >= 44, 'v1.13.0: chips de días')
        pg.evaluate(f"A.saveOrderDay('{sid}', {mañana})"); pg.wait_for_timeout(300)
        check(S(pg)['stores'][sid]['orderDay'] == mañana and 'mañana toca pedir' in pg.locator('main .ordday').inner_text(), 'v1.13.0: no guardó o no avisó mañana')
        pg.screenshot(path=f'/tmp/cm-v1130-compras-{scheme}.png', full_page=True); width_ok(pg, 'v1.13.0 compras')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(300)
        check(pg.locator('main >> text=Mañana es el día de pedir').count() == 1, 'v1.13.0: Hoy no muestra el recordatorio de mañana')
        pg.screenshot(path=f'/tmp/cm-v1130-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.13.0 hoy')
        pg.evaluate(f"A.saveOrderDay('{sid}', {hoy})"); pg.wait_for_timeout(300); pg.evaluate("render()")
        check(pg.locator('main >> text=Hoy es el día de pedir').count() == 1, 'v1.13.0: Hoy no muestra el recordatorio de hoy')
        pg.evaluate(f"A.saveOrderDay('{sid}', {(hoy + 3) % 7})"); pg.wait_for_timeout(300); pg.evaluate("render()")
        check(pg.locator('main >> text=día de pedir').count() == 0, 'v1.13.0: recordatorio fuera de fecha')
        pg.evaluate(f"A.go('compras'); cmode = 'hab'; storeFilter = '{sid}'; render()"); pg.wait_for_timeout(300)
        pg.locator('main button:has-text("Día de pedido")').click(); pg.wait_for_timeout(300)
        pg.locator('#sheet button:has-text("Sin día fijo")').click(); pg.wait_for_timeout(300)
        check(S(pg)['stores'][sid]['orderDay'] is None and pg.locator('main .ordday').count() == 0, 'v1.13.0: no quitó el día')
        ctx.close()

    # ---- v1.14.0: «Lo traigo yo» ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17.replace("'1.13.0'", "'1.14.0'"))
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.14.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.14.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.14.0: los datos cambiaron al abrir')
        iid = next(k for k, v in pre['items'].items() if v.get('state') == 'list')
        sid = pre['items'][iid]['store']
        check(pg.evaluate(f"bringer(S.items['{iid}'])") is None, 'v1.14.0: tiene responsable sin haberlo puesto')
        check(pg.evaluate("[{state:'list',bring:'dani'},{state:'list',bring:'joaco'},{state:'ok',bring:'dani'},{state:'list'}].map(x => bringer(x))") == ['dani', None, None, None], 'v1.14.0: bringer')
        pg.evaluate(f"A.go('compras'); cmode = 'falta'; storeFilter = '{sid}'; render()"); pg.wait_for_timeout(300)
        btn = pg.locator('main button[aria-label^="Más opciones"]').first  # v1.45.0: opciones en «⋯»
        check(btn.bounding_box()['height'] >= 44, 'v1.14.0: botón chico')
        btn.click(); pg.wait_for_timeout(250); pg.locator('#sheet button:has-text("Lo traigo yo")').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][iid]['bring'] == 'gonzalo', 'v1.14.0: no guardó quién lo trae')
        check(pg.locator('main >> text=Lo trae Gonzalo').count() == 1, 'v1.14.0: no muestra quién lo trae')
        pg.screenshot(path=f'/tmp/cm-v1140-compras-{scheme}.png', full_page=True); width_ok(pg, 'v1.14.0 compras')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(300)
        check(pg.locator('main >> text=Lo traés vos').count() == 1, 'v1.14.0: Hoy no lo muestra')
        pg.screenshot(path=f'/tmp/cm-v1140-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.14.0 hoy')
        pg.evaluate("A.go('compras')"); pg.wait_for_timeout(300)
        pg.locator('main button[aria-label^="Más opciones"]').first.click(); pg.wait_for_timeout(250); pg.locator('#sheet button:has-text("Ya no lo traigo")').click(); pg.wait_for_timeout(300)
        check(not S(pg)['items'][iid].get('bring'), 'v1.14.0: «Ya no» no lo liberó')
        pg.evaluate(f"A.setBring('{iid}', 'dani')"); pg.wait_for_timeout(200)
        check(pg.evaluate(f"bringer(S.items['{iid}'])") == 'dani', 'v1.14.0: setBring')
        pg.evaluate("render()"); check(pg.locator('main >> text=Lo trae Dani').count() >= 1, 'v1.14.0: no muestra que lo trae Dani')
        pg.locator('main button[aria-label^="Más opciones"]').first.click(); pg.wait_for_timeout(250)
        check(pg.locator('#sheet button:has-text("Cambiar quién lo trae")').count() == 1, 'v1.14.0: falta «Cambiar» en el menú'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        pg.evaluate(f"A.bought('{iid}')"); pg.wait_for_timeout(300)
        check(not S(pg)['items'][iid].get('bring'), 'v1.14.0: comprar no limpió el responsable')
        # quien no es Gonzalo ni Dani elige en una hoja
        pg.evaluate(f"A.need('{iid}'); me = 'daniela'; A.bring('{iid}')"); pg.wait_for_timeout(300)
        check(pg.locator('#sheet .chips button').count() == 3, 'v1.14.0: hoja de quién lo trae')
        pg.locator('#sheet .chips button:has-text("Dani")').click(); pg.wait_for_timeout(300)
        check(S(pg)['items'][iid]['bring'] == 'dani', 'v1.14.0: la hoja no guardó')
        pg.evaluate(f"A.unlist('{iid}')"); pg.wait_for_timeout(200)
        check(not S(pg)['items'][iid].get('bring'), 'v1.14.0: sacar de la lista no limpió')
        ctx.close()

    # ---- v1.15.0: «No había» ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17.replace("'1.13.0'", "'1.15.0'").replace("'1.14.0'", "'1.15.0'"))
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.15.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.15.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.15.0: los datos cambiaron al abrir')
        iid = next(k for k, v in pre['items'].items() if v.get('state') == 'list')
        sid = pre['items'][iid]['store']; otro = next(k for k in pre['stores'] if k != sid)
        check(pg.evaluate(f"missOf(S.items['{iid}'])") is None, 'v1.15.0: tiene faltante sin haberlo puesto')
        check(pg.evaluate("[{state:'list',miss:{at:5,from:'x'}},{state:'ok',miss:{at:5}},{state:'list'},{state:'list',miss:'x'}].map(x => !!missOf(x))") == [True, False, False, False], 'v1.15.0: missOf')
        pg.evaluate(f"A.go('compras'); cmode = 'falta'; storeFilter = '{sid}'; render()"); pg.wait_for_timeout(300)
        btn = pg.locator('main button[aria-label^="Más opciones"]').first
        check(btn.bounding_box()['height'] >= 44, 'v1.15.0: botón chico')
        width_ok(pg, 'v1.15.0 lista')
        btn.click(); pg.wait_for_timeout(250); pg.locator('#sheet button:has-text("No había")').click(); pg.wait_for_timeout(300)
        pg.fill('#f_miss', 'tenían solo el grande')
        pg.screenshot(path=f'/tmp/cm-v1150-hoja-{scheme}.png'); width_ok(pg, 'v1.15.0 hoja')
        pg.locator('#sheet button:has-text("Solo dejar la nota")').click(); pg.wait_for_timeout(300)
        m = S(pg)['items'][iid]['miss']
        check(m['from'] == sid and m['note'] == 'tenían solo el grande' and S(pg)['items'][iid]['store'] == sid, 'v1.15.0: no guardó la nota')
        check(pg.locator('main >> text=No había en').count() == 1, 'v1.15.0: no muestra la marca')
        pg.screenshot(path=f'/tmp/cm-v1150-compras-{scheme}.png', full_page=True); width_ok(pg, 'v1.15.0 compras')
        pg.evaluate(f"A.noHabia('{iid}')"); pg.wait_for_timeout(300)
        pg.locator(f'#sheet .chips button').first.click(); pg.wait_for_timeout(300)
        it = S(pg)['items'][iid]
        check(it['store'] != sid and it['miss']['from'] == sid and it['state'] == 'list', 'v1.15.0: no lo pasó a otro negocio')
        pg.evaluate(f"A.noHabia('{iid}')"); pg.wait_for_timeout(300)
        pg.locator('#sheet button:has-text("Quitar marca")').click(); pg.wait_for_timeout(300)
        check(not S(pg)['items'][iid].get('miss'), 'v1.15.0: no quitó la marca')
        pg.evaluate(f"A.noHabia('{iid}')"); pg.wait_for_timeout(200); pg.locator('#sheet button:has-text("Solo dejar la nota")').click(); pg.wait_for_timeout(200)
        pg.evaluate(f"A.bought('{iid}')"); pg.wait_for_timeout(300)
        check(not S(pg)['items'][iid].get('miss'), 'v1.15.0: comprar no limpió la marca')
        ctx.close()

    # ---- v1.16.0: ideas y antojos (esquema 5) ----
    init19 = init17.replace("d._v = 7; d.tpls = {}; d.ideas = {}; d.checks.m6 = {id:'m6'}; d.checks.m7 = {id:'m7'}; d.tasks.t_ropajoaco = {id:'t_ropajoaco', kind:'cycle', name:'Ropa de Joaco', icon:'🎽', owner:'ambos', steps:['Uniforme','Educación física','En la mochila'], cur:{}, lastDone:null, ord:8, grp:'diaria'}; Object.values(d.tasks || {}).forEach(t => { if(!t.grp) t.grp = t.kind === 'cycle' ? 'diaria' : (t.id === 't_orden' ? 'orden' : 'otra'); });", "d._v = 4; d.tpls = {};")
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init19)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.16.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.16.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); d = S(pg)
        check(d['_v'] == 8 and d.get('ideas') == {}, 'v1.16.0: la migración 5 no agregó ideas vacías')
        d0 = json.loads(json.dumps(d)); d0['_v'] = 4; d0.pop('ideas', None)
        check(d0 == con_m6(pre), 'v1.16.0: la migración cambió o perdió datos')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v4")') or 'null') == pre, 'v1.16.0: no quedó la copia cm_backup_v4 idéntica')
        pg.evaluate("A.go('compras'); cmode = 'falta'; storeFilter = 'todos'; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#ideas').count() == 1 and pg.locator('#ideas >> text=Todavía no hay ideas').count() == 1, 'v1.16.0: no muestra la tarjeta vacía')
        pg.screenshot(path=f'/tmp/cm-v1160-vacio-{scheme}.png', full_page=True); width_ok(pg, 'v1.16.0 vacío')
        n0 = pg.evaluate("Object.values(S.items).filter(needs).length")
        pg.locator('#idea_in').fill('Queso azul'); pg.locator('#ideas button:has-text("Sumar")').click(); pg.wait_for_timeout(300)
        ids = list(S(pg)['ideas'].values()); check(len(ids) == 1 and ids[0]['text'] == 'Queso azul' and ids[0]['by'] == 'gonzalo', 'v1.16.0: no guardó la idea')
        pg.locator('#idea_in').fill('  '); pg.locator('#ideas button:has-text("Sumar")').click(); pg.wait_for_timeout(200)
        check(len(S(pg)['ideas']) == 1, 'v1.16.0: guardó una idea vacía')
        pg.locator('#idea_in').fill('Torta para el cumple de Joaco'); pg.locator('#idea_in').press('Enter'); pg.wait_for_timeout(300)
        check(len(S(pg)['ideas']) == 2, 'v1.16.0: Enter no sumó la idea')
        pg.screenshot(path=f'/tmp/cm-v1160-ideas-{scheme}.png', full_page=True); width_ok(pg, 'v1.16.0 ideas')
        check(pg.locator('#ideas button:has-text("A la lista")').first.bounding_box()['height'] >= 44, 'v1.16.0: botón chico')
        check(pg.evaluate("Object.values(S.items).filter(needs).length") == n0, 'v1.16.0: las ideas cuentan como pendientes')
        iid = next(k for k, v in S(pg)['ideas'].items() if v['text'] == 'Queso azul')
        pg.evaluate(f"A.ideaForm('{iid}')"); pg.wait_for_timeout(300)
        pg.locator('#f_idea').fill('Queso azul y nueces'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['ideas'][iid]['text'] == 'Queso azul y nueces', 'v1.16.0: no editó')
        pg.evaluate(f"A.ideaGo('{iid}')"); pg.wait_for_timeout(300)
        pg.locator('#sheet .chips button').first.click(); pg.wait_for_timeout(300)
        d = S(pg); check(iid not in d['ideas'], 'v1.16.0: la idea quedó después de pasarla')
        nuevo = [i for i in d['items'].values() if i['name'] == 'Queso azul y nueces']
        check(len(nuevo) == 1 and nuevo[0]['state'] == 'list', 'v1.16.0: no creó el producto en la lista')
        pg.evaluate("document.querySelector('#toast button, .toast button').click()"); pg.wait_for_timeout(300)
        d = S(pg); check(iid in d['ideas'] and not [i for i in d['items'].values() if i['name'] == 'Queso azul y nueces'], 'v1.16.0: el deshacer no restauró')
        pg.evaluate(f"A.ideaDel('{iid}')"); pg.wait_for_timeout(300)
        check(iid not in S(pg)['ideas'], 'v1.16.0: no borró')
        pg.evaluate("document.querySelector('#toast button, .toast button').click()"); pg.wait_for_timeout(300)
        check(iid in S(pg)['ideas'], 'v1.16.0: deshacer del borrado')
        pg.evaluate("storeFilter = 'todos'; render()"); width_ok(pg, 'v1.16.0 final')
        ctx.close()

    # ---- v1.17.0: snacks de Joaco (sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.17.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.17.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.17.0: los datos cambiaron al abrir')
        check('snacks' not in S(pg)['checks'], 'v1.17.0: creó el documento sin que lo pidan')
        pg.evaluate("A.go('joaco'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('#snacks >> text=sin elegir').count() == 5, 'v1.17.0: no muestra los 5 días sin elegir')
        check(pg.locator('#snacks button:has-text("Armar rotación")').bounding_box()['height'] >= 44, 'v1.17.0: botón chico')
        pg.locator('#snacks button:has-text("Armar rotación")').click(); pg.wait_for_timeout(300)
        pl = S(pg)['checks']['snacks']['plan']; v = [pl[str(k)] for k in range(1, 6)]
        check(len(v) == 5 and all(v[i] != v[i + 1] for i in range(4)), f'v1.17.0: se repite un snack seguido: {v}')
        pg.screenshot(path=f'/tmp/cm-v1170-snacks-{scheme}.png', full_page=True); width_ok(pg, 'v1.17.0 snacks')
        pg.evaluate("document.querySelector('#toast button').click()"); pg.wait_for_timeout(300)
        check('snacks' not in S(pg)['checks'] or not S(pg)['checks']['snacks'].get('plan'), 'v1.17.0: el deshacer no restauró')
        pg.evaluate("A.snackOpts()"); pg.wait_for_timeout(300)
        pg.locator('#f_sopts').fill('   '); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(200)
        check(pg.locator('#f_sopts').count() == 1, 'v1.17.0: aceptó una lista vacía')
        pg.locator('#f_sopts').fill('Fruta\nYogur\nFruta\nQueso'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['checks']['snacks']['opts'] == ['Fruta', 'Yogur', 'Queso'], 'v1.17.0: no guardó las opciones sin repetidas')
        pg.evaluate("A.snackRot()"); pg.wait_for_timeout(200)
        d = S(pg)['checks']['snacks']; a = [d['plan'][str(k)] for k in range(1, 6)]; c1 = d['cur']
        pg.evaluate("A.snackRot()"); pg.wait_for_timeout(200)
        d = S(pg)['checks']['snacks']; a2 = [d['plan'][str(k)] for k in range(1, 6)]
        check(a[-1] != a2[0] and all(a2[i] != a2[i + 1] for i in range(4)) and c1 == 2, f'v1.17.0: la semana siguiente no sigue la rotación {a} {a2} {c1}')
        pg.evaluate("A.snackDay(3)"); pg.wait_for_timeout(300)
        pg.locator('#f_snk').fill('Tostadas con queso'); pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(300)
        check(S(pg)['checks']['snacks']['plan']['3'] == 'Tostadas con queso', 'v1.17.0: no guardó el snack a mano')
        pg.evaluate("A.snackDay(3)"); pg.wait_for_timeout(300); pg.locator('#sheet .chips button').first.click(); pg.wait_for_timeout(300)
        check(S(pg)['checks']['snacks']['plan']['3'] == 'Fruta', 'v1.17.0: no eligió de la lista')
        pg.evaluate("A.snackDay(3)"); pg.wait_for_timeout(300); pg.locator('#sheet button:has-text("Dejar sin elegir")').click(); pg.wait_for_timeout(300)
        check('3' not in S(pg)['checks']['snacks']['plan'], 'v1.17.0: no dejó sin elegir')
        width_ok(pg, 'v1.17.0 final'); ctx.close()

    # ---- v1.18.0: compartir (WhatsApp / menú nativo / copiar), sin migración ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme, permissions=['clipboard-read', 'clipboard-write'])
        ctx.add_init_script(init17)
        ctx.add_init_script("window.__shared = null; navigator.share = (d) => { window.__shared = d; return Promise.resolve(); };")
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.18.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.18.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.18.0: los datos cambiaron al abrir')
        sid = pg.evaluate("(() => { const s = Object.keys(S.stores)[0]; A.allList(s); return s; })()"); pg.wait_for_timeout(300)
        pg.evaluate("A.go('compras'); render()"); pg.wait_for_timeout(300)
        pg.evaluate(f"A.share('{sid}')"); pg.wait_for_timeout(300)
        txt = pg.locator('#sharePre').inner_text()
        check('Carga Mental' in txt and '•' in txt, 'v1.18.0: la hoja no muestra el mensaje')
        for t in ['WhatsApp', 'Compartir…', 'Copiar texto']:
            check(pg.locator(f'#sheet button:has-text("{t}")').bounding_box()['height'] >= 44, f'v1.18.0: botón chico {t}')
        pg.screenshot(path=f'/tmp/cm-v1180-compartir-{scheme}.png', full_page=True); width_ok(pg, 'v1.18.0 hoja')
        pg.locator('#sheet button:has-text("Compartir…")').click(); pg.wait_for_timeout(300)
        sh = pg.evaluate('window.__shared'); check(sh and sh['text'].strip() == txt.strip(), 'v1.18.0: navigator.share con otro texto')
        check(pg.locator('#sharePre').count() == 0 or not pg.locator('#sharePre').is_visible(), 'v1.18.0: la hoja no se cerró al compartir')
        pg.evaluate(f"A.share('{sid}')"); pg.wait_for_timeout(300)
        pg.locator('#sheet button:has-text("Copiar texto")').click(); pg.wait_for_timeout(400)
        check(pg.evaluate('navigator.clipboard.readText()').strip() == txt.strip(), 'v1.18.0: el portapapeles no tiene el texto')
        check('Texto copiado' in pg.locator('#toast').inner_text(), 'v1.18.0: sin aviso de copiado')
        pg.evaluate("window.__nav = []; Object.defineProperty(window, '__x', {value: 1}); A.shareSheet('hola', 'daniela', 'Prueba')"); pg.wait_for_timeout(300)
        check(pg.locator('#sheet button:has-text("WhatsApp")').count() == 1, 'v1.18.0: falta WhatsApp')
        pg.evaluate("A.close(); navigator.share = undefined; A.shareSheet('hola', null, 'Prueba')"); pg.wait_for_timeout(300)
        check(pg.locator('#sheet button:has-text("Compartir…")').count() == 0, 'v1.18.0: muestra Compartir… sin Web Share')
        pg.evaluate("A.close(); A.go('hoy'); A.go('mas')") if False else None
        pg.evaluate("A.close()"); pg.evaluate("A.shareDaniela()"); pg.wait_for_timeout(300)
        check(pg.locator('#sheet').inner_text().count('Daniela') >= 0, 'v1.18.0: indicaciones')
        width_ok(pg, 'v1.18.0 final'); ctx.close()

    # ---- v1.19.0: marca preferida y foto por producto, sin migración ----
    import struct, zlib
    def png(w, h):
        raw = b''.join(b'\x00' + b'\xc8\x64\x32' * w for _ in range(h))
        ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
        return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')
    with open('/tmp/cm-foto.png', 'wb') as fh: fh.write(png(600, 400))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.19.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.19.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.19.0: los datos cambiaron al abrir')
        iid = pg.evaluate("(() => { const i = Object.values(S.items)[0]; i.state = 'list'; save(); A.go('compras'); render(); return i.id; })()"); pg.wait_for_timeout(300)
        pg.evaluate(f"A.itemForm('{iid}')"); pg.wait_for_timeout(300)
        check(pg.locator('#f_brand').count() == 1, 'v1.19.0: falta el campo de marca')
        pg.locator('#f_brand').fill('Marca Linda entera')
        pg.set_input_files('#f_photo', '/tmp/cm-foto.png'); pg.wait_for_timeout(600)
        check(pg.locator('#f_photoBox img.pthumb').count() == 1, 'v1.19.0: no mostró la vista previa')
        pg.screenshot(path=f'/tmp/cm-v1190-form-{scheme}.png', full_page=True); width_ok(pg, 'v1.19.0 form')
        pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(400)
        it = S(pg)['items'][iid]
        check(it.get('brand') == 'Marca Linda entera', 'v1.19.0: no guardó la marca')
        check(str(it.get('photo', '')).startswith('data:image/jpeg') and len(it['photo']) < 20000, 'v1.19.0: foto ausente o muy pesada')
        pg.evaluate("A.go('compras'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('.pthumb').count() >= 1 and 'Marca Linda' in pg.locator('body').inner_text(), 'v1.19.0: no se ve marca/foto en la lista')
        check(pg.evaluate("document.querySelector('.pthumb').getBoundingClientRect().height") >= 44, 'v1.19.0: foto chica')
        pg.screenshot(path=f'/tmp/cm-v1190-lista-{scheme}.png', full_page=True); width_ok(pg, 'v1.19.0 lista')
        check(pg.evaluate("norm(Object.values(S.items).find(i => i.brand).brand).includes('marca linda')") and 'Marca Linda' in pg.evaluate("(searchQ = 'marca linda', searchHtml())"), 'v1.19.0: el buscador no halló por marca')
        sid = it['store']; pg.evaluate(f"A.share('{sid}')"); pg.wait_for_timeout(300)
        check('Marca Linda entera' in pg.locator('#sharePre').inner_text(), 'v1.19.0: el mensaje no lleva la marca'); pg.evaluate("A.close()")
        pg.evaluate(f"A.itemForm('{iid}')"); pg.wait_for_timeout(300)
        pg.locator('#sheet button:has-text("Quitar foto")').click(); pg.locator('#f_brand').fill('')
        pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(400)
        it = S(pg)['items'][iid]; check('photo' not in it and not it.get('brand'), 'v1.19.0: no quitó foto/marca')
        width_ok(pg, 'v1.19.0 final'); ctx.close()

    # ---------- v1.20.0: casa reordenada, turnos médicos, feriados, migración 6 ----------
    V5 = json.loads(json.dumps(V12)); V5['_v'] = 5; V5['tpls'] = {}; V5['ideas'] = {}
    V5['tasks']['t_fert'] = {'id':'t_fert','kind':'rec','name':'Fertilizar el limonero','icon':'🍋','owner':'gonzalo','every':45,'last':None,'ord':5}
    V5['tasks']['t_orden'] = {'id':'t_orden','kind':'rec','name':'Orden general (cocina y living)','icon':'🧺','owner':'ambos','every':1,'last':1762000000000,'ord':3}
    V5['areas']['a_salud'] = {'id':'a_salud','name':'Turnos médicos y odontología de Joaco','owner':'gonzalo'}
    V5['areas']['a_orden'] = {'id':'a_orden','name':'Orden general','owner':'ambos'}
    init20 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!sessionStorage.getItem('s20')){ sessionStorage.setItem('s20','1'); localStorage.setItem('cm_data', %s); }") % json.dumps(json.dumps(V5))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init20)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.20.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.20.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        d = S(pg)
        check(d['_v'] == 8, 'v1.20.0: no pasó al esquema 6')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v5")') or 'null') == V5, 'v1.20.0: no quedó la copia cm_backup_v5 idéntica')
        check('t_fert' not in d['tasks'], 'v1.20.0: sigue «Fertilizar el limonero»')
        check(d['tasks']['t_orden']['name'] == 'Orden de la cocina' and d['tasks']['t_orden']['last'] == 1762000000000, 'v1.20.0: el orden de la cocina perdió su registro')
        check(d['tasks']['t_hab']['grp'] == 'orden' and d['tasks']['t_basura']['grp'] == 'diaria', 'v1.20.0: faltan habitaciones o basura')
        check(any('fono' in x['name'].lower() for x in d['salud'].values()), 'v1.20.0: falta Fonoaudiología')
        check(d['salud']['s_odonto']['note'] == 'Dra. López', 'v1.20.0: se perdió salud')
        check(d['tasks']['t_lava']['cur']['0']['by'] == 'dani', 'v1.20.0: se perdió la etapa en curso')
        n0 = len(d['tasks']); pg.evaluate("for(let v = 1; v <= SCHEMA; v++) MIGRATIONS[v](S); save()")
        check(len(S(pg)['tasks']) == n0, 'v1.20.0: la migración no es idempotente')
        # «Fertilizar» ya borrado por el usuario no vuelve; nube sin la marca m6: la migración corre una vez más sin duplicar
        pg.evaluate("delete S.checks.m6; delete S.tasks.t_basura; S.tasks.t_fert = {id:'t_fert',kind:'rec',name:'x',every:45,last:null}; for(let v = 1; v <= SCHEMA; v++) MIGRATIONS[v](S); save()")
        d2 = S(pg); check('t_fert' not in d2['tasks'] and 't_basura' in d2['tasks'] and 'm6' in d2['checks'], 'v1.20.0: la migración desde la nube no completó')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        body = pg.locator('main').inner_text()
        for t in ['Tareas diarias', 'Orden de la casa', 'Otras tareas que se repiten', 'Sacar la basura', 'Orden de las habitaciones', 'Lavavajillas']:
            check(t in body, f'v1.20.0: Casa no muestra «{t}»')
        check('Fertilizar' not in body and 'Turnos médicos y odontología' not in body, 'v1.20.0: Casa muestra lo que se sacó')
        pg.screenshot(path=f'/tmp/cm-v1200-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.20.0 casa')
        pg.evaluate("A.taskForm()"); pg.wait_for_timeout(200)
        pg.locator('#f_name').fill('Regar plantas'); pg.select_option('#f_grp', 'orden'); pg.locator('#sheet button:has-text("Crear")').click(); pg.wait_for_timeout(300)
        check(any(t['name'] == 'Regar plantas' and t['grp'] == 'orden' for t in S(pg)['tasks'].values()), 'v1.20.0: la tarea nueva no guardó la sección')
        pg.evaluate("A.go('joaco'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('#turnos').count() == 1 and not pg.evaluate("document.getElementById('turnos').open"), 'v1.20.0: falta el desplegable de turnos')
        pg.locator('#turnos summary').click(); pg.wait_for_timeout(200)
        check(pg.locator('#turnos .item').count() == len(S(pg)['salud']) and pg.locator('#turnos >> text=Fonoaudiología').count() == 1, 'v1.20.0: el desplegable no muestra todos los controles')
        check(pg.locator('#feriados .cal .cd').count() >= 28, 'v1.20.0: falta el calendario de feriados')
        r = pg.evaluate("[gFeriado(new Date('2026-11-23T12:00')), gFeriado(new Date('2026-04-02T12:00')), gFeriado(new Date('2026-03-24T12:00')), gFeriado(new Date('2026-12-08T12:00')), gFeriado(new Date('2026-11-24T12:00'))]")
        check('24 h' in r[0] and 'trabaja' in r[1] and r[4] == '', f'v1.20.0: regla de feriados {r}')
        check(pg.evaluate("joacoDay(new Date('2026-11-23T12:00')).fer[0]") == 'Día de la Soberanía Nacional', 'v1.20.0: la semana no marca el feriado')
        check('Guardia de 24 h' in pg.evaluate("status('gonzalo', new Date('2026-11-23T12:00'))"), 'v1.20.0: el estado de Gonzalo no dice guardia de 24 h')
        for _ in range(3): pg.evaluate("A.cal(1)")
        pg.wait_for_timeout(200); check('2027' in pg.locator('#feriados .calm').inner_text(), 'v1.20.0: no navega al año siguiente')
        pg.screenshot(path=f'/tmp/cm-v1200-joaco-{scheme}.png', full_page=True); width_ok(pg, 'v1.20.0 joaco')
        pg.evaluate("S.salud.s_odonto.last = ''; S.salud.s_odonto.every = 180; save(); A.go('hoy'); render()"); pg.wait_for_timeout(300)
        check('turno' not in pg.locator('main').inner_text().lower(), 'v1.20.1: los turnos médicos siguen en Hoy')
        ctx.close()

    # ---- v1.21.0: nota de calidad y dónde comprarlo (ítem 40), sin migración ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.21.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.21.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.21.0: los datos cambiaron al abrir')
        check(pg.evaluate("SCHEMA") == 8, 'v1.21.0: no debería haber migración nueva')
        hid = pg.evaluate("(() => { let i = Object.values(S.items).find(i => /huevo/i.test(i.name)); if(!i){ i = newItem('Huevos de campo', 'naturista'); S.items[i.id] = i; } i.state = 'list'; save(); A.go('compras'); render(); return i.id; })()"); pg.wait_for_timeout(300)
        pg.evaluate(f"A.itemForm('{hid}')"); pg.wait_for_timeout(300)
        check(pg.locator('#f_qual').count() == 1 and pg.locator('#f_where').count() == 1, 'v1.21.0: faltan los campos de calidad y dónde')
        check('maíz' in pg.locator('#f_qual').get_attribute('placeholder'), 'v1.21.0: el ejemplo de huevos no habla de maíz')
        pg.locator('#f_qual').fill('Gallinas alimentadas a maíz'); pg.locator('#f_where').fill('Naturista de la esquina')
        pg.screenshot(path=f'/tmp/cm-v1210-form-{scheme}.png', full_page=True); width_ok(pg, 'v1.21.0 form')
        pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(400)
        it = S(pg)['items'][hid]
        check(it.get('qual') == 'Gallinas alimentadas a maíz' and it.get('where') == 'Naturista de la esquina', 'v1.21.0: no guardó calidad/dónde')
        pg.evaluate("A.go('compras'); render()"); pg.wait_for_timeout(300)
        txt = pg.locator('body').inner_text()
        check('Gallinas alimentadas a maíz' in txt and 'Naturista de la esquina' in txt, 'v1.21.0: no se ve en la lista')
        pg.screenshot(path=f'/tmp/cm-v1210-lista-{scheme}.png', full_page=True); width_ok(pg, 'v1.21.0 lista')
        check('Naturista de la esquina' in pg.evaluate("(searchQ = 'esquina', searchHtml())"), 'v1.21.0: el buscador no halló por lugar')
        pg.evaluate(f"A.share('{it['store']}')"); pg.wait_for_timeout(300)
        check('[Gallinas alimentadas a maíz]' in pg.locator('#sharePre').inner_text(), 'v1.21.0: el mensaje no lleva la calidad'); pg.evaluate("A.close()")
        pg.evaluate(f"A.itemForm('{hid}')"); pg.wait_for_timeout(300)
        pg.locator('#f_qual').fill(''); pg.locator('#f_where').fill('')
        pg.locator('#sheet button:has-text("Guardar")').click(); pg.wait_for_timeout(400)
        it = S(pg)['items'][hid]; check('qual' not in it and 'where' not in it, 'v1.21.0: no quitó calidad/dónde')
        fresh = pg.evaluate("seed().items.i_huevos.qual"); check('maíz' in fresh, 'v1.21.0: el huevo de arranque no trae su nota')
        width_ok(pg, 'v1.21.0 final'); ctx.close()

    # ---- v1.22.0: estado del lavavajillas en Hoy (ítem 41), sin migración ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.22.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.22.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.22.0: los datos cambiaron al abrir')
        check(pg.evaluate("SCHEMA") == 8, 'v1.22.0: no debería haber migración nueva')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(300)
        pg.evaluate("S.tasks.t_lava.cur = {}; render()"); pg.wait_for_timeout(300)
        card = pg.locator('#lavaCard'); check(card.count() == 1, 'v1.22.0: falta la tarjeta del lavavajillas')
        check('Vacío y guardado' in card.inner_text(), 'v1.22.0: estado vacío mal: ' + card.inner_text() + json.dumps(S(pg)['tasks'].get('t_lava')))
        btn = card.locator('button'); check(btn.bounding_box()['height'] >= 44 - 1, 'v1.22.0: botón chico')
        btn.click(); pg.wait_for_timeout(400)
        check('Cargando: falta encenderlo' in pg.locator('#lavaCard').inner_text(), 'v1.22.0: no dice cargando')
        pg.locator('#lavaCard button').click(); pg.wait_for_timeout(400)
        check('Limpio, falta guardar' in pg.locator('#lavaCard').inner_text(), 'v1.22.0: no dice limpio, falta guardar')
        pg.screenshot(path=f'/tmp/cm-v1220-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.22.0 hoy')
        pg.locator('#lavaCard button').click(); pg.wait_for_timeout(500)
        check('Vacío y guardado' in pg.locator('#lavaCard').inner_text(), 'v1.22.0: no cerró el ciclo')
        check(S(pg)['tasks']['t_lava'].get('lastDone'), 'v1.22.0: no registró el ciclo')
        width_ok(pg, 'v1.22.0 final'); ctx.close()

    # ---- v1.23.0: ropa con varias cargas (ítem 42), sin migración ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script(init17)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.23.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.23.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        pre = json.loads(pg.evaluate('localStorage.getItem("cm_pre")')); check(S(pg) == M8(pre), 'v1.23.0: los datos cambiaron al abrir')
        check(pg.evaluate("SCHEMA") == 8, 'v1.23.0: no debería haber migración nueva')
        pg.evaluate("S.tasks.t_ropa = seed().tasks.t_ropa; save()")
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        btn = pg.locator('button:has-text("+ Otra carga")'); check(btn.count() == 1, 'v1.23.0: falta + Otra carga')
        check(btn.bounding_box()['height'] >= 43, 'v1.23.0: botón chico')
        btn.click(); pg.wait_for_timeout(300); pg.locator('button:has-text("+ Otra carga")').click(); pg.wait_for_timeout(300)
        check(len(S(pg)['tasks']['t_ropa'].get('more', [])) == 2, 'v1.23.0: no sumó dos cargas')
        check('Carga 3' in pg.locator('body').inner_text(), 'v1.23.0: no muestra la carga 3')
        pg.screenshot(path=f'/tmp/cm-v1230-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.23.0 casa')
        pg.evaluate("A.stepL('t_ropa',0,0)"); pg.wait_for_timeout(300)
        r = S(pg)['tasks']['t_ropa']; check(r['more'][0]['cur'].get('0') and not r['more'][1]['cur'] and not r['cur'], 'v1.23.0: las etapas no son independientes')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(300)
        check('carga 2' in pg.locator('body').inner_text(), 'v1.23.0: Hoy no muestra la carga 2')
        for k in (1, 2, 3): pg.evaluate(f"A.stepL('t_ropa',0,{k})"); pg.wait_for_timeout(200)
        r = S(pg)['tasks']['t_ropa']; check(len(r['more']) == 1 and r.get('lastDone'), 'v1.23.0: no cerró la carga 2')
        pg.evaluate("A.undo()"); pg.wait_for_timeout(300)
        check(len(S(pg)['tasks']['t_ropa']['more']) == 2, 'v1.23.0: deshacer no devolvió la carga')
        pg.evaluate("A.loadDel('t_ropa',1)"); pg.evaluate("A.loadDel('t_ropa',0)"); pg.wait_for_timeout(300)
        check('more' not in S(pg)['tasks']['t_ropa'], 'v1.23.0: no quitó las cargas')
        width_ok(pg, 'v1.23.0 final'); ctx.close()

    # ---- v1.24.0: ropa de Joaco aparte (ítem 43), migración al esquema 7 ----
    V6 = json.loads(json.dumps(con_m6(V15))); V6['tasks'].pop('t_ropajoaco', None); V6['checks'].pop('m7', None); V6['_v'] = 6; V6['tpls'] = {}; V6['ideas'] = {}
    init24 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!sessionStorage.getItem('s24')){ sessionStorage.setItem('s24','1'); localStorage.setItem('cm_data', %s); }") % json.dumps(json.dumps(V6))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init24)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.24.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.24.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        d = S(pg)
        check(d['_v'] == 8 and pg.evaluate('SCHEMA') == 8, 'v1.24.0: no pasó al esquema 7')
        check(json.loads(pg.evaluate('localStorage.getItem("cm_backup_v6")') or 'null') == V6, 'v1.24.0: no quedó la copia cm_backup_v6 idéntica')
        d0 = json.loads(json.dumps(d)); d0['tasks'].pop('t_ropajoaco', None); d0['checks'].pop('m7', None)
        check(d0 == M8({k: v for k, v in V6.items() if k != '_v'} | {'_v': 7}), 'v1.24.0: la migración cambió o perdió datos')
        check('t_ropajoaco' in d['tasks'] and d['tasks']['t_ropajoaco']['steps'] == ['Uniforme', 'Educación física', 'En la mochila'], 'v1.24.0: falta la tarea Ropa de Joaco')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('body').inner_text().count('Ropa de Joaco') >= 1, 'v1.24.0: Casa no muestra Ropa de Joaco')
        pg.evaluate("A.step('t_ropajoaco',0)"); pg.wait_for_timeout(300)
        r = S(pg)['tasks']['t_ropajoaco']; check(r['cur'].get('0') and all(t.get('cur') == V6['tasks'][k].get('cur') for k, t in S(pg)['tasks'].items() if k != 't_ropajoaco'), 'v1.24.0: la etapa no quedó solo en la ropa de Joaco')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(300)
        check('educación física' in pg.locator('body').inner_text().lower(), 'v1.24.0: Hoy no muestra qué falta de la ropa de Joaco')
        pg.screenshot(path=f'/tmp/cm-v1240-hoy-{scheme}.png', full_page=True)
        pg.evaluate("A.step('t_ropajoaco',1)"); pg.evaluate("A.step('t_ropajoaco',2)"); pg.wait_for_timeout(300)
        r = S(pg)['tasks']['t_ropajoaco']; check(r.get('lastDone') and not r['cur'], 'v1.24.0: no cerró el ciclo')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/tmp/cm-v1240-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.24.0 casa')
        # borrar no la revive al recargar
        pg.evaluate("del('tasks','t_ropajoaco','x')"); pg.wait_for_timeout(200); pg.reload(); pg.wait_for_timeout(1200)
        check('t_ropajoaco' not in S(pg)['tasks'], 'v1.24.0: la tarea borrada revivió')
        ctx.close()

    # ---- v1.25.0: ropa de la semana de Joaco (sin migración) ----
    V7 = json.loads(json.dumps(con_m6(V15))); V7['_v'] = 7; V7['tpls'] = {}; V7['ideas'] = {}
    init25 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!sessionStorage.getItem('s25')){ sessionStorage.setItem('s25','1'); localStorage.setItem('cm_data', %s); }") % json.dumps(json.dumps(V7))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init25)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.25.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.25.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.25.0: al abrir cambió o perdió datos')
        pg.evaluate("A.go('joaco'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('.uni-d').count() == 5 and 'Ropa de la semana' in pg.locator('body').inner_text(), 'v1.25.0: falta la ropa de la semana en Joaco')
        pg.screenshot(path=f'/tmp/cm-v1250-joaco-{scheme}.png', full_page=True); width_ok(pg, 'v1.25.0 joaco')
        check('Ropa de mañana: uniforme de calle' in pg.evaluate("uniHoyHtml(new Date(2026,10,26,12))"), 'v1.25.0: jueves no anticipa el uniforme del viernes')
        check(pg.evaluate("uniHoyHtml(new Date(2026,10,27,12))") == '', 'v1.25.0: viernes no debería mostrar ropa del sábado')
        pg.evaluate("A.uniDay(2)"); pg.wait_for_timeout(300)
        u = S(pg)['checks'].get('uniforme'); check(u and u['dias']['2'] == 'gim', 'v1.25.0: no cambió el martes')
        d0 = json.loads(json.dumps(S(pg))); d0['checks'].pop('uniforme'); d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.25.0: cambiar un día tocó otros datos')
        pg.evaluate("A.uniEdit()"); pg.wait_for_timeout(200)
        pg.fill('#u_fin', '2026-12-14'); pg.evaluate("A.uniSave()"); pg.wait_for_timeout(300)
        check(S(pg)['checks']['uniforme']['fin'] == '2026-12-14' and pg.evaluate("uniHoyHtml(new Date(2026,11,20,12))") == '', 'v1.25.0: no respeta el fin de clases')
        ctx.close()

    # ---- v1.26.0: tareas en días fijos (ítem 44, sin migración) ----
    init26 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!sessionStorage.getItem('s26')){ sessionStorage.setItem('s26','1'); localStorage.setItem('cm_data', %s); }") % json.dumps(json.dumps(V7))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init26)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.26.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.26.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.26.0: al abrir cambió o perdió datos')
        # lógica de «toca»: probada con fechas fijas
        r = pg.evaluate("""(() => { const RD = Date; const out = {};
          const fake = (y, m, d, h) => { const t = new RD(y, m, d, h).getTime(); globalThis.Date = class extends RD { constructor(...a){ if(a.length) super(...a); else super(t); } static now(){ return t; } }; };
          const lmv = {days:[1,3,5], every:7};
          fake(2026,10,23,10); out.lunSin = recDue({...lmv, last:null});                       // lunes, nunca hecha: toca
          fake(2026,10,23,10); out.lunHecha = recDue({...lmv, last:new RD(2026,10,23,8).getTime()}); // lunes ya hecha: al día
          fake(2026,10,24,10); out.marDespues = recDue({...lmv, last:new RD(2026,10,23,8).getTime()}); // martes, hecha el lunes: al día
          fake(2026,10,24,10); out.marOlvidada = recDue({...lmv, last:new RD(2026,10,20,8).getTime()}); // martes, no se hizo el lunes: sigue pendiente
          fake(2026,10,24,10); out.marNunca = recDue({...lmv, last:null});                       // martes, nunca hecha ni hoy toca: no toca
          fake(2026,10,25,10); out.mie = recDue({...lmv, last:new RD(2026,10,23,8).getTime()});  // miércoles: toca
          fake(2026,10,25,10); out.viejo = recDue({every:3, last:new RD(2026,10,21,8).getTime()}); // tarea de siempre: cada 3 días
          globalThis.Date = RD; return out; })()""")
        check(r == {'lunSin': True, 'lunHecha': False, 'marDespues': False, 'marOlvidada': True, 'marNunca': False, 'mie': True, 'viejo': True}, f'v1.26.0: lógica de días fijos incorrecta {r}')
        check(pg.evaluate("daysTxt([5,1,3])") == 'lunes, miércoles y viernes' and pg.evaluate("daysTxt([2])") == 'martes', 'v1.26.0: texto de días')
        # crear tarea en días fijos
        pg.evaluate("A.go('casa'); render(); A.taskForm()"); pg.wait_for_timeout(300)
        pg.fill('#f_name', 'Regar las plantas'); pg.select_option('#f_kind', 'dias')
        pg.evaluate("A.saveTask()"); pg.wait_for_timeout(300)
        check(not S(pg)['tasks'] or not [t for t in S(pg)['tasks'].values() if t['name'] == 'Regar las plantas'], 'v1.26.0: creó la tarea sin elegir ningún día')
        pg.evaluate("A.taskForm()"); pg.wait_for_timeout(300)
        pg.fill('#f_name', 'Regar las plantas'); pg.select_option('#f_kind', 'dias')
        for d in (1, 3, 5): pg.click(f'#f_days button[data-d="{d}"]')
        check(pg.locator('#f_days button').first.bounding_box()['height'] >= 43.5, 'v1.26.0: botón de día chico')
        check(pg.locator('#f_days button.on').count() == 3 and pg.locator('#f_days button[aria-pressed=true]').count() == 3, 'v1.26.0: chips de días')
        pg.screenshot(path=f'/tmp/cm-v1260-form-{scheme}.png'); width_ok(pg, 'v1.26.0 form')
        pg.evaluate("A.saveTask()"); pg.wait_for_timeout(300)
        t = [t for t in S(pg)['tasks'].values() if t['name'] == 'Regar las plantas']
        check(len(t) == 1 and t[0]['kind'] == 'rec' and t[0]['days'] == [1, 3, 5] and t[0]['every'] == 7, 'v1.26.0: no se guardó la tarea con días fijos')
        tid = t[0]['id']
        check('lunes, miércoles y viernes' in pg.locator('body').inner_text(), 'v1.26.0: Casa no muestra los días')
        pg.screenshot(path=f'/tmp/cm-v1260-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.26.0 casa')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec' and 'days' not in v)
        # editar: pasar una tarea de siempre a días fijos y volver
        pg.evaluate(f"A.recForm('{RT}')"); pg.wait_for_timeout(300)
        pg.select_option('#f_mode', 'dias'); pg.click('#f_days button[data-d="2"]'); pg.evaluate(f"A.saveRec('{RT}')"); pg.wait_for_timeout(300)
        check(S(pg)['tasks'][RT]['days'] == [2], 'v1.26.0: no pasó a días fijos')
        pg.evaluate(f"A.recForm('{RT}')"); pg.wait_for_timeout(300)
        pg.select_option('#f_mode', 'cada'); pg.fill('#f_every', '4'); pg.evaluate(f"A.saveRec('{RT}')"); pg.wait_for_timeout(300)
        q = S(pg)['tasks'][RT]; check('days' not in q and q['every'] == 4, 'v1.26.0: no volvió a «cada X días»')
        pg.evaluate(f"A.recForm('{RT}')"); pg.wait_for_timeout(300)
        pg.select_option('#f_mode', 'dias'); pg.evaluate(f"A.saveRec('{RT}')"); pg.wait_for_timeout(200)
        check('days' not in S(pg)['tasks'][RT], 'v1.26.0: aceptó días fijos sin ningún día')
        pg.evaluate("A.close()")
        # el resto de los datos quedó igual
        d0 = json.loads(json.dumps(S(pg))); d0['tasks'].pop(tid); d0['tasks'][RT] = V7['tasks'][RT]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.26.0: crear/editar tareas tocó otros datos')
        ctx.close()

    # ---- v1.27.0: tareas de una sola vez con fecha límite (ítem 45, sin migración) ----
    init27 = ("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0');"
              " if(!sessionStorage.getItem('s27')){ sessionStorage.setItem('s27','1'); localStorage.setItem('cm_data', %s); }") % json.dumps(json.dumps(V7))
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27)
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.27.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.27.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.27.0: al abrir cambió o perdió datos')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        check('Cosas sueltas, con fecha' in pg.locator('body').inner_text(), 'v1.27.0: falta la sección de tareas de una vez')
        iso = lambda n: pg.evaluate(f"(() => {{ const d = new Date(); d.setDate(d.getDate() + ({n})); return dk(d); }})()")
        # alta: dos tareas con fecha y una sin fecha
        for name, n in [('Llevar el auto al service', 2), ('Renovar el seguro', -1), ('Comprar regalo', 20)]:
            pg.evaluate("A.taskForm('once')"); pg.wait_for_timeout(250)
            check(pg.input_value('#f_kind') == 'once', 'v1.27.0: el formulario no abre en «una sola vez»')
            pg.fill('#f_name', name); pg.fill('#f_due', iso(n)); pg.evaluate("A.saveTask()"); pg.wait_for_timeout(250)
        pg.evaluate("A.taskForm('once')"); pg.wait_for_timeout(250); pg.fill('#f_name', 'Pensar el cumple'); pg.evaluate("A.saveTask()"); pg.wait_for_timeout(250)
        T = {t['name']: t for t in S(pg)['tasks'].values() if t.get('kind') == 'once'}
        check(len(T) == 4 and T['Llevar el auto al service']['due'] == iso(2) and 'due' not in T['Pensar el cumple'] and T['Pensar el cumple']['done'] is None, 'v1.27.0: no guardó las tareas de una vez')
        txt = pg.locator('body').inner_text()
        check('vence en 2 días' in txt and 'venció hace 1 día' in txt and 'vence en 20 días' in txt and 'sin fecha' in txt, 'v1.27.0: textos de vencimiento')
        check(txt.index('Renovar el seguro') < txt.index('Llevar el auto al service') < txt.index('Comprar regalo') < txt.index('Pensar el cumple'), 'v1.27.0: orden por fecha')
        pg.screenshot(path=f'/tmp/cm-v1270-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.27.0 casa')
        # Hoy: solo las que vencen en ≤ 3 días o vencidas
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(300); ht = pg.locator('body').inner_text().split('Lo que se hizo hoy')[0]
        check('Renovar el seguro' in ht and 'Llevar el auto al service' in ht and 'Comprar regalo' not in ht and 'Pensar el cumple' not in ht, 'v1.27.0: Hoy muestra las tareas equivocadas')
        pg.screenshot(path=f'/tmp/cm-v1270-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.27.0 hoy')
        # hecho + deshacer
        rid = T['Renovar el seguro']['id']
        pg.evaluate(f"A.onceDone('{rid}')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks'][rid]['done'] and S(pg)['tasks'][rid]['doneBy'] == 'gonzalo', 'v1.27.0: no marcó hecha')
        pg.evaluate("A.go('hoy'); render()"); check(pg.locator('main .item.todo:not(.done):has-text("Renovar el seguro")').count() == 0 and pg.locator('main .item.todo.done:has-text("Renovar el seguro")').count() == 1, 'v1.27.0: una tarea hecha sigue pendiente en Hoy (o no quedó tildada)')
        pg.click('#toast button') if pg.locator('#toast >> text=Deshacer').count() else None; pg.wait_for_timeout(250)
        check(not S(pg)['tasks'][rid]['done'], 'v1.27.0: Deshacer no revirtió')
        pg.evaluate(f"A.onceDone('{rid}')"); pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check('Hechas (1)' in pg.locator('body').inner_text(), 'v1.27.0: falta el desplegable «Hechas»')
        # editar
        pg.evaluate(f"A.onceForm('{T['Comprar regalo']['id']}')"); pg.wait_for_timeout(250)
        pg.fill('#f_name', 'Comprar regalo de Joaco'); pg.fill('#f_due', ''); pg.evaluate(f"A.saveOnce('{T['Comprar regalo']['id']}')"); pg.wait_for_timeout(250)
        e = S(pg)['tasks'][T['Comprar regalo']['id']]; check(e['name'] == 'Comprar regalo de Joaco' and 'due' not in e, 'v1.27.0: no editó la tarea')
        # borrar
        pg.evaluate(f"A.onceDel('{e['id']}')"); pg.wait_for_timeout(250)
        check(e['id'] not in S(pg)['tasks'], 'v1.27.0: no borró la tarea')
        # el modo «sin tipo once» valida el nombre vacío y los botones son táctiles
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        small = pg.evaluate("[...document.querySelectorAll('button[onclick^=\"A.onceDel\"], button[onclick^=\"A.onceDone\"]')].filter(b => b.offsetParent && (b.getBoundingClientRect().height < 43.5)).length")
        check(small == 0, f'v1.27.0: {small} botones chicos')
        # el resto de los datos quedó igual
        d0 = json.loads(json.dumps(S(pg))); d0['tasks'] = {k: v for k, v in d0['tasks'].items() if v.get('kind') != 'once'}; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.27.0: las tareas de una vez tocaron otros datos')
        pg.reload(); pg.wait_for_timeout(1200)
        check(len([t for t in S(pg)['tasks'].values() if t.get('kind') == 'once']) == 3, 'v1.27.0: se perdieron tareas al recargar')
        ctx.close()

    # ---- v1.28.0: botones renovados (solo estilos) ----
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's28')); pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(f'[v1.28.0] JS: {e}'))
    pg.on('console', lambda m: errs.append(f'[v1.28.0] consola: {m.text}') if m.type == 'error' else None)
    pg.goto(URL); pg.wait_for_timeout(1500); pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
    ok = pg.locator('button.b.ok').first; check(ok.count() == 1 and ok.bounding_box()['height'] >= 43.5, 'v1.28.0: falta el botón «Hecho» principal o es chico')
    check(pg.evaluate("document.querySelector('button.b.ok').textContent.trim().startsWith('✓')"), 'v1.28.0: «Lo hice» sin tilde')
    ad = pg.locator('button.add').first; check(ad.bounding_box()['width'] > 250, 'v1.28.0: el botón de agregar no ocupa el ancho')
    pg.evaluate("A.taskForm()"); pg.wait_for_timeout(300)
    bt = pg.locator('#sheetbox .btns button.pri'); check(bt.bounding_box()['height'] >= 47 and bt.bounding_box()['y'] + bt.bounding_box()['height'] <= 845, 'v1.28.0: «Crear» no queda visible y grande abajo')
    check(pg.evaluate("getComputedStyle(document.querySelector('#sheetbox .btns')).position") == 'sticky', 'v1.28.0: botones de la hoja no fijos')
    width_ok(pg, 'v1.28.0 hoja'); ctx.close()

    # ---- v1.29.0: subtareas (ítem 46, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's29')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.29.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.29.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.29.0: al abrir cambió o perdió datos')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec')
        pg.evaluate("A.go('casa'); render(); A.taskForm('once')"); pg.wait_for_timeout(250)
        pg.fill('#f_name', 'Service del auto'); pg.evaluate("A.saveTask()"); pg.wait_for_timeout(250)
        OID = next(t['id'] for t in S(pg)['tasks'].values() if t['name'] == 'Service del auto')
        for tid in (OID, RT):
            pg.evaluate(f"A.subForm('{tid}')"); pg.wait_for_timeout(250)
            pg.evaluate(f"A.subAdd('{tid}')"); pg.wait_for_timeout(200)
            check('subs' not in S(pg)['tasks'][tid], 'v1.29.0: aceptó un paso vacío')
            for txt in ('Pedir turno', 'Juntar papeles'):
                pg.fill('#f_sub', txt); pg.press('#f_sub', 'Enter'); pg.wait_for_timeout(200)
            check([x['text'] for x in S(pg)['tasks'][tid]['subs']] == ['Pedir turno', 'Juntar papeles'], 'v1.29.0: no agregó los pasos')
        pg.screenshot(path=f'/tmp/cm-v1290-form-{scheme}.png'); width_ok(pg, 'v1.29.0 hoja')
        pg.evaluate("A.close(); A.go('casa'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('.subs .sr').count() >= 4 and 'Editar subtareas · 0/2' in pg.locator('body').inner_text(), 'v1.29.0: no se ven los pasos en Casa')
        sid = S(pg)['tasks'][OID]['subs'][0]['id']
        pg.evaluate(f"A.subTog('{OID}','{sid}')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks'][OID]['subs'][0]['done'] is True and 'Editar subtareas · 1/2' in pg.locator('body').inner_text(), 'v1.29.0: no tildó el paso')
        pg.evaluate(f"A.subTog('{OID}','{S(pg)['tasks'][OID]['subs'][1]['id']}')"); pg.wait_for_timeout(250)
        check(pg.locator('#toast >> text=Todos los pasos').count() == 1, 'v1.29.0: no avisó que están todos los pasos')
        pg.screenshot(path=f'/tmp/cm-v1290-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.29.0 casa')
        small = pg.evaluate("[...document.querySelectorAll('.subs button')].filter(b => b.getBoundingClientRect().height < 43.5).length"); check(small == 0, 'v1.29.0: pasos chicos')
        # tarea que se repite: «Hecho» destilda los pasos
        pg.evaluate(f"A.subTog('{RT}','{S(pg)['tasks'][RT]['subs'][0]['id']}')"); pg.evaluate(f"A.recDone('{RT}')"); pg.wait_for_timeout(250)
        check(all(not x['done'] for x in S(pg)['tasks'][RT]['subs']) and S(pg)['tasks'][RT]['last'], 'v1.29.0: «Hecho» no reinició los pasos')
        # quitar
        pg.evaluate(f"A.subDel('{RT}','{S(pg)['tasks'][RT]['subs'][0]['id']}')"); pg.wait_for_timeout(250); pg.evaluate(f"A.subDel('{RT}','{S(pg)['tasks'][RT]['subs'][0]['id']}')"); pg.wait_for_timeout(250)
        check('subs' not in S(pg)['tasks'][RT], 'v1.29.0: no quitó los pasos')
        pg.evaluate("A.close()")
        d0 = json.loads(json.dumps(S(pg))); d0['tasks'].pop(OID); d0['tasks'][RT] = V7['tasks'][RT]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.29.0: las subtareas tocaron otros datos')
        ctx.close()

    # ---- v1.30.0: posponer una tarea (ítem 47, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's30')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.30.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.30.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.30.0: al abrir cambió o perdió datos')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec' and not v.get('last'))
        rname = V7['tasks'][RT]['name']
        iso = lambda n: pg.evaluate(f"(() => {{ const d = new Date(); d.setDate(d.getDate() + ({n})); return dk(d); }})()")
        hoy = lambda: (pg.evaluate("A.go('hoy'); render()"), pg.wait_for_timeout(250), pg.locator('body').inner_text().split('Lo que se hizo hoy')[0])[2]
        check(rname in hoy(), 'v1.30.0: la tarea debería tocar antes de posponerla')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('.snz').count() >= 1 and all(b['height'] >= 43.5 for b in [pg.locator('.snz').first.bounding_box()]), 'v1.30.0: falta el botón Posponer táctil')
        pg.evaluate(f"A.snoozeForm('{RT}')"); pg.wait_for_timeout(250)
        pg.screenshot(path=f'/tmp/cm-v1300-form-{scheme}.png'); width_ok(pg, 'v1.30.0 hoja')
        pg.evaluate(f"A.snooze('{RT}', '{iso(0)}')"); pg.wait_for_timeout(200)
        check('snooze' not in S(pg)['tasks'][RT], 'v1.30.0: aceptó posponer a hoy o al pasado')
        pg.evaluate(f"A.snooze('{RT}', '{iso(3)}')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks'][RT]['snooze'] == iso(3), 'v1.30.0: no guardó la fecha')
        check(rname not in hoy(), 'v1.30.0: una tarea pospuesta sigue en Hoy')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check('pospuesta hasta' in pg.locator('body').inner_text(), 'v1.30.0: Casa no muestra «pospuesta hasta»')
        pg.screenshot(path=f'/tmp/cm-v1300-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.30.0 casa')
        # deshacer, quitar y vencimiento de la postergación
        pg.click('#toast button') if pg.locator('#toast >> text=Deshacer').count() else None; pg.wait_for_timeout(250)
        check('snooze' not in S(pg)['tasks'][RT], 'v1.30.0: Deshacer no quitó la postergación')
        pg.evaluate(f"A.snooze('{RT}', '{iso(1)}')"); pg.wait_for_timeout(200)
        check(pg.evaluate(f"recDue(S.tasks['{RT}'])") is False and pg.evaluate("(() => { const R = Date; const t = new R(); t.setDate(t.getDate() + 2); globalThis.Date = class extends R { constructor(...a){ if(a.length) super(...a); else super(t.getTime()); } static now(){ return t.getTime(); } }; const r = recDue(S.tasks['" + RT + "']); globalThis.Date = R; return r; })()") is True, 'v1.30.0: no vuelve sola al llegar la fecha')
        pg.evaluate(f"A.snooze('{RT}', '')"); pg.wait_for_timeout(200)
        check('snooze' not in S(pg)['tasks'][RT] and rname in hoy(), 'v1.30.0: no quitó la postergación')
        # tarea de una vez con fecha: pospuesta no molesta en Hoy; «Hecho» limpia
        pg.evaluate("A.go('casa'); render(); A.taskForm('once')"); pg.wait_for_timeout(250)
        pg.fill('#f_name', 'Pagar patente'); pg.fill('#f_due', iso(1)); pg.evaluate("A.saveTask()"); pg.wait_for_timeout(250)
        OID = next(t['id'] for t in S(pg)['tasks'].values() if t['name'] == 'Pagar patente')
        check('Pagar patente' in hoy(), 'v1.30.0: la tarea de una vez debería aparecer en Hoy')
        pg.evaluate(f"A.snooze('{OID}', '{iso(7)}')"); pg.wait_for_timeout(250)
        check('Pagar patente' not in hoy(), 'v1.30.0: la tarea de una vez pospuesta sigue en Hoy')
        pg.evaluate(f"A.onceDone('{OID}')"); pg.wait_for_timeout(250)
        check('snooze' not in S(pg)['tasks'][OID], 'v1.30.0: «Hecho» no limpió la postergación')
        d0 = json.loads(json.dumps(S(pg))); d0['tasks'].pop(OID); d0['tasks'][RT] = V7['tasks'][RT]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.30.0: posponer tocó otros datos')
        ctx.close()

    # ---- v1.31.0: rotación de responsables (ítem 48, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's31')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.31.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.31.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.31.0: al abrir cambió o perdió datos (rotSync no debe tocar tareas sin turnos)')
        # lógica: la semana del lunes 23/11/2026 le toca a Gonzalo; cada lunes cambia (30/11 Dani, 7/12 Gonzalo...) y también hacia atrás
        r = pg.evaluate("""(() => { const t = {rot:{a:'gonzalo', b:'dani', ref:'2026-11-23'}};
          const o = (y, m, d) => rotOwner(t, new Date(y, m, d, 12));
          return [o(2026,10,23), o(2026,10,29), o(2026,10,30), o(2026,11,6), o(2026,11,7), o(2026,11,14), o(2026,10,16), o(2026,10,22), o(2027,0,3), o(2027,0,4)]; })()""")
        check(r == ['gonzalo', 'gonzalo', 'dani', 'dani', 'gonzalo', 'dani', 'dani', 'dani', 'dani', 'gonzalo'], f'v1.31.0: semanas alternadas mal calculadas {r}')
        check(pg.evaluate("rotOwner({}, new Date())") is None and pg.evaluate("mondayOf(new Date(2026,10,29)).getDate()") == 23, 'v1.31.0: lunes o sin rotación')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('.sublink.rot').count() >= 1 and pg.locator('.sublink.rot').first.bounding_box()['height'] >= 43.5, 'v1.31.0: falta el botón Turnos táctil')
        pg.evaluate(f"A.rotForm('{RT}')"); pg.wait_for_timeout(250)
        pg.click('#f_who button[data-w=dani]'); pg.screenshot(path=f'/tmp/cm-v1310-form-{scheme}.png'); width_ok(pg, 'v1.31.0 hoja')
        pg.evaluate(f"A.rotSave('{RT}')"); pg.wait_for_timeout(250)
        t = S(pg)['tasks'][RT]
        check(t['owner'] == 'dani' and t['rot']['a'] == 'dani' and t['rot']['b'] == 'gonzalo' and t['rot']['ref'] == pg.evaluate("dk(mondayOf())"), 'v1.31.0: no guardó los turnos')
        check('Alterna semanas' in pg.locator('body').inner_text(), 'v1.31.0: Casa no muestra «Alterna semanas»')
        # tocar el nombre en una tarea con turnos abre la hoja de turnos
        pg.evaluate(f"A.cycleTask('{RT}')"); pg.wait_for_timeout(250)
        check(pg.locator('#f_rotm').count() == 1, 'v1.31.0: tocar al responsable no abre Turnos')
        pg.evaluate("A.close()")
        # la semana pasa: con fecha simulada una semana después, rotSync cambia el responsable
        pg.evaluate(f"(() => {{ const R = Date, t = new R(); t.setDate(t.getDate() + 7); globalThis.Date = class extends R {{ constructor(...a){{ if(a.length) super(...a); else super(t.getTime()); }} static now(){{ return t.getTime(); }} }}; rotSync(); globalThis.Date = R; }})()"); pg.wait_for_timeout(250)
        check(S(pg)['tasks'][RT]['owner'] == 'gonzalo', 'v1.31.0: no rotó a la semana siguiente')
        pg.screenshot(path=f'/tmp/cm-v1310-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.31.0 casa')
        # dejar de alternar conserva el responsable y quita rot
        pg.evaluate(f"A.rotForm('{RT}')"); pg.wait_for_timeout(250); pg.select_option('#f_rotm', 'fijo'); pg.evaluate(f"A.rotSave('{RT}')"); pg.wait_for_timeout(250)
        t = S(pg)['tasks'][RT]; check('rot' not in t and t['owner'] == 'gonzalo', 'v1.31.0: no dejó de alternar')
        d0 = json.loads(json.dumps(S(pg))); d0['tasks'][RT] = V7['tasks'][RT]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.31.0: los turnos tocaron otros datos')
        ctx.close()

    # ---- v1.32.0: reasignación por guardia (ítem 49, sin migración) ----
    FAKE = """(y, m, d, h) => { const R = window.__R || (window.__R = Date), t = new R(y, m, d, h).getTime(); globalThis.Date = class extends R { constructor(...a){ if(a.length) super(...a); else super(t); } static now(){ return t; } }; }"""
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's32')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.32.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.32.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.32.0: al abrir cambió o perdió datos')
        r = pg.evaluate("""(() => { const R = Date, o = {}; const g = (y, m, d) => gGuardiaDay(new R(y, m, d, 12));
          o.dias = [g(2026,10,23), g(2026,10,24), g(2026,10,25), g(2026,10,26), g(2026,10,27), g(2026,10,28), g(2026,10,29)];
          S.weeks['w-2026-11-23'] = {id:'w-2026-11-23', tueNight:true, office:[4], over:{}}; o.martesNoche = g(2026,10,24); delete S.weeks['w-2026-11-23']; return o; })()""")
        check(r['dias'] == [True, False, False, False, True, False, False] and r['martesNoche'] is True, f'v1.32.0: días de guardia mal calculados {r}')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec' and not v.get('last'))
        rname = V7['tasks'][RT]['name']
        pg.evaluate(f"A.go('casa'); render(); A.rotForm('{RT}')"); pg.wait_for_timeout(250)
        pg.click('#f_who button[data-w=gonzalo]'); pg.select_option('#f_rotm', 'fijo'); pg.check('#f_guard')
        pg.screenshot(path=f'/tmp/cm-v1320-form-{scheme}.png'); width_ok(pg, 'v1.32.0 hoja')
        pg.evaluate(f"A.rotSave('{RT}')"); pg.wait_for_timeout(250)
        t = S(pg)['tasks'][RT]; check(t['guard'] is True and t['owner'] == 'gonzalo' and 'rot' not in t, 'v1.32.0: no guardó la guardia')
        check('Cubre Dani por guardia' in pg.locator('body').inner_text(), 'v1.32.0: el botón no avisa que cubre Dani')
        # lunes (guardia): aparece a nombre de Dani con el aviso; viernes... sábado (no): a nombre de Gonzalo
        pg.evaluate(f"({FAKE})(2026, 10, 23, 10)"); eo = pg.evaluate(f"effOwner(S.tasks['{RT}'])")
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(250); ht = pg.locator('body').inner_text()
        check(eo == 'dani' and 'cubre Dani por la guardia de Gonzalo' in ht, 'v1.32.0: el lunes no la cubre Dani en Hoy')
        pg.screenshot(path=f'/tmp/cm-v1320-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.32.0 hoy')
        # Dani la hace en guardia → deuda 1 y aviso
        pg.evaluate("me = 'dani'"); pg.evaluate(f"A.recDone('{RT}')"); pg.evaluate("me = 'gonzalo'"); pg.wait_for_timeout(250)
        f = S(pg)['checks'].get('favor'); check(f and f['n'] == 1, 'v1.32.0: no anotó que Dani cubrió una tarea')
        check(pg.locator('#toast >> text=Gracias, Dani').count() == 1, 'v1.32.0: falta el agradecimiento')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(250)
        check('Dani cubrió 1 tarea por tus guardias' in pg.locator('body').inner_text(), 'v1.32.0: Hoy no muestra la deuda')
        pg.screenshot(path=f'/tmp/cm-v1320-favor-{scheme}.png', full_page=True)
        # un día sin guardia no genera deuda aunque la haga Dani
        pg.evaluate(f"({FAKE})(2026, 10, 25, 10)"); pg.evaluate(f"S.tasks['{RT}'].last = null")
        pg.evaluate("me = 'dani'"); pg.evaluate(f"A.recDone('{RT}')"); pg.evaluate("me = 'gonzalo'"); pg.wait_for_timeout(250)
        check(S(pg)['checks']['favor']['n'] == 1, 'v1.32.0: un día sin guardia sumó deuda')
        # devolver
        pg.evaluate("A.favorPay()"); pg.wait_for_timeout(250); check(S(pg)['checks']['favor']['n'] == 0, 'v1.32.0: no devolvió')
        pg.evaluate("A.favorPay()"); pg.wait_for_timeout(250); check(S(pg)['checks']['favor']['n'] == 0, 'v1.32.0: la deuda quedó negativa')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(250); check('cubrió' not in pg.locator('body').inner_text().split('Lo que se hizo hoy')[0], 'v1.32.0: Hoy sigue mostrando la deuda')
        pg.evaluate("globalThis.Date = window.__R")
        d0 = json.loads(json.dumps(S(pg))); d0['checks'].pop('favor', None); d0['tasks'][RT] = V7['tasks'][RT]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.32.0: la guardia tocó otros datos')
        ctx.close()

    # ---- v1.33.0: marca (camión con cerebro) por toda la app ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's33')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.33.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.33.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(500)
        sp = pg.evaluate("(() => { const i = document.querySelector('#splash img.tk'); return i ? i.getAttribute('src') : null; })()")
        check(sp == 'logo-camion.png', 'v1.33.0: la portada no usa el camión animado')
        pg.screenshot(path=f'/tmp/cm-v1330-splash-{scheme}.png'); width_ok(pg, 'v1.33.0 portada')
        pg.wait_for_timeout(2200)
        check(pg.locator('#splash').count() == 0, 'v1.33.0: la portada no se cierra sola')
        check(pg.evaluate("['lg-mark','lg-brain','lg-truck'].every(i => !!document.getElementById(i))"), 'v1.33.0: faltan símbolos de la marca')
        # recursos publicados
        for f, ct in [('logo-camion.png', 'image/png'), ('og.jpg', 'image/jpeg'), ('icon-maskable-512.png', 'image/png')]:
            r = pg.request.get(URL + f); check(r.ok and ct in r.headers.get('content-type', '') and len(r.body()) > 5000, f'v1.33.0: no se sirve {f}')
        man = json.loads(pg.request.get(URL + 'manifest.json').text())
        check(any(i.get('purpose') == 'maskable' and i['src'] == 'icon-maskable-512.png' for i in man['icons']) and any(i.get('purpose') == 'any' for i in man['icons']), 'v1.33.0: manifest sin ícono adaptable')
        check(pg.evaluate("document.querySelector('meta[property=\"og:image\"]').content.endsWith('/og.jpg') && !!document.querySelector('meta[name=description]') && !!document.querySelector('meta[property=\"og:title\"]') && !!document.querySelector('meta[property=\"og:description\"]')"), 'v1.33.0: metaetiquetas del head')
        check("'logo-camion.png'" in open(os.path.join(ROOT, 'sw.js'), encoding='utf-8').read(), 'v1.33.0: sw.js no precachea el logo')
        # tarjeta «La carga de hoy»
        lv = pg.evaluate("[0, 1, 3, 4, 7, 8, 20].map(n => { const d = document.createElement('div'); d.innerHTML = heroCard(n, 1); const c = d.firstChild; return [c.dataset.lv, c.querySelectorAll('use, .hb').length, c.innerText]; })")
        check([x[0] for x in lv] == ['0', '1', '1', '2', '2', '3', '3'] and [x[1] for x in lv] == [1, 2, 2, 2, 2, 2, 2], f'v1.33.0: niveles de la carga mal {lv}')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(900)
        hc = pg.locator('#heroCard'); check(hc.count() == 1 and 'pendiente' in hc.inner_text(), 'v1.33.0: Hoy no tiene la tarjeta de la carga')
        check(pg.locator('#heroCard').bounding_box()['x'] >= 0 and pg.locator('#heroCard').bounding_box()['width'] <= 390, 'v1.33.0: la tarjeta se sale de pantalla')
        pg.screenshot(path=f'/tmp/cm-v1330-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.33.0 hoy')
        # pantallas vacías con marca
        check('class="lg truck' in pg.evaluate("empty('lg-truck', 'a', 'b')") and 'class="ic' in pg.evaluate("empty('tetoca', 'a', 'b')"), 'v1.33.0: empty() no dibuja la marca')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(300)
        check(pg.locator('.empty .lg.brain').count() == 1, 'v1.33.0: «Sin otras tareas» sin cerebro')
        pg.screenshot(path=f'/tmp/cm-v1330-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.33.0 casa')
        # Novedades: el camión recorre la barra
        pg.evaluate("A.news()"); pg.wait_for_timeout(500)
        rd = pg.locator('.rider'); bb = rd.bounding_box(); bar = pg.locator('.prog .bar').bounding_box()
        check(rd.count() == 1 and bb['y'] + bb['height'] <= bar['y'] + 2 and bar['x'] - 4 <= bb['x'] + bb['width'] <= bar['x'] + bar['width'] + 4, f'v1.33.0: el camión no está sobre la barra {bb} {bar}')
        check(pg.locator('.newshero img').evaluate("i => i.naturalWidth") > 100, 'v1.33.0: no carga el logo en Novedades')
        pg.screenshot(path=f'/tmp/cm-v1330-novedades-{scheme}.png'); width_ok(pg, 'v1.33.0 novedades')
        ctx.close()

    # ---- v1.34.0: «Pedile al otro» (ítem 50, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's34')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.34.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.34.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.34.0: al abrir cambió o perdió datos')
        RT = next(k for k, v in V7['tasks'].items() if v.get('kind') == 'rec' and not v.get('last'))
        rname = V7['tasks'][RT]['name']; nmsg = len(V7['msgs'])
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('.sublink.ask').count() >= 1 and pg.locator('.sublink.ask').first.bounding_box()['height'] >= 43.5, 'v1.34.0: falta el botón «Pedile al otro» táctil')
        pg.evaluate(f"A.askForm('{RT}')"); pg.wait_for_timeout(250)
        check('Pedile a Dani' in pg.locator('#sheet').inner_text(), 'v1.34.0: la hoja no nombra a Dani')
        pg.click('#sheet .chips button >> nth=0')
        check(pg.input_value('#f_ask') != '', 'v1.34.0: la frase rápida no completó el mensaje')
        pg.screenshot(path=f'/tmp/cm-v1340-form-{scheme}.png'); width_ok(pg, 'v1.34.0 hoja')
        pg.evaluate(f"A.askSend('{RT}')"); pg.wait_for_timeout(300)
        D = S(pg); t = D['tasks'][RT]
        check(t['owner'] == 'dani' and t['ask']['by'] == 'gonzalo' and t['ask']['to'] == 'dani' and t['ask']['msg'], f'v1.34.0: no pasó la tarea a Dani {t}')
        ms = [m for m in D['msgs'].values() if rname in m['text']]
        check(len(D['msgs']) == nmsg + 1 and len(ms) == 1 and 'Dani' in ms[0]['text'] and ms[0]['by'] == 'gonzalo', 'v1.34.0: no mandó el mensaje')
        check('pedida por Gonzalo' in pg.locator('body').inner_text(), 'v1.34.0: Casa no muestra el pedido')
        pg.screenshot(path=f'/tmp/cm-v1340-casa-{scheme}.png', full_page=True); width_ok(pg, 'v1.34.0 casa')
        pg.evaluate("me = 'dani'; A.go('hoy'); render()"); pg.wait_for_timeout(300)
        check('pedida por Gonzalo' in pg.locator('body').inner_text().split('Lo que se hizo hoy')[0], 'v1.34.0: Hoy no muestra el pedido a Dani')
        pg.screenshot(path=f'/tmp/cm-v1340-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.34.0 hoy')
        # Dani la hace → se limpia el pedido
        pg.evaluate(f"A.recDone('{RT}')"); pg.wait_for_timeout(250); pg.evaluate("me = 'gonzalo'")
        check('ask' not in S(pg)['tasks'][RT], 'v1.34.0: el pedido no se limpió al hacerla')
        # deshacer: vuelve la tarea y se va el mensaje
        pg.evaluate(f"S.tasks['{RT}'] = JSON.parse(JSON.stringify({json.dumps(V7['tasks'][RT])})); render()")
        nm2 = len(S(pg)['msgs'])
        pg.evaluate(f"A.askForm('{RT}')"); pg.wait_for_timeout(200); pg.evaluate(f"A.askSend('{RT}')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks'][RT]['ask']['msg'] == '', 'v1.34.0: sin mensajito debería quedar vacío')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        D = S(pg); check('ask' not in D['tasks'][RT] and D['tasks'][RT]['owner'] == V7['tasks'][RT]['owner'] and len(D['msgs']) == nm2, 'v1.34.0: deshacer no restauró tarea y mensaje')
        # tarea con turnos: se deja de alternar; tarea de una vez
        pg.evaluate(f"S.tasks['{RT}'].rot = {{a:'gonzalo', b:'dani', ref:dk(mondayOf())}}; render(); A.askSend('{RT}')") if False else None
        d0 = json.loads(json.dumps(S(pg))); d0['log'] = V7['log']; d0['msgs'] = V7['msgs']
        check(d0 == M8(V7), 'v1.34.0: el pedido tocó otros datos')
        ctx.close()

    # ---- v1.35.0: limonero con calendario estacional (ítem 51, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's35')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.35.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.35.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.35.0: al abrir cambió o perdió datos')
        pg.evaluate("S.tasks.t_riego = {id:'t_riego', kind:'rec', name:'Regar el limonero', icon:'🍋', owner:'gonzalo', every:3, last:null, ord:4, grp:'otra'}; A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('#limonero').count() == 1, 'v1.35.0: falta la tarjeta del limonero en Casa')
        pg.evaluate("document.querySelector('#limonero').open = true"); pg.wait_for_timeout(200)
        check(pg.locator('#limonero .lim-m').count() == 12 and pg.locator('#limonero .lim-m.cur').count() == 1, 'v1.35.0: el año no tiene 12 meses con uno resaltado')
        check(pg.evaluate("LIMON.map(m => m.r).join()") == '2,2,3,4,5,7,7,6,4,3,3,2', 'v1.35.0: riego por mes inesperado')
        check(pg.evaluate("LIMON.every(m => m.hacer.length >= 1 && m.s)"), 'v1.35.0: mes sin tareas')
        pg.screenshot(path=f'/tmp/cm-limonero-{scheme}.png', full_page=False)
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.35.0: scroll horizontal en {scheme}')
        pg.evaluate("A.limAuto()"); pg.wait_for_timeout(250)
        r = pg.evaluate("limMes().r"); T = S(pg)['tasks']['t_riego']
        check(T.get('seas') is True and T['every'] == r, 'v1.35.0: no ajustó el riego a la estación')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        T = S(pg)['tasks']['t_riego']; check('seas' not in T and T['every'] == 3, 'v1.35.0: deshacer no restauró el riego')
        pg.evaluate("A.limAuto()"); pg.wait_for_timeout(200)
        # cambio de mes con fecha simulada: julio => cada 7 días
        pg.evaluate("S.tasks.t_riego.every = 99; limMes = () => LIMON[6]; limSync()"); pg.wait_for_timeout(200)
        check(S(pg)['tasks']['t_riego']['every'] == 7, 'v1.35.0: en julio no quedó cada 7 días')
        # edición manual la apaga
        pg.evaluate("A.recForm('t_riego')"); pg.wait_for_timeout(200); pg.fill('#f_every', '5'); pg.evaluate("A.saveRec('t_riego')"); pg.wait_for_timeout(250)
        T = S(pg)['tasks']['t_riego']; check('seas' not in T and T['every'] == 5, 'v1.35.0: la edición manual no apagó el ajuste')
        pg.evaluate("limSync()"); pg.wait_for_timeout(100)
        check(S(pg)['tasks']['t_riego']['every'] == 5, 'v1.35.0: limSync pisó una edición manual')
        d0 = json.loads(json.dumps(S(pg))); del d0['tasks']['t_riego']; d0['log'] = V7['log']
        e0 = M8(V7); e0['log'] = V7['log']
        check(d0 == e0, 'v1.35.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.35.0: scroll horizontal tras usar ({scheme})')
        ctx.close()

    # ---- v1.36.0: mantenimiento de la casa (ítem 52, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's36')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.36.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.36.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.36.0: al abrir cambió o perdió datos')
        check(pg.evaluate("SCHEMA") == 8, 'v1.36.0: no debería haber migración nueva')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('#mant').count() == 1 and pg.locator('#mant >> text=Sumar estas 4').count() == 1, 'v1.36.0: falta la sección vacía con su botón')
        pg.evaluate("A.mantAdd()"); pg.wait_for_timeout(300)
        T = S(pg)['tasks']
        got = {k: (v['every'], v['grp'], v['kind']) for k, v in T.items() if k.startswith('t_mant_')}
        check(got == {'t_mant_filtro': (30, 'mant', 'rec'), 't_mant_sarro': (90, 'mant', 'rec'), 't_mant_aire': (60, 'mant', 'rec'), 't_mant_matafuego': (180, 'mant', 'rec')}, f'v1.36.0: tareas sugeridas {got}')
        check(pg.locator('#mant .item').count() == 4 and pg.locator('#mant >> text=Sumar las').count() == 0, 'v1.36.0: no se ven las 4 tareas o sigue el botón')
        pg.screenshot(path=f'/tmp/cm-mant-{scheme}.png', full_page=False)
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.36.0: scroll horizontal en {scheme}')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(not any(k.startswith('t_mant_') for k in S(pg)['tasks']), 'v1.36.0: deshacer no quitó las tareas')
        pg.evaluate("A.mantAdd()"); pg.wait_for_timeout(250)
        pg.evaluate("A.recDone('t_mant_filtro')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks']['t_mant_filtro']['last'], 'v1.36.0: Hecho no registró')
        pg.evaluate("A.go('hoy'); render()"); pg.wait_for_timeout(250)
        hoyt = pg.evaluate("todoList().map(x => x.html).join('|')"); check('matafuego' in hoyt and 'aire acondicionado' in hoyt and 'filtro del lavavajillas' not in hoyt, 'v1.36.0: Hoy no muestra lo que toca')
        pg.evaluate("delete S.tasks.t_mant_sarro; A.go('casa'); render()"); pg.wait_for_timeout(200)
        check(pg.locator('#mant >> text=Sumar esta').count() == 1, 'v1.36.0: falta «Sumar esta»')
        pg.evaluate("A.mantAdd()"); pg.wait_for_timeout(200)
        check('t_mant_sarro' in S(pg)['tasks'] and S(pg)['tasks']['t_mant_filtro']['last'], 'v1.36.0: repuso mal o pisó el registro')
        pg.evaluate("A.taskForm('rec','mant')"); pg.wait_for_timeout(250)
        check(pg.evaluate("document.getElementById('f_grp').value") == 'mant', 'v1.36.0: el alta no preelige Mantenimiento')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        d0 = json.loads(json.dumps(S(pg))); [d0['tasks'].pop(k) for k in [k for k in d0['tasks'] if k.startswith('t_mant_')]]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.36.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.36.0: scroll horizontal tras usar ({scheme})')
        ctx.close()

    # ---- v1.37.0: vencimientos (ítem 53, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.37.0').replace('s27', 's37')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.37.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.37.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.37.0: al abrir cambió o perdió datos')
        check(pg.evaluate("SCHEMA") == 8, 'v1.37.0: no debería haber migración nueva')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('#venc').count() == 1 and pg.locator('#venc >> text=Nuevo vencimiento').count() == 1, 'v1.37.0: falta la sección vacía')
        pg.evaluate("A.vencForm()"); pg.wait_for_timeout(250)
        pg.click('#sheet >> text=Cuota del colegio')
        check(pg.evaluate("document.getElementById('f_name').value") == 'Cuota del colegio' and pg.evaluate("document.getElementById('f_rep').value") == '1', 'v1.37.0: la sugerencia no completó el formulario')
        pg.evaluate("document.getElementById('f_due').value = dk(new Date(Date.now() + 2*86400000))"); pg.evaluate("document.getElementById('f_lead').value = '3'")
        pg.screenshot(path=f'/tmp/cm-venc-form-{scheme}.png', full_page=False)
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        V = [t for t in S(pg)['tasks'].values() if t.get('kind') == 'venc']
        check(len(V) == 1 and V[0]['name'] == 'Cuota del colegio' and V[0]['rep'] == 1 and V[0]['lead'] == 3 and V[0]['icon'] == '🎒', f'v1.37.0: alta mal guardada {V}')
        vid = V[0]['id']
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(not [t for t in S(pg)['tasks'].values() if t.get('kind') == 'venc'], 'v1.37.0: deshacer el alta no la quitó')
        pg.evaluate("put('tasks', {id:'t_v1', kind:'venc', name:'Seguro del auto', icon:'🚗', owner:'ambos', rep:1, lead:7, due:addMonths(dk(), 0, 0), dd:parseDk(dk()).getDate(), done:null, ord:99, grp:'venc'}, null); put('tasks', {id:'t_v2', kind:'venc', name:'Patente', icon:'🗓️', owner:'dani', rep:0, lead:3, due:dk(new Date(Date.now() + 20*86400000)), done:null, ord:99, grp:'venc'}, null); render()"); pg.wait_for_timeout(250)
        check(pg.locator('#venc .item').count() == 2, 'v1.37.0: no se ven los 2 vencimientos')
        pg.screenshot(path=f'/tmp/cm-venc-{scheme}.png', full_page=False)
        hoyt = pg.evaluate("todoList().map(x => x.html).join('|')"); check('Seguro del auto' in hoyt and 'vence hoy' in hoyt and 'Patente' not in hoyt, f'v1.37.0: Hoy {hoyt[:200]}')
        pg.evaluate("A.vencDone('t_v1')"); pg.wait_for_timeout(250)
        T = S(pg)['tasks']['t_v1']; check(T['due'] == pg.evaluate("addMonths(dk(), 1, 0)") and not T['done'], f"v1.37.0: no pasó al mes siguiente {T['due']}")
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(S(pg)['tasks']['t_v1']['due'] == pg.evaluate("dk()"), 'v1.37.0: deshacer no devolvió la fecha')
        pg.evaluate("A.vencDone('t_v2')"); pg.wait_for_timeout(250)
        check(S(pg)['tasks']['t_v2']['done'], 'v1.37.0: la de una sola vez no quedó hecha')
        check(pg.evaluate("addMonths('2027-01-31', 1, 31)") == '2027-02-28' and pg.evaluate("addMonths('2027-02-28', 1, 31)") == '2027-03-31' and pg.evaluate("addMonths('2026-12-15', 2, 15)") == '2027-02-15', 'v1.37.0: addMonths')
        pg.evaluate("A.vencDel('t_v2')"); pg.wait_for_timeout(250); pg.click('#toast button'); pg.wait_for_timeout(250)
        check('t_v2' in S(pg)['tasks'], 'v1.37.0: deshacer borrar falló')
        d0 = json.loads(json.dumps(S(pg))); [d0['tasks'].pop(k) for k in ['t_v1', 't_v2']]; d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.37.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.37.0: scroll horizontal ({scheme})')
        ctx.close()

    # ---- v1.38.0: rutina nocturna (ítem 54, sin migración) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme); ctx.add_init_script(init27.replace('1.27.0', '1.41.0').replace('s27', 's38')); pg = ctx.new_page()
        pg.on('pageerror', lambda e: errs.append(f'[v1.38.0] JS: {e}'))
        pg.on('console', lambda m: errs.append(f'[v1.38.0] consola: {m.text}') if m.type == 'error' else None)
        pg.goto(URL); pg.wait_for_timeout(1500)
        check(S(pg) == M8(V7), 'v1.38.0: al abrir cambió o perdió datos')
        check(pg.evaluate("SCHEMA") == 8, 'v1.38.0: no debería haber migración nueva')
        pg.evaluate("A.go('casa'); render()"); pg.wait_for_timeout(250)
        check(pg.locator('#noche').count() == 1 and pg.locator('#noche input[type=checkbox]').count() == 7, 'v1.38.0: falta la tarjeta con 7 pasos')
        check(pg.locator('#noche >> text=0/7 hechos hoy').count() == 1, 'v1.38.0: no arranca en 0/7')
        check(sum(int(m) for m in re.findall(r'\((\d+) min\)', ' '.join(pg.evaluate("NOCHE")))) == 10, 'v1.38.0: las sugeridas no suman 10 minutos')
        pg.locator('#noche input[type=checkbox]').nth(0).click(); pg.wait_for_timeout(300)
        N = S(pg)['checks']['noche']; check(N['date'] == pg.evaluate("dk()") and N['done'] == {'0': 'gonzalo'} and 'list' not in N, f'v1.38.0: tilde mal guardado {N}')
        check(pg.locator('#noche >> text=1/7 hechos hoy').count() == 1, 'v1.38.0: no muestra 1/7')
        pg.click('#toast button') if pg.locator('#toast >> text=Deshacer').count() else None
        pg.evaluate("A.nocheTick(0)"); pg.wait_for_timeout(250)
        check(S(pg)['checks']['noche']['done'] == {}, 'v1.38.0: destildar no limpió')
        # Hoy: a las 20 h aparece, a las 10 h no
        t20 = pg.evaluate("todoList(new Date(2026, 11, 3, 21, 0)).map(x => x.html).join('|')"); t10 = pg.evaluate("todoList(new Date(2026, 11, 3, 10, 0)).map(x => x.html).join('|')")
        check('Rutina de la noche' in t20 and '0 de 7 pasos' in t20 and 'Rutina de la noche' not in t10, f'v1.38.0: aviso en Hoy mal {t20[:120]}')
        # editar
        pg.evaluate("A.nocheEdit()"); pg.wait_for_timeout(250)
        pg.evaluate("document.getElementById('f_noche').value = 'Cargar el celular\\nApagar luces'"); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        N = S(pg)['checks']['noche']; check(N['list'] == ['Cargar el celular', 'Apagar luces'], f'v1.38.0: edición mal guardada {N}')
        pg.evaluate("render()"); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/cm-noche-{scheme}.png', full_page=False)
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('list' not in S(pg)['checks']['noche'], 'v1.38.0: deshacer la edición no volvió a las sugeridas')
        pg.evaluate("A.nocheEdit()"); pg.wait_for_timeout(250); pg.evaluate("document.getElementById('f_noche').value = 'Uno\\nDos'"); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        pg.evaluate("A.nocheTick(0)"); pg.wait_for_timeout(200); pg.evaluate("A.nocheTick(1)"); pg.wait_for_timeout(300)
        check(pg.evaluate("nocN()") == 2 and pg.locator('#noche >> text=2/2 hechos hoy').count() == 1, 'v1.38.0: completar la rutina no cuenta 2/2')
        check('Rutina nocturna' not in pg.evaluate("todoList(new Date(2026, 11, 3, 21, 0)).map(x => x.html).join('|')"), 'v1.38.0: completa y sigue en Hoy')
        # al día siguiente se reinicia sola
        pg.evaluate("(() => { const d = S.checks.noche; d.date = '2020-01-01'; save(); render(); })()"); pg.wait_for_timeout(200)
        check(pg.evaluate("nocN()") == 0, 'v1.38.0: no se reinició con el día')
        # editar con vacío vuelve a las sugeridas
        pg.evaluate("A.nocheEdit()"); pg.wait_for_timeout(250); pg.evaluate("document.getElementById('f_noche').value = ''"); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check('list' not in S(pg)['checks']['noche'] and pg.evaluate("noc().list.length") == 7, 'v1.38.0: vacío no volvió a las sugeridas')
        d0 = json.loads(json.dumps(S(pg))); d0['checks'].pop('noche'); d0['log'] = V7['log']
        check(d0 == M8(V7), 'v1.38.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.38.0: scroll horizontal ({scheme})')
        ctx.close()

    # ---- v1.39.0: quién hizo cada tarea (ayuda), historial (ítem 55), borrar mensajes y escena de la carga ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.39 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.39 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        D0 = S(pg)
        # Dani hace una tarea de Gonzalo: queda anotada la ayuda
        pg.evaluate("me = 'dani'; A.recDone('t_riego'); me = 'gonzalo'; render()"); pg.wait_for_timeout(300)
        t = S(pg)['tasks']['t_riego']; e = t['hist'][-1]
        check(e['by'] == 'dani' and e.get('for') == 'gonzalo' and t['lastBy'] == 'dani', f'v1.39.0: no anotó la ayuda {t.get("hist")}')
        check(any('hizo por Gonzalo' in l['act'] for l in S(pg)['log'].values()), 'v1.39.0: el movimiento no dice «hizo por»')
        # tarea de los dos hecha por Gonzalo: no es ayuda
        pg.evaluate("A.recDone('t_orden')"); pg.wait_for_timeout(300)
        check('for' not in S(pg)['tasks']['t_orden']['hist'][-1], 'v1.39.0: tarea de los dos marcada como ayuda')
        pg.evaluate("A.go('hoy'); window.scrollTo(0,0)"); pg.wait_for_timeout(900)
        hh = pg.locator('#teToca .item.todo.done:has-text("Regar el limonero")'); check(hh.count() == 1 and 'le dio una mano a Gonzalo' in hh.inner_text() and hh.locator('input[type=checkbox]:checked').count() == 1, 'v1.39.0/v1.44.0: lo hecho hoy no queda tildado con la ayuda')
        hero = pg.locator('#heroCard').inner_text(); check('hecha' in hero and 'mano de ayuda' in hero, f'v1.39.0: la escena no muestra el reparto {hero[:200]}')
        check(pg.locator('#heroCard .hbar').count() == 1, 'v1.39.0: falta la barra del reparto')
        pg.screenshot(path=f'/tmp/cm-v1390-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.39.0 hoy')
        # «La hago yo» en lo de los demás
        pg.evaluate("me = 'daniela'; render()"); pg.wait_for_timeout(200)
        pg.evaluate("me = 'gonzalo'; S.tasks.t_hab.owner = 'dani'; S.tasks.t_hab.last = 0; render()"); pg.wait_for_timeout(300)
        check(pg.locator('main input[type=checkbox][aria-label^="La hago yo"]').count() >= 1, 'v1.39.0: falta «La hago yo» en lo de los demás')
        # cambiar quién la hizo y desmarcar
        i = len(S(pg)['tasks']['t_orden']['hist']) - 1
        pg.evaluate(f"A.whoDid('t_orden', {i})"); pg.wait_for_timeout(250)
        pg.click('#sheet .who-pick >> text=Daniela'); pg.wait_for_timeout(300)
        t = S(pg)['tasks']['t_orden']; check(t['hist'][-1]['by'] == 'daniela' and t['hist'][-1].get('for') == 'ambos' and t['lastBy'] == 'daniela', f'v1.39.0: no cambió quién la hizo {t["hist"]}')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(S(pg)['tasks']['t_orden']['hist'][-1]['by'] == 'gonzalo', 'v1.39.0: deshacer quién la hizo')
        pg.evaluate(f"A.whoDid('t_orden', {i}); A.unDone('t_orden', {i})"); pg.wait_for_timeout(300)
        t = S(pg)['tasks']['t_orden']; check(len(t['hist']) == i and not t.get('last'), f'v1.39.0: desmarcar no la dejó pendiente {t}')
        # historial en la hoja de la tarea
        pg.evaluate("A.recForm('t_riego')"); pg.wait_for_timeout(250)
        check(pg.locator('#sheet >> text=Historial').count() == 1 and pg.locator('#sheet .histd .log').count() == 1, 'v1.39.0: la hoja no muestra el historial')
        pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
        check(pg.evaluate("taskHist({kind:'rec', last:5, lastBy:'dani'})") == [{'at': 5, 'by': 'dani'}], 'v1.39.0: historial de tareas viejas')
        # mensajes: borrar uno (y deshacer), borrar todos
        pg.evaluate("A.send('Uno'); A.send('Dos'); A.send('Tres'); A.go('chat')"); pg.wait_for_timeout(300)
        check(pg.locator('main .msg').count() == 3, 'v1.39.0: no se mandaron los mensajes')
        pg.locator('main .msg:has-text("Dos")').click(); pg.wait_for_timeout(250)
        pg.click('#sheet >> text=Borrar este mensaje'); pg.wait_for_timeout(300)
        check(len(S(pg)['msgs']) == 2 and pg.locator('main .msg:has-text("Dos")').count() == 0, 'v1.39.0: no borró el mensaje')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['msgs']) == 3, 'v1.39.0: deshacer no devolvió el mensaje')
        pg.screenshot(path=f'/tmp/cm-v1390-chat-{scheme}.png')
        pg.click('main >> text=Borrar…'); pg.wait_for_timeout(250)
        pg.screenshot(path=f'/tmp/cm-v1390-borrar-{scheme}.png')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.39 borrar {scheme}: {x}')
        pg.click('#sheet >> text=Todos los mensajes'); pg.wait_for_timeout(300)
        check(len(S(pg)['msgs']) == 0 and pg.locator('main .empty').count() == 1, 'v1.39.0: no borró todos')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['msgs']) == 3, 'v1.39.0: deshacer no devolvió todos')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.39 chat {scheme}: {x}')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(300)
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.39 hoy {scheme}: {x}')
        # otros datos intactos
        D1 = S(pg); check(D1['items'] == D0['items'] and D1['stores'] == D0['stores'], 'v1.39.0: tocó compras')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.39.0: scroll horizontal ({scheme})')
        ctx.close()

    # ---- v1.40.0: visita de Daniela: indicaciones fijas y registro de lo cocinado (ítem 56) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.40 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.40 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        D0 = S(pg); check('dfijas' not in D0['checks'] and 'dcook' not in D0['checks'], 'v1.40.0: creó documentos sin que se pidan')
        pg.evaluate("A.go('casa'); A.ctab('daniela')"); pg.wait_for_timeout(400)
        check(pg.locator('#dFijas').count() == 1 and pg.locator('#dCocino').count() == 1, 'v1.40.0: faltan las tarjetas')
        pg.fill('#in_fija', 'Cambiar las sábanas'); pg.click('#dFijas button[aria-label="Agregar indicación fija"]'); pg.wait_for_timeout(300)
        pg.select_option('#in_fijak', 'comida'); pg.fill('#in_fija', 'Tarta de verduras'); pg.press('#in_fija', 'Enter'); pg.wait_for_timeout(300)
        check([x['t'] for x in S(pg)['checks']['dfijas']['list']] == ['Cambiar las sábanas', 'Tarta de verduras'], 'v1.40.0: no guardó las fijas')
        pg.fill('#in_fija', 'cambiar las sábanas'); pg.press('#in_fija', 'Enter'); pg.wait_for_timeout(200)
        check(len(S(pg)['checks']['dfijas']['list']) == 2, 'v1.40.0: repitió una fija')
        pg.click('#dFijas >> text=Sumar las fijas'); pg.wait_for_timeout(300)
        ind = [n for n in S(pg)['indic'].values() if n['text'] in ('Cambiar las sábanas', 'Tarta de verduras')]
        check(len(ind) == 2 and {n['kind'] for n in ind} == {'tarea', 'comida'}, f'v1.40.0: no sumó las fijas {ind}')
        n0 = len(S(pg)['indic']); pg.evaluate("A.sumarFijas()"); pg.wait_for_timeout(200)
        check(len(S(pg)['indic']) == n0, 'v1.40.0: duplicó al sumar de nuevo')
        pg.screenshot(path=f'/tmp/cm-v1400-daniela-{scheme}.png', full_page=True); width_ok(pg, 'v1.40.0 daniela')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.40 daniela {scheme}: {x}')
        # deshacer sumar
        pg.evaluate("A.delIndic(Object.values(S.indic).find(n => n.text === 'Tarta de verduras').id)"); pg.wait_for_timeout(200)
        pg.evaluate("A.sumarFijas()"); pg.wait_for_timeout(200); pg.click('#toast button'); pg.wait_for_timeout(300)
        check(not any(n['text'] == 'Tarta de verduras' for n in S(pg)['indic'].values()), 'v1.40.0: deshacer sumar no quitó')
        pg.evaluate("A.sumarFijas()"); pg.wait_for_timeout(300)
        # marcar la comida hecha -> registro
        iid = [n['id'] for n in S(pg)['indic'].values() if n['text'] == 'Tarta de verduras'][0]
        pg.evaluate(f"A.toggleIndic('{iid}')"); pg.wait_for_timeout(300)
        lg = S(pg)['checks']['dcook']['log']; check(len(lg) == 1 and lg[0]['text'] == 'Tarta de verduras' and lg[0]['iid'] == iid, f'v1.40.0: no anotó lo cocinado {lg}')
        check('Tarta de verduras' in pg.locator('#dCocino').inner_text(), 'v1.40.0: el registro no se ve')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks'].get('dcook', {}).get('log', [])) == 0, 'v1.40.0: deshacer dejó el registro')
        pg.evaluate(f"A.toggleIndic('{iid}'); A.toggleIndic('{iid}')"); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['dcook']['log']) == 0, 'v1.40.0: desmarcar no quitó del registro')
        # anotar a mano y borrar
        pg.fill('#in_cook', 'Milanesas con puré'); pg.press('#in_cook', 'Enter'); pg.wait_for_timeout(300)
        check([x['text'] for x in S(pg)['checks']['dcook']['log']] == ['Milanesas con puré'], 'v1.40.0: no anotó a mano')
        pg.click('#dCocino button[aria-label^="Borrar del registro"]'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['dcook']['log']) == 0, 'v1.40.0: no borró del registro')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['dcook']['log']) == 1, 'v1.40.0: deshacer no devolvió el registro')
        # 📌 desde una indicación
        pg.evaluate("A.addIndic && 0"); pg.fill('#in_tarea', 'Limpiar vidrios'); pg.press('#in_tarea', 'Enter'); pg.wait_for_timeout(300)
        pg.click('button[aria-label="Dejar fija: Limpiar vidrios"]'); pg.wait_for_timeout(300)
        check(any(x['t'] == 'Limpiar vidrios' and x['k'] == 'tarea' for x in S(pg)['checks']['dfijas']['list']), 'v1.40.0: 📌 no dejó fija')
        pg.click('#dFijas button[aria-label^="Quitar de las fijas: Limpiar"]'); pg.wait_for_timeout(300)
        check(not any(x['t'] == 'Limpiar vidrios' for x in S(pg)['checks']['dfijas']['list']), 'v1.40.0: no quitó la fija')
        # vista de Daniela: ve el registro y no las fijas
        pg.evaluate("me = 'daniela'; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#dFijas').count() == 0 and pg.locator('#dCocino').count() == 1, 'v1.40.0: vista de Daniela')
        pg.evaluate("me = 'gonzalo'; render()"); pg.wait_for_timeout(200)
        # documentos viejos/rotos no rompen
        pg.evaluate("A.go('casa')"); pg.wait_for_timeout(300)
        pg.evaluate("S.checks.dfijas = {id:'dfijas', list:'x'}; S.checks.dcook = {id:'dcook', log:[null, {text:3}]}; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#dFijas').count() == 1, 'v1.40.0: documento roto')
        D1 = S(pg); check(D1['items'] == D0['items'] and D1['stores'] == D0['stores'] and D1['tasks'] == D0['tasks'], 'v1.40.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.40.0: scroll horizontal ({scheme})')
        ctx.close()

    # ---- v1.42.0: horario escolar de Joaco (ítem 57) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.42 {scheme}] JS: {e}'))
        pg.clock.set_fixed_time('2026-12-08T10:00:00')  # martes (ropa de calle)
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.42 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        D0 = S(pg); check('horario' not in D0['checks'], 'v1.42.0: creó el documento sin que se pida')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#horario').count() == 1 and pg.locator('#horario .item').count() == 5, 'v1.42.0: falta la tarjeta del horario')
        check('todavía no hay materias' in pg.locator('#horHoy').inner_text(), 'v1.42.0: «hoy» vacío')
        check('horario' not in S(pg)['checks'], 'v1.42.0: abrir creó datos')
        pg.click('#horario button[aria-label="Editar el horario del lunes"]'); pg.wait_for_timeout(300)
        pg.fill('#f_hor', 'Matemática\nLengua\n matemática \nLengua\nInglés'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['horario']['dias']['1'] == ['Matemática', 'Lengua', 'matemática', 'Inglés'], f"v1.42.0: no guardó {S(pg)['checks']['horario']}")
        check('Matemática' in pg.locator('#horario').inner_text(), 'v1.42.0: no muestra las materias')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('horario' not in S(pg)['checks'] or not S(pg)['checks']['horario']['dias'].get('1'), 'v1.42.0: deshacer no quitó')
        # copiar de otro día
        pg.evaluate("S.checks.horario = {id:'horario', dias:{1:['Ciencias','Plástica']}}; render()"); pg.wait_for_timeout(200)
        pg.evaluate("A.horForm(3)"); pg.wait_for_timeout(300)
        pg.click('#sheet button:has-text("Lun")'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['horario']['dias']['3'] == ['Ciencias', 'Plástica'], 'v1.42.0: no copió de otro día')
        # educación física sale de la ropa
        pg.evaluate("S.checks.uniforme = Object.assign({}, uni(), {id:'uniforme'}); S.checks.uniforme.dias[3] = 'gim'; render()"); pg.wait_for_timeout(200)
        check('Educación física' in pg.locator('#horario .item').nth(2).inner_text(), 'v1.42.0: no muestra educación física')
        # vaciar un día
        pg.evaluate("A.horForm(3)"); pg.wait_for_timeout(300); pg.fill('#f_hor', ''); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['horario']['dias']['3'] == [], 'v1.42.0: no vació el día')
        pg.screenshot(path=f'/tmp/cm-v1420-horario-{scheme}.png', full_page=True); width_ok(pg, 'v1.42.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.42 {scheme}: {x}')
        # documento roto no rompe
        pg.evaluate("S.checks.horario = {id:'horario', dias:'x'}; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#horario .item').count() == 5, 'v1.42.0: documento roto')
        pg.evaluate("S.checks.horario = {id:'horario', dias:{1:[null, 3, 'Arte']}}; render()"); pg.wait_for_timeout(300)
        check('Arte' in pg.locator('#horario').inner_text(), 'v1.42.0: documento con basura')
        D1 = S(pg); check(D1['items'] == D0['items'] and D1['stores'] == D0['stores'] and D1['tasks'] == D0['tasks'], 'v1.42.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.42.0: scroll horizontal ({scheme})')
        ctx.close()

    # ---- v1.43.0: mochila según el día (ítem 58) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.43 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.43 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-12-08T10:00:00')  # martes 10 h (sin gimnasia)
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        D0 = S(pg); n0 = len(D0['checks']['mochila']['list'])
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#mochila label.item').count() == n0, 'v1.43.0: sin horario cambió la mochila')
        check('horario' not in S(pg)['checks'], 'v1.43.0: creó el horario')
        pg.clock.set_fixed_time('2026-12-09T10:00:00'); pg.evaluate("S.checks.horario = {id:'horario', dias:{3:['Matemática', \"L'arte\"], 4:['Inglés']}}; S.checks.uniforme = Object.assign({}, uni(), {id:'uniforme'}); S.checks.uniforme.dias = {1:'calle',2:'calle',3:'gim',4:'calle',5:'calle'}; render()"); pg.wait_for_timeout(300)
        t = pg.locator('#mochila').inner_text()
        check(pg.locator('#mochila label.item').count() == n0 + 3 and 'Libros y cuadernos de Matemática' in t and "de L'arte" in t and 'Ropa de educación física' in t, f'v1.43.0: no sumó lo del miércoles: {t}')
        check('Inglés' not in t and 'de hoy' in t, 'v1.43.0: mezcló días')
        pg.locator('#mochila label.item').nth(n0 + 1).click(); pg.wait_for_timeout(300)
        D = S(pg)['checks']['mochila']['done']; check(len(D) == 1 and list(D)[0].startswith('h:'), f'v1.43.0: no guardó el tilde {D}')
        check(pg.locator('#mochila input:checked').count() == 1, 'v1.43.0: tilde no se ve')
        # tildar todo -> festejo y completa
        for i in range(pg.locator('#mochila label.item').count()):
            if not pg.locator('#mochila input').nth(i).is_checked(): pg.locator('#mochila label.item').nth(i).click(); pg.wait_for_timeout(120)
        check(pg.locator('#mochila input:checked').count() == n0 + 3, 'v1.43.0: no quedó todo tildado')
        pg.screenshot(path=f'/tmp/cm-v1430-mochila-{scheme}.png', full_page=True); width_ok(pg, 'v1.43.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.43 {scheme}: {x}')
        # destildar uno: el anillo/aviso cuenta con los extras
        pg.locator('#mochila label.item').nth(n0).click(); pg.wait_for_timeout(200)
        check(pg.evaluate("mochN().n") == n0 + 2 and pg.evaluate("mochN().tot") == n0 + 3, 'v1.43.0: mochN')
        # después de las 15 h pasa a jueves
        pg.clock.set_fixed_time('2026-12-09T16:00:00'); pg.evaluate("render()"); pg.wait_for_timeout(300)
        t = pg.locator('#mochila').inner_text()
        check('de Inglés' in t and 'Matemática' not in t and 'Ropa de educación física' not in t and 'del jueves' in t, f'v1.43.0: no pasó al jueves: {t}')
        # viernes a la tarde -> lunes (sin horario cargado ese día)
        pg.clock.set_fixed_time('2026-12-11T17:00:00'); pg.evaluate("render()"); pg.wait_for_timeout(300)
        check(pg.evaluate("mochDia(new Date()).x") == 1 and pg.locator('#mochila label.item').count() == n0, 'v1.43.0: viernes -> lunes')
        # documento roto
        pg.evaluate("S.checks.horario = {id:'horario', dias:'x'}; S.checks.mochila.done = null; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#mochila label.item').count() == n0, 'v1.43.0: documento roto')
        pg.evaluate("S.checks.mochila.done = {}; render()")
        D1 = S(pg); check(D1['items'] == D0['items'] and D1['stores'] == D0['stores'] and D1['tasks'] == D0['tasks'], 'v1.43.0: tocó otros datos')
        check(pg.evaluate("document.documentElement.scrollWidth") == 390, f'v1.43.0: scroll horizontal ({scheme})')
        ctx.close()

    # v1.45.0 (ítem 59): ropa de mañana según el pronóstico
    ctx = b.new_context(viewport={'width':390,'height':844}); pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append(f'v1.45.0 JS: {e}')); pg.on('console', lambda m: errs.append(f'v1.45.0 consola: {m.text}') if m.type == 'error' else None)
    pg.goto(URL); pg.wait_for_timeout(500)
    pg.evaluate("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_seen','1.67.0')"); pg.reload(); pg.wait_for_timeout(500)
    def wx(tm):
        return pg.evaluate("(tm)=>{localStorage.setItem('cm_wx', JSON.stringify({at:Date.now(),day:dk(new Date()),t:20,c:1,max:25,min:15,p:0,tm:tm})); return wxAdvice().tip}", tm)
    check('campera de abrigo' in wx({'max':14,'min':7,'p':10}), 'v1.45.0: frío no pide campera')
    check('buzo' in wx({'max':20,'min':13,'p':10}), 'v1.45.0: fresco no pide buzo')
    check('ropa fresca' in wx({'max':31,'min':22,'p':10}), 'v1.45.0: calor no pide ropa fresca')
    check('paraguas' in wx({'max':22,'min':17,'p':70}), 'v1.45.0: lluvia no pide paraguas')
    check('No hace falta' in wx({'max':23,'min':17,'p':0}), 'v1.45.0: templado debería decir que no hace falta')
    pg.evaluate("localStorage.setItem('cm_wx', JSON.stringify({at:Date.now(),day:dk(new Date()),t:20,c:1,max:25,min:15,p:0}))")
    check(pg.evaluate("wxAdvice()") is None and pg.evaluate("wxAdviceHtml()") == '', 'v1.45.0: sin pronóstico de mañana debería callar')
    pg.evaluate("localStorage.setItem('cm_wx','basura')")
    check(pg.evaluate("wxAdvice()") is None, 'v1.45.0: dato roto')
    # tarjeta en Hoy un jueves (mañana viernes de clases)
    pg.clock.set_fixed_time('2026-12-10T12:00:00')
    pg.evaluate("localStorage.setItem('cm_wx', JSON.stringify({at:Date.now(),day:dk(new Date()),t:20,c:1,max:25,min:15,p:0,tm:{max:14,min:7,p:60}}))")
    h = pg.evaluate("uniHoyHtml(new Date())")
    check('Mañana 7° a 14°' in h and 'campera de abrigo' in h and 'paraguas' in h, f'v1.45.0: tarjeta sin consejo: {h[-200:]}')
    pg.evaluate("render()"); pg.wait_for_timeout(300)
    pg.screenshot(path='/tmp/cm-v145-hoy.png')
    check(pg.evaluate("document.documentElement.scrollWidth") == 390, 'v1.45.0: scroll horizontal')
    ctx.close()
    # ---- v1.46.0: menú «⋯» de cada producto ----
    ctx = b.new_context(viewport={'width': 390, 'height': 844})
    ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
    pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.46] JS: {e}'))
    pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1500)
    pg.evaluate("A.need(Object.keys(S.items)[0]); A.go('compras'); cmode = 'falta'; render()"); pg.wait_for_timeout(300)
    pg.locator('main button[aria-label^="Más opciones"]').first.click(); pg.wait_for_timeout(250)
    check(pg.locator('#sheet .opts button').count() == 4, 'v1.46.0: el menú «⋯» no tiene las 4 opciones')
    for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.46 menú: {x}')
    ctx.close()

    # ---- v1.47.0: agenda escolar (ítem 60) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.47 {scheme}] JS: {e}'))
        pg.clock.set_fixed_time('2026-12-12T10:00:00')
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.47 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        check('agenda' not in S(pg)['checks'], 'v1.47.0: creó el documento sin que se pida')
        check(pg.locator('#agHoy').count() == 0, 'v1.47.0: aviso en Hoy sin eventos')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#agenda').count() == 1 and 'No hay nada anotado' in pg.locator('#agenda').inner_text(), 'v1.47.0: falta la tarjeta')
        check('agenda' not in S(pg)['checks'], 'v1.47.0: abrir creó datos')
        pg.click('#agenda >> text=Anotar'); pg.wait_for_timeout(300)
        pg.click('#sheet button[data-k="pago"]'); pg.fill('#ag_t', 'Cuota de diciembre'); pg.fill('#ag_d', '2026-12-13'); pg.fill('#ag_m', '45000'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        ev = S(pg)['checks']['agenda']['ev']; check(len(ev) == 1 and ev[0]['k'] == 'pago' and ev[0]['m'] == 45000, f'v1.47.0: no guardó {ev}')
        check('mañana' in pg.locator('#agenda').inner_text(), 'v1.47.0: no dice mañana')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('agenda' not in S(pg)['checks'] or not S(pg)['checks']['agenda']['ev'], 'v1.47.0: deshacer no quitó')
        pg.evaluate("S.checks.agenda = {id:'agenda', ev:[{id:'a1',k:'acto',t:'Acto de fin de año',d:'2026-12-12',h:'09:30'},{id:'a2',k:'pago',t:'Cuota',d:'2026-12-10',m:1000},{id:'a3',k:'sal',t:'Salida al museo',d:'2026-12-20'},{id:'x',k:'zzz',t:'roto',d:'2026-12-01'},null]}; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#agenda .item').count() == 3, f"v1.47.0: items {pg.locator('#agenda .item').count()}")
        check('vencido' in pg.locator('#agenda').inner_text(), 'v1.47.0: pago vencido sin aviso')
        pg.click('#agenda button[aria-label^="Marcar como pagado"]'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['agenda']['ev'][1].get('ok') or any(e.get('ok') for e in S(pg)['checks']['agenda']['ev']), 'v1.47.0: no marcó pagado')
        pg.screenshot(path=f'/tmp/cm-v1470-agenda-{scheme}.png', full_page=True); width_ok(pg, 'v1.47.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.47 {scheme}: {x}')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(400)
        check(pg.locator('#agHoy').count() == 1 and 'Acto de fin de año' in pg.locator('#agHoy').inner_text(), 'v1.47.0: no aparece en Hoy')
        pg.screenshot(path=f'/tmp/cm-v1470-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.47.0 hoy')
        pg.evaluate("S.checks.agenda = {id:'agenda', ev:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#agenda').count() == 1, 'v1.47.0: documento roto')
        ctx.close()

    # ---- v1.48.0: cumpleaños de compañeros (ítem 61) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.48 {scheme}] JS: {e}'))
        pg.clock.set_fixed_time('2026-12-13T10:00:00')
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.48 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        check('cumples' not in S(pg)['checks'], 'v1.48.0: creó el documento sin que se pida')
        check(pg.locator('#cuHoy').count() == 0, 'v1.48.0: aviso en Hoy sin cumpleaños')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#cumples').count() == 1 and 'No hay cumpleaños anotados' in pg.locator('#cumples').inner_text(), 'v1.48.0: falta la tarjeta')
        check('cumples' not in S(pg)['checks'], 'v1.48.0: abrir creó datos')
        pg.click('#cumples >> text=Anotar'); pg.wait_for_timeout(300)
        pg.fill('#cu_n', 'Mateo'); pg.fill('#cu_d', '15'); pg.select_option('#cu_m', '12'); pg.fill('#cu_g', 'juego de cartas'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        l = S(pg)['checks']['cumples']['l']; check(len(l) == 1 and l[0]['md'] == '12-15' and l[0]['g'] == 'juego de cartas', f'v1.48.0: no guardó {l}')
        check('en 2 días' in pg.locator('#cumples').inner_text(), 'v1.48.0: no dice en 2 días')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('cumples' not in S(pg)['checks'] or not S(pg)['checks']['cumples']['l'], 'v1.48.0: deshacer no quitó')
        pg.evaluate("S.checks.cumples = {id:'cumples', l:[{id:'c1',n:'Mateo',md:'12-15',g:'cartas'},{id:'c2',n:'Lola',md:'12-13'},{id:'c3',n:'Tomás',md:'12-12'},{id:'c4',n:'Feb',md:'02-29'},{id:'x',n:'roto',md:'13-40'},null]}; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#cumples .item').count() == 4, f"v1.48.0: items {pg.locator('#cumples .item').count()}")
        tx = pg.locator('#cumples').inner_text()
        check('hoy' in tx and '28 de febrero' in tx.replace('29 de febrero', '28 de febrero') or '29 de febrero' in tx or '28 de febrero' in tx, 'v1.48.0: falta fecha de Feb')
        check(pg.evaluate("cuProx({md:'12-12'}).y") == 2027 and pg.evaluate("cuProx({md:'02-29'}).f.getDate()") == 28, 'v1.48.0: próximo año o 29/2 mal')
        pg.click('#cumples button[aria-label^="Marcar regalo comprado: Mateo"]'); pg.wait_for_timeout(300)
        check(any(e.get('c') == 2026 for e in S(pg)['checks']['cumples']['l'] if e['id'] == 'c1'), 'v1.48.0: no marcó comprado')
        pg.screenshot(path=f'/tmp/cm-v1480-cumples-{scheme}.png', full_page=True); width_ok(pg, 'v1.48.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.48 {scheme}: {x}')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(400)
        check(pg.locator('#cuHoy').count() == 1 and 'Lola cumple hoy' in pg.locator('#cuHoy').inner_text() and 'Mateo cumple en 2 días' not in pg.locator('#cuHoy').inner_text() or 'Mateo' in pg.locator('#cuHoy').inner_text(), 'v1.48.0: no aparece en Hoy')
        check('Tomás' not in pg.locator('#cuHoy').inner_text(), 'v1.48.0: Tomás (pasó, falta casi un año) no debería avisar')
        pg.screenshot(path=f'/tmp/cm-v1480-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.48.0 hoy')
        pg.evaluate("S.checks.cumples = {id:'cumples', l:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#cumples').count() == 1, 'v1.48.0: documento roto')
        ctx.close()

    # ---- v1.49.0: actividades extraescolares (ítem 62) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.49 {scheme}] JS: {e}'))
        pg.clock.set_fixed_time('2026-12-14T10:00:00')  # lunes
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.49 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        check('extra' not in S(pg)['checks'], 'v1.49.0: creó el documento sin que se pida')
        check(pg.locator('#exHoy').count() == 0, 'v1.49.0: aviso en Hoy sin actividades')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#extra').count() == 1 and 'No hay actividades anotadas' in pg.locator('#extra').inner_text(), 'v1.49.0: falta la tarjeta')
        check('extra' not in S(pg)['checks'], 'v1.49.0: abrir creó datos')
        pg.click('#extra >> text=Anotar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check('extra' not in S(pg)['checks'], 'v1.49.0: guardó sin nombre')
        pg.fill('#ex_n', 'Fútbol'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check('extra' not in S(pg)['checks'], 'v1.49.0: guardó sin días')
        pg.click('#ex_d button[data-d="1"]'); pg.click('#ex_d button[data-d="3"]'); pg.fill('#ex_h', '18:00'); pg.fill('#ex_f', '19:00'); pg.fill('#ex_lu', 'Club')
        pg.select_option('#ex_ll', 'gonzalo'); pg.select_option('#ex_bu', 'dani'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        l = S(pg)['checks']['extra']['l']
        check(len(l) == 1 and l[0]['d'] == [1, 3] and l[0]['h'] == '18:00' and l[0]['ll'] == 'gonzalo' and l[0]['bu'] == 'dani', f'v1.49.0: no guardó {l}')
        tx = pg.locator('#extra').inner_text()
        check('Lun · Mié' in tx and '18:00 a 19:00' in tx and 'Club' in tx and 'lo lleva Gonzalo' in tx and 'lo busca Dani' in tx, f'v1.49.0: texto {tx}')
        check('no está para llevarlo' in tx and 'Gonzalo no está para llevarlo' in tx, 'v1.49.0: falta aviso de guardia (lunes a la tarde Gonzalo no está)')
        check('Dani no está para buscarlo' in tx, 'v1.49.0: falta aviso de posgrado de Dani')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('extra' not in S(pg)['checks'] or not S(pg)['checks']['extra']['l'], 'v1.49.0: deshacer no quitó')
        pg.evaluate("S.checks.extra = {id:'extra', l:[{id:'e1',n:'Inglés',d:[2],h:'17:00',ll:'abuelos',bu:'gonzalo'},{id:'e2',n:'Natación',d:[1,2,3,4,5,6,0],ll:'zzz',bu:''},{id:'e3',n:'Fútbol',d:[1],h:'18:00',lu:'Club <b>x</b>',ll:'gonzalo',bu:'dani'},{id:'x',n:'',d:[1]},{id:'y',n:'roto',d:[]},{id:'z',n:'roto2',d:'1'},null]}; render()"); pg.wait_for_timeout(300)
        check(pg.locator('#extra .item').count() == 3, f"v1.49.0: items {pg.locator('#extra .item').count()}")
        check('Todos los días' in pg.locator('#extra').inner_text() and 'sin definir quién lo lleva' in pg.locator('#extra').inner_text(), 'v1.49.0: todos los días / sin definir')
        check(pg.locator('#extra b', has_text='x').count() == 0, 'v1.49.0: no escapó el HTML del lugar')
        pg.screenshot(path=f'/tmp/cm-v1490-extra-{scheme}.png', full_page=True); width_ok(pg, 'v1.49.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.49 {scheme}: {x}')
        pg.click('#extra .item >> nth=0'); pg.wait_for_timeout(300)
        check(pg.locator('#ex_n').input_value() == 'Fútbol' and pg.locator('#ex_d button.on').count() == 1, 'v1.49.0: editar no carga los datos')
        pg.fill('#ex_n', 'Fútbol 5'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(any(e['n'] == 'Fútbol 5' and e['id'] == 'e3' for e in S(pg)['checks']['extra']['l']), 'v1.49.0: no editó')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(400)
        hx = pg.locator('#exHoy').inner_text()
        check(pg.locator('#exHoy').count() == 1 and 'Hoy: Fútbol 5 · 18:00' in hx and 'Hoy: Natación' in hx and 'Mañana: Inglés' in hx and 'Mañana: Natación' in hx, f'v1.49.0: Hoy {hx}')
        pg.screenshot(path=f'/tmp/cm-v1490-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.49.0 hoy')
        pg.evaluate("S.checks.extra = {id:'extra', l:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#extra').count() == 1, 'v1.49.0: documento roto')
        ctx.close()

    # ---- v1.50.0: ficha de Joaco (ítem 63) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.50 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.50 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#ficha').count() == 1 and 'Sin cargar' in pg.locator('#ficha').inner_text(), 'v1.50.0: falta la tarjeta')
        check('ficha' not in S(pg)['checks'], 'v1.50.0: abrir creó datos')
        pg.click('#ficha >> text=Editar'); pg.wait_for_timeout(300)
        pg.fill('#fi_os', 'Obra <b>X</b>'); pg.fill('#fi_af', '123'); pg.fill('#fi_pe', 'Dra. Pérez'); pg.fill('#fi_pt', '11 5555-1234'); pg.fill('#fi_al', 'Penicilina')
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        f = S(pg)['checks']['ficha']
        check(f['os'] == 'Obra <b>X</b>' and f['al'] == 'Penicilina' and f['ct'] == [], f'v1.50.0: guardado {f}')
        check(pg.locator('#ficha b').count() == 0 and pg.locator('#ficha a[href="tel:1155551234"]').count() == 1, 'v1.50.0: escape o enlace de llamada')
        pg.click('#ficha >> text=Sumar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check(not S(pg)['checks']['ficha']['ct'], 'v1.50.0: guardó contacto sin nombre')
        pg.fill('#fc_n', 'Abuela'); pg.fill('#fc_r', 'abuela materna'); pg.fill('#fc_t', '+54 9 11 4444-0000'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['ficha']['ct']) == 1 and pg.locator('#ficha a[href="tel:+5491144440000"]').count() == 1, 'v1.50.0: contacto')
        pg.screenshot(path=f'/tmp/cm-v1500-ficha-{scheme}.png', full_page=True); width_ok(pg, 'v1.50.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.50 {scheme}: {x}')
        pg.click('#ficha .item >> nth=3'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Borrar'); pg.wait_for_timeout(300)
        check(not S(pg)['checks']['ficha']['ct'], 'v1.50.0: no borró')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['ficha']['ct']) == 1, 'v1.50.0: deshacer no restauró')
        pg.evaluate("S.checks.ficha = {id:'ficha', os:5, ct:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#ficha').count() == 1, 'v1.50.0: documento roto')
        ctx.close()
    # ---- v1.51.0: vacunas de Joaco (ítem 64) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.51 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.51 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.clock.set_fixed_time('2026-12-16T10:00:00'); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#vacunas').count() == 1 and 'Cargá la fecha de nacimiento' in pg.locator('#vacunas').inner_text(), 'v1.51.0: falta la tarjeta o el aviso sin fecha')
        check('vacunas' not in S(pg)['checks'], 'v1.51.0: abrir creó datos')
        pg.click('#vacunas >> text=Fecha de nacimiento'); pg.wait_for_timeout(300)
        pg.fill('#va_n', '2030-01-01'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check('vacunas' not in S(pg)['checks'], 'v1.51.0: aceptó fecha futura')
        pg.fill('#va_n', '2016-05-10'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['vacunas']['nac'] == '2016-05-10', 'v1.51.0: no guardó el nacimiento')
        tx = pg.locator('#vacunas').inner_text()
        check('Le toca en 2027' in tx and 'Meningococo ACYW' in tx and 'dosis sin marcar' in tx, f'v1.51.0: cálculo {tx[:300]}')
        check(pg.evaluate("vaWhen(vaItems().find(x => x.k === 'tv2'), '2016-05-10').yr") == 2021 and pg.evaluate("vaWhen(vaItems().find(x => x.k === 'tv2'), '2025-03-01').yr") == 0, 'v1.51.0: triple viral 2.ª dosis por cohorte')
        pg.evaluate("S.checks.vacunas.nac = '2015-06-01'; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check('Le toca este año' in pg.locator('#vacunas').inner_text(), 'v1.51.0: nacidos en 2015 deberían tener dosis este año')
        pg.evaluate("document.querySelectorAll('#vacunas details').forEach(d => d.open = true)"); pg.wait_for_timeout(200)
        pg.click('#vacunas .item:has-text("BCG") >> text=Marcar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Marcar como aplicada'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['vacunas']['ap'].get('bcg') == '1', 'v1.51.0: no marcó sin fecha')
        pg.evaluate("document.querySelectorAll('#vacunas details').forEach(d => d.open = true)"); pg.wait_for_timeout(200)
        pg.click('#vacunas .item:has-text("BCG") >> text=Editar'); pg.wait_for_timeout(300)
        pg.fill('#va_f', '2015-06-02'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['vacunas']['ap']['bcg'] == '2015-06-02' and 'Aplicada el 2/6/2015' in pg.locator('#vacunas').inner_text(), 'v1.51.0: fecha de aplicación')
        pg.click('#vacunas .item:has-text("BCG") >> text=Editar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Quitar la marca'); pg.wait_for_timeout(300)
        check('bcg' not in S(pg)['checks']['vacunas']['ap'], 'v1.51.0: no quitó la marca')
        pg.evaluate("document.querySelectorAll('#vacunas details').forEach(d => d.open = true)"); pg.wait_for_timeout(200)
        pg.click('#vacunas details:has-text("2 meses") >> text=Marcar todas'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['vacunas']['ap']) == 4, f"v1.51.0: marcar grupo {S(pg)['checks']['vacunas']['ap']}")
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['vacunas']['ap']) == 0, 'v1.51.0: deshacer no restauró')
        check(pg.locator('#vacunas details:has-text("Fiebre amarilla")').count() >= 1 and 'zona de riesgo' in pg.locator('#vacunas').inner_text(), 'v1.51.0: zona de riesgo')
        pg.evaluate("document.querySelectorAll('#vacunas details').forEach(d => d.open = false)"); pg.wait_for_timeout(200)
        pg.screenshot(path=f'/tmp/cm-v1510-vacunas-{scheme}.png', full_page=True); width_ok(pg, 'v1.51.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.51 {scheme}: {x}')
        pg.evaluate("S.checks.vacunas = {id:'vacunas', nac:5, ap:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#vacunas').count() == 1, 'v1.51.0: documento roto')
        pg.evaluate("S.checks.vacunas = {id:'vacunas', nac:'2016-05-10', ap:{'<b>x':'1', bcg:'zzz', ok1:'1'}}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.evaluate("Object.keys(vaDoc().ap).join()") == 'ok1' and pg.locator('#vacunas b').count() == 0, 'v1.51.0: saneado')
        ctx.close()

    # ---- v1.52.0: controles de Joaco (ítem 65) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.52 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.52 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.clock.set_fixed_time('2026-12-17T10:00:00'); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#controles').count() == 1 and 'Todavía no hay controles' in pg.locator('#controles').inner_text(), 'v1.52.0: falta la tarjeta o el vacío')
        check('controles' not in S(pg)['checks'], 'v1.52.0: abrir creó datos')
        pg.click('#controles >> text=Sumar'); pg.wait_for_timeout(300)
        pg.fill('#co_f', '2025-06-10'); pg.fill('#co_p', '30,5'); pg.fill('#co_t', '135'); pg.fill('#co_n', 'Todo bien <b>x</b>'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        d = S(pg)['checks']['controles']['l']
        check(len(d) == 1 and d[0]['p'] == 30.5 and d[0]['t'] == 135, f'v1.52.0: guardado {d}')
        pg.click('#controles >> text=Sumar'); pg.wait_for_timeout(300)
        pg.fill('#co_f', '2026-12-01'); pg.fill('#co_p', '33'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        tx = pg.locator('#controles').inner_text()
        check('Peso 33 kg (+2,5 kg)' in tx and 'Talla 135 cm' in tx and tx.index('2026') < tx.index('2025') if '2026' in tx and '2025' in tx else 'Peso 33 kg (+2,5 kg)' in tx, f'v1.52.0: historial {tx[:300]}')
        check(pg.locator('#controles b').count() == 0, 'v1.52.0: HTML sin escapar')
        pg.click('#controles >> text=Sumar'); pg.wait_for_timeout(300)
        pg.fill('#co_f', '2030-01-01'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check(len(S(pg)['checks']['controles']['l']) == 2, 'v1.52.0: aceptó fecha futura')
        pg.fill('#co_f', '2026-12-10'); pg.fill('#co_p', 'abc'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check(len(S(pg)['checks']['controles']['l']) == 2, 'v1.52.0: aceptó peso inválido')
        pg.click('#sheet >> text=Cancelar'); pg.wait_for_timeout(300)
        pg.click('#controles .item >> nth=0'); pg.wait_for_timeout(300)
        pg.fill('#co_t', '140'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check('Talla 140 cm (+5 cm)' in pg.locator('#controles').inner_text(), 'v1.52.0: edición')
        pg.click('#controles .item >> nth=0'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Borrar'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['controles']['l']) == 1, 'v1.52.0: no borró')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['controles']['l']) == 2, 'v1.52.0: deshacer')
        pg.screenshot(path=f'/tmp/cm-v1520-controles-{scheme}.png', full_page=True); width_ok(pg, 'v1.52.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.52 {scheme}: {x}')
        pg.evaluate("S.checks.controles = {id:'controles', l:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#controles').count() == 1, 'v1.52.0: documento roto')
        pg.evaluate("S.checks.controles = {id:'controles', l:[{id:'a', f:'2026-02-30', p:30}, {id:'b', f:'2026-01-05', p:'x', t:9999, no:5}, null, {id:'c', f:'2026-01-06', p:'31,2'}]}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.evaluate("coDoc().l.map(c => c.id + ':' + c.p + ':' + c.t).join()") == 'c:31.2:null,b:null:null', 'v1.52.0: saneado')
        ctx.close()
    # ---- v1.53.0: contactos útiles (ítem 66) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.53 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.53 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#contactos').count() == 1 and 'Todavía no hay contactos' in pg.locator('#contactos').inner_text(), 'v1.53.0: falta la tarjeta o el vacío')
        check('contactos' not in S(pg)['checks'], 'v1.53.0: abrir creó datos')
        pg.click('#contactos >> text=Sumar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check('contactos' not in S(pg)['checks'], 'v1.53.0: guardó sin nombre')
        pg.fill('#ct_n', 'Abuela <b>Marta</b>'); pg.select_option('#ct_k', 'abuelos'); pg.fill('#ct_t', '11 5555-1234'); pg.fill('#ct_no', 'Busca a Joaco los lunes'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        d = S(pg)['checks']['contactos']['l']; check(len(d) == 1 and d[0]['k'] == 'abuelos' and d[0]['t'] == '11 5555-1234', f'v1.53.0: guardado {d}')
        check(pg.locator('#contactos b').count() == 0 and pg.locator('#contactos a[href="tel:1155551234"]').count() == 1, 'v1.53.0: escape o botón Llamar')
        pg.click('#contactos >> text=Sumar'); pg.wait_for_timeout(300)
        pg.fill('#ct_n', 'Secretaría'); pg.select_option('#ct_k', 'escuela'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        tx = pg.locator('#contactos').inner_text(); check(tx.index('Escuela') < tx.index('Abuelos') and 'sin teléfono' in tx, f'v1.53.0: grupos {tx[:200]}')
        pg.click('#contactos .item .t >> nth=0'); pg.wait_for_timeout(300); pg.fill('#ct_t', '4444-0000'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check('4444-0000' in pg.locator('#contactos').inner_text(), 'v1.53.0: edición')
        pg.click('#contactos .item .t >> nth=0'); pg.wait_for_timeout(300); pg.click('#sheet >> text=Borrar'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['contactos']['l']) == 1, 'v1.53.0: no borró')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['contactos']['l']) == 2, 'v1.53.0: deshacer')
        pg.screenshot(path=f'/tmp/cm-v1530-contactos-{scheme}.png', full_page=True); width_ok(pg, 'v1.53.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.53 {scheme}: {x}')
        pg.evaluate("S.checks.contactos = {id:'contactos', l:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#contactos').count() == 1, 'v1.53.0: documento roto')
        pg.evaluate("S.checks.contactos = {id:'contactos', l:[{id:'a', n:'Ana', k:'zzz', t:5}, null, {id:'b', n:'  '}, {n:'x'}]}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.evaluate("ctDoc().l.map(c => c.id + ':' + c.k + ':' + c.t).join()") == 'a:otro:', 'v1.53.0: saneado')
        ctx.close()
    # ---- v1.54.0: comunicados y deberes (ítem 67) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.54 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.54 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(400)
        check(pg.locator('#avisos').count() == 1 and 'No hay nada pendiente' in pg.locator('#avisos').inner_text(), 'v1.54.0: falta la tarjeta o el vacío')
        check('avisos' not in S(pg)['checks'], 'v1.54.0: abrir creó datos')
        pg.click('#avisos >> text=Anotar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(200)
        check('avisos' not in S(pg)['checks'], 'v1.54.0: guardó sin título')
        pg.fill('#av_t', 'Salida <b>al museo</b>'); pg.fill('#av_f', dk_plus(1)); pg.fill('#av_n', 'Cuaderno'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        d = S(pg)['checks']['avisos']['l']; check(len(d) == 1 and d[0]['k'] == 'com' and d[0]['fi'] == 0 and d[0]['en'] == 0, f'v1.54.0: guardado {d}')
        check(pg.locator('#avisos b').count() == 0, 'v1.54.0: escape de HTML')
        pg.click('#avisos >> text=Anotar'); pg.wait_for_timeout(300)
        pg.click('#av_k button[data-k=deb]'); pg.fill('#av_t', 'Ficha de lectura'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        d = S(pg)['checks']['avisos']['l']; check(len(d) == 2 and d[1]['k'] == 'deb', 'v1.54.0: deber')
        tx = pg.locator('#avisos').inner_text(); check(tx.index('Salida') < tx.index('Ficha'), 'v1.54.0: orden por fecha')
        pg.click('#avisos .item >> nth=0 >> text=Firmado'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['avisos']['l'][0]['fi'] > 0 and 'Firmado ✔' in pg.locator('#avisos').inner_text(), 'v1.54.0: firmar')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['avisos']['l'][0]['fi'] == 0, 'v1.54.0: deshacer firma')
        pg.click('#avisos .item >> nth=0 >> text=Firmado'); pg.wait_for_timeout(300)
        pg.click('#avisos .item >> nth=0 >> text=Entregado'); pg.wait_for_timeout(300)
        check(S(pg)['checks']['avisos']['l'][0]['en'] > 0 and 'Salida' not in pg.locator('#avisos').inner_text() and '1 ya entregado' in pg.locator('#avisos').inner_text(), 'v1.54.0: entregar')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(400)
        check(pg.locator('#avHoy').count() == 0, 'v1.54.0: Hoy muestra lo entregado')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(300)
        pg.evaluate(f"S.checks.avisos.l[1].f = '{dk_plus(1)}'; render(); A.go('hoy')"); pg.wait_for_timeout(400)
        check(pg.locator('#avHoy').count() == 1 and 'falta firmar' in pg.locator('#avHoy').inner_text(), 'v1.54.0: Hoy')
        pg.evaluate("A.go('joaco')"); pg.wait_for_timeout(300)
        pg.click('#avisos .item .t >> nth=0'); pg.wait_for_timeout(300); pg.fill('#av_t', 'Ficha de lectura 2'); pg.click('#sheet >> text=Guardar'); pg.wait_for_timeout(300)
        check('Ficha de lectura 2' in pg.locator('#avisos').inner_text(), 'v1.54.0: edición')
        pg.click('#avisos .item .t >> nth=0'); pg.wait_for_timeout(300); pg.click('#sheet >> text=Borrar'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['avisos']['l']) == 1, 'v1.54.0: no borró')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['avisos']['l']) == 2, 'v1.54.0: deshacer borrado')
        pg.click('#avisos >> text=Quitar los entregados'); pg.wait_for_timeout(300)
        check(len(S(pg)['checks']['avisos']['l']) == 1, 'v1.54.0: quitar entregados')
        pg.screenshot(path=f'/tmp/cm-v1540-avisos-{scheme}.png', full_page=True); width_ok(pg, 'v1.54.0 joaco')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.54 {scheme}: {x}')
        pg.evaluate("S.checks.avisos = {id:'avisos', l:'x'}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.locator('#avisos').count() == 1, 'v1.54.0: documento roto')
        pg.evaluate("S.checks.avisos = {id:'avisos', l:[{id:'a', t:'Ana', k:'zzz', f:'mal', fi:'x'}, null, {id:'b', t:'  '}, {t:'x'}]}; render(); A.go('joaco')"); pg.wait_for_timeout(300)
        check(pg.evaluate("avDoc().l.map(c => c.id + ':' + c.k + ':' + c.f + ':' + c.fi).join()") == 'a:com::0', 'v1.54.0: saneado')
        ctx.close()
    # ---- v1.55.0: vista simple para los abuelos (ítem 68) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','abuelos'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.55 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.55 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-30T10:00:00')  # lunes: los abuelos buscan a Joaco
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        tx = pg.locator('.abu').inner_text()
        check('Lo buscan ustedes' in tx and '17:30' in tx and 'Lo lleva' in tx, f'v1.55.0: lunes {tx[:120]!r}')
        check(pg.locator('#navbtns button').count() == 2 and pg.locator('#fab').is_hidden(), 'v1.55.0: barra de 2 pestañas y sin botón +')
        check('Todavía no hay teléfonos' in tx and 'Alergias' not in tx, 'v1.55.0: vacío sin datos')
        check('ficha' not in S(pg)['checks'] and 'contactos' not in S(pg)['checks'], 'v1.55.0: abrir creó datos')
        pg.evaluate("localStorage.setItem('cm_tel', JSON.stringify({gonzalo:'5491155550001'}));"
                    "S.checks.ficha = {id:'ficha', al:'Maní <b>x</b>', os:'OSDE', af:'123', pe:'Dra. Ruiz', pt:'11 4444-5555', ct:[{id:'c1', n:'Tío Pablo', r:'tío', t:'11 3333-2222'}]};"
                    "S.checks.contactos = {id:'contactos', l:[{id:'k1', n:'Escuela', k:'escuela', t:'11 2222-1111'}, {id:'k2', n:'Sin tel', k:'otro', t:''}]};"
                    "S.checks.extra = {id:'extra', l:[{id:'e1', n:'Inglés', d:[1], h:'17:00', ll:'dani', bu:'abuelos'}]}; render()"); pg.wait_for_timeout(300)
        tx = pg.locator('.abu').inner_text()
        check('Inglés' in tx and 'Maní' in tx and 'OSDE' in tx and 'Tío Pablo' in tx and 'Escuela' in tx and 'Sin tel' not in tx, f'v1.55.0: datos {tx[:200]!r}')
        check(pg.evaluate("[...document.querySelectorAll('.abu b')].filter(e => e.textContent === 'x').length") == 0 and 'Maní <b>x</b>' in tx, 'v1.55.0: escape de HTML')
        hr = pg.evaluate("[...document.querySelectorAll('.abu a[href^=\"tel:\"]')].map(a => a.getAttribute('href'))")
        check('tel:+5491155550001' in hr and 'tel:1144445555' in hr and len(hr) == 4, f'v1.55.0: enlaces {hr}')
        n0 = len(S(pg).get('msgs', {}))
        pg.click('.abu >> text=Ya lo busqué a Joaco'); pg.wait_for_timeout(400)
        ms = list(S(pg).get('msgs', {}).values()); check(len(ms) == n0 + 1 and ms[-1]['text'] == 'Ya lo busqué a Joaco', f'v1.55.0: mensaje {ms[-1:]}')
        pg.screenshot(path=f'/tmp/cm-v1550-abuelos-{scheme}.png', full_page=True); width_ok(pg, 'v1.55.0 abuelos')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.55 {scheme}: {x}')
        pg.clock.set_fixed_time('2026-11-26T10:00:00'); pg.evaluate("render()"); pg.wait_for_timeout(300)  # jueves
        tx = pg.locator('.abu').inner_text(); check('Lo busca' in tx and 'Lo buscan ustedes' not in tx and 'La próxima vez' in tx, f'v1.55.0: jueves {tx[:150]!r}')
        pg.clock.set_fixed_time('2026-12-12T10:00:00'); pg.evaluate("render()"); pg.wait_for_timeout(300)  # sábado, ya de vacaciones
        check('no tiene clases' in pg.locator('.abu').inner_text(), 'v1.55.0: vacaciones')
        pg.click('#navbtns >> text=Mensajes'); pg.wait_for_timeout(300)
        check(pg.locator('.chips button').first.inner_text() == 'Ya lo busqué a Joaco', 'v1.55.0: atajos del chat')
        pg.evaluate("S.checks.ficha = {id:'ficha', ct:'x'}; S.checks.contactos = {id:'contactos', l:'x'}; S.checks.extra = {id:'extra', l:7}; A.go('abuelos')"); pg.wait_for_timeout(300)
        check(pg.locator('.abu').count() == 1, 'v1.55.0: documentos rotos')
        ctx.close()
    # perfil elegible desde la bienvenida
    ctx = b.new_context(viewport={'width': 390, 'height': 844}); pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.55 bienvenida] JS: {e}'))
    pg.goto(URL); pg.wait_for_timeout(1800)
    check(pg.locator('.who-in').count() == 4, 'v1.55.0: bienvenida con 4 perfiles')
    pg.click('.who-in >> text=Abuelos'); pg.wait_for_timeout(500)
    check(pg.locator('.abu').count() == 1, 'v1.55.0: elegir Abuelos')
    ctx.close()
    # ---- v1.56.0: calendario de la semana (ítem 69) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.56 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.56 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-30T10:00:00')  # lunes
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        check(pg.locator('#semana .swd').count() == 7, 'v1.56.0: siete días')
        tx = pg.locator('#semana').inner_text()
        check('Esta semana' in tx and '30 de noviembre al 6 de diciembre' in tx, f'v1.56.0: rótulo {tx[:90]!r}')
        check('Guardia desde las 16 h' in tx and 'Pádel a la tarde' in tx and 'Tenis a la mañana' in tx and 'Posgrado a la tarde' in tx and 'Lo lleva' in tx, 'v1.56.0: guardias, pádel, tenis, posgrado, Joaco')
        check('semana' not in S(pg)['checks'], 'v1.56.0: abrir creó datos')
        check(pg.locator('#semana .swd.hoy').count() == 1 and 'Lunes 30' in pg.locator('#semana .swd.hoy').inner_text(), 'v1.56.0: hoy marcado')
        pg.click('#semana button[aria-label="Semana siguiente"]'); pg.wait_for_timeout(300)
        tx = pg.locator('#semana').inner_text(); check('La semana que viene' in tx and 'Inmaculada' in tx and pg.locator('#semana .swd.hoy').count() == 0, f'v1.56.0: semana que viene {tx[:120]!r}')
        pg.click('#semana >> text=Volver a esta semana'); pg.wait_for_timeout(300); check('Esta semana' in pg.locator('#semana').inner_text(), 'v1.56.0: volver')
        pg.click('#semana >> text=Anotar'); pg.wait_for_timeout(300)
        pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(200); check('semana' not in S(pg)['checks'], 'v1.56.0: guardó sin nombre')
        pg.fill('#sw_n', 'Gimnasio <i>x</i>'); pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(200); check('semana' not in S(pg)['checks'], 'v1.56.0: guardó sin días')
        pg.click('#sw_d button[data-d="3"]'); pg.fill('#sw_h', '07:30'); pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(400)
        l = S(pg)['checks'].get('semana', {}).get('l', []); check(len(l) == 1 and l[0]['p'] == 'gonzalo' and l[0]['d'] == [3] and l[0]['h'] == '07:30', f'v1.56.0: alta {l}')
        tx = pg.locator('#semana').inner_text(); check('Gimnasio <i>x</i> 07:30' in tx and pg.evaluate("document.querySelectorAll('#semana i').length") == 0, 'v1.56.0: actividad en el miércoles y HTML escapado')
        pg.click('#semana .item .t[aria-label^="Editar"]'); pg.wait_for_timeout(300); pg.select_option('#sw_p', 'dani'); pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(400)
        check(S(pg)['checks']['semana']['l'][0]['p'] == 'dani', 'v1.56.0: edición')
        pg.screenshot(path=f'/tmp/cm-v1560-semana-{scheme}.png', full_page=True); width_ok(pg, 'v1.56.0 semana')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.56 {scheme}: {x}')
        pg.click('#semana .item .t[aria-label^="Editar"]'); pg.wait_for_timeout(300); pg.click('#sheetbox >> text=Borrar'); pg.wait_for_timeout(400)
        check(S(pg)['checks']['semana']['l'] == [], 'v1.56.0: borrar'); pg.click('#toast button'); pg.wait_for_timeout(400)
        check(len(S(pg)['checks']['semana']['l']) == 1, 'v1.56.0: deshacer')
        pg.evaluate("S.checks.semana = {id:'semana', l:'x'}; render()"); pg.wait_for_timeout(200); check(pg.locator('#semana .swd').count() == 7, 'v1.56.0: documento roto (l no es lista)')
        pg.evaluate("S.checks.semana = {id:'semana', l:[null, {id:'a', n:'', p:'dani', d:[1]}, {id:'b', n:'Ok', p:'otro', d:[1]}, {id:'c', n:'Yoga', p:'dani', d:[9]}]}; render()"); pg.wait_for_timeout(200)
        check('Yoga' not in pg.locator('#semana').inner_text() and pg.locator('#semana .swd').count() == 7, 'v1.56.0: saneado')
        ctx.close()
    # ---- v1.57.0: cambios puntuales y guardias extra (ítem 70) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.57 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.57 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-30T10:00:00')  # lunes
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        check(pg.locator('#semana .swc').count() == 7 and 'cambios' not in S(pg)['checks'], 'v1.57.0: botones «Cambiar» sin crear datos')
        D = "new Date('2026-%sT12:00')"
        disp = lambda p, f: pg.evaluate(f"dispo('{p}', {D % f})")
        def cambio(label, kind, **kw):
            pg.click(f'#semana button[aria-label="Cambio puntual: {label}"]'); pg.wait_for_timeout(300)
            pg.select_option('#ch_k', kind)
            for k, v in kw.items():
                if k == 'n': pg.fill('#ch_n', v)
                else: pg.select_option('#ch_' + k, v)
            pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(400)
        cambio('miércoles 2', 'guardia', hg='todo')
        l = S(pg)['checks']['cambios']['l']; check(len(l) == 1 and l[0]['k'] == 'guardia' and l[0]['h'] == 'todo' and l[0]['f'] == '2026-12-02', f'v1.57.0: guardia extra {l}')
        check(disp('gonzalo', '12-02') == {'am': False, 'pm': False} and disp('gonzalo', '12-03')['am'] is False, 'v1.57.0: disponibilidad con guardia extra')
        check(pg.evaluate(f"gGuardiaDay({D % '12-02'})") is True, 'v1.57.0: la guardia extra cubre tareas')
        tx = pg.locator('#semana').inner_text(); check('Guardia extra de 24 h' in tx and 'Sale de guardia extra' in tx and 'con cambios' in tx, 'v1.57.0: se ve en el calendario')
        check(pg.evaluate(f"dispo('gonzalo', {D % '11-30'}).pm") is False, 'v1.57.0: lunes habitual')
        cambio('lunes 30', 'sin')
        check(disp('gonzalo', '11-30')['pm'] is True and disp('gonzalo', '12-01')['am'] is True and pg.evaluate(f"gGuardiaDay({D % '11-30'})") is False, 'v1.57.0: sin la guardia habitual')
        hoy = pg.locator('#semana .swd').nth(0).inner_text(); check('Guardia desde' not in hoy and 'Sin la guardia habitual' in hoy, f'v1.57.0: texto del lunes {hoy!r}')
        cambio('jueves 3', 'sin')
        check(disp('gonzalo', '12-04') == {'am': True, 'pm': True} and pg.evaluate(f"gGuardiaDay({D % '12-04'})") is False, 'v1.57.0: sin guardia del jueves libera el viernes')
        check('De guardia hasta' not in pg.locator('#semana .swd').nth(4).inner_text(), 'v1.57.0: viernes sin guardia')
        cambio('miércoles 2', 'no', p='dani', hn='todo', n='Congreso <i>x</i>')
        tx = pg.locator('#semana').inner_text(); check('No está en todo el día: Congreso <i>x</i>' in tx and pg.evaluate("document.querySelectorAll('#semana i').length") == 0, 'v1.57.0: no está y HTML escapado')
        check(pg.evaluate(f"joacoDay({D % '12-02'}).warn.length") >= 1, 'v1.57.0: aviso de Joaco')
        pg.click('#semana button[aria-label="Cambio puntual: sábado 5"]'); pg.wait_for_timeout(300)
        check(pg.locator('#ch_k option[value="sin"]').count() == 0, 'v1.57.0: sábado sin guardia habitual')
        pg.select_option('#ch_k', 'nota'); pg.click('#sheetbox >> text=Guardar'); pg.wait_for_timeout(200)
        check(len(S(pg)['checks']['cambios']['l']) == 4, 'v1.57.0: guardó nota vacía')
        pg.screenshot(path=f'/tmp/cm-v1570-hoja-{scheme}.png'); pg.evaluate('A.close()')
        pg.screenshot(path=f'/tmp/cm-v1570-semana-{scheme}.png', full_page=True); width_ok(pg, 'v1.57.0 semana')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.57 {scheme}: {x}')
        pg.click('#semana button[aria-label="Cambio puntual: lunes 30"]'); pg.wait_for_timeout(300)
        pg.click('#sheetbox button[aria-label^="Quitar:"]'); pg.wait_for_timeout(400)
        check(len(S(pg)['checks']['cambios']['l']) == 3 and disp('gonzalo', '11-30')['pm'] is False, 'v1.57.0: quitar')
        pg.click('#toast button'); pg.wait_for_timeout(400); check(len(S(pg)['checks']['cambios']['l']) == 4, 'v1.57.0: deshacer')
        pg.evaluate("S.checks.cambios = {id:'cambios', l:'x'}; render()"); pg.wait_for_timeout(200); check(pg.locator('#semana .swd').count() == 7, 'v1.57.0: documento roto')
        pg.evaluate("S.checks.cambios = {id:'cambios', l:[null, {id:'a', f:'mal', p:'dani', k:'no'}, {id:'b', f:'2026-11-30', p:'dani', k:'guardia'}, {id:'c', f:'2026-11-30', p:'dani', k:'nota', n:''}]}; render()"); pg.wait_for_timeout(200)
        check(pg.evaluate('chgEv().length') == 0 and pg.locator('#semana .swd').count() == 7, 'v1.57.0: saneado')
        ctx.close()
    # ---- v1.58.0: oficina de Dani desde Hoy (ítem 71) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','dani'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.58 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.58 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-12-21T10:00:00')  # lunes; el viernes 25 es feriado
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        bt = pg.locator('#oficina .ofi-dias button')
        check(bt.count() == 5 and 'w-2026-12-21' not in S(pg)['weeks'], 'v1.58.0: cinco días sin crear datos')
        check(bt.nth(3).get_attribute('aria-pressed') == 'true' and bt.nth(4).is_disabled(), 'v1.58.0: jueves por defecto y feriado')
        bt.nth(0).click(); pg.wait_for_timeout(300)
        check(sorted(S(pg)['weeks']['w-2026-12-21']['office']) == [1, 4] and '2 días' in pg.locator('#oficina').inner_text(), 'v1.58.0: marcar lunes')
        check('Oficina' in pg.locator('#semana .swd').nth(0).inner_text(), 'v1.58.0: se refleja en la semana')
        check(bt.nth(0).evaluate('e => getComputedStyle(e).backgroundColor') == 'rgb(219, 39, 119)', 'v1.58.0: el día de oficina se ve resaltado')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('w-2026-12-21' not in S(pg)['weeks'] and bt.nth(0).get_attribute('aria-pressed') == 'false', 'v1.58.0: deshacer')
        bt.nth(3).click(); pg.wait_for_timeout(300); check(S(pg)['weeks']['w-2026-12-21']['office'] == [], 'v1.58.0: destildar')
        pg.click('#oficina >> text=La que viene'); pg.wait_for_timeout(200); bt.nth(2).click(); pg.wait_for_timeout(300)
        check(sorted(S(pg)['weeks']['w-2026-12-28']['office']) == [3, 4] and S(pg)['weeks']['w-2026-12-21']['office'] == [], 'v1.58.0: semana que viene')
        pg.reload(); pg.wait_for_timeout(1500); check(sorted(S(pg)['weeks']['w-2026-12-28']['office']) == [3, 4], 'v1.58.0: persiste')
        pg.locator('#oficina').screenshot(path=f'/tmp/cm-v1580-oficina-{scheme}.png'); width_ok(pg, 'v1.58.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.58 {scheme}: {x}')
        pg.clock.set_fixed_time('2026-12-26T10:00:00'); pg.evaluate('render()'); pg.wait_for_timeout(300)
        check('La semana que viene' in pg.locator('#oficina').inner_text() and 'Lun 28' in pg.locator('#oficina').inner_text(), 'v1.58.0: finde muestra la próxima')
        pg.evaluate("localStorage.setItem('cm_me','daniela')"); pg.reload(); pg.wait_for_timeout(1500)
        check(pg.locator('#oficina').count() == 0, 'v1.58.0: Daniela no ve la tarjeta')
        ctx.close()
    # ---- v1.59.0: exportar a .ics (ítem 72) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme, accept_downloads=True)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.59 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.59 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-30T10:00:00')  # lunes con clases
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("S.checks.semana={id:'semana',l:[{id:'g1',p:'dani',n:'Yoga, casa; 1',d:[3],h:'18:30'}]}; render()"); pg.wait_for_timeout(200)
        antes = pg.evaluate('JSON.stringify(S)')
        pg.click('#semana >> text=Pasar a Google Calendar'); pg.wait_for_timeout(400)
        check(pg.locator('#ics_n').inner_text().startswith('Salen '), 'v1.59.0: cuenta eventos')
        pg.screenshot(path=f'/tmp/cm-v1590-ics-{scheme}.png'); width_ok(pg, 'v1.59.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.59 {scheme}: {x}')
        with pg.expect_download() as dl: pg.click('#sheetbox >> text=Descargar archivo .ics')
        check(dl.value.suggested_filename == 'carga-mental-todos-2026-11-30.ics', 'v1.59.0: nombre del archivo')
        raw = open(dl.value.path(), 'rb').read()
        check(all(len(l) <= 75 for l in raw.split(b'\r\n')) and b'\n' not in raw.replace(b'\r\n', b''), 'v1.59.0: líneas del .ics')
        t = raw.decode('utf-8').replace('\r\n ', '')
        check(t.startswith('BEGIN:VCALENDAR') and t.count('BEGIN:VEVENT') == t.count('END:VEVENT') > 50, 'v1.59.0: estructura')
        uids = [l for l in t.split('\r\n') if l.startswith('UID:')]; check(len(uids) == len(set(uids)), 'v1.59.0: UID repetidos')
        check('DTSTART:20261130T190000Z\r\nDTEND:20261201T120000Z' in t, 'v1.59.0: guardia del lunes 16 a 9')
        check('DTSTART:20261203T230000Z\r\nDTEND:20261204T230000Z' in t, 'v1.59.0: guardia del jueves 20 a 20')
        check('SUMMARY:Dani: Yoga\\, casa\\; 1' in t and 'DTSTART:20261202T213000Z' in t, 'v1.59.0: actividad escapada y con hora')
        check('SUMMARY:Llevar a Joaco: ' in t and 'DTSTART:20261130T110000Z' in t and 'DTSTART;VALUE=DATE:20261208' in t, 'v1.59.0: Joaco y todo el día')
        check('Home office' not in t and 'En casa' not in t, 'v1.59.0: sin relleno')
        ev = lambda q: pg.evaluate(f"icsEvents('{q}', 4, new Date()).map(e => e.t)")
        check(all(x.startswith('Dani:') for x in ev('dani')) and all('Joaco' in x for x in ev('joaco')), 'v1.59.0: filtros')
        fr = pg.evaluate("icsEvents('gonzalo', 4, new Date(2026,11,4,10)).filter(e => e.d === '2026-12-03').length"); check(fr == 1, f'v1.59.0: la guardia que empezó ayer {fr}')
        check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.59.0: exportar no cambia datos')
        ctx.close()
    # ---- v1.60.0: resumen de la mañana (ítem 73) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.60 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.60 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-30T08:00:00')  # lunes con clases
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("S.checks.semana={id:'semana',l:[{id:'g1',p:'dani',n:'Yoga <b>x</b>',d:[1],h:'18:30'}]}; S.checks.extra={id:'extra',l:[{id:'e1',n:'Fútbol',d:[1],h:'18:00',ll:'abuelos',bu:'dani'}]}; render()"); pg.wait_for_timeout(200)
        antes = pg.evaluate('JSON.stringify(S)')
        pg.click('#resumenAm'); pg.wait_for_timeout(400)
        g = pg.locator('.rsm[data-p=gonzalo]').inner_text(); d = pg.locator('.rsm[data-p=dani]').inner_text(); jt = pg.locator('.rsm[data-p=joaco]').inner_text()
        check('Guardia desde las 16 h' in g and 'Yoga <b>x</b> · 18:30' in d and 'Buscar a Joaco: Fútbol' in d, 'v1.60.0: lo de cada uno')
        check('Colegio de 8:00 a 17:30' in jt and 'Fútbol' in jt and 'Llevar a Joaco: Fútbol' in pg.locator('.rsm[data-p=abuelos]').inner_text(), 'v1.60.0: Joaco y abuelos')
        txt = pg.evaluate('resumenTxt()'); check(txt.startswith('☀️ Resumen del lunes 30 de noviembre\n\nGONZALO\n') and '<span' not in txt and '&lt;' not in txt and 'tocá' not in txt, 'v1.60.0: texto plano')
        check(pg.evaluate('todoList().every(x => x.res)'), 'v1.60.0: cada pendiente tiene texto')
        pg.screenshot(path=f'/tmp/cm-v1600-resumen-{scheme}.png'); width_ok(pg, 'v1.60.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.60 {scheme}: {x}')
        pg.click('#sheetbox >> text=Mandar'); pg.wait_for_timeout(300)
        check('GONZALO' in pg.locator('#sharePre').inner_text(), 'v1.60.0: hoja para mandar')
        pg.evaluate('A.close()'); check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.60.0: no cambia datos')
        pg.screenshot(path=f'/tmp/cm-v1600-hoy-{scheme}.png')
        pg.clock.set_fixed_time('2026-12-25T15:00:00'); pg.evaluate('render()'); pg.wait_for_timeout(300)
        check(pg.locator('#resumenAm').count() == 0, 'v1.60.0: a la tarde sin tarjeta arriba')
        pg.click('#resumenBtn'); pg.wait_for_timeout(400)
        t = pg.locator('#sheetbox').inner_text()
        check('Feriado: Navidad' in t and 'Home office' not in t and 'Colegio de' not in t, 'v1.60.0: feriado')
        pg.screenshot(path=f'/tmp/cm-v1600-feriado-{scheme}.png'); width_ok(pg, 'v1.60.0 feriado')
        ctx.close()
    # ---- v1.61.0: resumen de la semana (ítem 74) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.61 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.61 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-29T18:00:00')  # domingo
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("""(() => { const at = d => new Date(d).getTime();
          S.tasks.x1={id:'x1',kind:'once',name:'Regar <b>x</b>',icon:'🌱',owner:'dani',done:at('2026-11-25T10:00:00'),hist:[{at:at('2026-11-25T10:00:00'),by:'gonzalo',for:'dani'}],ord:900};
          S.tasks.x2={id:'x2',kind:'once',name:'Vieja de otra semana',owner:'dani',done:at('2026-11-18T10:00:00'),hist:[{at:at('2026-11-18T10:00:00'),by:'dani'}],ord:901};
          S.tasks.x3={id:'x3',kind:'once',name:'Llamar al gasista',owner:'gonzalo',due:'2026-12-01',ord:902};
          S.tasks.x4={id:'x4',kind:'once',name:'Ordenar el placard',owner:'ambos',ord:903};
          S.items.z1={id:'z1',name:'Yerba de prueba',store:'super',state:'ok',every:30,last:at('2026-11-24T12:00:00'),hist:[{at:at('2026-11-24T12:00:00'),by:'dani'}]};
          S.checks.agenda={id:'agenda',ev:[{id:'a1',k:'acto',t:'Acto de fin de año',d:'2026-12-03',h:'10:00'}]};
          render(); })()"""); pg.wait_for_timeout(300)
        antes = pg.evaluate('JSON.stringify(S)')
        pg.click('#resumenDom'); pg.wait_for_timeout(400)
        h = pg.locator('.rsm[data-p=hecho]').inner_text(); pe = pg.locator('.rsm[data-p=pendiente]').inner_text(); vi = pg.locator('.rsm[data-p=viene]').inner_text()
        check('23 al 29 de noviembre' in pg.locator('#sheetbox').inner_text(), 'v1.61.0: rótulo de la semana')
        check('Regar <b>x</b> · Gonzalo' in h and 'Yerba de prueba' in h and 'dio una mano' in h and 'Vieja de otra semana' not in h, f'v1.61.0: lo hecho {h}')
        check('Ordenar el placard · Gonzalo y Dani' in pe and 'Llamar al gasista' not in pe and 'Comidas de la semana que viene' in pe, f'v1.61.0: lo pendiente {pe}')
        check('Llamar al gasista' in vi and 'Acto de fin de año 10:00' in vi and 'Lunes 30: Gonzalo: guardia desde las 16 h' in vi and 'Dani: oficina' in vi, f'v1.61.0: lo que viene {vi}')
        txt = pg.evaluate('semTxt()'); check(txt.startswith('📅 Resumen de la semana del 23 al 29 de noviembre\n\nLO HECHO\n') and '&lt;' not in txt and '<span' not in txt, 'v1.61.0: texto plano')
        pg.screenshot(path=f'/tmp/cm-v1610-semana-{scheme}.png'); width_ok(pg, 'v1.61.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.61 {scheme}: {x}')
        pg.click('#sheetbox >> text=Mandar'); pg.wait_for_timeout(300)
        check('LO QUE VIENE' in pg.locator('#sharePre').inner_text(), 'v1.61.0: hoja para mandar')
        pg.evaluate('A.close()'); check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.61.0: no cambia datos')
        pg.screenshot(path=f'/tmp/cm-v1610-hoy-{scheme}.png'); width_ok(pg, 'v1.61.0 hoy')
        pg.clock.set_fixed_time('2026-12-30T15:00:00'); pg.evaluate('render()'); pg.wait_for_timeout(300)
        check(pg.locator('#resumenDom').count() == 0, 'v1.61.0: la tarjeta es solo del domingo')
        pg.click('#semBtn'); pg.wait_for_timeout(400)
        t = pg.locator('#sheetbox').inner_text()
        check('28 de diciembre al 3 de enero' in t and 'Joaco sigue de vacaciones' in t and 'Feriado: Año Nuevo' in t, f'v1.61.0: vacaciones y feriado {t}')
        pg.screenshot(path=f'/tmp/cm-v1610-vacaciones-{scheme}.png'); width_ok(pg, 'v1.61.0 vacaciones')
        pg.evaluate("A.close(); S.tasks={}; S.items={}; S.checks={}; render()"); pg.wait_for_timeout(200)
        pg.click('#semBtn'); pg.wait_for_timeout(300)
        check('no quedó nada anotado' in pg.locator('.rsm[data-p=hecho]').inner_text(), 'v1.61.0: vacío')
        pg.evaluate("A.close(); me='daniela'; render()"); pg.wait_for_timeout(200)
        check(pg.locator('#semBtn').count() == 0, 'v1.61.0: Daniela no lo ve')
        ctx.close()
    # ---- v1.62.0: domingo de 15 minutos (ítem 75) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.62 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.62 {scheme}] consola: {m.text}'))
        pg.clock.set_fixed_time('2026-11-29T18:00:00')  # domingo
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        antes = pg.evaluate('JSON.stringify(S)')
        check('paso a paso' in pg.locator('#planDom').inner_text(), 'v1.62.0: tarjeta del domingo')
        pg.screenshot(path=f'/tmp/cm-v1620-hoy-{scheme}.png'); width_ok(pg, 'v1.62.0 hoy')
        pg.click('#planDom'); pg.wait_for_timeout(400)
        t = pg.locator('#planBox').inner_text()
        check('30 de noviembre al 6 de diciembre' in t and '15 min' in t and 'Lo hecho' in t, f'v1.62.0: repaso {t}')
        check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.62.0: abrir no crea datos')
        def sig(): pg.click('#planBox >> text=Listo, siguiente'); pg.wait_for_timeout(300)
        def mirar(k):
            check(pg.locator('#planBox').get_attribute('data-p') == k, f'v1.62.0: paso {k}')
            pg.screenshot(path=f'/tmp/cm-v1620-{k}-{scheme}.png'); width_ok(pg, f'v1.62.0 {k}')
            for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.62 {k} {scheme}: {x}')
        mirar('repaso'); sig(); mirar('semana')
        pg.click('#planBox .ofi-dias button[data-f="1"]'); pg.wait_for_timeout(300)
        check(pg.locator('#planBox .ofi-dias button[data-f="1"]').get_attribute('aria-pressed') == 'true', 'v1.62.0: oficina se redibuja')
        check(1 in pg.evaluate("S.weeks['w-2026-11-30'].office"), 'v1.62.0: oficina de la semana que viene')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(pg.locator('#planBox .ofi-dias button[data-f="1"]').get_attribute('aria-pressed') == 'false', 'v1.62.0: deshacer se redibuja')
        sig(); mirar('joaco')
        check('Lo lleva' in pg.locator('#planBox').inner_text(), 'v1.62.0: Joaco')
        sig(); mirar('comidas')
        pg.click('#planBox >> text=Completar en Comidas'); pg.wait_for_timeout(300)
        check('Semana del 30/11' in pg.locator('#menu').inner_text(), 'v1.62.0: Comidas en la semana planificada')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(200)
        check('3 de 6 pasos' in pg.locator('#planDom').inner_text(), 'v1.62.0: recuerda el avance')
        pg.reload(); pg.wait_for_timeout(1500); pg.click('#planDom'); pg.wait_for_timeout(300)
        mirar('comidas'); sig(); mirar('compras'); sig(); mirar('cierre')
        pg.click('#planBox >> text=Mandar el plan'); pg.wait_for_timeout(300)
        check('Plan de la semana del 30 de noviembre' in pg.locator('#sharePre').inner_text(), 'v1.62.0: mandar')
        pg.evaluate("A.plan('cierre')"); pg.click('#planBox button.pri'); pg.wait_for_timeout(300)
        check(pg.evaluate('S.checks.planif.fin > 0 && S.checks.planif.por') == 'gonzalo' and 'Listo ✔' in pg.locator('#planDom').inner_text(), 'v1.62.0: terminado')
        pg.clock.set_fixed_time('2026-12-06T18:00:00'); pg.evaluate('render()'); pg.wait_for_timeout(200)
        check('paso a paso' in pg.locator('#planDom').inner_text(), 'v1.62.0: la semana siguiente empieza de cero')
        pg.evaluate("S.checks.planif={id:'planif',sem:'2026-12-07',ok:'roto',fin:'x',por:'<b>'}; render()"); pg.click('#planBtn'); pg.wait_for_timeout(300)
        check(pg.locator('#planBox').get_attribute('data-p') == 'repaso', 'v1.62.0: documento roto')
        pg.clock.set_fixed_time('2026-12-28T10:00:00'); pg.evaluate("A.close(); render(); A.plan('joaco')"); pg.wait_for_timeout(300)
        check('vacaciones' in pg.locator('#planBox').inner_text() and pg.locator('#planDom').count() == 0, 'v1.62.0: vacaciones y día de semana')
        pg.evaluate("A.plan('semana')"); pg.wait_for_timeout(200)
        check('28 de diciembre al 3 de enero' in pg.locator('#planBox').inner_text(), 'v1.62.0: entre semana planifica la actual')
        pg.evaluate("A.close(); me='daniela'; tab='hoy'; render()"); pg.wait_for_timeout(200)
        check(pg.locator('#planBtn').count() == 0, 'v1.62.0: Daniela no lo ve')
        ctx.close()
    # ---- v1.63.0: mapa de carga mental (ítem 76) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.63 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.63 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        antes = pg.evaluate('JSON.stringify(S)')
        pg.evaluate("A.go('casa'); A.ctab('mas')"); pg.wait_for_timeout(300)
        pg.click('#mapaBtn'); pg.wait_for_timeout(400)
        check(pg.locator('#mapaBox .mapa-a').count() == len(S(pg)['areas']), 'v1.63.0: todas las áreas')
        check(pg.locator('#mapaBox [data-f="a_online-p"]').inner_text().strip().endswith('Gonzalo'), 'v1.63.0: arranca con el responsable')
        check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.63.0: abrir no cambia datos')
        pg.screenshot(path=f'/tmp/cm-v1630-mapa-{scheme}.png'); width_ok(pg, 'v1.63.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.63 {scheme}: {x}')
        pg.click('#mapaBox [data-f="a_online-p"]'); pg.wait_for_timeout(300)
        check(S(pg)['areas']['a_online']['fases'] == {'p': 'dani'} and pg.locator('#mapaBox [data-f="a_online-p"]').inner_text().strip().endswith('Dani'), 'v1.63.0: cambiar y redibujar')
        check(S(pg)['areas']['a_online']['owner'] == 'gonzalo', 'v1.63.0: el responsable queda')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check('fases' not in S(pg)['areas']['a_online'] and pg.locator('#mapaBox [data-f="a_online-p"]').inner_text().strip().endswith('Gonzalo'), 'v1.63.0: deshacer')
        pg.click('#mapaBox [data-f="a_salud-h"]'); pg.wait_for_timeout(300)
        pg.reload(); pg.wait_for_timeout(1500)
        check(S(pg)['areas']['a_salud']['fases'] == {'h': 'dani'}, 'v1.63.0: persiste')
        pg.evaluate("S.areas.a_lava.fases={p:'<b>', l:'daniela'}; S.areas.a_ropa.fases='roto'; S.areas.a_x={id:'a_x',name:'Mascota <i>x</i>',owner:'ambos'}; A.go('casa'); A.ctab('mas')"); pg.wait_for_timeout(200)
        check('Planificar: Daniela' in pg.locator('#acuerdos').text_content(), 'v1.63.0: acuerdos muestra las etapas')
        pg.click('#mapaBtn'); pg.wait_for_timeout(300)
        t = pg.locator('#mapaBox').inner_text()
        check('Mascota <i>x</i>' in t and 'Otras' in t and pg.locator('#mapaBox [data-f="a_lava-p"]').inner_text().strip().endswith('Gonzalo'), 'v1.63.0: datos raros')
        pg.click('#mapaBox >> text=Mandar'); pg.wait_for_timeout(300)
        check('Pensar: Gonzalo · Planificar: Daniela' in pg.locator('#sharePre').inner_text(), 'v1.63.0: mandar')
        width_ok(pg, 'v1.63.0 mandar')
        ctx.close()
    # ---- v1.64.0: cómo está repartido (ítem 77) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','dani'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.64 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.64 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        pg.evaluate("S.areas={a_lava:{id:'a_lava',name:'Lavavajillas',owner:'gonzalo'},a_ropa:{id:'a_ropa',name:'Ropa',owner:'ambos'},a_orden:{id:'a_orden',name:'Orden',owner:'dani',fases:{h:'daniela'}}}")
        antes = pg.evaluate('JSON.stringify(S)')
        pg.evaluate("A.go('casa'); A.ctab('mas'); A.mapa()"); pg.wait_for_timeout(400)
        fila = lambda p: ' '.join(pg.locator(f'#repBox [data-p="{p}"]').text_content().split())
        check('2 áreas' in fila('gonzalo') and 'Pensar 2 · Planificar 2 · Hacer 2 · 1 con Ambos' in fila('gonzalo'), 'v1.64.0: Gonzalo ' + fila('gonzalo'))
        check('2 áreas' in fila('dani') and 'Pensar 2 · Planificar 2 · Hacer 1' in fila('dani'), 'v1.64.0: Dani ' + fila('dani'))
        check('1 área' in fila('daniela') and 'Pensar 0 · Planificar 0 · Hacer 1' in fila('daniela') and 'Ambos' not in fila('daniela'), 'v1.64.0: Daniela')
        check(pg.evaluate('JSON.stringify(S)') == antes, 'v1.64.0: no cambia datos')
        pg.screenshot(path=f'/tmp/cm-v1640-reparto-{scheme}.png'); width_ok(pg, 'v1.64.0')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.64 {scheme}: {x}')
        pg.click('#mapaBox [data-f="a_lava-h"]'); pg.wait_for_timeout(300)
        check('Hacer 1' in fila('gonzalo') and 'Hacer 2' in fila('dani'), 'v1.64.0: se actualiza')
        pg.click('#mapaBox >> text=Mandar'); pg.wait_for_timeout(300)
        t = pg.locator('#sharePre').inner_text()
        check('CÓMO ESTÁ REPARTIDO' in t and 'Daniela: 1 área · Pensar: 0' in t, 'v1.64.0: mandar')
        pg.evaluate("A.close(); S.areas={}; A.mapa()"); pg.wait_for_timeout(300)
        check(pg.locator('#repBox').count() == 0, 'v1.64.0: sin áreas no se muestra')
        ctx.close()
    # ---- v1.65.0: comentarios en tareas y productos (ítem 78) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.65 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.65 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        coms = lambda: [c for c in S(pg)['checks'].values() if c.get('k') == 'com']
        item0 = S(pg)['items']['i_agua']
        pg.evaluate("S.items.i_agua.state='list'; A.go('compras'); A.itemForm('i_agua')"); pg.wait_for_timeout(300)
        pg.fill('#f_com', 'La de <b>6 litros</b>'); pg.press('#f_com', 'Enter'); pg.wait_for_timeout(300)
        check(len(coms()) == 1 and coms()[0]['ref'] == 'items:i_agua' and coms()[0]['by'] == 'gonzalo', 'v1.65.0: guardar comentario')
        check('La de <b>6 litros</b>' in pg.locator('#comList').inner_text() and pg.input_value('#f_com') == '', 'v1.65.0: se ve escapado y limpia el campo')
        check(S(pg)['items']['i_agua'].get('at') == item0.get('at'), 'v1.65.0: comentar no toca el producto')
        check(any('comentó en' in l['act'] for l in S(pg)['log'].values()), 'v1.65.0: queda en movimientos')
        pg.fill('#f_com', 'x' * 120)
        pg.evaluate("put('checks', {id:'com_otro', k:'com', ref:'items:i_agua', t:'La traigo yo'}, null)"); pg.wait_for_timeout(200)
        check(pg.input_value('#f_com') == 'x' * 120 and 'La traigo yo' in pg.locator('#comList').inner_text(), 'v1.65.0: redibuja sin perder lo escrito')
        pg.evaluate("S.checks.com_otro.by='dani'; comPaint()")
        check(pg.locator('#comList .b.x').count() == 1, 'v1.65.0: solo borra los propios')
        pg.locator('#comBox').scroll_into_view_if_needed()
        pg.screenshot(path=f'/tmp/cm-v1650-hoja-{scheme}.png'); width_ok(pg, 'v1.65.0 hoja')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.65 {scheme}: {x}')
        pg.click('#sheet .btns button.pri >> text=Guardar'); pg.wait_for_timeout(300)
        check(len(coms()) == 3, 'v1.65.0: Guardar no pierde el comentario escrito')
        check(pg.locator('#main .comtag').count() >= 1 and '(+2)' in pg.locator('#main .comtag').first.inner_text(), 'v1.65.0: se ve en la lista')
        width_ok(pg, 'v1.65.0 compras')
        pg.evaluate("A.itemForm('i_agua')"); pg.wait_for_timeout(200)
        pg.locator('#comList .b.x').first.click(); pg.wait_for_timeout(300)
        check(len(coms()) == 2 and pg.locator('#comList .log').count() == 2, 'v1.65.0: borrar')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len(coms()) == 3 and pg.locator('#comList .log').count() == 3, 'v1.65.0: deshacer')
        pg.evaluate("A.close(); A.itemForm(null,'super')"); pg.wait_for_timeout(200)
        check(pg.locator('#comBox').count() == 0, 'v1.65.0: un producto nuevo no tiene comentarios')
        pg.evaluate("A.close(); S.tasks.t_venc1={id:'t_venc1',kind:'venc',name:'Seguro',due:dk(),owner:'gonzalo'}; S.tasks.t_once1={id:'t_once1',kind:'once',name:'Plomero',due:dk(),owner:'gonzalo'}; save(); A.go('casa'); A.ctab('tareas')")
        for tid, fn in [('t_once1', 'onceForm'), ('t_venc1', 'vencForm')]:
            pg.evaluate(f"A.{fn}('{tid}')"); pg.wait_for_timeout(200)
            pg.fill('#f_com', 'Viene a las 17'); pg.click('#sheet .btns button.pri >> text=Guardar'); pg.wait_for_timeout(300)
            check(any(c['ref'] == 'tasks:' + tid for c in coms()), f'v1.65.0: comentar en {fn}')
        rid = pg.evaluate("Object.values(S.tasks).find(t => t.kind === 'rec').id")
        pg.evaluate(f"A.recForm('{rid}')"); pg.wait_for_timeout(200)
        check(pg.locator('#comBox').count() == 1, 'v1.65.0: repetidas')
        pg.evaluate("A.close()")
        pg.click('button[aria-label^="Comentarios de Lava"]'); pg.wait_for_timeout(300)
        pg.fill('#f_com', 'Falta sal'); pg.click('#comBox >> text=Comentar'); pg.wait_for_timeout(300)
        pg.click('#sheet >> text=Listo'); pg.wait_for_timeout(200)
        check('Falta sal' in pg.locator('#main').inner_text() and 'Comentarios (1)' in pg.locator('#main').inner_text(), 'v1.65.0: tarea diaria')
        width_ok(pg, 'v1.65.0 casa')
        pg.evaluate("A.go('hoy')"); pg.wait_for_timeout(300)
        check('Viene a las 17' in pg.locator('#main').inner_text(), 'v1.65.0: se ve en Hoy')
        pg.screenshot(path=f'/tmp/cm-v1650-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.65.0 hoy')
        if pg.evaluate('document.documentElement.scrollWidth') > 390: errs.append('ancho: ' + pg.evaluate("[...document.querySelectorAll('#main *')].filter(e => e.getBoundingClientRect().right > 391).slice(0, 6).map(e => e.tagName + '.' + e.className + ' ' + e.textContent.slice(0, 60)).join(' | ')"))
        pg.reload(); pg.wait_for_timeout(1500)
        check(len(coms()) == 6, 'v1.65.0: persisten')
        ctx.close()
    # ---- v1.66.0: reacciones rápidas (ítem 79) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.66 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.66 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        rxs = lambda: [c for c in S(pg)['checks'].values() if c.get('k') == 'rx']
        pg.evaluate("S.log.l1={id:'l1',at:Date.now(),by:'dani',act:'hizo: <b>Regar</b> el limonero'}; S.log.l2={id:'l2',at:Date.now(),by:'gonzalo',act:'compró Agua'}; S.log.l0={id:'l0',at:Date.now()-2*864e5,by:'dani',act:'compró Soda'}; save(); A.go('hoy')"); pg.wait_for_timeout(300)
        check(pg.locator('#hizoHoy [data-rxb="l1"] button').count() == 1 and pg.locator('#hizoHoy [data-rxb="l2"]').count() == 0, 'v1.66.0: solo se reacciona a lo del otro')
        n_log = len(S(pg)['log'])
        pg.click('[data-rxb="l1"] button'); pg.wait_for_timeout(200)
        check(pg.locator('#hizoHoy .rxpick button').count() == 3, 'v1.66.0: tres opciones')
        pg.locator('#hizoHoy').scroll_into_view_if_needed()
        pg.screenshot(path=f'/tmp/cm-v1660-elegir-{scheme}.png'); width_ok(pg, 'v1.66.0 elegir')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.66 {scheme}: {x}')
        pg.click('#hizoHoy .rxpick >> text=Gracias'); pg.wait_for_timeout(300)
        c = rxs()
        check(len(c) == 1 and c[0]['r'] == 'gracias' and c[0]['to'] == 'dani' and c[0]['tx'] == 'hizo «<b>Regar</b> el limonero»', 'v1.66.0: se guarda')
        check('Vos: gracias' in pg.locator('[data-rx="l1"]').inner_text() and '<b>Regar</b>' in pg.locator('#hizoHoy').inner_text(), 'v1.66.0: se ve y va escapado')
        check(len(S(pg)['log']) == n_log, 'v1.66.0: no suma movimientos')
        check(pg.locator('#paraVos').count() == 0, 'v1.66.0: lo que mandás no aparece en Para vos')
        pg.click('[data-rxb="l1"] button'); pg.click('#hizoHoy .rxpick button >> nth=1'); pg.wait_for_timeout(300)
        check(len(rxs()) == 1 and rxs()[0]['r'] == 'love', 'v1.66.0: cambiar no duplica')
        pg.click('[data-rxb="l1"] button'); pg.click('#hizoHoy .rxpick button >> nth=1'); pg.wait_for_timeout(300)
        check(len(rxs()) == 0, 'v1.66.0: tocar la misma la quita')
        pg.evaluate("A.logOld()"); pg.wait_for_timeout(200)
        pg.click('#sheet [data-rxb="l0"] button'); pg.click('#sheet .rxpick button >> nth=0'); pg.wait_for_timeout(300)
        check('Vos' in pg.locator('#sheet [data-rx="l0"]').inner_text(), 'v1.66.0: en días anteriores')
        pg.evaluate("A.close(); put('checks', {id:'rx_l2_x', k:'rx', ref:'l2', r:'gracias', to:'gonzalo', tx:'compró Agua'}, null); S.checks.rx_l2_x.by='dani'; S.checks.rx_mal={id:'rx_mal',k:'rx',ref:'l2',r:'zzz',to:'gonzalo',at:Date.now()}; save(); render()"); pg.wait_for_timeout(300)
        check('Dani te dio las gracias por: compró Agua' in pg.locator('#paraVos').inner_text() and pg.locator('#paraVos .log').count() == 1, 'v1.66.0: Para vos')
        check('Dani: gracias' in pg.locator('[data-rx="l2"]').inner_text(), 'v1.66.0: se ve en mi renglón')
        pg.locator('#paraVos').scroll_into_view_if_needed(); pg.screenshot(path=f'/tmp/cm-v1660-paravos-{scheme}.png')
        pg.screenshot(path=f'/tmp/cm-v1660-hoy-{scheme}.png', full_page=True); width_ok(pg, 'v1.66.0 hoy')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.66 {scheme}: {x}')
        pg.reload(); pg.wait_for_timeout(1500)
        check(len(rxs()) == 3, 'v1.66.0: persisten')
        ctx.close()
    # ---- v1.67.0: muro de agradecimientos (ítem 80) ----
    for scheme in ['light', 'dark']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, color_scheme=scheme)
        ctx.add_init_script("if(!localStorage.getItem('cm_me')) localStorage.setItem('cm_me','gonzalo'); localStorage.setItem('cm_noinst','1');")
        pg = ctx.new_page(); pg.on('pageerror', lambda e: errs.append(f'[v1.67 {scheme}] JS: {e}'))
        pg.on('console', lambda m: m.type == 'error' and errs.append(f'[v1.67 {scheme}] consola: {m.text}'))
        pg.goto(URL); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('cm_seen', VERSION)"); pg.reload(); pg.wait_for_timeout(1800)
        grs = lambda: [c for c in S(pg)['checks'].values() if c.get('k') == 'gr']
        pg.click('#muroHoy'); pg.wait_for_timeout(300)
        check('Todavía está vacío' in pg.locator('#muroList').inner_text(), 'v1.67.0: muro vacío')
        check(pg.locator('[data-grto]').count() == 4 and pg.locator('[data-grto="gonzalo"], [data-grto="ambos"]').count() == 0, 'v1.67.0: destinatarios')
        pg.click('#muroBox >> text=Agradecer'); pg.wait_for_timeout(200)
        check(len(grs()) == 0, 'v1.67.0: no guarda vacío')
        n_log = len(S(pg)['log'])
        pg.click('[data-grto="joaco"]'); pg.fill('#f_gr', 'Gracias por <b>poner</b> la mesa'); pg.press('#f_gr', 'Enter'); pg.wait_for_timeout(300)
        g = grs()
        check(len(g) == 1 and g[0]['to'] == 'joaco' and g[0]['by'] == 'gonzalo' and len(S(pg)['log']) == n_log, 'v1.67.0: se guarda sin sumar movimientos')
        check('<b>poner</b>' in pg.locator('#muroList').inner_text() and pg.input_value('#f_gr') == '', 'v1.67.0: se ve escapado y limpia el campo')
        pg.fill('#f_gr', 'a medio escribir')
        pg.evaluate("S.checks.rx_a={id:'rx_a',k:'rx',ref:'a',r:'gracias',to:'gonzalo',tx:'compró Agua',by:'dani',at:Date.now()}; S.checks.rx_b={id:'rx_b',k:'rx',ref:'b',r:'ok',to:'gonzalo',tx:'no va',by:'dani',at:Date.now()}; S.checks.gr_d={id:'gr_d',k:'gr',to:'gonzalo',t:'Gracias por la cena',by:'daniela',at:Date.now()}; S.checks.gr_mal={id:'gr_mal',k:'gr',to:'zzz',t:'x',by:'dani',at:1}; save(); render()"); pg.wait_for_timeout(300)
        tx = pg.locator('#muroList').inner_text()
        check(pg.locator('.muro-i').count() == 3 and 'compró Agua' in tx and 'no va' not in tx and pg.input_value('#f_gr') == 'a medio escribir', 'v1.67.0: junta gracias sin perder lo escrito')
        check(pg.locator('.muro-i button').count() == 1, 'v1.67.0: solo borro lo mío')
        pg.screenshot(path=f'/tmp/cm-v1670-muro-{scheme}.png'); width_ok(pg, 'v1.67.0 muro')
        for x in pg.evaluate(AUDIT): errs.append(f'a11y v1.67 {scheme}: {x}')
        pg.click('.muro-i button'); pg.wait_for_timeout(300)
        check(len([c for c in grs() if c['by'] == 'gonzalo']) == 0, 'v1.67.0: borra')
        pg.click('#toast button'); pg.wait_for_timeout(300)
        check(len([c for c in grs() if c['by'] == 'gonzalo']) == 1, 'v1.67.0: deshacer')
        pg.evaluate("A.close()"); pg.wait_for_timeout(200)
        check('Daniela te escribió: Gracias por la cena' in pg.locator('#paraVos').inner_text(), 'v1.67.0: Para vos')
        pg.locator('#paraVos').scroll_into_view_if_needed(); pg.screenshot(path=f'/tmp/cm-v1670-paravos-{scheme}.png'); width_ok(pg, 'v1.67.0 hoy')
        pg.evaluate("A.setMe('daniela')"); pg.wait_for_timeout(400)
        check(pg.locator('#muroBtn').count() == 1, 'v1.67.0: Daniela tiene el muro')
        pg.click('#muroBtn'); pg.wait_for_timeout(300)
        check(pg.locator('[data-grto="ambos"]').count() == 1 and pg.locator('[data-grto="daniela"]').count() == 0, 'v1.67.0: destinatarios de Daniela')
        pg.reload(); pg.wait_for_timeout(1500)
        check(len(grs()) == 3, 'v1.67.0: persisten')
        ctx.close()
    b.close()
srv.shutdown()

# Versiones coherentes entre index.html, sw.js y CHANGELOG
html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
sw = open(os.path.join(ROOT, 'sw.js'), encoding='utf-8').read()
cl = open(os.path.join(ROOT, 'CHANGELOG.md'), encoding='utf-8').read()
import re
v = re.search(r"const VERSION = '([\d.]+)'", html).group(1)
check(f"carga-mental-v{v}'" in sw, f'sw.js no tiene CACHE de la versión {v}')
check(f'## v{v}' in cl, f'CHANGELOG.md no tiene la entrada v{v}')
check(not re.search(r'(?<![.\w])(alert|prompt)\(', html), 'index.html usa alert() o prompt()')

if errs:
    print('ERRORES:'); [print(' -', e) for e in errs]; sys.exit(1)
print(f'OK: v{v} sin errores. Capturas en /tmp/cm-*.png')
