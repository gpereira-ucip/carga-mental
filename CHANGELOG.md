# Novedades de Carga Mental

## v1.67.0 — 2027-01-02
- Ítem 80 del plan: muro de agradecimientos. Se abre desde «Hoy en casa» («🙏 Dar las gracias») y desde Casa → Más. Junta los agradecimientos escritos a mano y las reacciones «🙏 Gracias». Quien lo recibe lo ve en «Para vos» (lo de ayer y hoy) y, con los teléfonos conectados y la app abierta o en segundo plano, le llega el aviso. Daniela también ve «Para vos» y el muro en su pantalla; los abuelos ven «Para vos».
- Criterios míos, a revisar por Gonzalo: se puede agradecer a Gonzalo, Dani, Daniela, Joaco o los abuelos («Gonzalo y Dani» juntos si escribe otra persona); Joaco no usa la app, así que lo suyo hay que mostrárselo; todos ven todo el muro; cada uno borra solo lo suyo; sin conteos ni ranking.
- Datos: documento opcional por agradecimiento en `checks` (`{id:'gr_…', k:'gr', to, t, by, at}`). Sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.66.0 — 2027-01-01
- Ítem 79 del plan: reacciones rápidas. En «Lo que se hizo hoy» (y en «Días anteriores»), el botón 🙂 al lado de lo que hizo otro abre 👍, ❤️ y «🙏 Gracias». Quien la recibe ve arriba en Hoy la tarjeta «Para vos» (lo de ayer y hoy) y, con los teléfonos conectados y la app abierta o en segundo plano, le llega el aviso.
- Criterios míos, a revisar por Gonzalo: una reacción por persona y por cosa (tocar la misma la quita); no se reacciona a lo propio; las reacciones no suman renglones en «Lo que se hizo hoy»; no hay conteos ni ranking.
- Datos: un documento opcional por reacción en `checks` (`{id:'rx_…', k:'rx', ref, r, to, tx, by, at}`). Guarda el texto de lo que se hizo para el muro de agradecimientos (ítem 80). Sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.65.0 — 2026-12-31
- Ítem 78 del plan: comentarios en cada tarea o producto. Al tocar un producto o una tarea, abajo aparece «💬 Comentarios»; las tareas diarias con pasos tienen el botón «💬 Comentar». El último comentario se ve en la lista (y en «Te toca hoy», para las tareas). Lo que hayas escrito se guarda también si tocás «Guardar».
- Criterios míos, a revisar por Gonzalo: cada uno borra solo sus comentarios (con «Deshacer»); quedan anotados en «Últimos movimientos», así al otro le llega el aviso igual que con los demás cambios; en «Estoy en el negocio» no se muestran, para que la lista se lea rápido.
- Datos: un documento opcional por comentario en `checks` (`{id:'com_…', k:'com', ref, t, by, at}`), así dos celulares no se pisan. Sin migración (SCHEMA sigue en 8).
- Arreglo: en modo oscuro automático la tarjeta «Mañana es feriado» quedaba blanca y no se leía; también se cortan las palabras muy largas en «Lo que se hizo hoy».
- Pruebas ampliadas en tests/smoke.py.
- Feriados 2027: revisado el 31/12 solo por buscador (prensa y guías de viaje, por ejemplo https://www.infoviajera.com/2026/12/y-los-feriados-puente-para-el-2027/): no apareció la resolución oficial. No se cargó nada.

## v1.64.0 — 2026-12-30
- Ítem 77 del plan: reparto visible sin competencia. En el mapa de carga mental hay un cuadro «Cómo está repartido» con Gonzalo, Dani y Daniela: en cuántas áreas está cada uno y en cuántas piensa, planifica y hace. Se actualiza al cambiar un nombre y se incluye al «Mandar».
- Criterios míos, a revisar por Gonzalo: una persona «tiene» un área si está en al menos una de sus tres etapas; «Ambos» suma para Gonzalo y para Dani (y se aclara cuántas son); el orden es siempre el mismo, sin barras, porcentajes ni ranking.
- Datos: se calcula al mostrar y no guarda nada; sin migración (SCHEMA sigue en 8).
- Feriados 2027: revisado el 30/12 solo por buscador (prensa, entre otras La Nación del 29/12: https://www.lanacion.com.ar/feriados/calendario-de-feriados-2027-que-se-sabe-de-los-asuetos-y-fines-de-semana-largos-del-ano-que-viene-nid29122026/): los días no laborables turísticos todavía no figuraban publicados. No se cargó nada.
- Pruebas ampliadas en tests/smoke.py.

## v1.63.0 — 2026-12-29
- Ítem 76 del plan: mapa de carga mental. En Casa → Más, «🧠 Mapa de carga mental»: cada área de los acuerdos (agrupadas en Compras, Casa y Joaco) con quién la piensa, quién la planifica y quién la hace. Se cambia tocando el nombre, con «Deshacer», y «Mandar» lo comparte como texto. En «Acuerdos de la casa», las áreas repartidas por etapas muestran el detalle.
- Criterios míos, a revisar por Gonzalo: cada etapa arranca con quien ya figuraba a cargo del área; se elige entre Gonzalo, Dani, Ambos y Daniela; las descripciones de las tres etapas son una redacción propia inspirada en la idea de «Fair Play» (no es un texto oficial). Sin conteos por persona (eso es el ítem 77).
- Datos: campo opcional `areas.fases {p, l, h}`; lo que falta o está mal formado toma el responsable del área. Sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.62.0 — 2026-12-28
- Ítem 75 del plan: «Domingo de 15 minutos». Planificación de la semana en 6 pasos: repaso (lo hecho y lo pendiente), la semana (días de oficina de Dani, que se cambian ahí mismo, y lo que conviene tener en cuenta), Joaco (quién lleva y quién busca), comidas, compras y cierre. Los domingos aparece arriba en Hoy; cualquier día está el botón «🗓️ Planificar la semana». Se puede cortar y seguir, y «Mandar el plan» lo comparte.
- Criterios míos, a revisar por Gonzalo: sábado y domingo se planifica la semana que viene, y de lunes a viernes la actual; los minutos por paso (2, 3, 2, 5, 2, 1) son orientativos, sin reloj que apure; lo ven solo Gonzalo y Dani.
- Datos: documento opcional `checks.planif {id, sem, ok, fin, por}`; se crea recién al avanzar un paso, y si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.61.0 — 2026-12-27
- Ítem 74 del plan: resumen del domingo. Tres partes: «Lo hecho» desde el lunes (tareas con quién las hizo, compras, entregas del colegio y las veces que alguien dio una mano), «Lo pendiente» (compras, tareas, comunicados, pagos sin marcar y, los domingos, las comidas si falta planificarlas) y «Lo que viene» en los próximos 7 días (feriados, guardias de Gonzalo, oficina de Dani, cambios puntuales, Daniela, pedidos, agenda, vencimientos, cumpleaños y avisos de quién lleva o busca a Joaco). Los domingos aparece arriba en Hoy; cualquier día está el botón «📅 Resumen de la semana» en «Hoy en casa». «Mandar» lo comparte.
- Criterios míos, a revisar por Gonzalo: lo ven solo Gonzalo y Dani; la semana va de lunes a domingo; no hay conteo por persona (para que no sea una competencia); las rutinas fijas (pádel, tenis, posgrado, gimnasio, extraescolares) no se repiten en «Lo que viene», que muestra lo que conviene anticipar.
- Datos: no guarda nada nuevo; sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.60.0 — 2026-12-25
- Ítem 73 del plan: resumen de la mañana. Una pantalla con lo de hoy de cada uno: Gonzalo y Dani (guardia u oficina, quién lleva y busca a Joaco, actividades, compras y tareas), lo que es de los dos, Joaco (colegio, ropa, materias, snack, agenda, entregas, cumpleaños), Daniela, los abuelos si les toca y la comida del día. Antes del mediodía aparece arriba en Hoy; todo el día está el botón «☀️ Resumen de hoy» en «Hoy en casa». «Mandar» lo comparte por WhatsApp, con el menú del teléfono o copiado como texto.
- Criterios míos, a revisar por Gonzalo: «a la mañana» es de 5 a 12 h; en feriados y días no laborables no se muestra la oficina ni el home office de Dani; Gonzalo y Dani aparecen siempre y el resto solo si tiene algo. No llega solo con la app cerrada (eso es de los ítems 91/92).
- Datos: no guarda nada nuevo; sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py.

## v1.59.0 — 2026-12-24
- Ítem 72 del plan: exportar el calendario a Google Calendar. En «📅 La semana», botón «📤 Pasar a Google Calendar»: se elige de quién (todos, Gonzalo, Dani o Joaco) y cuántas semanas (4, 8 o 13) desde hoy, y se descarga un archivo .ics.
- Qué sale: guardias con horario (lunes 16 h a martes 9 h, jueves 20 h a viernes 20 h); pádel, tenis, posgrado, oficina, guardia de noche del martes y cambios puntuales como eventos de todo el día (no tienen hora cargada); gimnasio y extraescolares con su hora (1 hora si no hay hora de fin); quién lleva y quién busca a Joaco (con horario hasta el fin del ciclo 2026; después, todo el día hasta confirmar los horarios 2027) y la agenda escolar pendiente. No incluye feriados.
- Criterios míos, a revisar por Gonzalo: home office, «en casa» y las salidas de guardia no generan eventos; las extraescolares se repiten todas las semanas, igual que en «La semana» (también en vacaciones).
- Fuente sobre la importación: Ayuda de Google Calendar, «Import events to Google Calendar» (https://support.google.com/calendar/answer/37118): se importa desde una computadora (Configuración → Importar y exportar). Consultada solo por el buscador (la página no está permitida en la red de esta sesión); pendiente de revisión de Gonzalo.
- Datos: no guarda nada nuevo; sin migración (SCHEMA sigue en 8).
- Pruebas ampliadas en tests/smoke.py (contenido del .ics, horarios en UTC, filtros, líneas de 75 bytes, texto escapado, descarga, sin cambios en los datos, 390 px en claro y oscuro).

## v1.58.0 — 2026-12-23
- Ítem 71 del plan: días de oficina de Dani elegibles rápido desde Hoy. Tarjeta «💼 Oficina de Dani» (la ven Gonzalo y Dani) con lunes a viernes: un toque cambia entre oficina y casa, con «Deshacer»; botón para la semana que viene; los sábados y domingos muestra la semana que empieza el lunes; los feriados no se pueden elegir. El mismo cambio desde la pestaña Joaco ahora también se puede deshacer. Corregido: los días marcados como oficina en la pestaña Joaco no se veían resaltados.
- Datos: usa lo que ya existía (`weeks/w-<lunes>.office`); sin migración (SCHEMA sigue en 8) y no crea nada hasta que se toca un día. Las semanas sin tocar siguen con el jueves por defecto.
- Pruebas ampliadas en tests/smoke.py (sin crear datos, marcar, destildar, «Deshacer», semana siguiente, persistencia, fin de semana, feriado, perfil de Daniela, 390 px en claro y oscuro).

## v1.57.0 — 2026-12-22
- Ítem 70 del plan: guardias extra y cambios puntuales desde el calendario. En «📅 La semana», botón «Cambiar» en cada día: guardia extra de Gonzalo (de noche, de día o 24 h), «no hace la guardia habitual» (lunes, jueves o martes de noche), alguien no está (mañana, tarde o todo el día) o una nota. Vale solo para esa fecha; se quita con «Quitar» y «Deshacer».
- Se refleja en el calendario y en Hoy, en los avisos de quién lleva y quién busca a Joaco y de las extraescolares, y en las tareas «si Gonzalo está de guardia, la hace Dani».
- Criterios míos, a revisar por Gonzalo: la guardia extra de noche ocupa la tarde de ese día y la mañana siguiente; la de 24 h, todo el día y la mañana siguiente; la de día, solo ese día. Cualquier guardia extra activa la cobertura de tareas por Dani (la del jueves de noche habitual sigue sin contar). La app no reasigna sola quién lleva o busca a Joaco: avisa con ⚠.
- Datos: documento opcional `checks.cambios {id, l:[{id,f,p,k,h,n}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados.
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, guardia extra, sin guardia, no está, nota, validación, avisos de Joaco, cobertura de tareas, quitar y «Deshacer», escape de HTML, documento roto, 390 px en claro y oscuro).

## v1.56.0 — 2026-12-21
- Ítem 69 del plan: calendario semanal de todos. En Hoy, tarjeta «📅 La semana» con los siete días (lunes a domingo): guardias, pádel, tenis, oficina o home office y posgrado (salen de las mismas reglas de siempre), quién lleva y quién busca a Joaco, sus extraescolares y los feriados; el día de hoy queda marcado y hay flechas para otras semanas (hasta 8 atrás y 26 adelante) y «Volver a esta semana». Los avisos de disponibilidad de Joaco (⚠) se ven por día.
- Gimnasio y ejercicio de Dani: botón «Anotar» en la misma tarjeta para sumar actividades de Gonzalo o de Dani con días y hora opcional; se editan tocando y se borran con «Deshacer».
- Datos: documento opcional `checks.semana {id, l:[{id,p,n,d,h}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados.
- Falta (ítem 70, siguiente): cargar guardias extra o cambios puntuales de un día desde el calendario. Hoy el calendario refleja la guardia de noche del martes y los días de oficina ya configurados por semana.
- Pruebas ampliadas en tests/smoke.py (siete días, rótulo, hoy, semana siguiente, alta con validaciones, escape de HTML, edición, borrar con «Deshacer», documento roto, saneado, 390 px en claro y oscuro).

## v1.55.0 — 2026-12-20
- Ítem 68 del plan: vista simple para los abuelos. Nuevo perfil «Abuelos» (en la bienvenida y en Ajustes, «¿Quién usa este teléfono?»). Con ese perfil la app muestra solo dos pestañas, «Joaco» y «Mensajes», sin botón «+»: la pantalla Joaco es de lectura y de letra grande, con (1) quién lleva y quién busca a Joaco el próximo día de clase (hoy, mañana o el día que sea), con la hora de salida del colegio y un recuadro destacado si los buscan los abuelos; (2) las actividades extraescolares de ese día; (3) cuándo es la próxima vez que lo buscan ellos; (4) tres botones que mandan un mensaje al chat («Ya lo busqué a Joaco», «Estamos llegando», «Llegamos tarde»); (5) teléfonos con botón «Llamar» (Gonzalo y Dani si cargaron los teléfonos en Ajustes, pediatra, contactos de emergencia y contactos útiles); (6) alergias y obra social de la ficha.
- Todo se lee de lo que ya cargaron Gonzalo y Dani (horario, extraescolares, ficha, contactos); el perfil de abuelos no guarda datos propios ni edita nada. Sin migración (SCHEMA sigue en 8) y sin datos precargados. Si los documentos están rotos o faltan se lee vacío.
- Hasta que vuelvan las clases (vacaciones de verano) la pantalla dice «Por ahora Joaco no tiene clases».
- Criterios míos, a revisar por Gonzalo: los abuelos ven los teléfonos de Gonzalo y Dani solo si están cargados en ese mismo celular (se guardan por dispositivo); los botones de aviso son esos tres textos fijos.
- Pruebas ampliadas en tests/smoke.py (lunes con abuelos, jueves, vacaciones, vacío sin crear datos, escape de HTML, enlaces tel:, mensajes, atajos del chat, documentos rotos, bienvenida con 4 perfiles, 390 px en claro y oscuro).

## v1.54.0 — 2026-12-19
- Ítem 67 del plan: comunicados y deberes. En Joaco, tarjeta «📨 Comunicados y deberes»: cada uno es un comunicado o un deber, con título, fecha de entrega y nota opcionales, y dos botones: «Firmado» y «Entregado» (se pueden destildar; todo con «Deshacer»). Lo pendiente se ordena por fecha de entrega, con «vencido» si ya pasó; al marcar «Entregado» sale de la lista y queda contado como «N ya entregados», con «Quitar los entregados» para limpiar. Se edita tocando el título y se borra con «Deshacer».
- En Hoy aparece «Comunicados y deberes» cuando falta entregar algo con fecha de hoy, de mañana o vencido, diciendo si falta firmar o solo entregar.
- Datos: documento opcional `checks.avisos {id, l:[{id,k,t,f,n,fi,en}]}` (k = com|deb, f = fecha, fi/en = marcas de tiempo de firmado y entregado); si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados.
- Criterio mío, a revisar por Gonzalo: un ítem se considera terminado al entregarlo (la firma es un paso previo opcional, porque un deber puede no necesitarla).
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, validación, alta de comunicado y deber, orden, firmar/entregar con «Deshacer», Hoy, edición, borrar, quitar entregados, documento roto, saneado, escape de HTML, 390 px en claro y oscuro). Las pruebas viejas que fijaban la versión vista pasaron a 1.54.0.

## v1.53.0 — 2026-12-18
- Ítem 66 del plan: contactos útiles. En Joaco, tarjeta «📇 Contactos útiles»: nombre, tipo (escuela, abuelos, pediatra y salud, familias amigas, otros), teléfono y nota opcional, con botón «Llamar». Se agrupan por tipo y por nombre; se editan tocando y se borran con «Deshacer».
- Datos: documento opcional `checks.contactos {id, l:[{id,n,k,t,no}]}`; si falta o está mal formado se lee vacío; un tipo desconocido se lee como «otro». Sin migración (SCHEMA sigue en 8). Sin datos precargados: no se inventó ningún teléfono.
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, validación, alta, escape de HTML, enlace tel:, grupos, edición, borrar con «Deshacer», documento roto, saneado, 390 px en claro y oscuro).

## v1.52.0 — 2026-12-17
- Ítem 65 del plan: controles con historial. En Joaco, tarjeta «📏 Controles»: cada control lleva fecha, peso (kg) y talla (cm) opcionales y una nota. Se lista del más nuevo al más viejo con la diferencia de peso y talla respecto del control anterior que tenga ese dato; se edita tocando y se borra con «Deshacer». Valores aceptados: peso 0,5–300 kg, talla 20–250 cm, fecha no futura.
- La app no interpreta los valores ni calcula percentiles ni da curvas de crecimiento (eso exigiría tablas oficiales, que no se copiaron): es solo un registro para llevar a la consulta.
- Datos: documento opcional `checks.controles {id, l:[{id,f,p,t,no}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados.
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, alta, diferencias, validaciones, edición, borrar con «Deshacer», documento roto, saneado, escape de HTML, 390 px en claro y oscuro).

## v1.51.0 — 2026-12-16
- Ítem 64 del plan: vacunas de Joaco. En Joaco, tarjeta «💉 Vacunas» con el Calendario Nacional de Vacunación 2026, de recién nacido a 11 años, agrupado por edad. Con la fecha de nacimiento (que carga Gonzalo o Dani) calcula cuándo le toca cada dosis, qué le toca este año y cuáles son las próximas; las edades en meses se cuentan desde el nacimiento y las de 5 y 11 años valen para el año en que cumple esa edad. Cada dosis se marca como aplicada (con fecha opcional) o se quita; cada edad tiene «Marcar todas» con «Deshacer». Fiebre amarilla (solo zonas de riesgo) se muestra aparte y no cuenta como pendiente; el antigripal es anual.
- Fuente oficial: Ministerio de Salud de la Nación, afiche «Calendario Nacional de Vacunación 2026» (PDF del 10/03/2026, enlazado desde https://www.argentina.gob.ar/salud/vacunas) y Resolución 339/2026 (Boletín Oficial 26/02/2026, https://www.argentina.gob.ar/normativa/nacional/norma-423397): triple viral 1.ª dosis a los 12 meses y 2.ª entre los 15 y 18 meses; los nacidos en 2021, 2022, 2023 y hasta el 30/6/2024 se la dan a los 5 años. Edades y dosis copiadas del afiche; el 11 años sale de la fila «Nacidos en 2015» (el calendario 2026 la aplica en el año en que cumplen 11).
- **Pendiente de revisión de Gonzalo**: (1) ampliar a más edades solo si hace falta; (2) el IPV de 5 años figura en el afiche solo para los nacidos en 2021 y se muestra con esa aclaración; (3) generalicé «nacidos en 2015» a «el año en que cumple 11»; (4) el afiche trae notas por cohorte (rotavirus, antigripal) que no se copiaron al detalle; (5) la app no sabe qué se aplicó Joaco: no se precargó nada.
- Datos: documento opcional `checks.vacunas {id, nac, ap:{clave: fecha o '1'}}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados.
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, cálculo con reloj fijo, marcar con y sin fecha, quitar, grupo con «Deshacer», documento roto, escape de HTML, 390 px en claro y oscuro).
## v1.50.0 — 2026-12-15
- Ítem 63 del plan: ficha de Joaco. En Joaco, tarjeta «Ficha de Joaco»: obra social y número de afiliado, pediatra con teléfono (botón «Llamar»), alergias, notas y contactos de emergencia (nombre, relación, teléfono, «Llamar»; se editan y se borran con «Deshacer»).
- Datos: documento opcional `checks.ficha {id, os, af, pe, pt, al, no, ct:[{id,n,r,t}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8). Sin datos precargados: no se inventó ningún dato médico; Gonzalo y Dani cargan los reales. Los teléfonos se limpian a dígitos y «+» para el enlace `tel:`.
- Pruebas ampliadas en tests/smoke.py (vacío sin crear datos, guardado, contactos, deshacer, escape de HTML, documento roto, 390 px en claro y oscuro).

## v1.49.0 — 2026-12-14
- Ítem 62 del plan: actividades extraescolares con quién lleva y quién busca. En Joaco, tarjeta «Actividades extraescolares»: nombre, días de la semana, hora de comienzo y de fin (opcionales), lugar (opcional), quién lo lleva y quién lo busca (Gonzalo, Dani, Abuelos o sin definir). Se edita tocando, se borra con «Deshacer».
- Aviso de disponibilidad: si quien lleva o busca no está ese día según las guardias y el posgrado ya cargados (mismas reglas de `avail`: Gonzalo lunes y viernes a la tarde y martes y viernes a la mañana; Dani lunes y miércoles a la tarde), la actividad lo marca con ⚠. Antes de las 13 h cuenta la mañana, desde las 13 h (o sin hora) la tarde.
- En Hoy aparece «Actividades de Joaco» con lo de hoy y mañana.
- Datos: documento opcional `checks.extra {id, l:[{id,n,d,h,f,lu,ll,bu}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8) y sin actividades precargadas: Gonzalo y Dani cargan las reales. No se inventó ningún dato. Las extraprogramáticas del colegio (lunes y martes hasta las 17:30) siguen aparte, en el horario escolar.
- Pruebas ampliadas en tests/smoke.py (alta con validaciones, edición, deshacer, avisos de guardia y posgrado, Hoy con reloj fijo, documento roto, escape de HTML, sin crear datos al abrir, 390 px en claro y oscuro).

## v1.48.0 — 2026-12-13
- Ítem 61 del plan: cumpleaños de compañeros con recordatorio de regalo. En Joaco, tarjeta «Cumpleaños de compañeros»: nombre, día, mes e idea de regalo opcional. Cada uno dice «hoy», «mañana» o «en N días» y se marca «Regalo comprado» (con «Deshacer»); el cumpleaños se repite solo cada año (29/2 se festeja el 28/2 en años no bisiestos) y la marca de «comprado» vale solo para el cumpleaños de ese año.
- En Hoy aparece «Cumpleaños» desde 7 días antes si falta el regalo, y hoy o mañana aunque ya esté comprado («llevalo»).
- Datos: documento opcional `checks.cumples {l:[{id,n,md,g,c}]}`; si falta o está mal formado se lee vacío. Sin migración (SCHEMA sigue en 8) y sin fechas precargadas: Gonzalo y Dani cargan las reales. Los 7 días de anticipación son un criterio mío, pendiente de revisión de Gonzalo.
- Pruebas ampliadas en tests/smoke.py (alta, edición, comprado, deshacer, año siguiente, 29/2, Hoy, documento roto, sin crear datos al abrir).

## v1.47.0 — 2026-12-12
- Ítem 60 del plan: agenda escolar. En Joaco, tarjeta «Agenda escolar» para anotar actos, reuniones, salidas y pagos (fecha, hora, nota y monto en los pagos). Dice «hoy», «mañana» o «en N días»; se marca «Listo» o «Pagado» con «Deshacer»; los pagos vencidos sin marcar quedan arriba con aviso; «Quitar los hechos» limpia.
- En Hoy aparece «Agenda de Joaco» si hay algo hoy o mañana (o un pago vencido).
- Datos: documento opcional `checks.agenda {ev:[…]}`; si falta o está mal formado se lee vacío. Sin migración y sin fechas precargadas (no se inventó ninguna fecha escolar: Gonzalo y Dani cargan las reales).
- Pruebas ampliadas en tests/smoke.py (alta, edición, pagado, deshacer, Hoy, documento roto, sin crear datos al abrir).

## v1.46.0 — 2026-12-10
- Pedido de Gonzalo (10/12): «que quede para mostrársela a mi esposa, como una app de tienda: tipografía bien, botones bien».
- Sistema de diseño (capa final de CSS): escala tipográfica corta en Poppins (24 / 16 / 15 / 13,5 / 12,5), títulos 650 con tracking negativo, nombres de renglón en 500; botones rectangulares redondeados (12 px) con tres niveles: principal azul marino (48 px), secundario celeste y fantasma con borde (todos de 44 px o más); chips y filtros siguen redondos; tarjetas de 20 px con borde fino y sombra muy suave; renglones de 56 px; casillas propias de 24 px con tilde animado (verde cuando ya está hecho); campos con foco azul; barra inferior translúcida con desenfoque; hojas con esquinas de 24 px; foco visible en todo.
- Compras: un solo botón «⋯» por producto (`A.itemMenu`) con «Lo traigo yo / Ya no lo traigo / Cambiar quién lo trae», «No había», «Editar» y «Sacar de la lista». Botones de cada negocio a lo ancho; el secundario, con borde.
- Hoy: lo que se abre tocando (mochila, compras, ropa) tiene un círculo punteado en lugar de casilla; «Hoy en casa» dice «Lo lleva Gonzalo a las 8:00 · lo busca Gonzalo a las 16:20» sin avatares en el medio.
- Organizar la casa: botón redondo «←» para volver a Hoy, título en una línea, las tres partes sin subtítulo para que entren; acciones de cada tarea (Subtareas, Posponer, Turnos, Pedile) como texto discreto en un renglón; «Hecho» pasa a «✓ Lo hice» también ahí.
- Gasto del mes y semana de Comidas: flechas redondas.
- Bienvenida: «Te damos la bienvenida», qué es la app en una frase y «¿Quién usa este teléfono?» con tarjetas grandes (Papá, Mamá, Ayuda en la casa).
- Sin cambios de datos.
- Esta versión se armó sobre la v1.45.0 de la tarea diaria (ítem 59): se dejó su pronóstico (`wxAdvice`) y se descartó el duplicado (`wxManana`).

## v1.45.0 — 2026-12-10
- Ítem 59 del plan: ropa de mañana según el pronóstico. La tarjeta «Ropa de mañana» de Hoy y «Ropa de la semana» de Joaco suman una línea con el clima de mañana (mínima, máxima y probabilidad de lluvia) y qué llevar: campera de abrigo (mínima de 10° o menos), buzo o campera finita (mínima de 15° o menos, o máxima de 18° o menos), ropa fresca y gorra (máxima de 27° o más), piloto o paraguas (lluvia de 50% o más); si nada aplica, «No hace falta abrigo extra».
- Fuente: Open-Meteo (api.open-meteo.com, gratis y sin clave), el mismo pedido del clima de Hoy ahora con `forecast_days=2`; el pronóstico de mañana se guarda en `cm_wx.tm` (caché de 1 hora). Sin conexión, sin datos o con datos rotos, la línea no aparece. Si la caché de v1.44.0 no trae `tm`, se vuelve a pedir.
- Los umbrales de temperatura son un criterio general de abrigo, no un dato oficial ni médico: **pendiente de revisión de Gonzalo**.
- Estructura de datos: sin migración (SCHEMA sigue en 8); solo cambia la caché local `cm_wx`, que no es dato de la familia.
- Pruebas: cinco combinaciones de pronóstico (frío, fresco, calor, lluvia, templado), sin pronóstico, dato roto, tarjeta de Hoy con reloj fijo y 390 px. Pruebas viejas adaptadas a 59/100.
## v1.44.0 — 2026-12-09
- Pedido de Gonzalo (9/12): «no me gusta esa cara de miedo, quiero cara de enojo». Con carga pesada el cerebro ahora está enojado: cejas fruncidas hacia el centro, ojos entrecerrados, boca para abajo, vena roja (💢) arriba a la derecha y humito saliendo de la cabeza, en lugar de las gotitas de sudor. Las caritas de carga liviana y normal no cambian.
- Pedido de Gonzalo: «esa manito amarilla, poneme un color normal». El saludo de Hoy usa 👋🏼 (tono de piel) que saluda una sola vez (respeta «reducir movimiento»), dice «Buen día / Buenas tardes / Buenas noches» según la hora y muestra la fecha completa («Miércoles 9 de diciembre»). El saludo de Daniela también tiene la mano con color de piel.
- Clima al lado de la fecha (pedido de Gonzalo): Open-Meteo (api.open-meteo.com, sin clave) para Belgrano–Núñez: ícono, temperatura actual, máxima y mínima; con 50% o más de lluvia, «☔ llevá paraguas». Se guarda 1 hora en `cm_wx`; sin conexión no se muestra. El service worker no guarda esas respuestas.
- Encabezado claro (pedido de Gonzalo: que el logo del cuadrado se funda mejor): fondo blanquecino con reborde y sombra suave, logo con borde fino, nombre en azul marino y botón de perfil en celeste. En oscuro usa el color de las tarjetas.
- La línea «Por ahora solo en este teléfono · podés sincronizar en ⚙» ya no aparece arriba (no se entendía). En su lugar, mientras no haya sincronización, Hoy termina con la tarjeta «Conectar los teléfonos de la familia», que explica para qué sirve y abre Opciones. Los otros estados (conectando, sincronizado, error, sin conexión) siguen arriba.
- «Te toca» (pedido de Gonzalo: «dice Hecho y no se entiende»): el botón de acción dice «Lo hice» (en lo de los demás, «La hago yo»). Los avatares G/D superpuestos se cambiaron por texto: «con Dani» / «con Gonzalo» si es de los dos, «le toca a …» en lo de los demás.
- Mochila de Joaco (pedido de Gonzalo: «¿qué es 0 de 7?»): «Preparar la mochila de Joaco · 7 cosas para guardar · tocá para ver la lista», y con avance «3 de 7 cosas listas». La rutina de la noche: «2 de 5 pasos hechos».
- «Te toca hoy» como lista con tildes (pedido de Gonzalo: «que uno tenga que poner una tilde»; «lo que hice hace muchos días no me tendría que figurar en la página principal»). Cada tarea del día es un renglón con casilla. Al tildarla se registra quién y a qué hora y queda tildada y tachada en la misma lista hasta mañana; destildarla la vuelve pendiente (tareas que se repiten y de una vez; en las de pasos abre «¿Quién la hizo?»). Arriba, «2 de 5». Cuando no queda nada: «¡Listo por hoy! 🎉». En Hoy ya no aparece «hace X días» ni «todavía sin hacer»; eso queda en el historial de cada tarea. Lo de otro paso (mochila, rutina de la noche, Daniela) se abre tocándolo (›).
- «Lo de los demás» también con tildes («La hago yo» queda como ayuda) y con lo que los demás ya hicieron hoy, tildado. Reemplaza a la tarjeta «Hecho hoy» (que repetía la información).
- Limonero todos los días (pedido de Gonzalo). Migración 8 (SCHEMA 7 → 8): `t_riego.every = 1` y `seas = false` (apaga el ajuste por estación); no toca nada más. La semilla de instalaciones nuevas también trae `every:1`.
- Hoy más simple (pedido de Gonzalo: «no entiendo los anillos ni Últimos movimientos»): se sacaron los anillos de Compras/Tareas/Mochila (la función `ringsCard` queda). «Últimos movimientos» pasa a «Lo que se hizo hoy»: solo lo de hoy, con ícono (🛒 compras, ✅ tareas, 💬 mensajes, 📝 anotaciones) y hora; lo anterior se ve en «Ver días anteriores», agrupado por día. Las compras aparecen ahí cuando se tildan los productos en Compras.
- Compras en dos partes (pedido de Gonzalo): dos botones grandes arriba. «🛒 Qué falta» (por defecto) muestra solo los negocios con algo para comprar (y los avisos de «se acaba pronto»): tildás lo que compraste y se va; botones «Estoy en el negocio», «Mandar lista» y «Compré todo». Los negocios sin nada quedan en un renglón al final, y si no falta nada en ningún lado, «No falta nada». «📋 Habituales» es la ayuda memoria: lo de siempre de cada negocio con tildes; al tildar, pasa a «Qué falta» (con «Deshacer»). Ahí quedan los botones de cada negocio (pedido habitual, plantillas, día de pedido, web, + Producto). La elección se recuerda en el teléfono (`cm_cmode`). En «Habituales», lo que ya está en «Qué falta» aparece tildado y con fondo verde («ya está en «Qué falta»»); destildarlo lo saca de la lista (`A.unlist`, con «Deshacer»).
- Casa (pedido de Gonzalo: «la lista enorme de quién se encarga de qué; ya está acordado»): pasa al final como «🤝 Acuerdos de la casa», un apartado plegado que se abre al tocarlo. Barra de abajo: sin globito numérico en Casa ni en Joaco («un 4 resaltado y no sé por qué»); quedan Hoy, Compras y Mensajes.
- Tareas diarias en Hoy (pedido de Gonzalo): las de pasos (ropa, ropa de Joaco y las que se sumen) aparecen en «Te toca hoy» aunque nadie las haya empezado, con el primer paso como botón; si ya se completaron hoy no vuelven a aparecer. El lavavajillas sigue con su tarjeta propia. Las diarias que se repiten (sacar la basura, orden) ya aparecían cuando tocan.
- Casa: «Para hacer una vez» pasa a «Cosas sueltas, con fecha», con una línea de ejemplo («llamar al plomero, renovar un documento, comprar un regalo»).
- Mantenimiento (pedido de Gonzalo: «sumar sugerencias, no sé qué querés poner»): explica que lo que toca aparece en «Te toca hoy», lista las sugeridas por nombre con su frecuencia y el botón dice «Sumar estas 4».
- Vencimientos (pedido de Gonzalo: tiene que ver con la app de gastos): pasa al final de Casa como «🗓️ Vencimientos y pagos», plegado (abierto solo si hay alguno cargado), con la aclaración de que los pagos se llevan en Control Mensual. No se borra nada de lo cargado. No se enlaza Control Mensual porque ahora vive en una página privada de Claude sin dirección fija.
- Casa en tres partes (pedido de Gonzalo: «lo de Daniela va a otro sector», «el limonero figura en muchos lugares»): botones «🏠 Tareas» (diarias, orden, cosas sueltas, mantenimiento, rutina de la noche), «🧹 Daniela» (visitas e indicaciones; muestra cuántas indicaciones hay) y «🤝 Más» (cuidados del limonero, vencimientos y acuerdos). Se recuerda en el teléfono (`cm_ctab`). La tarjeta del limonero dice «cuidados de este mes» en vez de «regar cada X días». «Regar el limonero» pasa a «Tareas diarias» (migración 8 también pone `grp:'diaria'` si estaba en «otra»).
- Horario de Joaco (dato de Gonzalo, 9/12): constante `ESCUELA` con entrada 8:00, salida 16:20 y lunes y martes 17:30 (extraprogramáticas); fin del ciclo 2026 el viernes 11/12. El horario escolar muestra las horas arriba y en cada día; desde el 7/12 avisa que el ciclo termina y que para 2027 hay que confirmar horarios; después del 11/12, «Terminaron las clases». En Hoy, «Hoy en casa» dice a qué hora lo llevan y lo buscan. Del 12/12/2026 al 28/2/2027 `joacoDay` devuelve vacaciones («De vacaciones: terminaron las clases»), así no aparecen mochila ni quién lo lleva.
- Nueva pestaña «Comidas» (pedido de Gonzalo: planificar los domingos qué cocinar y qué tener). Plan por semana (lunes a domingo; el domingo ya muestra la semana que viene) con almuerzo y cena por día, que se guardan al escribir; navegación ◀ ▶. «🧺 Qué tener disponible»: lista con tildes («ya hay en casa») y «🛒 Pasar las N cosas que faltan a Compras», que marca como faltante el producto si ya existe (mismo nombre) o lo crea en el negocio por defecto. Datos: un documento por semana en `checks` (`menu:AAAA-MM-DD`), sin migración. Los domingos, «Te toca hoy» suma «🍲 Planificar las comidas de la semana» (de los dos) hasta que haya 3 días cargados; «Hoy en casa» muestra el almuerzo y la cena del día.
- Barra de abajo (pedido de Gonzalo): Hoy, Compras, Comidas, Joaco y Mensajes. «Casa» sale de la barra; se abre desde Hoy con la tarjeta «🏠 Organizar la casa» y tiene «← Volver a Hoy». Daniela sigue viendo Indicaciones y Mensajes.

## v1.43.0 — 2026-12-09
- Ítem 58 del plan: mochila según el día. La tarjeta «Mochila y ropa» de Joaco suma sola lo del horario escolar (ítem 57): «Libros y cuadernos de <materia>» por cada materia del día y «Ropa de educación física» cuando la ropa de la semana marca gimnasia. Hasta las 15 h arma la mochila de hoy; después de las 15 h (y los fines de semana) arma la del próximo día de clase (el viernes a la tarde, la del lunes). Una leyenda aclara de qué día es.
- Los ítems fijos de siempre no cambian. Cada ítem del día se tilda con el nombre de quien lo hizo y cuenta para el anillo de Hoy, el aviso «Mochila de Joaco n/m», el globito de la pestaña y el festejo de «mochila lista». Si no hay horario cargado, la mochila es idéntica a la anterior.
- Sin datos médicos ni fechas oficiales: no hubo consulta web. Los feriados no se consideran para elegir el día (la mochila de un feriado se ve igual, se ignora).
- Estructura de datos: sin migración (SCHEMA sigue en 7). Las cosas del día no se guardan como lista: se calculan desde `checks.horario` y la ropa; en `checks.mochila.done` solo se agregan claves `h:<materia>` y `g` al tildar (el reinicio diario ya existente las limpia).
- Pruebas: sin horario no cambia nada, ítems de miércoles (con apóstrofo en el nombre), tilde y festejo, conteo `mochN`, cambio al jueves después de las 15 h, viernes a la tarde → lunes, documentos rotos, datos ajenos intactos, accesibilidad y 390 px en claro y oscuro. Las pruebas del horario (57) ahora fijan la fecha del reloj; pruebas viejas adaptadas a 58/100.

## v1.42.0 — 2026-12-08
- Ítem 57 del plan: horario escolar por día. En Joaco hay una tarjeta nueva «📚 Horario escolar» con las materias de lunes a viernes. Cada día se edita con una hoja (una materia por renglón, sin repetir; hasta 12), con «Copiar de otro día» y «Deshacer». Educación física aparece sola en los días con ropa de gimnasia (se toma de «Ropa de la semana», no se duplica). Arriba, «Hoy en la escuela» (o «El lunes» si es fin de semana).
- No se precargó ninguna materia ni horario: no hay datos oficiales del colegio de Joaco; **Gonzalo y Dani cargan el real**. Sin consulta web (no hay datos médicos ni fechas oficiales).
- Esto prepara el ítem 58 (mochila según el día).
- Estructura de datos: sin migración (SCHEMA sigue en 7). `checks.horario` ({id, dias:{1..5:[materias]}}) es un documento opcional que se crea recién al guardar un día; si falta o está mal formado se lee vacío.
- Pruebas: no se crean datos al abrir, alta con limpieza de renglones, deshacer, copiar de otro día, educación física desde la ropa, vaciar un día, documentos rotos o con basura, datos ajenos intactos, accesibilidad y 390 px en claro y oscuro. Pruebas viejas adaptadas a 57/100.

## v1.41.0 — 2026-12-07
- Pedido de Gonzalo (7/12): «el cerebro no es lindo en el camión, mejoralo» y seguir con la estética.
- Cerebro nuevo (símbolo `lg-brain` y escena de la carga): silueta con lóbulos y cerebelo, surcos, brillo y degradé rosa (`#brg`). En la tarjeta de la carga tiene carita según el nivel: contento (liviana), tranquilo (normal) y preocupado con gotitas (pesada). Es más grande (×1, ×1,25, ×1,5) y la escena ajusta su alto al tamaño del cerebro.
- Camión de la escena con faro amarillo y sombra en la ruta; el cerebro tiene una sombra suave.
- Reparto: «por hacer» y «hechas hoy» en dos renglones y avatares centrados.
- Prolijidad: títulos de pantalla más chicos, Joaco con el título corto («Joaquín, 10 años» abajo), categorías de compras sin mayúsculas, nombres de productos menos pesados y «sin compras aún» en lugar de «última sin registro».
- Sin cambios de datos. La prueba de niveles de la carga ahora cuenta el camión y el cerebro dibujado.

## v1.40.0 — 2026-12-07
- Ítem 56 del plan: visita de Daniela. En Casa → Daniela hay dos tarjetas nuevas.
- «📌 Indicaciones que se repiten» (solo Gonzalo y Dani): lista de tareas y comidas que se le piden casi siempre. Se agregan con «+» (tipo Tarea o Comida, sin repetir), se quitan con ✕ y se pueden crear desde cualquier indicación con el 📌. «Sumar las fijas a esta visita» las agrega como indicaciones pendientes sin duplicar las que ya están. Todo con «Deshacer».
- «🍲 Lo que cocinó Daniela» (la ve también Daniela): al marcar una comida como hecha queda en el registro con la fecha (si se desmarca, se quita); también se puede anotar a mano. Se muestran las últimas 10 y se guardan 40. Con «Deshacer».
- Las fijas son un ejemplo de uso, no hay ninguna precargada: Gonzalo y Dani cargan las suyas.
- Accesibilidad: las casillas de la rutina nocturna y de «Ajustar el riego con las estaciones» ahora tienen nombre para lectores de pantalla.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `checks.dfijas` ({id, list:[{t, k}]}) y `checks.dcook` ({id, log:[{at, text, iid?, by}]}) son documentos opcionales que se crean recién al usarlos; si faltan o están mal formados se leen como vacíos.
- Pruebas: no se crean documentos al abrir, alta de fijas (sin duplicar), sumar a la visita (sin duplicar) y deshacer, 📌 desde una indicación, registro al marcar/desmarcar comida con deshacer, anotar y borrar a mano, vista de Daniela, documentos rotos, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 56/100.

## v1.39.0 — 2026-12-04
- Pedido de Gonzalo (4/12): mejorar la estética a fondo, poder borrar mensajes y que en las tareas del día quede quién las hizo, aunque no le tocara.
- La carga de hoy: la tarjeta pasó a ser una escena azul marino con el camión en la ruta. El cerebro crece con los pendientes (liviana, normal, pesada) y con carga pesada transpira; sin pendientes, el camión va vacío con unas chispitas. Un medidor de tres barritas marca el nivel. Abajo, el reparto: una barra con lo que le queda a Gonzalo (azul), a Dani (rosa) y a los dos (rayado), y cuántas tareas hizo cada uno hoy, más las «manos de ayuda» del día. De noche aparece la luna en vez del sol.
- Ayudar al otro: en «Lo de los demás» el botón dice «La hago yo». Toda tarea marcada como hecha guarda quién la hizo; si le tocaba a otra persona queda anotado «le dio una mano a …» y el movimiento dice «hizo por …». El caso de Dani cubriendo una guardia de Gonzalo sigue igual (con compensación).
- Nueva tarjeta «Hecho hoy» en Hoy: cada tarea hecha en el día, quién y a qué hora. Tocándola se cambia quién la hizo (Gonzalo, Dani, Daniela, Joaco, abuelos) o se desmarca si no se hizo. Todo con «Deshacer».
- Ítem 55 del plan: historial por tarea. Al abrir una tarea (que se repite o de una vez) se ve quién la hizo y cuándo (últimas 12; se guardan 30).
- Mensajes: tocar un mensaje abre «Copiar el texto» o «Borrar este mensaje»; «Borrar…» permite borrar los de más de una semana o todos. Se borran en todos los teléfonos y tienen «Deshacer».
- Estética: Hoy ordenado por prioridad (carga, te toca, lo de los demás, hecho hoy y después el estado de la casa), títulos más livianos, «Hecho» en verde suave, renglones con el detalle abajo, acciones de cada tarea en una barrita discreta y «todavía sin hacer» en lugar de «sin registro».
- Estructura de datos: sin migración (SCHEMA sigue en 7). `hist` ([{at, by, for?}], hasta 30) es un campo opcional de las tareas; las viejas se leen desde `last`/`done`/`lastDone`.
- Pruebas: ayuda anotada y «hizo por», tarea de los dos sin ayuda, «Hecho hoy», reparto en la escena, «La hago yo», cambiar quién y deshacer, desmarcar, historial en la hoja, borrar uno/todos con deshacer, accesibilidad, datos ajenos intactos y 390 px en claro y oscuro.

## v1.38.0 — 2026-12-03
- Ítem 54 del plan: rutina nocturna de orden de 10 minutos. En Casa hay una tarjeta nueva «🌙 Rutina nocturna» con una checklist de 7 pasos que suman 10 minutos: platos y mesada (3), juntar el living y la mesa (2), ropa sucia al cesto (1), ropa de mañana lista (1), mochila de Joaco junto a la puerta (1), basura de la cocina (1) y mirar la agenda de mañana (1). Cada paso se tilda con el nombre de quien lo hizo, hay barra de progreso y se reinicia sola cada día. Al completarla hay confeti y «Deshacer».
- A partir de las 20 h, si falta algo, aparece en Hoy «Rutina nocturna 3/7» (para Gonzalo y Dani) que lleva a Casa. «Editar» permite cambiar los pasos (uno por renglón), con «Volver a las sugeridas»; guardar vacío o igual a las sugeridas vuelve al modo estándar. «Deshacer» devuelve la lista anterior.
- Los pasos y tiempos son una propuesta mía, sin consulta web (no hay datos médicos ni fechas oficiales): **pendiente de revisión de Gonzalo** por si querés otros pasos o minutos.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `checks.noche` ({id, date, done, list?}) es un documento opcional que se crea al tildar o editar; si falta se leen las sugeridas.
- Pruebas: datos intactos al abrir, 7 pasos que suman 10 min, tilde y destilde, aviso en Hoy solo desde las 20 h y que desaparece al completar, edición y deshacer, vacío vuelve a las sugeridas, reinicio por cambio de día, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 54/100.

## v1.37.0 — 2026-12-02
- Ítem 53 del plan: vencimientos. En Casa hay una sección nueva «Vencimientos» para seguros, servicios y la cuota del colegio. Cada uno lleva nombre, próxima fecha, repetición (una sola vez, cada mes, 2, 3 o 6 meses, cada año), aviso con 1, 3, 7, 15 o 30 días de anticipación y a quién le toca. Hay sugerencias con un toque (seguro del auto y del hogar, colegio, luz, gas, internet) que solo completan el formulario: no se carga ninguna fecha inventada.
- Cuando entra en el plazo del aviso, el vencimiento aparece en Hoy («vence en 3 días», «vence hoy», «venció hace 2 días») con el botón «Hecho». Si se repite, al tocarlo la fecha pasa sola al período siguiente (conserva el día del mes: un 31 vuelve a 31 después de febrero); si era de una sola vez, queda en «Hechos». «Deshacer» funciona en alta, hecho y borrado.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `kind:'venc'` es un tipo nuevo de tarea con campos `due`, `rep` (meses), `lead` (días), `dd` (día del mes) y `done`; las tareas existentes no cambian.
- Pruebas: datos intactos al abrir, sección vacía, sugerencia que completa el formulario, alta y deshacer, aparece en Hoy solo dentro del plazo, Hecho que avanza un mes y se deshace, una sola vez, cálculo de meses con fin de mes, borrar y deshacer, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 53/100.

## v1.36.0 — 2026-12-01
- Ítem 52 del plan: mantenimiento de la casa. En Casa hay una sección nueva «Mantenimiento de la casa» con el botón «Sumar las sugeridas», que crea cuatro tareas que se repiten: limpiar el filtro del lavavajillas (cada 30 días), sacar el sarro del lavavajillas (cada 90), limpiar los filtros del aire acondicionado (cada 60) y revisar el matafuego (aguja y vencimiento, cada 180). Son tareas comunes (Hecho, posponer, turnos, «Pedile al otro», avisos en Hoy). «Sumar las que faltan» repone solo las que se borraron, «Deshacer» las quita, y «Nueva tarea de mantenimiento» abre el alta con la sección ya elegida (la sección también se puede elegir al crear cualquier tarea).
- Los plazos son sugerencias generales, escritas sin consulta web: **pendientes de revisión de Gonzalo** (conviene mirar el manual del lavavajillas, del aire y la fecha de recarga del matafuego).
- Estructura de datos: sin migración (SCHEMA sigue en 7). `grp:'mant'` es un valor nuevo del campo ya existente `grp`; las tareas se crean recién al tocar el botón.
- Pruebas: datos intactos al abrir, sección vacía con botón, alta de las 4 tareas con su frecuencia y sección, aparecen en Hoy, Hecho, deshacer, «las que faltan», alta con la sección preelegida, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 52/100.

## v1.35.0 — 2026-11-30
- Ítem 51 del plan: limonero con calendario estacional. En Casa hay una tarjeta desplegable «🍋 Limonero» con la estación actual, cada cuántos días regar, lo que toca este mes (fertilizar, podar, proteger de heladas, cosechar) y el año completo con el mes actual resaltado. Opción «Ajustar el riego con las estaciones»: la tarea «Regar el limonero» pasa sola a cada 2 días en verano, 3-5 en otoño y primavera y 6-7 en invierno; se apaga con el mismo botón (con «Deshacer») y también si se edita a mano el «cada X días» de esa tarea.
- Fuente: calendario hortícola general para cítricos en el hemisferio sur (clima de Buenos Aires), escrito sin consulta web; **pendiente de revisión de Gonzalo** (fechas de poda y fertilización).
- Estructura de datos: sin migración (SCHEMA sigue en 7). `seas` (true) es un campo opcional de la tarea «Regar el limonero»; si falta, nada cambia. El calendario es solo cálculo.
- Pruebas: datos intactos al abrir, tarjeta en Casa con 12 meses y el actual resaltado, riego de cada mes, opción que ajusta y revierte con Deshacer, cambio de mes con fecha simulada, edición manual que la apaga, datos ajenos intactos y 390 px en claro y oscuro.

## v1.34.0 — 2026-11-28
- Ítem 50 del plan: «Pedile al otro». Debajo de cada tarea (que se repite o de una sola vez) hay un botón nuevo «Pedile al otro»: abre una hoja con un mensajito opcional (con tres frases rápidas) y «Pedírselo a Dani» (o a Gonzalo, según quién use la app). La tarea pasa a nombre del otro, con «🙏 pedida por Gonzalo: «mensaje»» a la vista en Casa y en Hoy, y le llega un mensaje en la pestaña Mensajes (que dispara el aviso de siempre). El pedido se borra solo cuando alguien marca la tarea como hecha. «Deshacer» devuelve la tarea y quita el mensaje. Si la tarea alternaba semanas, deja de alternar (también se deshace). Solo Gonzalo y Dani pueden pedirse cosas entre ellos.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `ask` ({by, to, msg, at}) es un campo opcional de la tarea; si falta, nada cambia.
- Pruebas: datos intactos al abrir, botón ≥ 44 px, hoja con la frase rápida, tarea a nombre del otro con el pedido, mensaje enviado, pedido visible en Casa y en Hoy, limpieza al hacerla, deshacer (tarea y mensaje), datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 50/100.

## v1.33.0 — 2026-11-27
- Pedido de Gonzalo (27/11): usar el logo del camión con el cerebro en más lugares, por separado y en distintos tamaños, con un trabajo de diseño profesional.
  - Logo con fondo transparente (`logo-camion.png`, recortado de la portada) para usarlo sobre blanco, azul o modo oscuro.
  - Marca vectorial propia en tres piezas (marca completa, camión y cerebro), que cambian de color con el tema y se ven nítidas en cualquier tamaño.
  - Portada animada: el camión llega manejando sobre una ruta punteada y después aparece el nombre.
  - Hoy: nueva tarjeta «La carga de hoy». El cerebro del camión crece con los pendientes de la casa: «Camión liviano» (0), «Carga liviana» (1 a 3), «Carga normal» (4 a 7) y «Carga pesada» (8 o más), con el texto «Conviene repartir entre los dos».
  - Novedades: el camión avanza por la barra de progreso hacia las 100 mejoras y la hoja lleva el logo.
  - Pantallas vacías: «Nada pendiente para vos» usa el camión vacío y «Sin otras tareas» el cerebro.
  - Ícono de la app (adaptable de Android): fondo azul con el camión centrado en la zona segura (`icon-maskable-512.png`); los íconos de siempre quedan para los navegadores que no usan el adaptable.
  - Imagen para compartir el link (`og.jpg`, 1200×630): logo, nombre y lema. Las demás metaetiquetas del `<head>` quedan como estaban.
  - Guía de marca (`marca.html`): idea, logo principal, versión vectorial, piezas por separado y tamaños, los cuatro niveles de carga, paleta, espacio mínimo, qué sí y qué no, y dónde aparece cada cosa. Abre en https://gpereira-ucip.github.io/carga-mental/marca.html
- Estructura de datos: sin cambios (SCHEMA sigue en 7); solo vista y recursos gráficos. Sin movimiento si el sistema pide menos animaciones.
- Pruebas: la portada usa el camión animado y se cierra sola, símbolos de la marca, que se sirvan el logo, el og.jpg y el ícono adaptable, manifest con ambos tipos de ícono, metaetiquetas del head, niveles de la tarjeta (0, 1 a 3, 4 a 7, 8 o más), tarjeta dentro de la pantalla, pantallas vacías con marca, camión sobre la barra de Novedades y 390 px en claro y oscuro.

## v1.32.0 — 2026-11-27
- Ítem 49 del plan: reasignación por guardia. En la hoja «🔁 Turnos y guardias» de una tarea (botón debajo de la tarea) hay una casilla: «Si Gonzalo está de guardia (lunes, viernes y martes de noche), la hace Dani ese día». Esos días la tarea aparece en Hoy a nombre de Dani con el aviso «cubre Dani por la guardia de Gonzalo». Si Dani la marca como hecha, se anota (con un «¡Gracias, Dani! 💙») y en Hoy aparece «🤝 Dani cubrió 1 tarea por tus guardias. Cuando puedas, devolvele una» con el botón «Devolví una» para compensar otro día; el contador nunca baja de cero. Los días sin guardia, o si la hace Gonzalo, no se anota nada.
- Regla de guardia usada: lunes (desde las 16 h), viernes (hasta las 20 h) y martes solo si esa semana está marcada «guardia el martes de noche»; el jueves de noche (desde las 20 h) no cuenta como día completo. Se puede ajustar si Gonzalo lo prefiere distinto.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `guard` es un campo opcional de la tarea y `checks.favor` ({id:'favor', n}) un documento que se crea recién al usarlo.
- Pruebas: datos intactos al abrir, días de guardia (con y sin martes de noche), guardar la casilla, aviso en el botón, Hoy a nombre de Dani con la fecha simulada de un lunes, deuda al hacerla Dani, sin deuda en día sin guardia, devolver sin bajar de cero, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 49/100.

## v1.31.0 — 2026-11-27
- Ítem 48 del plan: rotación automática de responsables. Debajo de cada tarea (que se repite o de una sola vez) hay un botón «🔁 Turnos»: se elige quién la hace esta semana (Gonzalo o Dani) y «Alternar cada semana». Cada lunes la tarea pasa sola al otro; el botón pasa a decir «Alterna semanas». Tocar el nombre del responsable en una tarea con turnos abre esa hoja (en vez de ir rotando). «Siempre la misma persona» deja de alternar y conserva a quien le tocaba.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `rot` ({a, b, ref}) es un campo opcional de la tarea; `ref` es el lunes de una semana en la que le toca a `a`. El responsable de la semana se calcula igual en todos los teléfonos (una vez por día al abrir la app), así que no hay conflicto.
- Pruebas: datos intactos al abrir, cálculo de semanas alternadas (incluido cambio de año y semanas anteriores a la referencia), guardar, la hoja desde el nombre, rotación a la semana siguiente con fecha simulada, dejar de alternar, botón ≥ 44 px, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 48/100.

## v1.30.0 — 2026-11-27
- Ítem 47 del plan: posponer una tarea. Debajo de cada tarea (que se repite o de una sola vez) hay un botón «⏰ Posponer» que abre una hoja con «Mañana», «En 3 días», «En una semana» o una fecha a elección (no acepta hoy ni el pasado). Pospuesta, la tarea no figura como «toca», no aparece en Hoy ni suma al numerito de Casa; se ve «pospuesta hasta mañana / vie 4/12» y vuelve sola cuando llega la fecha. Se puede quitar la postergación y todo tiene «Deshacer»; marcar «Hecho» también la limpia.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `snooze` ('AAAA-MM-DD') es un campo opcional de la tarea; si falta, nada cambia.
- Pruebas: datos intactos al abrir, rechazo de fechas de hoy o pasadas, la tarea sale de Hoy y vuelve al llegar la fecha (con fecha simulada), Deshacer, quitar, tareas de una vez, «Hecho» que limpia, botón ≥ 44 px, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 47/100.

## v1.29.0 — 2026-11-27
- Ítem 46 del plan: subtareas. Las tareas que se repiten y las de una sola vez tienen debajo un botón «＋ Subtareas» que abre una hoja para armar los pasos (con Enter o «Agregar paso»; «✕» quita uno). Los pasos se ven en la lista como círculos que se tildan con un toque, y el botón pasa a «Editar subtareas · 2/3». Al tildar el último paso aparece un aviso con confeti para tocar «Hecho» (no se cierra sola). En las tareas que se repiten, «Hecho» destilda los pasos para la próxima vuelta.
- Estructura de datos: sin migración (SCHEMA sigue en 7). `subs` ([{id, text, done}]) es un campo opcional de la tarea; si falta, la tarea es como antes.
- Pruebas: datos intactos al abrir, rechazo de pasos vacíos, alta con Enter, pasos en Casa, tildar, aviso de «todos listos», reinicio con «Hecho», quitar, botones ≥ 44 px, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 46/100.

## v1.28.0 — 2026-11-27
- Pedido de Gonzalo (27/11): mejorar la estética y que la app sea más intuitiva, con mejores botones. Jerarquía clara: «Hecho» es un botón azul lleno con tilde ✓ (acción principal); los botones comunes son pastillas tonales; «+ Nueva tarea» y «+ Tarea de una vez» ocupan todo el ancho con borde punteado; «✕» es un botón redondo discreto que se pone rojo al pasar; «Cancelar» es un botón liso. Todos se hunden un poco al tocarlos (se desactiva si el sistema pide menos movimiento). En las hojas, «Guardar»/«Crear» son más grandes y quedan fijos abajo aunque haya que desplazarse.
- Estructura de datos: sin cambios (solo estilos y clases).
- Pruebas: «Hecho» con clase `ok` y tilde, botón de agregar a todo el ancho, botones de la hoja fijos y ≥ 44 px, 390 px sin desborde. Todas las pruebas anteriores siguen en OK.

## v1.27.0 — 2026-11-27
- Ítem 45 del plan: tareas de una sola vez con fecha límite. Al crear una tarea hay un tipo nuevo, «Una sola vez (con fecha límite)», con fecha opcional. En Casa aparecen en «Para hacer una vez», ordenadas por fecha (las sin fecha al final) con «vence en 2 días», «vence hoy» o «venció hace 1 día»; las hechas quedan en un desplegable «Hechas» (las últimas 10). Tocar el nombre abre una hoja para cambiar texto y fecha; «Hecho» las cierra (con «Deshacer») y «✕» las borra (con «Deshacer», sin cartel de confirmación). En Hoy y en el numerito de Casa aparecen solo cuando faltan 3 días o menos, o ya venció; las sin fecha no molestan en Hoy.
- Estructura de datos: sin migración (SCHEMA sigue en 7). Es un tipo nuevo de tarea (`kind: 'once'`, con `due` opcional y `done` / `doneBy`); las tareas existentes no se tocan.
- Pruebas: datos intactos al abrir, alta con y sin fecha, textos de vencimiento, orden, qué aparece en Hoy, hecho y deshacer, edición, borrado, botones ≥ 44 px, datos ajenos intactos, persistencia al recargar y 390 px en claro y oscuro. Pruebas viejas adaptadas a 45/100.

## v1.26.0 — 2026-11-27
- Ítem 44 del plan: tareas que se repiten en días fijos de la semana (por ejemplo lunes, miércoles y viernes). Al crear una tarea hay un tipo nuevo «Se repite en días fijos de la semana» con siete botones de día; en Casa se ve «lunes, miércoles y viernes» en vez de «cada X días». Esos días la tarea figura como «toca» (en Casa, en Hoy y en el numerito de Casa) y, si queda sin hacer, sigue pendiente hasta que alguien toque «Hecho». Tocando el nombre de cualquier tarea que se repite se abre una hoja para pasarla a días fijos o volver a «cada X días» (con «Deshacer»).
- Estructura de datos: sin migración (SCHEMA sigue en 7). `days` ([0-6], 0 = domingo) es un campo opcional de la tarea; si falta, la tarea funciona exactamente como antes.
- Pruebas: datos intactos al abrir, lógica de «toca» con fechas simuladas (hoy toca, ya hecha, olvidada de un día anterior, hoy no toca, tarea de siempre), texto de días, alta con y sin días elegidos, edición en ambos sentidos, botones ≥ 44 px, datos ajenos intactos y 390 px en claro y oscuro. Pruebas viejas adaptadas a 44/100.

## v1.25.0 — 2026-11-27
- Pedido de Gonzalo: «Ropa de la semana» de Joaco. En la pestaña Joaco, arriba de la mochila, hay un dibujo de lunes a viernes con la ropa de cada día: gimnasia (remera amarilla, pantalón bordó, zapatillas blancas) o uniforme de calle (chomba crema con cuello bordó, pantalón gris, zapatillas negras). Tocar un día cambia entre gimnasia y uniforme, con «Deshacer». «Editar» permite cambiar nombres, prendas, colores, chomba o remera y las fechas de inicio y fin de clases, para el año que viene. En Hoy aparece «Ropa de mañana» cuando mañana hay clases (no en fin de semana, feriado ni fuera de las fechas de clases).
- Estructura de datos: sin migración (SCHEMA sigue en 7). El documento `checks.uniforme` se crea recién al editar; mientras no existe se usan los valores de fábrica, así que no se toca ningún dato guardado.
- Pruebas: datos intactos al abrir, dibujo de la semana en Joaco, cambio de un día, Hoy con la ropa de mañana y 390 px en claro y oscuro.

## v1.24.0 — 2026-11-27
- Ítem 43 del plan: la ropa de Joaco va aparte. En Casa, dentro de «Tareas diarias», hay una tarea nueva «Ropa de Joaco» (🎽) con tres etapas: Uniforme, Educación física y En la mochila, para dejar todo listo para el día. En Hoy aparece qué falta apenas se empieza (y suma al numerito de Casa). Cada etapa lleva quién y cuándo, festejo al cerrar el ciclo y «Deshacer». Se puede borrar como cualquier tarea propia.
- Estructura de datos: SCHEMA pasa a 7. La migración 7 solo suma la tarea `t_ropajoaco` (una sola vez, marca `checks.m7`, que viaja a la nube; si se borra, no revive) y antes guarda la copia `cm_backup_v6`. No toca nada más.
- Pruebas: migración desde el esquema 6 con copia idéntica y datos intactos, la tarea en Casa y en Hoy, etapas independientes de la ropa del lavarropas, cierre del ciclo, que no reviva al borrarla y 390 px en claro y oscuro. Pruebas viejas adaptadas al esquema 7 y a 43/100.

## v1.23.0 — 2026-11-26
- Ítem 42 del plan: la ropa admite varias cargas a la vez. En Casa, la tarea «Ropa (lavarropas)» tiene «+ Otra carga»: cada carga extra tiene sus propias etapas (Lavar, Colgar, Doblar, Guardar), se completa por separado (con festejo y «Deshacer») y se puede quitar. En Hoy aparece qué falta de cada carga y el numerito de Casa las cuenta. La carga 1 sigue siendo la de siempre.
- Estructura de datos: sin cambios (SCHEMA sigue en 6, sin migración): `more` ([{id, cur}]) es un campo opcional de la tarea; si falta, hay una sola carga como antes.
- Pruebas: datos intactos al abrir, sumar cargas, etapas independientes, Hoy, completar una carga sin tocar la otra, quitar y deshacer, y 390 px en claro y oscuro.

## v1.22.0 — 2026-11-24
- Ítem 41 del plan: en Hoy hay una tarjeta «Lavavajillas» con el estado según las etapas ya marcadas: «Vacío y guardado», «Cargando: falta encenderlo» o «Limpio, falta guardar», más un botón para marcar la etapa que sigue (si no hay ciclo en curso muestra cuándo fue el último). La tarjeta se oculta si la tarea del lavavajillas no existe.
- Estructura de datos: sin cambios (SCHEMA sigue en 6, sin migración): se calcula con los datos que ya tiene la tarea.
- Pruebas: los tres estados, el botón avanza y cierra el ciclo, datos intactos y 390 px en claro y oscuro.

## v1.21.0 — 2026-11-23
- Ítem 40 del plan: nota de calidad y dónde comprarlo. Al editar un producto hay dos campos opcionales: «Nota de calidad» (por ejemplo «gallinas alimentadas a maíz, yema bien naranja») y «Dónde comprarlo» (por ejemplo «el naturista de la esquina»). Se ven en la lista de compras con ⭐ y 📍, el buscador los encuentra (y los muestra en los resultados) y la nota de calidad viaja entre corchetes en el mensaje al negocio. Los huevos de un hogar nuevo arrancan con «Gallinas alimentadas a maíz»; a los hogares existentes no se les cambia nada: cada uno la carga cuando quiera.
- Estructura de datos: sin cambios (SCHEMA sigue en 6, sin migración): `qual` y `where` son campos opcionales del producto; si faltan o se vacían, el producto se ve igual que antes.
- Pruebas: datos intactos al abrir, sin migración nueva, guardar y quitar calidad/lugar, que se vean en la lista y en el buscador, que viajen en el mensaje, el huevo de arranque y 390 px en claro y oscuro. Pruebas viejas adaptadas a 40/100.

## v1.20.1 — 2026-11-22
- Pedido de Gonzalo: los turnos médicos («Sacar turno…», «Turno … el día…») salen de «Te toca» en Hoy y del numerito de la pestaña Joaco; siguen en el desplegable «Turnos médicos», que muestra cuántos hay para revisar.
- Estructura de datos: sin cambios.

## v1.20.0 — 2026-11-22
- Pedido de Gonzalo (22/11), fuera del plan de 100 mejoras:
  - Casa reordenada en «Tareas diarias» (lavavajillas, ropa con lavarropas, sacar la basura), «Orden de la casa» (orden de la cocina y orden de las habitaciones, separados) y «Otras tareas que se repiten». Las tareas nuevas eligen sección.
  - Sale «Fertilizar el limonero» (nadie la hace).
  - «Turnos médicos y odontología de Joaco» sale de «Quién se encarga de qué» y pasa a un desplegable «Turnos médicos» en la pestaña Joaco, con todos los controles y quién se encarga. Se suma Fonoaudiología (frecuencia según indicación).
  - Calendario de feriados (pestaña Joaco): mes con los feriados marcados, próximo feriado y aviso en Hoy el día anterior. Regla de Gonzalo: si el feriado cae en su día de guardia lo trabaja, y si cae lunes es guardia de 24 h. Ese día la semana de Joaco muestra «Feriado» en lugar de lleva/busca. Fuente: calendario oficial 2026 (Ley 27.399, Res. 164/2025); 2027 solo con los inamovibles, falta sumar trasladables y no laborables cuando se publiquen.
  - Estética: encabezado con degradé y bordes redondeados, tarjetas sin borde con sombra suave, títulos con ícono, botones redondeados, barra inferior flotante.
- Estructura de datos: SCHEMA 6 con migración (copia previa en cm_backup_v5). Agrega `grp` a las tareas, borra `t_fert`, renombra «Orden general» y «Ropa» solo si conservan el nombre original, y suma «Orden de las habitaciones», «Sacar la basura» y Fonoaudiología. Corre una sola vez por hogar (marca `checks.m6`, que viaja a la nube).

## v1.19.0 — 2026-11-22
- Marca o variedad preferida y foto (ítem 39): al editar un producto hay un campo «Marca o variedad preferida» y una foto opcional («📷 Agregar foto», con cámara o galería; se achica sola a 160 px y JPEG, unos pocos KB). La marca se ve junto al nombre en las listas, la encuentra el buscador y viaja en el mensaje al negocio («Leche — La Serenísima entera: 2 L»); la foto aparece como miniatura en la lista de compras. «Quitar foto» la borra. El campo «Detalle» sigue existiendo para presentación o comentarios.
- Estructura de datos: sin cambios (SCHEMA sigue en 5, sin migración): `brand` y `photo` son campos opcionales del producto; si faltan, el producto se ve igual que antes.
- Pruebas: datos intactos al abrir, guardar marca y foto (JPEG liviano), vista previa, miniatura ≥ 44 px y marca en la lista, búsqueda por marca, marca en el mensaje, quitar foto y marca, botones ≥ 44 px y 390 px en claro y oscuro. Pruebas viejas adaptadas a 39/100.

## v1.18.0 — 2026-11-21
- Compartir de más formas (ítem 38): «📲 Mandar lista» de cada negocio y «Mandar indicaciones» a Daniela abren una hoja con el mensaje y tres botones: «WhatsApp» (igual que antes, directo a quien corresponde), «Compartir…» (menú nativo de Android vía Web Share; solo aparece si el navegador lo permite) y «Copiar texto» (portapapeles, con respaldo para navegadores viejos). Cancelar el menú nativo no da error.
- Estructura de datos: sin cambios (SCHEMA sigue en 5, sin migración).
- Pruebas: la hoja muestra el texto, WhatsApp abre wa.me con el mensaje, Compartir… llama a navigator.share con el mismo texto, Copiar deja el texto en el portapapeles, sin Web Share no aparece el botón, indicaciones a Daniela, botones ≥ 44 px y 390 px en claro y oscuro.

## v1.17.0 — 2026-11-20
- Snacks de Joaco (ítem 37): en la pestaña Joaco, tarjeta «🍎 Snacks de la semana» con el snack de lunes a viernes. «Armar rotación» reparte las opciones en orden para que no se repita el mismo dos días seguidos, y la próxima vez sigue desde donde quedó (también entre semanas). Tocar un día permite elegir de la lista, escribir otro o dejarlo sin elegir; «Opciones» edita la lista (sin repetidas). Todo lleva «Deshacer». Las opciones de arranque (fruta, yogur, frutos secos, galletitas de arroz, barrita de cereal) son ideas comunes y se cambian a gusto; no son indicaciones médicas.
- Estructura de datos: sin cambios (SCHEMA sigue en 5, sin migración): `checks.snacks` ({opts, plan, cur}) es un documento opcional que recién se crea al usar la tarjeta; si falta, se leen las opciones por defecto.
- Pruebas: datos intactos al abrir, sin documento hasta usarlo, rotación sin repetidos seguidos y continuidad entre semanas, deshacer, validación de lista vacía y duplicados, elegir/escribir/vaciar un día, botón ≥ 44 px y 390 px en claro y oscuro. Pruebas viejas adaptadas a 37/100.

## v1.16.0 — 2026-11-20
- Ideas y antojos (ítem 36): al final de Compras (con el filtro «Todos») hay una tarjeta «💡 Ideas y antojos» para lo que no es urgente. Se anota con el campito y «Sumar» (o Enter); tocar una idea la edita; «A la lista» abre una hoja para elegir el negocio y la pasa a la lista de compras (si el producto ya existe ahí, lo reutiliza); «✕» la borra. Todo lleva «Deshacer». Las ideas no cuentan como pendientes ni aparecen en «Hoy».
- Estructura de datos: SCHEMA pasa a 5. La migración 5 solo agrega la colección `ideas` (vacía) y antes guarda la copia `cm_backup_v4`; no toca productos, negocios ni plantillas. Se sincroniza con la nube como las demás colecciones.
- Pruebas: migración desde esquema 4 (solo se suma `ideas`, copia idéntica), tarjeta vacía, alta (con botón y con Enter, rechaza vacías), edición, pasar a la lista y su deshacer, borrar y deshacer, botón ≥ 44 px, ideas que no cuentan como pendientes y 390 px en claro y oscuro. Las pruebas viejas se adaptaron al esquema 5 y a 36/100.

## v1.15.0 — 2026-11-19
- «No había» (ítem 35): en la lista de cada negocio, cada producto tiene «🚫 No había». Se abre una hoja para dejar una nota opcional («tenían solo el grande») y, si se quiere, pasar el producto a otro negocio para reintentar ahí (queda en la lista del nuevo negocio). El producto muestra «No había en <negocio> (fecha): nota» para que nadie lo busque de nuevo en el mismo lugar; «Quitar marca» la saca y todo lleva «Deshacer». Al comprarlo o sacarlo de la lista, la marca se limpia sola.
- Estructura de datos: sin cambios (SCHEMA sigue en 4, sin migración): `miss` ({at, by, from, note}) es un campo opcional del producto; si falta, no hubo faltante.
- Pruebas: datos intactos al abrir, lectura de `miss`, nota sin mover el producto, pasarlo a otro negocio, quitar la marca, limpieza al comprar, botón ≥ 44 px y 390 px en claro y oscuro.

## v1.14.0 — 2026-11-18
- «Lo traigo yo» (ítem 34): en la lista de cada negocio, cada producto tiene «🙋 Lo traigo». Queda «Lo trae Gonzalo/Dani» en el producto y a esa persona le aparece en «Hoy» (en «Te toca») «Lo traés vos: …». «Ya no» lo libera y «Cambiar» lo toma otra persona. Si quien toca es Daniela u otra persona, se abre una hoja para elegir quién lo trae. Al comprarlo o sacarlo de la lista, el responsable se limpia solo; lleva «Deshacer».
- Estructura de datos: sin cambios (SCHEMA sigue en 4, sin migración): `bring` es un campo opcional del producto; si falta, nadie lo trae.
- Pruebas: datos intactos al abrir, asignar, mostrar en Compras y en Hoy, liberar, cambiar, hoja para otros usuarios, limpieza al comprar y al sacar de la lista, botón ≥ 44 px y 390 px en claro y oscuro.


## v1.13.0 — 2026-11-17
- Día fijo de pedido (ítem 33): cada negocio tiene «📅 Día de pedido», con los siete días de la semana o «Sin día fijo». El negocio muestra «Se pide los domingos» y, el día anterior y el mismo día, aparece «Mañana/Hoy es el día de pedir en <negocio>» en «Hoy» (en «Te toca» de quien se encarga, con cuántos productos hay anotados) y una etiqueta en la tarjeta. No se cargó ningún día de fábrica: lo elige la familia.
- Estructura de datos: sin cambios (SCHEMA sigue en 4, sin migración): `orderDay` es un campo opcional del negocio (0 = domingo … 6 = sábado); si falta, no hay día fijo. Se sincroniza con el negocio.
- Pruebas: validación de `orderDay`, días que faltan, guardar, recordatorio de mañana y de hoy, que no aparezca fuera de fecha, quitar el día, chips ≥ 44 px y 390 px en claro y oscuro. Los recordatorios con la app cerrada quedan para el ítem 91/92.

## v1.12.1 — 2026-11-16
- Links a la web de cada negocio (ítem 32): en Compras, cada negocio muestra «🌐 Abrir web» (abre en otra pestaña) y «✎ Enlace» para cambiarlo o quitarlo; si no tiene, «🔗 Poner web». MercadoLibre trae por defecto https://www.mercadolibre.com.ar/. Pendiente de Gonzalo: cargar el enlace de Berardi y del súper desde la app (no se inventaron direcciones). Solo se aceptan enlaces http/https; se guarda en el negocio y se sincroniza.
- Estructura de datos: sin cambios (SCHEMA sigue en 4, sin migración): `url` es un campo opcional del negocio.
- Pruebas: datos intactos al abrir, validación de enlaces (rechaza javascript: y texto suelto), guardar, link con rel noopener y ≥ 44 px, quitar, valor por defecto de MercadoLibre y 390 px en claro y oscuro. Paleta azul marino y Poppins sin cambios.

## v1.12.0 — 2026-11-17
- Plantillas de pedido (ítem 31): cada negocio tiene el botón «📋 Plantillas» con pedidos armados de antemano. De fábrica: «Súper semanal» (los productos del súper que se reponen cada 7 días o menos), «MercadoLibre mensual» y «Berardi quincenal» (todos los productos de cada uno). «Armar pedido» pasa a la lista los productos de la plantilla que todavía no estaban, avisa cuántos anotó y tiene «Deshacer». Se pueden editar (nombre y productos), borrar (con «Deshacer»), crear nuevas y guardar la lista actual de un negocio como plantilla.
- Estructura de datos: SCHEMA pasa a 4. La migración 4 solo agrega la colección `tpls` (plantillas de fábrica armadas con los productos que ya existen); no toca productos ni negocios, y antes guarda la copia `cm_backup_v3`. Una plantilla borrada no reaparece al sincronizar. Se sincroniza con la nube como las demás colecciones.
- Pruebas: migración desde v1.11.0 (nada cambia salvo `tpls`, copia idéntica), plantillas de fábrica coherentes, armar pedido y su deshacer, crear desde la lista, validación de nombre (sin alterar la plantilla guardada), borrar y deshacer, que una borrada no reaparezca, y 390 px en claro y oscuro. Las pruebas viejas se adaptaron al esquema 4 y a 31/100.
## v1.11.0 — 2026-11-16
- Gasto mensual por negocio (ítem 30): al final de Compras (con el filtro «Todos») aparece «Gasto de <mes>» con el total y lo gastado en cada negocio, con barras proporcionales y de mayor a menor. Suma los precios guardados en el historial de compras (los que quedan al marcar algo como comprado con precio cargado). Las flechas ‹ › cambian de mes; si hubo compras sin precio, avisa cuántas no se suman.
- Estructura de datos: sin cambios (SCHEMA sigue en 3, sin migración); solo lee el historial existente.
- Pruebas: datos de v1.10.0 intactos, suma por negocio y mes (mes anterior, compras sin precio, otro año), tarjeta, navegación de meses y 390 px en claro y oscuro.

## v1.10.0 — 2026-11-15
- Precios y total estimado (ítem 29): cada producto tiene «Precio del último pedido» (para la cantidad indicada; acepta 1500, 1.500 o 1.234,50). En cada negocio, arriba de la lista, aparece «Total estimado: $X» con la suma de lo pendiente y, si faltan precios, «N de M con precio»; el mismo total se ve en el modo «Estoy en el negocio». Al marcar algo como comprado, el precio queda en su historial. En la lista, cada producto muestra su precio.
- Estructura de datos: sin cambios (SCHEMA sigue en 3, sin migración): `price` es un campo opcional que, si falta, se lee como «sin precio». Los datos guardados no se tocan.
- Pruebas: datos de v1.9.1 intactos al abrir, lectura de precios (con puntos y coma) y formato de pesos, total parcial y completo, total en modo negocio, precio en el historial y su deshacer, borrar el precio, y 390 px en claro y oscuro.
## v1.9.1 — 2026-11-14
- Sombra de la barra inferior sin tono marrón.

## v1.9.0 — 2026-11-14
- Portada nueva (pedido de Gonzalo): el camión sin bandera sobre fondo blanco, como el ícono; el título va como texto.
- Paleta sin marrón: azul marino (#24476b) en claro y oscuro. Tipografía Poppins incluida en la app (carpeta fonts/, solo letras latinas) para que funcione sin conexión.
- Teléfonos para WhatsApp en ⚙ Ajustes (solo en el dispositivo; nunca en el repo). La lista de un comercio se manda directo al responsable y las indicaciones a Daniela. También se pueden cargar con un enlace `#tel=`.

## v1.8.2 — 2026-11-14
- Ícono más nítido (pedido de Gonzalo): sin restos del palo ni de la bandera, fondo blanco limpio y mejor definición.

## v1.8.1 — 2026-11-14
- Ícono nuevo (pedido de Gonzalo): el camión con el cerebro sobre fondo blanco, sin la bandera blanca. Se sacó el ícono «maskable» para que Android no lo recorte.

## v1.8.0 — 2026-11-14
- Modo «Estoy en el negocio» (ítem 28): cada negocio con pendientes tiene el botón «🛒 Estoy en el negocio», que abre una hoja con letra grande, solo con lo que falta comprar (agrupado por categoría si hay varias) y un contador «Faltan N de M». Tocar un producto lo tacha (y vuelve a tocar para destacharlo); «Terminé» registra como comprados los tachados —con historial, frecuencia aprendida, confeti si no queda nada y «Deshacer»— y deja el resto en la lista. «Seguir después» cierra sin perder lo tachado.
- Lo tachado se guarda en el teléfono (`cm_shop`) hasta tocar «Terminé», por si se cierra la app a mitad de compra; no cambia los datos de la familia: SCHEMA sigue en 3, sin migración.
- Pruebas: datos de v1.7.0 intactos, pendientes mostrados, letra y filas ≥ 44 px, tachado y contador, persistencia tras recargar, destachar, «Terminé» (solo tachados, historial) y su deshacer, 390 px en claro y oscuro. Se actualizó 28/100 en pruebas anteriores.

## v1.7.0 — 2026-11-13
- Aviso anticipado (ítem 27): en Compras, cada negocio muestra arriba «Por acabarse» con los productos al día que, según su «cada X días» y la última compra, se terminan en 2 días o menos («se acaba mañana», «se acaba en 2 días»). El botón «Anotar» los pasa a la lista antes de que falten, con «Deshacer». En «Habituales» esos productos llevan la misma etiqueta.
- Solo se avisa de productos que se reponen cada 4 días o más (con frecuencias más cortas estarían siempre «por acabarse»). No toca ningún dato: no cambia SCHEMA (sigue en 3) ni hay migración.
- Pruebas: cálculo de días restantes (límites, lista, sin compra, frecuencia corta), tarjeta y etiqueta, «Anotar» y su deshacer, y 390 px en claro y oscuro. Se actualizó el texto 27/100 de las pruebas anteriores.

## v1.6.0 — 2026-11-12
- Frecuencia aprendida (ítem 26): al registrar una compra, la app promedia los intervalos reales entre las últimas compras del producto (hasta 6 intervalos; hacen falta al menos 3 compras; las del mismo día cuentan una sola vez) y ajusta sola el «cada X días». Cuando lo cambia avisa en el mismo cartel («Agua: ahora cada 5 días (antes 7)») y «Deshacer» devuelve también la frecuencia. «Compré todo» cuenta cuántos productos se ajustaron.
- En el formulario del producto: opción «Que se ajuste solo con las compras reales» (tildada de fábrica), el promedio calculado («Según las últimas 4 compras, lo reponen cada 5 días») y un botón «Usar X días» si difiere. Escribir el número a mano destilda la opción y lo deja fijo. En «Habituales», los productos cuya frecuencia viene del promedio llevan la etiqueta «aprendido».
- Estructura de datos: SCHEMA pasa a 3. La migración 3 solo agrega `auto: true` a cada producto (no cambia ninguna frecuencia: recién se ajusta con la próxima compra); antes guarda la copia `cm_backup_v2`. Un producto sin el campo (de un teléfono con versión vieja) se trata como `auto` prendido.
- El cartel de aviso ahora usa todo el ancho disponible cuando el texto es largo.
- Pruebas: migración desde v1.5.0 (nada cambia salvo `auto`, copia idéntica), cálculo del promedio (pocas compras, mismo día, tope de 6 intervalos, mínimo 1 día), ajuste con aviso y deshacer, producto fijo que no se toca, formulario, «Compré todo» y 390 px en claro y oscuro.

## v1.5.0 — 2026-11-11
- Cantidad y unidad por producto (ítem 21): en el formulario del producto hay «Cantidad» (acepta coma: 1,5) y «Unidad» (unidades, kg, g, L, ml, docenas, paquetes, cajas, botellas, latas, bolsas, rollos, atados). Se muestra al lado del nombre («Agua · 6 L»), en el buscador y en la lista que se manda por WhatsApp («• Agua: 6 L»). El campo «Detalle» queda para marca o variedad; las notas que ya estaban no se tocan.
- Categorías dentro de cada negocio (ítem 22): frescos, almacén, bebidas, limpieza, papeles y otros. La app la elige sola según el nombre (se puede cambiar en el formulario) y agrupa con un título cada categoría, tanto en la lista como en «Habituales»; si un negocio tiene una sola categoría no muestra títulos.
- Buscador con alta rápida (ítem 23): arriba de Compras, busca en todos los negocios sin importar mayúsculas ni acentos (también en el detalle), sin redibujar la pantalla para no perder el teclado. Cada resultado tiene «Se acaba» o avisa que ya está en la lista; si no existe, ofrece anotarlo como producto nuevo en el negocio que elijas (Enter lo anota en el negocio filtrado o en el súper). Con «Deshacer».
- Anotar por voz (ítem 24): botón de micrófono al lado del buscador. Usa el reconocimiento de voz del navegador (es-AR) y entiende frases como «leche, dos kilos de tomate y papel higiénico», «un kilo y medio de carne» o «media docena de huevos»: separa productos, cantidades y unidades, reconoce los que ya existen y muestra una revisión para destildar antes de anotar. Si el navegador no escucha, se puede dictar con el micrófono del teclado en el mismo cuadro. Con «Deshacer».
- Historial de compras por producto (ítem 25): cada compra (tilde o «Compré todo») guarda quién, cuándo y cuánto, hasta 30 por producto; se ve en «Historial de compras» dentro del producto. «Deshacer» también saca la compra del historial.
- Estructura de datos: SCHEMA pasa a 2. La migración 2 agrega a cada producto `cat`, `qty`, `unit` e `hist` (si había una última compra, queda como primer renglón del historial) sin tocar nada más; antes guarda la copia `cm_backup_v1`. Los datos que bajan de la nube o de una copia vieja se completan igual.
- Pruebas: migración desde v1.4.0 (nada cambia salvo los campos nuevos, copia idéntica), categorías de los productos de fábrica, formulario de cantidad, historial y su deshacer, buscador (foco, acentos, Enter, alta rápida), 8 frases dictadas, flujo de voz con reconocimiento simulado y sin él, accesibilidad de las pantallas nuevas en claro, oscuro y letra grande, y 390 px.

## v1.4.0 — 2026-11-10
- Accesibilidad (ítem 16): todos los botones, chips, tildes y campos miden al menos 44 px; las tildes de compras e indicaciones tienen un área de toque de 44×44 (`.chk`); la manija de las hojas también. Cada botón, campo y fila tocable tiene nombre para lectores de pantalla (p. ej. «Comprado: Agua», «Sacar Agua de la lista») y las filas que se tocan se pueden usar con teclado (`role=button`, Enter/Espacio). Las hojas reciben el foco al abrirse, se nombran con su título y devuelven el foco al cerrarse; las etiquetas de los formularios quedan asociadas a su campo. Nuevo «Tamaño de letra: Normal / Grande» en ⚙ Ajustes → Apariencia (`cm_big`, se aplica antes de pintar). Contraste AA verificado en más pares (etiquetas sobre arcilla, globito rojo, botón de Dani, avatares) en claro y oscuro.
- Deshacer (ítem 17): los avisos de anotar, comprar, «Compré todo», pedido habitual, sacar de la lista, tareas hechas, ciclos completos, mochila, indicaciones hechas/borradas/limpiadas y borrados de productos, tareas y controles traen «Deshacer» durante 6,5 s. Restaura el estado anterior (también en la nube) y saca el movimiento de «Últimos movimientos».
- Botón «+» flotante (ítem 18): en Hoy abre «¿Qué querés sumar?» (compra, tarea, control de salud, mensaje); en Compras anota un producto en el negocio elegido; en Casa crea una tarea; en Joaco carga un control de salud. No aparece en Mensajes ni en la vista de Daniela.
- Anillos de progreso (ítem 19): en Hoy, «Cómo va el día» con compras (compradas hoy / pendientes), tareas que se repiten (hechas hoy / que tocan) y mochila de Joaco; se animan al entrar a la pestaña y se pintan en verde al completarse.
- Textos (ítem 20): revisión de mensajes de error y estados para que suenen amables y sin reproches («Ese archivo no parece una copia de Carga Mental», «ya pasó el turno: cargá el nuevo», «No se pudo sincronizar por ahora»…); el estado de sincronización y el permiso de avisos ya no muestran palabras en inglés.
- Sin cambios en la estructura de datos (SCHEMA sigue en 1); una clave nueva de preferencias del teléfono (`cm_big`).
- Pruebas: datos de v1.3.0 intactos, auditoría de 44 px / nombres / teclado en todas las pestañas y hojas (claro, oscuro y letra grande), deshacer de cada acción, botón + por pestaña, anillos, foco de las hojas y letra grande en las 5 pestañas a 390 px.

## v1.3.0 — 2026-11-10
- Barra inferior (ítem 11): indicador tipo píldora que se desliza a la pestaña activa y globitos con la cantidad de pendientes por sección (Hoy: lo tuyo; Compras: productos en lista o vencidos; Casa: tareas que tocan o ciclos empezados; Joaco: mochila incompleta y controles por vencer; Mensajes: sin leer, con `cm_read`; Daniela: indicaciones pendientes). Lectores de pantalla leen «, N pendientes».
- Tilde animada y festejo (ítem 12): la tilde/etapa/fila recién marcada hace un salto con brillo; papelitos de confeti al completar un ciclo, la mochila, la lista de un negocio («Compré todo» o el último producto) y todas las indicaciones de Daniela. Respeta «reducir movimiento» del teléfono.
- Vibración corta (ítem 13): 15 ms al marcar, patrón corto al festejar; se apaga en ⚙ Ajustes → Apariencia (`cm_vib`).
- Hojas modales (ítem 14): entran deslizando, tienen manija arriba y se cierran tirando hacia abajo (si están arriba de todo) o con Escape; no se arrastra desde campos de texto.
- Estados vacíos ilustrados (ítem 15) en Te toca, Últimos movimientos, cada negocio, tareas que se repiten, indicaciones y comidas de Daniela, salud de Joaco y mensajes.
- Sin cambios en la estructura de datos (SCHEMA sigue en 1); solo dos claves nuevas de preferencias del teléfono.
- Pruebas: globitos, indicador, mensajes sin leer, confeti, vibración, cerrar la hoja deslizando (toques reales por CDP), estados vacíos y migración desde v1.2.0.

## v1.2.0 — 2026-11-09
- Sistema de diseño (ítem 6): tokens de color en tono arcilla, espacios (`--s1…--s6`), radios (`--r1…--r4`) y sombras (`--sh1`, `--sh2`); ya no quedan colores sueltos en la interfaz.
- Tipografía (ítem 7): pila del sistema (Roboto en Android), escala `--fs-xs…--fs-2xl`, pesos y títulos con jerarquía; números tabulares en contadores.
- Íconos SVG propios (ítem 8) en la barra inferior, el botón de ajustes y los títulos de cada sección (los íconos de negocios y tareas siguen siendo los que eligió la familia).
- Avatares (ítem 9): círculo con inicial y color por persona (G, D, Da, J, Ab; «Ambos» = G+D superpuestos) en Hoy, Compras, Casa, la semana de Joaco, mensajes y ajustes.
- Modo oscuro (ítem 10): automático según el teléfono y manual en ⚙ Ajustes → Apariencia; se aplica antes de pintar (sin parpadeo) y cambia el color de la barra del teléfono.
- Pruebas: contraste AA (4.5:1) de los pares de colores principales en claro y oscuro, íconos, avatares y tema manual.

## v1.1.0 — 2026-11-09
- Pantalla «Novedades y progreso» (ítem 1): versión, cambios de cada día y barra X/100; se abre sola la primera vez que se entra a una versión nueva. Acceso desde Hoy, Ajustes y la vista de Daniela.
- Pruebas automáticas ampliadas (ítem 2): usuario nuevo, compras, etapas, tareas que se repiten, indicaciones, mochila, mensajes, ajustes, atajos, vista de Daniela, migración, importación, errores de consola y ancho de 390 px.
- Migraciones de datos versionadas (ítem 3): `SCHEMA` + `MIGRATIONS`; antes de migrar se guarda copia en `cm_backup_v{n}`; también se migran las copias importadas y se completan campos al bajar de la nube.
- Botón «Instalar app» con `beforeinstallprompt` y guía para Android (ítem 4).
- Accesos directos del ícono (ítem 5): «Anotar compra», «Mensajes» y «Hoy» (`?go=…`); el service worker sirve la página guardada aunque la dirección tenga `?go=`.

## v1.0.0 — 2026-11-09
- Primera versión publicada: compras por negocio con alertas, tareas por etapas, semana de Joaco según las guardias, mochila, salud, indicaciones para Daniela y mensajes.
- Portada e ícono con el camión de la carga mental.
- Plan de 100 mejoras en BACKLOG.md.
