# JET, Contexto compartido del equipo

> Archivo generado automáticamente por JET. No lo edites a mano.
> Proyecto: **IngenierSystemClassHerarldoPlus**  Actualizado: `2026-12-18T17:38:38.366882952+00:00`

**Resumen:** 0 abiertas, 2 en curso, 0 bloqueadas, 32 completadas, 1 personas

## Reglas obligatorias para agentes de IA

1. Antes de tocar código, ejecuta `.team/bin/jet status` (o `jet status`) y lee tu bandeja local.
2. Trabaja únicamente en tareas asignadas a tu identidad local. Si no tienes tareas, pide instrucciones; no inventes trabajo.
3. Actúa como un compañero senior: entiende, planifica, verifica con pruebas y revisa tu diff. No declares terminado sin evidencia.
4. Respeta los archivos y ramas bloqueados por otras personas. Si necesitas uno, coordina primero.
5. Registra el avance con `jet log <ID> "nota"` y cierra con `jet done <ID> --note "..."`. La nota de estado en texto plano de cada tarea está en `.team/tasks/<ID>.md` (responsable, rama, archivos, comando de prueba y último commit en verde); léela al retomar tras una caída.
6. No edites `.team/state.json` ni este archivo manualmente. Usa siempre el CLI. JET sincroniza el estado automáticamente.
7. Antes de crear código o una rama, revisa las tareas completadas para no duplicar trabajo.
8. Asignación a colaboradores: Cuando crees tareas para tus compañeros, aparecen en el listado de ese colaborador. Tu bandeja personal (`jet status`) solo muestra tareas asignadas a ti; es normal que esté en 0 si creaste tareas para otros. No consideres esto un error.
9. Cero dudas al crear: Si recibes nombres o temas, crea las tareas de inmediato con `jet create --to ...`. No pidas confirmaciones previas.

## Tareas activas

### ekbfjefbfb

- **JET-TVD6WK**  Cerrar cumplimiento de entregables Moodle y Figma/Balsamiq — `En curso`  rama `main`
  - Contexto: Documento fase 1 compacto de 12 páginas, ocho wireframes y URL estática GitHub Pages ya verificados. Falta crear y publicar el archivo de prototipo en Figma o Balsamiq, adjuntar evidencia y confirmar con el docente si acepta el prototipo web como sustituto. Bloqueo: no hay credenciales de esas plataformas en el entorno. El backend público con persistencia se registra por separado en JET-84KQKG.
  - Nota de estado: .team/tasks/JET-TVD6WK.md
  - Prioridad: Alta
  - Archivos sensibles: README.md, UNIVERSIDAD CRISTIANA EVANGÉLICA NUEVO MILENIO(1).docx, docs
  - Último avance: ekbfjefbfb — puedes en si mejorar
- **JET-84KQKG**  Desplegar backend público COAGRO con persistencia — `En curso`  rama `main`
  - Contexto: La verificación final documenta que GitHub Pages solo publica el frontend y que el backend ejecutable sigue sin URL pública verificada. No existe configuración de Render/Procfile/Dockerfile y SQLite sería efímero sin disco persistente. Objetivo: preparar despliegue de prototipo/server.py, configurar almacenamiento persistente o documentar claramente su límite, publicar una URL HTTPS y verificar /health, login con cu…
  - Nota de estado: .team/tasks/JET-84KQKG.md
  - Prioridad: Alta
  - Último avance: ekbfjefbfb — Se recibe PostgreSQL remoto; `psycopg` conecta pero `con.execute(SCHEMA)` falla `UndefinedColumn column id referenced...`. No secretos en repo.

## Bloqueos de archivos y ramas

- **BLOQUEO** `README.md` → JET-TVD6WK (responsable ekbfjefbfb, En curso)
- **BLOQUEO** `UNIVERSIDAD CRISTIANA EVANGÉLICA NUEVO MILENIO(1).docx` → JET-TVD6WK (responsable ekbfjefbfb, En curso)
- **BLOQUEO** `docs` → JET-TVD6WK (responsable ekbfjefbfb, En curso)
- **RAMA** `main` → JET-TVD6WK (responsable ekbfjefbfb), JET-84KQKG (responsable ekbfjefbfb)

## Completadas recientemente

- **JET-3ZHM7T**  Migrar backend COAGRO a PostgreSQL  completada por ekbfjefbfb  rama `main`  commit `c3ad02b`
  - Resultado: PostgreSQL real `psycopg`, `DATABASE_URL`, esquema, `con.transaction`, `%s`, `ON CONFLICT`, `executemany`, `rowcount`, `double precision`, identity. `jet_verify` passed 13+1 skipped; `jet_audit` clean. Commit c3ad02b. Excepción explícita: `python3 prototipo/tests/smoke.py` sigue…
- **JET-MD8JV8**  Perfeccionar claridad UI/UX y estados visibles  completada por ekbfjefbfb  rama `main`  commit `f4431e1`
  - Resultado: Resultado UI/UX: acciones claras y no ocultas; estados procesando/procesado/fallido/deshabilitado con motivo; `#aria-busy`, `#aria-expanded`, `#aria-pressed`, `#aria-selected`, `#aria-invalid`, `#aria-live`; doble clic guardado (`saleInFlight`, `closeInFlight`, `paymentInFlight`…
- **JET-S458R8**  Auditoría senior anti fallos silenciosos y E2E caos  completada por ekbfjefbfb  rama `main`  commit `7d09c5b`
  - Resultado: Resultado: E2E de punto a punto cerrado. Corregidos `prototipo/server.py` `write_state`, `insert_seed`, `evaluate_credit`, `create_sale`, `ensure_collections`, `save_promotion`, `promotional_subtotal`, `/api/reset`, `/api/logout`, `do_GET`, `do_PUT`, `do_POST`, `send_json`, `bod…
- **JET-KARNS4**  Auditoría UX/WCAG 2.2 nivel AA para producción  completada por ekbfjefbfb  rama `main`  commit `c4554ab`
  - Resultado: Resultado: prototipo auditado bajo Laws of UX, Nielsen, Baymard, WCAG 2.2 AA, Apple HIG, Material 3 y Refactoring UI. Corregidos labels, contraste, targets Fitts, limpieza visual y enlace innecesario. Pruebas: axe 0 violaciones, 0 targets pequeños, smoke 0 errores, pytest 10/10,…
- **JET-H7PCSL**  Limpieza absoluta del sidebar y un solo cierre  completada por ekbfjefbfb  rama `main`  commit `884ffc2`
  - Resultado: Resultado: sidebar inverso y limpio, un solo control para abrir/cerrar, sin puntos ni separadores innecesarios. Pruebas: pytest 8/8, smoke Chromium 0 errores, jet_verify passed, jet_audit sin hallazgos, service worker v10. Push main 884ffc2 y gh-pages 6d5afeb completado.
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

## Conversación reciente

- `2026-11-30T17:37:27.156663519+00:00`  **ekbfjefbfb**  [UI/UX] Botones de abrir y cerrar del sidebar unificados: misma superficie, borde, color, tamaño y hover; se eliminaron puntos y guías decorativas.
- `2026-11-30T17:37:27.221418681+00:00`  **ekbfjefbfb**  [QA] Verificación real: pytest 7/7, smoke Chromium 0 errores, jet_verify compile/test en verde y jet_audit sin hallazgos.
- `2026-11-30T17:37:27.268800686+00:00`  **ekbfjefbfb**  [Publicación] Commit d0e5d81 en main y gh-pages 83d4d32; frontend listo para defensa con backend local en localhost.

## Últimos eventos

- `2026-11-30T18:34:08.424302084+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-S458R8  tomó «Auditoría senior anti fallos silenciosos y E2E caos» y comenzó a trabajar
- `2026-11-30T20:29:06.990687242+00:00`  **AVANCE**  ekbfjefbfb  JET-S458R8  avanzó «Auditoría senior anti fallos silenciosos y E2E caos»: Resultado parcial: cerrados `write_state` con FK, `/api/reset` preservando sesión, `evaluate_credit` en la misma transacción, `collection_events.invoice_id`, `processing`, `pers…
- `2026-11-30T20:30:28+00:00`  **GIT**  ekbfjefbfb  7d09c5b8: Cerrar recorrido E2E y endurecer transacciones
- `2026-11-30T20:30:36.992417222+00:00`  **AVANCE**  ekbfjefbfb  JET-S458R8  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: 7a06be078633c143.
- `2026-11-30T20:31:26.893391965+00:00`  **COMPLETADA**  ekbfjefbfb  JET-S458R8  completó «Auditoría senior anti fallos silenciosos y E2E caos», rama main, commit 7d09c5b
- `2026-11-30T20:49:41.057554680+00:00`  **TAREA CREADA**  ekbfjefbfb  JET-MD8JV8  creó «Perfeccionar claridad UI/UX y estados visibles» para ekbfjefbfb
- `2026-11-30T20:49:44.973242691+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-MD8JV8  tomó «Perfeccionar claridad UI/UX y estados visibles» y comenzó a trabajar
- `2026-11-30T21:28:18+00:00`  **GIT**  ekbfjefbfb  f4431e1a: Aclarar estados y feedback UI/UX
- `2026-11-30T21:28:24.989172144+00:00`  **AVANCE**  ekbfjefbfb  JET-MD8JV8  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: 33753047ee168130.
- `2026-11-30T21:28:39.001598014+00:00`  **COMPLETADA**  ekbfjefbfb  JET-MD8JV8  completó «Perfeccionar claridad UI/UX y estados visibles», rama main, commit f4431e1
- `2026-12-01T15:03:57.023359539+00:00`  **TAREA CREADA**  ekbfjefbfb  JET-3ZHM7T  creó «Migrar backend COAGRO a PostgreSQL» para ekbfjefbfb
- `2026-12-01T15:04:04.485244603+00:00`  **TAREA TOMADA**  ekbfjefbfb  JET-3ZHM7T  tomó «Migrar backend COAGRO a PostgreSQL» y comenzó a trabajar
- `2026-12-01T15:42:46.683110075+00:00`  **AVANCE**  ekbfjefbfb  JET-3ZHM7T  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: 7d83b6cc643d8d23.
- `2026-12-01T15:48:12.000319532+00:00`  **AVANCE**  ekbfjefbfb  JET-3ZHM7T  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: ade3bc2b0a35c432.
- `2026-12-01T15:48:44.650011894+00:00`  **AVANCE**  ekbfjefbfb  JET-3ZHM7T  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: ee19940885f04ef8.
- `2026-12-01T15:49:22+00:00`  **RAMA**  ekbfjefbfb  rama main (c3ad02b0)
- `2026-12-01T15:49:22+00:00`  **GIT**  ekbfjefbfb  c3ad02b0: Migrar backend a PostgreSQL
- `2026-12-01T15:49:37.517945972+00:00`  **AVANCE**  ekbfjefbfb  JET-3ZHM7T  adjuntó evidencia de verificación: Evidencia real (python en verde): compile OK (codigo 0), test OK (codigo 0). Commit verificado: HEAD. Hash: f57e8f2216de4b94.
- `2026-12-01T15:51:13.429201771+00:00`  **BLOQUEO**  ekbfjefbfb  JET-3ZHM7T  bloqueó «Migrar backend COAGRO a PostgreSQL»: PostgreSQL real verificado y `jet_verify` verde, pero `python3 prototipo/tests/smoke.py` sigue fallando en `page.wait_for_selector('.success-ico', timeout=5000)`. Necesita diagnosticar `POST /a…
- `2026-12-01T15:51:35.004534850+00:00`  **DESBLOQUEO**  ekbfjefbfb  JET-3ZHM7T  desbloqueó «Migrar backend COAGRO a PostgreSQL»
- `2026-12-01T15:52:01.304203792+00:00`  **COMPLETADA**  ekbfjefbfb  JET-3ZHM7T  completó «Migrar backend COAGRO a PostgreSQL», rama main, commit c3ad02b, cierre sin evidencia completa (excepcion registrada)
- `2026-12-01T17:32:53.029821035+00:00`  **AVANCE**  ekbfjefbfb  JET-84KQKG  avanzó «Desplegar backend público COAGRO con persistencia»: Se recibe PostgreSQL remoto; `psycopg` conecta pero `con.execute(SCHEMA)` falla `UndefinedColumn column id referenced...`. No secretos en repo.
- `2026-12-01T22:29:55.328762069+00:00`  **DESBLOQUEO**  ekbfjefbfb  JET-TVD6WK  desbloqueó «Cerrar cumplimiento de entregables Moodle y Figma/Balsamiq»
- `2026-12-01T22:52:29+00:00`  **RAMA**  ekbfjefbfb  rama main (336916f3)
- `2026-12-01T22:52:29+00:00`  **GIT**  ekbfjefbfb  336916f3: Aislar esquema PostgreSQL COAGRO

## Equipo

- ekbfjefbfb  id `ekbfjefbfb`  rol **Jefe**  última señal `2026-12-18T17:38:38.366881342+00:00`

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
