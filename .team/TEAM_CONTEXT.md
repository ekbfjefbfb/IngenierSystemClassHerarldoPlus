# JET, Contexto compartido del equipo

> Archivo generado automáticamente por JET. No lo edites a mano.
> Proyecto: **IngenierSystemClassHerarldoPlus**  Actualizado: `2026-11-29T04:05:37.950126780+00:00`

**Resumen:** 1 abiertas, 1 en curso, 1 bloqueadas, 16 completadas, 1 personas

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
- **JET-9DQWPF**  Publicar acceso demo en GitHub — `Pendiente`  rama `main`
  - Contexto: El acceso sin PIN quedó implementado y commiteado en main como 8c2f40d; main está 5 commits adelante de origin/main y gh-pages conserva una versión anterior. Bloqueo externo: gh auth status informa que no hay sesión; el intento de dispositivo venció y git push origin main agotó el tiempo incluso sin helper de credenciales. Al autenticar, ejecutar git push origin main, después git subtree push --prefix=prototipo orig…
  - Prioridad: Alta
  - Último avance: ekbfjefbfb — Push completado tras autenticación: main actualizado a fffeeb5 y gh-pages a 557fa5f. La rama gh-pages ya contiene login por rol, app.js nuevo y service worker v3. GitHub Pages reporta build 557fa5f en estado building; falta verificar la URL pública cuando termine la compilación.

## Bloqueos de archivos y ramas

- **BLOQUEO** `README.md` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **BLOQUEO** `UNIVERSIDAD CRISTIANA EVANGÉLICA NUEVO MILENIO(1).docx` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **BLOQUEO** `docs` → JET-TVD6WK (responsable ekbfjefbfb, Bloqueada)
- **RAMA** `main` → JET-84KQKG (responsable ekbfjefbfb), JET-TVD6WK (responsable ekbfjefbfb)

## Completadas recientemente

- **JET-JQQ8QP**  Revalidar prototipo real contra rúbrica oficial  completada por ekbfjefbfb  rama `main`  commit `fffeeb5`
  - Resultado: Resultado: prototipo real revalidado y corregido contra la rúbrica oficial. Login por tipo de usuario, historial de compras persistente, pagos combinados completos, dashboard con rentabilidad real por cliente, seguridad de bitácora y manual breve. Pruebas: API+Chromium independi…
- **JET-WZTXPV**  Acceso demo sin PIN obligatorio  completada por ekbfjefbfb  rama `main`  commit `8c2f40d`
  - Resultado: Resultado: cualquier PIN o clave abre la demo; el número de empleado selecciona rol y desconocido entra como cajero. COAGRO_DEMO_OPEN=0 conserva validación estricta. Cambios: backend, login UI, documentación, smoke y caché offline v2. Pruebas: API abierta 1001/cualquier-clave, 9…
- **JET-Z6FQ76**  Acceso rápido con número de empleado y PIN 1234  completada por ekbfjefbfb  rama `main`  commit `f15cc76`
  - Resultado: Completado. Login con número de empleado y PIN de 4 dígitos; PIN demo 1234 protegido con PBKDF2. Códigos 1001 cajero, 1002 vendedor, 1003 créditos, 1004 gerente, 1005 admin. API acepta employee_code/pin y conserva compatibilidad legacy. UI, ayuda y documentación actualizadas. Pr…
- **JET-6T377W**  Verificación final de cumplimiento de la consigna  completada por ekbfjefbfb  rama `main`  commit `815eeaf`
  - Resultado: Verificación completada. 14/14 RF, 8/8 RNF, 6/6 módulos y 7/7 tablas. Documento fase 1 de 12 páginas, 8 wireframes, guía de 23 páginas y URL pública verificada. Cinco suites con 0 errores; API, ACID, idempotencia, promociones, crédito, cobranza, dashboard, comisiones, PWA/offlin…
- **JET-YVXQEN**  Derivar comisiones y metas desde ventas persistentes  completada por ekbfjefbfb  rama `main`  commit `aa5984c`
  - Resultado: Completado. Metas mensuales persistentes en seller_goals. /api/dashboard calcula ventas por vendedor y equipo, cumplimiento, tasa y comisión desde sales. UI y metas usan esos datos, sin caché estática. Verificado: Alberto 89.70/meta 28000/0.3%/2.5%/2.24; Carlos 89.70/meta 24000/…
- **JET-KRXGFP**  Normalizar excedentes de pago en el servidor  completada por ekbfjefbfb  rama `main`  commit `f42b11a`
  - Resultado: Corregido. El servidor normaliza cada tender al monto aplicado, registra cambio en la referencia y suma a caja solo el efectivo aplicado. Verificado: total 239.26 con tarjeta 153.68 y efectivo 100 deja efectivo aplicado 85.58, cambio 14.42 y cash_sales 85.58. Cinco suites con 0 …
- **JET-RZNGXE**  Mejorar disponibilidad y respaldo operativo  completada por ekbfjefbfb  rama `main`  commit `7275471`
  - Resultado: Completado. Service worker y manifiesto PWA, caché de shell y API GET, cola local de ventas offline, reconexión automática y sincronización con clave idempotente. Verificado: venta offline genera cola 1, chip Offline·1, al reconectar cola 0 y SQLite tiene 1 venta; reintento de m…
- **JET-WGW2DY**  Agregar ventas netas y margen por línea al dashboard  completada por ekbfjefbfb  rama `main`  commit `404b46d`
  - Resultado: Completado. Endpoint /api/dashboard calcula brutas, descuentos, netas, ticket, margen por línea/categoría, series y top 10 desde ventas persistentes. UI muestra netas con desglose de brutas/descuentos, ticket, margen y card de rentabilidad por categoría; filtro hoy/7d/mes. Verif…
- **JET-N8HGZE**  Implementar promociones temporales, combos y descuentos por vendedor  completada por ekbfjefbfb  rama `main`  commit `a1c0278`
  - Resultado: Completado. Promociones persistentes con tipo porcentaje/monto/combo, vigencia, producto y estado. POS y servidor aplican la misma promoción. Límite de descuento por vendedor persistente y validado en UI/API. Verificado: Aceite 5% 87.40 base; Frijol 2x125 subtotal 125; promoción…
- **JET-P9VNP9**  Implementar autenticación, roles y trazabilidad real  completada por ekbfjefbfb  rama `main`  commit `26e4c72`
  - Resultado: Completado. Login real con PBKDF2 120000 iteraciones, migración de hash legacy, sesiones de 8 h en SQLite, token en sessionStorage, roles cajero/vendedor/creditos/gerente/admin, navegación y endpoints autorizados por rol, bitácora de login/logout/estado/turno/venta y visor de au…
- **JET-RJWY8F**  Persistir turnos, ventas, detalles y facturas en SQLite  completada por ekbfjefbfb  rama `main`  commit `47ca361`
  - Resultado: Completado. SQLite ahora persiste users, sessions, audit_log, shifts, sales, sale_items, sale_tenders, invoices, talonarios, promotions, evaluaciones y cobranza. API transaccional de turno y venta con validación, stock, ISV, pagos, factura, CxC y rollback. Front-end abre/restaur…
- **JET-LTYA4A**  Auditar consigna y generar PDF de defensa  completada por ekbfjefbfb  rama `main`  commit `82bef43`
  - Resultado: Completado. Auditoría contra PDF oficial, DOCX y código: 10/14 RF, 3/8 RNF, 3/7 tablas persistentes; entregables y rúbrica evaluados. Creadas 8 tareas pendientes JET-RJWY8F, JET-P9VNP9, JET-5THMMC, JET-N8HGZE, JET-WGW2DY, JET-N2T8HD, JET-RZNGXE y JET-TVD6WK. PDF de 23 páginas co…
- **JET-8D88LZ**  Auditoría HCI por pantalla y aplicación de los 18 agentes  completada por ekbfjefbfb  rama `main`  commit `e0012ac`
  - Resultado: Completado y validado. Leídos los 18 agentes y aplicado lo procedente a web; agentes geoespaciales marcados no aplicables. Auditoría por 8 pantallas y secciones en UIUX_AUDIT.md. Corregidos overflow móvil, targets WCAG 2.2, contraste AA, credencial demo, foco, ayuda, confirmacio…
- **JET-LPSNR9**  Aligerar rendimiento y densidad visual de la interfaz  completada por ekbfjefbfb  rama `main`  commit `ea33582`
  - Resultado: Completado y validado. Catálogo progresivo de 8, búsquedas con debounce y sin acentos, dashboard cacheado, renders ocultos eliminados, animaciones/sombras reducidas y blur retirado en móvil. Métricas: dashboard 55→36-38 layouts y 0.316→0.267-0.273 s; repetido 0.141 s/3 layouts; …
- **JET-WP7RDV**  Pulido final de producción y accesibilidad  completada por ekbfjefbfb  rama `main`  commit `53bc88b`
  - Resultado: Completado y validado. Pulido de producción: favicon y metadatos, ARIA, arranque seguro, timeout/aborto API, CSP y Permissions-Policy, límite de cuerpo, hover táctil y contraste preferido. Pruebas: 4 suites Chromium 0 errores, /health 200, favicon 200, ciclo mouse login-abrir-ce…

## Conversación reciente

_Sin mensajes del equipo._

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

- ekbfjefbfb  id `ekbfjefbfb`  rol **Jefe**  última señal `2026-11-29T02:29:05.770735039+00:00`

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
