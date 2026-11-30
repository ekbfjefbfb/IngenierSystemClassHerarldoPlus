# JET, Contexto compartido del equipo

> Archivo generado automáticamente por JET. No lo edites a mano.
> Proyecto: **IngenierSystemClassHerarldoPlus**  Actualizado: `2026-11-30T17:37:46.389722773+00:00`

**Resumen:** 0 abiertas, 1 en curso, 1 bloqueadas, 27 completadas, 1 personas

## Reglas obligatorias para agentes de IA

1. Antes de tocar código, ejecuta `.team/bin/jet status` (o `jet status`) y lee tu bandeja local.
2. Trabaja únicamente en tareas asignadas a tu identidad local. Si no tienes tareas, pide instrucciones; no inventes trabajo.
3. Actúa como un compañero senior: entiende, planifica, verifica con pruebas y revisa tu diff. No declares terminado sin evidencia.
4. Respeta los archivos y ramas bloqueados por otras personas. Si necesitas uno, coordina primero.
5. Registra el avance con `jet log <ID> "nota"` y cierra con `jet done <ID> --note "..."`.
6. No edites `.team/state.json` ni este archivo manualmente. Usa siempre el CLI. JET sincroniza el estado automáticamente.
7. Antes de crear código o una rama, revisa las tareas completadas para no duplicar trabajo.
8. Asignación a colaboradores: Cuando crees tareas para tus compañeros, aparecen en el listado de ese colaborador. Tu bandeja personal (`jet status`) solo muestra tareas asignadas a ti; es normal que esté en 0 si creaste tareas para otros. No consideres esto un error.
9. Cero dudas al crear: Si recibes nombres o temas, crea las tareas de inmediato con `jet create --to ...`. No pidas confirmaciones previas.

## Tareas activas

### ekbfjefbfb

- **JET-84KQKG**  Desplegar backend público COAGRO con persistencia — `En curso`  rama `main`
  - Contexto: La verificación final documenta que GitHub Pages solo publica el frontend y que el backend ejecutable sigue sin URL pública verificada. No existe configuración de Render/Procfile/Dockerfile y SQLite sería efímero sin disco persistente. Objetivo: preparar despliegue de prototipo/server.py, configurar almacenamiento persistente o documentar claramente su límite, publicar una URL HTTPS y verificar /health, login con cu…
  - Prioridad: Alta
  - Último avance: ekbfjefbfb — Bloqueo: Falta una cuenta o servicio de hosting con permisos de despliegue y disco persistente. No hay URL pública de backend verificada ni configuración de despliegue; publicar requiere credenciales externas.
- **JET-TVD6WK**  Cerrar cumplimiento de entregables Moodle y Figma/Balsamiq — `Bloqueada`  rama `main`
  - Contexto: Documento fase 1 compacto de 12 páginas, ocho wireframes y URL estática GitHub Pages ya verificados. Falta crear y publicar el archivo de prototipo en Figma o Balsamiq, adjuntar evidencia y confirmar con el docente si acepta el prototipo web como sustituto. Bloqueo: no hay credenciales de esas plataformas en el entorno. El backend público con persistencia se registra por separado en JET-84KQKG.
  - Prioridad: Alta
  - Archivos sensibles: README.md, UNIVERSIDAD CRISTIANA EVANGÉLICA NUEVO MILENIO(1).docx, docs
  - Último avance: ekbfjefbfb — puedes en si mejorar

## Bloqueos de archivos y ramas

- **BLOQUEO** `README.md` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **BLOQUEO** `UNIVERSIDAD CRISTIANA EVANGÉLICA NUEVO MILENIO(1).docx` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **BLOQUEO** `docs` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **RAMA** `main` → JET-84KQKG (responsable ekbfjefbfb), JET-TVD6WK (responsable ekbfjefbfb)

## Completadas recientemente

- **JET-WHTDYL**  Unificar botones de menú y producción ready  completada por ekbfjefbfb  rama `main`  commit `d0e5d81`
  - Resultado: Resultado: botones de menú unificados, funcionales y sin estilo café raro; interfaz limpia y lista para producción en frontend. Pruebas: pytest 7/7, smoke Chromium 0 errores, node/py syntax OK, jet_verify passed, jet_audit sin hallazgos. Push main d0e5d81 y gh-pages 83d4d32; Pag…
- **JET-FKLSBR**  Consolidar fase 1, ocho wireframes y URL pública  completada por ekbfjefbfb  rama `main`  commit `1ecb40d`
  - Resultado: Resultado: fase 1 compacta de 12 páginas, ocho wireframes y URL pública estática consolidados. Evidencia: commit 1ecb40d; PDF y wireframes verificados visualmente; URL pública final verificada. Figma/Balsamiq sigue bloqueado en JET-TVD6WK.
- **JET-TUYHL3**  Añadir requirements.txt para build de Python  completada por ekbfjefbfb  rama `main`  commit `ab74c02`
  - Resultado: Resultado: requirements.txt añadido para compatibilidad con el build de Python. Evidencia: commit ab74c02. No implica que el despliegue público ya esté terminado.
- **JET-B2LVN2**  Configurar backend para red y PORT de Render  completada por ekbfjefbfb  rama `main`  commit `22c1dd7`
  - Resultado: Resultado: backend preparado para entorno de hosting con PORT inyectada y escucha en todas las interfaces. Evidencia: commit 22c1dd7; health y API local verificados. El despliegue público persistente sigue en JET-84KQKG.
- **JET-TTJABZ**  Construir prototipo inicial COAGRO POS  completada por ekbfjefbfb  rama `main`  commit `7a5be32`
  - Resultado: Resultado: prototipo inicial de COAGRO POS construido con frontend HTML/CSS/JavaScript, backend Python/SQLite y documentación. Evidencia: commit 7a5be32 y evolución posterior del prototipo hasta main 86d39e3.
- **JET-9DQWPF**  Publicar acceso demo en GitHub  completada por ekbfjefbfb  rama `main`  commit `86d39e3`
  - Resultado: Resultado: prototipo final publicado y verificado en https://ekbfjefbfb.github.io/IngenierSystemClassHerarldoPlus/. GitHub Pages build 99b89ba completado; index, app.js?v=7 y sw v8 responden 200 con el contenido correcto. Push main 86d39e3 y gh-pages 99b89ba; working tree limpio.
- **JET-TE3NR9**  Dar acabado premium al sidebar  completada por ekbfjefbfb  rama `main`  commit `86d39e3`
  - Resultado: Resultado: sidebar con acabado premium, nítido y minimalista; cierre interno y microinteracciones funcionales. Pruebas: smoke 0 errores, menú móvil 390, botón interno, toggle, navegación y service worker v8 OK; sintaxis y diff check OK. Push main 86d39e3 y gh-pages 99b89ba compl…
- **JET-X7828Z**  Pulir sidebar y usar menú de usuario  completada por ekbfjefbfb  rama `main`  commit `2bb79df`
  - Resultado: Resultado: sidebar más claro y ordenado, tipo de usuario en menú desplegable y sin desenfoque. Pruebas: cinco roles con menú OK, smoke 0 errores, menú lateral móvil OK, filtros de blur none, service worker v7 OK, sintaxis y diff check OK. Push main 2bb79df y gh-pages 6c9e291 com…
- **JET-KDA64N**  Corregir menú lateral móvil y capas UI  completada por ekbfjefbfb  rama `main`  commit `a9239bd`
  - Resultado: Resultado: menú lateral móvil abre y cierra correctamente; el scrim ya no tapa el sidebar; cierre por botón, outside, navegación y Escape. Pruebas: 390 px con capas 60/50/70, toggle y navegación OK; smoke 0 errores; service worker v6 OK; sintaxis y diff check OK. Push main a9239…
- **JET-LV4DP3**  Corregir cierre de sesión vertical y limpiar UI  completada por ekbfjefbfb  rama `main`  commit `f286e7d`
  - Resultado: Resultado: cierre de sesión vertical, ancho y funcional para los cinco roles; interfaz simplificada sin puntos ni avisos estáticos innecesarios. Pruebas: logout 1001-1005 OK, token eliminado, smoke permanente 0 errores, móvil 390 sin overflow, service worker v5 OK, sintaxis y di…
- **JET-A4XUAY**  Corregir ingreso visible por roles y caché  completada por ekbfjefbfb  rama `main`  commit `01ae5d1`
  - Resultado: Resultado: ingreso por roles visible y funcional, con cache-busting de app.js y service worker v4. Pruebas: cinco roles acceden a su pantalla/espera de apertura correspondiente, botón habilitado, smoke 0 errores, caché v4 OK, sintaxis y diff check OK. Push main 01ae5d1 y gh-page…
- **JET-JQQ8QP**  Revalidar prototipo real contra rúbrica oficial  completada por ekbfjefbfb  rama `main`  commit `fffeeb5`
  - Resultado: Resultado: prototipo real revalidado y corregido contra la rúbrica oficial. Login por tipo de usuario, historial de compras persistente, pagos combinados completos, dashboard con rentabilidad real por cliente, seguridad de bitácora y manual breve. Pruebas: API+Chromium independi…
- **JET-WZTXPV**  Acceso demo sin PIN obligatorio  completada por ekbfjefbfb  rama `main`  commit `8c2f40d`
  - Resultado: Resultado: cualquier PIN o clave abre la demo; el número de empleado selecciona rol y desconocido entra como cajero. COAGRO_DEMO_OPEN=0 conserva validación estricta. Cambios: backend, login UI, documentación, smoke y caché offline v2. Pruebas: API abierta 1001/cualquier-clave, 9…
- **JET-Z6FQ76**  Acceso rápido con número de empleado y PIN 1234  completada por ekbfjefbfb  rama `main`  commit `f15cc76`
  - Resultado: Completado. Login con número de empleado y PIN de 4 dígitos; PIN demo 1234 protegido con PBKDF2. Códigos 1001 cajero, 1002 vendedor, 1003 créditos, 1004 gerente, 1005 admin. API acepta employee_code/pin y conserva compatibilidad legacy. UI, ayuda y documentación actualizadas. Pr…
- **JET-6T377W**  Verificación final de cumplimiento de la consigna  completada por ekbfjefbfb  rama `main`  commit `815eeaf`
  - Resultado: Verificación completada. 14/14 RF, 8/8 RNF, 6/6 módulos y 7/7 tablas. Documento fase 1 de 12 páginas, 8 wireframes, guía de 23 páginas y URL pública verificada. Cinco suites con 0 errores; API, ACID, idempotencia, promociones, crédito, cobranza, dashboard, comisiones, PWA/offlin…

## Conversación reciente

- `2026-11-30T17:37:27.156663519+00:00`  **ekbfjefbfb**  [UI/UX] Botones de abrir y cerrar del sidebar unificados: misma superficie, borde, color, tamaño y hover; se eliminaron puntos y guías decorativas.
- `2026-11-30T17:37:27.221418681+00:00`  **ekbfjefbfb**  [QA] Verificación real: pytest 7/7, smoke Chromium 0 errores, jet_verify compile/test en verde y jet_audit sin hallazgos.
- `2026-11-30T17:37:27.268800686+00:00`  **ekbfjefbfb**  [Publicación] Commit d0e5d81 en main y gh-pages 83d4d32; frontend listo para defensa con backend local en localhost.

## Últimos eventos

- `2026-11-25T21:30:27+00:00`  **GIT**  ekbfjefbfb  0a7b8e69: COAGRO POS: prototipo UI/UX con backend SQLite y documentacion del proyecto
- `2026-11-25T21:30:27+00:00`  **GIT**  ekbfjefbfb  7a5be329: COAGRO POS: prototipo UI/UX con backend SQLite y documentacion del proyecto
- `2026-11-25T21:34:49+00:00`  **GIT**  ekbfjefbfb  22c1dd72: Backend compatible con Render: usar PORT y escuchar en 0.0.0.0
- `2026-11-25T21:34:49+00:00`  **GIT**  ekbfjefbfb  c0b27319: Backend compatible con Render: usar PORT y escuchar en 0.0.0.0
- `2026-11-25T21:35:25+00:00`  **GIT**  ekbfjefbfb  4a088839: Añadir requirements.txt vacío para build de Python en Render
- `2026-11-25T21:35:25+00:00`  **GIT**  ekbfjefbfb  ab74c02d: Añadir requirements.txt vacío para build de Python en Render
- `2026-11-25T22:10:34.589741515+00:00`  **EQUIPO**  ekbfjefbfb  ekbfjefbfb se unió al espacio de equipo
- `2026-11-25T22:12:50.535074202+00:00`  **TAREA CREADA**  ekbfjefbfb  JET-3R9S92  creó «Reducir fatiga visual y validar apertura/cierre con mouse» para ekbfjefbfb
- `2026-11-25T22:13:05.786771770+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-3R9S92  tomó «Reducir fatiga visual y validar apertura/cierre con mouse» y comenzó a trabajar
- `2026-11-25T22:16:40.111817130+00:00`  **AVANCE**  ekbfjefbfb  JET-3R9S92  avanzó «Reducir fatiga visual y validar apertura/cierre con mouse»: Paleta cambiada a marfil/carbón/cobre sin azul ni verde. Login separado del shell. Añadido cierre de turno desde la barra superior. Reducida la competencia visual: total y…
- `2026-11-25T22:31:06+00:00`  **RAMA**  ekbfjefbfb  rama main (5a716f31)
- `2026-11-25T22:31:06+00:00`  **RAMA**  ekbfjefbfb  rama origin/main (5a716f31)
- `2026-11-25T22:31:06+00:00`  **GIT**  ekbfjefbfb  5a716f31: UI marfil-carbon-cobre, login independiente y cierre de turno directo
- `2026-11-25T22:31:06+00:00`  **GIT**  ekbfjefbfb  f2444dd0: UI marfil-carbon-cobre, login independiente y cierre de turno directo
- `2026-11-25T22:31:24.651628669+00:00`  **AVANCE**  ekbfjefbfb  JET-3R9S92  avanzó «Reducir fatiga visual y validar apertura/cierre con mouse»: Validación completa: 4 suites en Chromium con 0 errores de consola; /health responde 200 con cabeceras de seguridad; ciclo mouse login→abrir→cerrar→login OK; SQLite verifi…
- `2026-11-25T22:31:41.101661823+00:00`  **COMPLETADA**  ekbfjefbfb  JET-3R9S92  completó «Reducir fatiga visual y validar apertura/cierre con mouse», rama main, commit 5a716f3
- `2026-11-25T22:38:50.060926917+00:00`  **TAREA CREADA**  ekbfjefbfb  JET-WP7RDV  creó «Pulido final de producción y accesibilidad» para ekbfjefbfb
- `2026-11-25T22:39:02.071687228+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-WP7RDV  tomó «Pulido final de producción y accesibilidad» y comenzó a trabajar
- `2026-11-25T22:45:23+00:00`  **GIT**  ekbfjefbfb  3f413b56: Pulido final: favicon, ARIA, timeout API y cabeceras de seguridad
- `2026-11-25T22:45:23+00:00`  **GIT**  ekbfjefbfb  53bc88b9: Pulido final: favicon, ARIA, timeout API y cabeceras de seguridad
- `2026-11-25T22:45:38.578654909+00:00`  **AVANCE**  ekbfjefbfb  JET-WP7RDV  avanzó «Pulido final de producción y accesibilidad»: Pulido final aplicado y validado: favicon, meta theme-color y descripción, aria-current/aria-live/aria-label, login bloqueado durante arranque, API con AbortController y timeout de 5 s, …
- `2026-11-25T22:45:52.331844535+00:00`  **COMPLETADA**  ekbfjefbfb  JET-WP7RDV  completó «Pulido final de producción y accesibilidad», rama main, commit 53bc88b
- `2026-11-25T23:03:22.901699644+00:00`  **TAREA CREADA**  ekbfjefbfb  JET-LPSNR9  creó «Aligerar rendimiento y densidad visual de la interfaz» para ekbfjefbfb
- `2026-11-25T23:03:43.828755925+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-LPSNR9  tomó «Aligerar rendimiento y densidad visual de la interfaz» y comenzó a trabajar
- `2026-11-25T23:18:13+00:00`  **GIT**  ekbfjefbfb  dd8acec1: Aligerar UI: catalogo progresivo, busqueda fluida y dashboard cacheado

## Equipo

- ekbfjefbfb  id `ekbfjefbfb`  rol **Jefe**  última señal `2026-11-30T15:50:25.469093095+00:00`

## CLI JET

```bash
.team/bin/team status --json        # mi bandeja + bloqueos del equipo
.team/bin/team list --all --json    # todas las tareas y estado
.team/bin/team create --to "Nombre" --title "..." --context "..." --branch "feat/..." --files "a,b"
.team/bin/team take JET-XXXX        # empezar una tarea asignada a mí
.team/bin/team log JET-XXXX "avance"
.team/bin/team done JET-XXXX --note "resultado" --pr "https://..."
.team/bin/team sync                  # forzar sincronización con GitHub
```

_La sincronización de JET usa una rama dedicada `team-sync`; la rama de trabajo nunca se modifica._
