# COAGRO · Verificación final de cumplimiento

Fecha: 26 de noviembre de 2026  
Método: inspección de documentos, esquema SQLite, API, navegador Chromium, PWA y URL pública.

## Resultado por bloque

| Bloque | Resultado | Evidencia |
|---|---|---|
| RF funcionales | 14 / 14 | Login, turnos, ventas, pagos combinados, SAR, impuestos, productos, promociones, clientes, créditos, abonos, cierre, comisiones y dashboard. |
| RNF | 8 / 8 | PBKDF2, roles, ACID, usabilidad, rendimiento, PWA, bitácora y validación. |
| Módulos | 6 / 6 | POS, fiscal, catálogo, CRM, comisiones y dashboard. |
| Tablas exigidas | 7 / 7 | Clientes, Productos, TurnosCaja, VentasPOS, DetalleVentas, FacturasFiscalesSAR y CuentasPorCobrar. |
| DFD | 2 / 2 | Nivel 0 y nivel 1 con seis procesos y almacenes D1–D5. |
| Diccionario | 19 elementos | Tipo, descripción y restricción. |
| Navegación y wireframes | Completos | Mapa y ocho wireframes. |
| Documento fase 1 | 12 páginas | `docs/COAGRO_Fase1_Compacta.pdf`. |
| Guía de defensa | 23 páginas | `docs/COAGRO_Guia_Defensa.pdf`. |
| URL pública web | Verificada | https://ekbfjefbfb.github.io/IngenierSystemClassHerarldoPlus/ |
| Figma/Balsamiq | Pendiente externo | No hay credenciales de la plataforma. |

## Pruebas ejecutadas

- `node --check` sin errores.
- `py_compile` sin errores.
- Cinco suites de Chromium con cero errores de consola.
- Resoluciones 360, 390, 768 y 1440 sin desbordamiento ni objetivos menores de 24 px.
- Login inválido 401; sin sesión 403; cajero no edita productos 403.
- Venta transaccional con detalle, tenders, factura, stock y auditoría.
- Reintento idempotente: misma venta y factura, sin duplicar correlativo.
- Pago insuficiente: rollback, cero ventas y stock intacto.
- Talonario de un número: permite una factura y bloquea la segunda.
- Promoción por porcentaje, combo y promoción vencida verificados.
- Descuento superior al límite rechazado.
- Score crediticio moroso rechazado y cobranza automática generada.
- Dashboard: bruto − descuento = neto y margen por categoría.
- Comisiones y metas calculadas desde ventas persistentes.
- Venta offline: cola 1; reconexión: cola 0 y una venta en SQLite.
- `/health`, manifiesto y service worker responden 200.
- Cabeceras CSP, Permissions-Policy, nosniff, anti-clickjacking y no-referrer activas.

## Bugs encontrados y corregidos durante esta verificación

1. El servidor sumaba a caja todo el efectivo recibido aunque hubiera cambio. Ahora normaliza el monto aplicado y registra el cambio. Verificado: total 239.26, tarjeta 153.68, efectivo recibido 100, efectivo aplicado 85.58 y cambio 14.42.
2. Las comisiones usaban cifras estáticas. Ahora `seller_goals` y `sales` alimentan metas, cumplimiento, tasa y comisión por vendedor y equipo.

## Pendientes reales

- Crear y publicar el archivo Figma o Balsamiq. Pasos en `docs/COAGRO_Figma_Checklist.md`.
- GitHub Pages publica el frontend y el código del backend, pero no ejecuta Python. El backend ejecutable requiere Render Web Service con `python3 server.py`.
- Los últimos commits locales `f42b11a` y `aa5984c` están pendientes de push porque el entorno perdió la autenticación de GitHub.
- SAR, QR fiscal y pasarelas bancarias son ilustrativos.
- SQLite es efímero en Render sin disco persistente.

## Veredicto

El prototipo cumple los requisitos técnicos y documentales implementables en este entorno. No se debe afirmar cumplimiento total de la consigna hasta cerrar Figma/Balsamiq y publicar el backend ejecutable en una URL única.
