# Carga Mental: plan de 100 mejoras

Se hacen **en este orden**. Cada mañana la tarea programada toma las siguientes sin tildar, las implementa y las tilda con la fecha y la versión.
Formato al terminar: `- [x] 12. Texto… — ✔ 2026-11-10 (v1.3.0)`.
Las marcadas 🔑 necesitan algo de Gonzalo (una cuenta, una clave, un dato). En ese caso se deja todo preparado, se anota qué falta y se sigue con la próxima.

## Base y visibilidad del progreso
- [x] 1. Pantalla "Novedades y progreso": versión, cambios de cada día y barra X/100. Se abre sola la primera vez que se entra a una versión nueva. — ✔ 2026-11-09 (v1.1.0)
- [x] 2. Pruebas automáticas ampliadas (tests/smoke.py): cada flujo principal, migración de datos y cero errores de consola. — ✔ 2026-11-09 (v1.1.0)
- [x] 3. Migraciones de datos versionadas: los datos guardados nunca se pierden al actualizar. — ✔ 2026-11-09 (v1.1.0)
- [x] 4. Botón "Instalar app" (beforeinstallprompt) y guía de instalación para Android. — ✔ 2026-11-09 (v1.1.0)
- [x] 5. Accesos directos del ícono (shortcuts del manifest): "Anotar compra", "Mensajes", "Hoy". — ✔ 2026-11-09 (v1.1.0)

## Estética
- [x] 6. Sistema de diseño: tokens de color, espacios, radios y sombras en tono arcilla, coherentes con el logo. — ✔ 2026-11-09 (v1.2.0)
- [x] 7. Tipografía más cuidada (pila de fuentes del sistema bien elegida, pesos y escala) y jerarquía clara de títulos. — ✔ 2026-11-09 (v1.2.0)
- [x] 8. Íconos SVG propios en la barra inferior y en las secciones, en lugar de emojis. — ✔ 2026-11-09 (v1.2.0)
- [x] 9. Avatares redondos con inicial y color por persona, en lugar de pastillas de texto. — ✔ 2026-11-09 (v1.2.0)
- [x] 10. Modo oscuro automático (según el sistema) y manual. — ✔ 2026-11-09 (v1.2.0)
- [x] 11. Barra inferior con indicador activo animado y globitos con cantidad de pendientes. — ✔ 2026-11-10 (v1.3.0)
- [x] 12. Animación de tilde al marcar y festejo sutil (confeti) al completar un ciclo o una lista. — ✔ 2026-11-10 (v1.3.0)
- [x] 13. Vibración corta al completar algo (navigator.vibrate). — ✔ 2026-11-10 (v1.3.0)
- [x] 14. Hojas modales que se cierran deslizando hacia abajo. — ✔ 2026-11-10 (v1.3.0)
- [x] 15. Estados vacíos ilustrados y amables en cada sección. — ✔ 2026-11-10 (v1.3.0)
- [x] 16. Accesibilidad: contraste AA, áreas táctiles de 44 px, etiquetas ARIA y tamaño de letra grande opcional. — ✔ 2026-11-10 (v1.4.0)
- [x] 17. Avisos (toasts) con botón "Deshacer". — ✔ 2026-11-10 (v1.4.0)
- [x] 18. Botón flotante "+" contextual por pestaña. — ✔ 2026-11-10 (v1.4.0)
- [x] 19. Indicadores de progreso circulares (mochila, compras del día, tareas). — ✔ 2026-11-10 (v1.4.0)
- [x] 20. Revisión de todos los textos: tono rioplatense amable, sin reproches, claro para Daniela. — ✔ 2026-11-10 (v1.4.0)

## Compras
- [x] 21. Cantidad y unidad por producto (ej.: 2 docenas, 6 L, 1 kg). — ✔ 2026-11-11 (v1.5.0)
- [x] 22. Categorías dentro de cada negocio (bebidas, limpieza, papeles, almacén). — ✔ 2026-11-11 (v1.5.0)
- [x] 23. Buscador de productos con alta rápida si no existe. — ✔ 2026-11-11 (v1.5.0)
- [x] 24. Anotar compras por voz (reconocimiento de voz del navegador). — ✔ 2026-11-11 (v1.5.0)
- [x] 25. Historial de compras por producto (quién, cuándo). — ✔ 2026-11-11 (v1.5.0)
- [x] 26. Frecuencia aprendida: "cada X días" se ajusta solo con el promedio real. — ✔ 2026-11-12 (v1.6.0)
- [x] 27. Aviso anticipado: "se acaba en 2 días". — ✔ 2026-11-13 (v1.7.0)
- [x] 28. Modo "estoy en el negocio": letra grande, solo pendientes, tachado al tocar. — ✔ 2026-11-14 (v1.8.0)
- [x] 29. Precio del último pedido y total estimado de cada lista. — ✔ 2026-11-15 (v1.10.0)
- [x] 30. Resumen de gasto mensual por negocio. — ✔ 2026-11-16 (v1.11.0)
- [x] 31. Plantillas de pedido (súper semanal, MercadoLibre mensual, Berardi quincenal). — ✔ 2026-11-17 (v1.12.0)
- [x] 32. Links directos a la web de Berardi, a MercadoLibre (yerba) y al súper. — ✔ 2026-11-16 (v1.12.1) · Falta que Gonzalo cargue desde la app el enlace de Berardi y del súper (MercadoLibre ya viene).
- [x] 33. Día fijo de pedido por negocio con recordatorio (ej.: súper los domingos). — ✔ 2026-11-17 (v1.13.0) · El recordatorio se ve dentro de la app (Hoy); con la app cerrada depende de los ítems 91/92.
- [x] 34. "Lo traigo yo": asignar quién compra un ítem puntual. — ✔ 2026-11-18 (v1.14.0)
- [x] 35. "No había": nota y reintento en otro negocio. — ✔ 2026-11-19 (v1.15.0)
- [x] 36. Lista de ideas y antojos no urgentes. — ✔ 2026-11-20 (v1.16.0)
- [x] 37. Rotación de snacks de Joaco para variar en la semana. — ✔ 2026-11-20 (v1.17.0)
- [x] 38. Compartir con el menú nativo (Web Share) y copiar como texto, además de WhatsApp. — ✔ 2026-11-21 (v1.18.0)
- [x] 39. Marca o variedad preferida por producto (y foto opcional). — ✔ 2026-11-22 (v1.19.0)
- [x] 40. Huevos de gallinas alimentadas a maíz y productos del naturista con nota de calidad y dónde comprarlos. — ✔ 2026-11-23 (v1.21.0)

## Tareas del hogar
- [x] 41. Estado del lavavajillas visible en Hoy ("limpio, falta guardar" / "cargando"). — ✔ 2026-11-24 (v1.22.0)
- [x] 42. Ropa: varias cargas a la vez. — ✔ 2026-11-26 (v1.23.0)
- [x] 43. Ropa de Joaco aparte (uniforme y ropa de educación física lista para el día). — ✔ 2026-11-27 (v1.24.0)
- [x] 44. Tareas recurrentes en días específicos (lun-mié-vie). — ✔ 2026-11-27 (v1.26.0)
- [x] 45. Tareas de una sola vez con fecha límite. — ✔ 2026-11-27 (v1.27.0)
- [x] 46. Subtareas dentro de una tarea. — ✔ 2026-11-27 (v1.29.0)
- [x] 47. Posponer una tarea (mañana / en 3 días). — ✔ 2026-11-27 (v1.30.0)
- [x] 48. Rotación automática de responsables (semanas alternas). — ✔ 2026-11-27 (v1.31.0)
- [x] 49. Reasignación por guardia: si Gonzalo está de guardia, la tarea pasa a Dani con aviso y se compensa otro día. — ✔ 2026-11-27 (v1.32.0) · Regla usada: lunes, viernes y martes de noche; el jueves de noche no cuenta (a revisar por Gonzalo).
- [x] 50. "Pedile al otro": mandar una tarea con un mensaje. — ✔ 2026-11-28 (v1.34.0)
- [x] 51. Limonero con calendario estacional (riego verano/invierno, fertilización, poda). — ✔ 2026-11-30 (v1.35.0) · Calendario general para Buenos Aires, pendiente de revisión de Gonzalo.
- [x] 52. Mantenimiento de la casa (filtro del lavavajillas, sarro, aire acondicionado, matafuego). — ✔ 2026-12-01 (v1.36.0) · Plazos sugeridos pendientes de revisión de Gonzalo.
- [x] 53. Vencimientos (seguros, servicios, cuota del colegio) como recordatorios. — ✔ 2026-12-02 (v1.37.0) · Sin fechas precargadas: Gonzalo carga las suyas.
- [x] 54. Rutina nocturna de orden de 10 minutos con checklist. — ✔ 2026-12-03 (v1.38.0) · Pasos y minutos sugeridos, pendientes de revisión de Gonzalo.
- [x] 55. Historial por tarea (quién la hizo y cuándo). — ✔ 2026-12-04 (v1.39.0)
- [x] 56. Visita de Daniela: plantilla de indicaciones que se repiten y registro de qué cocinó. — ✔ 2026-12-07 (v1.40.0) · Sin fijas precargadas: Gonzalo y Dani cargan las suyas.

## Joaco
- [x] 57. Horario escolar por día (materias, educación física). — ✔ 2026-12-08 (v1.42.0) · Sin materias precargadas: Gonzalo y Dani cargan el horario real.
- [x] 58. Mochila según el día: ítems fijos más los del horario. — ✔ 2026-12-09 (v1.43.0) · Hasta las 15 h es la mochila de hoy; después, la del próximo día de clase.
- [x] 59. Ropa para mañana según el pronóstico (Open-Meteo, sin clave). — ✔ 2026-12-10 (v1.45.0) · Umbrales de abrigo generales, pendientes de revisión de Gonzalo.
- [x] 60. Agenda escolar: actos, reuniones, salidas, pagos. — ✔ 2026-12-12 (v1.47.0) · Sin fechas precargadas: Gonzalo y Dani cargan las reales.
- [x] 61. Cumpleaños de compañeros con recordatorio de regalo. — ✔ 2026-12-13 (v1.48.0) · Sin cumpleaños precargados; aviso desde 7 días antes (criterio a revisar por Gonzalo).
- [x] 62. Actividades extraescolares con quién lleva y quién busca. — ✔ 2026-12-14 (v1.49.0) · Sin actividades precargadas: Gonzalo y Dani cargan las reales; el aviso de disponibilidad usa las reglas de guardia/posgrado ya existentes.
- [x] 63. Ficha de Joaco: obra social, pediatra, alergias, contactos de emergencia. — ✔ 2026-12-15 (v1.50.0) · Sin datos precargados: Gonzalo y Dani cargan los reales.
- [x] 64. Vacunas según el calendario nacional argentino, con próximas dosis. — ✔ 2026-12-16 (v1.51.0) · Fuente: afiche oficial 2026 del Ministerio de Salud y Res. 339/2026; sin datos precargados; detalle pendiente de revisión de Gonzalo (ver CHANGELOG).
- [x] 65. Controles con historial (peso y talla opcionales). — ✔ 2026-12-17 (v1.52.0) · Sin datos precargados; la app no calcula percentiles (requeriría tablas oficiales de la OMS/Sociedad Argentina de Pediatría, a revisar por Gonzalo si las quiere).
- [x] 66. Contactos útiles: escuela, abuelos, pediatra, familias amigas. — ✔ 2026-12-18 (v1.53.0) · Sin contactos precargados: Gonzalo y Dani cargan los reales.
- [x] 67. Comunicados y deberes con "firmado" y "entregado". — ✔ 2026-12-19 (v1.54.0) · Sin datos precargados; se considera terminado al entregarlo (criterio a revisar por Gonzalo).
- [x] 68. Vista simple para los abuelos (lunes a la tarde). — ✔ 2026-12-20 (v1.55.0) · Perfil «Abuelos» de solo lectura; los teléfonos de Gonzalo y Dani aparecen si están cargados en ese celular (criterio a revisar por Gonzalo).

## Coordinación y pareja
- [x] 69. Calendario semanal de todos: guardias, posgrado, pádel, tenis, gimnasio y ejercicio de Dani. — ✔ 2026-12-21 (v1.56.0) · Tarjeta «La semana» en Hoy; gimnasio y ejercicio se cargan a mano (sin datos precargados).
- [x] 70. Guardias extra o cambios puntuales desde el calendario. — ✔ 2026-12-22 (v1.57.0) · Regla usada: una guardia extra (de cualquier turno) pasa a Dani las tareas marcadas para cubrir; a revisar por Gonzalo.
- [x] 71. Días de oficina de Dani elegibles rápido desde Hoy. — ✔ 2026-12-23 (v1.58.0)
- [x] 72. Exportar el calendario a Google Calendar (.ics). — ✔ 2026-12-24 (v1.59.0) · Se importa desde una computadora; lo que no tiene hora cargada sale como evento de todo el día (a revisar por Gonzalo).
- [x] 73. Resumen de la mañana: qué le toca hoy a cada uno. — ✔ 2026-12-25 (v1.60.0) · Se abre tocando (tarjeta en Hoy antes del mediodía); no llega solo como aviso con la app cerrada (ítems 91/92).
- [x] 74. Resumen del domingo: lo hecho, lo pendiente y lo que viene. — ✔ 2026-12-27 (v1.61.0) · La tarjeta aparece los domingos en Hoy (para Gonzalo y Dani); no llega sola como aviso con la app cerrada (ítems 91/92).
- [x] 75. "Domingo de 15 minutos": planificación semanal guiada juntos. — ✔ 2026-12-28 (v1.62.0) · Sábado y domingo planifica la semana que viene; minutos por paso orientativos (a revisar por Gonzalo).
- [x] 76. Mapa de carga mental (Fair Play): pensar, planificar y hacer, por área. — ✔ 2026-12-29 (v1.63.0) · Cada etapa arranca con quien figura a cargo en los acuerdos; a revisar por Gonzalo.
- [x] 77. Reparto visible sin competencia: cuántas áreas tiene cada uno. — ✔ 2026-12-30 (v1.64.0) · «Ambos» suma para los dos; sin ranking (criterios a revisar por Gonzalo).
- [x] 78. Comentarios en cada tarea o producto. — ✔ 2026-12-31 (v1.65.0) · Cada uno borra solo los suyos; no se ven en «Estoy en el negocio» (criterios a revisar por Gonzalo).
- [x] 79. Reacciones rápidas (👍 ❤️ gracias) a lo que hizo el otro. — ✔ 2027-01-01 (v1.66.0) · Una por persona y por cosa; sin conteos (criterios a revisar por Gonzalo).
- [x] 80. Muro de agradecimientos. — ✔ 2027-01-02 (v1.67.0) · Todos ven el muro; sin conteos ni ranking (criterios a revisar por Gonzalo).
- [ ] 81. Mensajes urgentes destacados.
- [ ] 82. Modo vacaciones o viaje que pausa recurrencias.
- [ ] 83. Acuerdos de la casa: notas fijadas.

## Comidas
- [ ] 84. Plan de comidas semanal (incluye lo que cocina Daniela).
- [ ] 85. Recetas favoritas con ingredientes y "agregar a la lista".
- [ ] 86. Viandas y snacks de Joaco por día.
- [ ] 87. Días de pescado conectados con el pedido de Berardi.

## Técnica y confiabilidad
- [ ] 88. Asistente de configuración de Firebase paso a paso dentro de la app.
- [ ] 89. Indicador de sincronización por ítem y reintentos.
- [ ] 90. Resolución de conflictos (último cambio gana, con historial).
- [ ] 91. 🔑 Notificaciones con la app cerrada (Firebase Cloud Messaging + Cloud Function). Dejar el código listo; activarlo requiere el plan Blaze.
- [ ] 92. Recordatorios locales programados donde el navegador lo permita.
- [ ] 93. Copia de seguridad automática semanal (descarga o nube).
- [ ] 94. Funciona sin conexión de punta a punta, con cola de cambios.
- [ ] 95. Rendimiento: render por sección, sin parpadeos, carga en menos de 1 s.
- [ ] 96. Perfiles editables (nombres, roles y colores) para usarla en otras familias.
- [ ] 97. Configuración inicial para una familia nueva (preparar la versión universal).
- [ ] 98. Idioma y textos centralizados (preparar la traducción).
- [ ] 99. Ayuda integrada: "¿cómo se usa?" por sección.
- [ ] 100. Revisión final: auditoría visual completa, Lighthouse PWA y pulido general.

## Pedidos sueltos de Gonzalo
- [x] 27/11 · v1.33.0: el logo (camión con el cerebro) en más lugares: portada animada, tarjeta «La carga de hoy» en Hoy, camión en la barra de progreso, pantallas vacías, ícono adaptable, imagen para compartir y guía de marca (marca.html).
- [x] 27/11 · v1.28.0: botones renovados (Hecho con tilde, agregar a todo el ancho, ✕ discreto, hojas con botones fijos) y estética más clara e intuitiva.
- [x] 27/11 · v1.25.0: ropa de la semana de Joaco (gimnasia o uniforme de calle por día, editable para el año que viene) y ropa de mañana en Hoy.
- [x] 22/11 · v1.20.0: casa en tareas diarias / orden de la casa (cocina y habitaciones) / otras; sin «Fertilizar el limonero»; turnos médicos como desplegable en Joaco con Fonoaudiología; calendario de feriados con su regla de guardias; estética renovada.
- [ ] Sumar los feriados trasladables y días no laborables de 2027 cuando salga la resolución oficial (fines de 2026). Revisado el 29/12 solo por buscador (prensa): los días no laborables turísticos de 2027 todavía no figuraban como publicados; volver a mirar el Boletín Oficial. Vuelto a revisar el 30/12 (solo buscador): sigue sin publicarse. Y el 31/12 (solo buscador): sin novedades.
