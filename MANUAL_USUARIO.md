# COAGRO POS · Manual breve de navegación

## 1. Ingreso y apertura

1. Abra `http://localhost:8000` con el backend activo.
2. Seleccione su **tipo de usuario**: Cajero, Vendedor, Créditos, Gerente o Administrador.
3. En modo demo ingrese cualquier clave y pulse **Ingresar**.
4. Si es cajero o vendedor, registre el fondo inicial por denominación y pulse **Abrir turno**.

Para exigir PIN real, inicie el servidor con `COAGRO_DEMO_OPEN=0`. El PIN de demo es `1234`, se almacena con PBKDF2 y las sesiones expiran en 8 horas.

## 2. Flujo de venta

1. Busque un producto por nombre, código o barras; también puede usar el lector simulado.
2. Agregue productos, ajuste cantidades y descuentos autorizados.
3. Seleccione cliente si la venta es a crédito.
4. Pulse **Cobrar** y elija efectivo, ACH, tarjeta, crédito o una combinación de dos métodos.
5. Confirme el pago y revise el cambio.
6. Abra la factura fiscal, verifique CAI, correlativo, ISV y QR, y pulse **Emitir factura**.

La venta se guarda en SQLite con detalle, pagos, factura, stock, turno y auditoría. Si falla la red, queda en cola y se reconcilia sin duplicarse.

## 3. Clientes, créditos y cartera

- **Clientes:** ficha 360°, historial de compras persistente, límite, saldo, evaluación crediticia y bloqueo por mora.
- **Cuentas por cobrar:** filtros por vigencia, estado de cuenta, abonos validados, recibo y nuevo saldo.
- **Cobranza:** ejecuta recordatorios automáticos y registra los envíos.

## 4. Catálogo y promociones

- Crear y editar productos, precios mostrador/distribuidor/mayor, costo, stock e ISV.
- Crear promociones por porcentaje, monto fijo o combo, con vigencia.
- Definir límites de descuento por vendedor.
- Administrar talonarios SAR con CAI, rango, correlativo y fecha límite.

## 5. Cierre y dashboard

1. Pulse **Cerrar turno**.
2. Registre retiros parciales con motivo.
3. Ingrese el conteo de efectivo sin ver el teórico.
4. Pulse **Revelar cuadre** y confirme el cierre.
5. El dashboard muestra ventas brutas/netas, ticket, margen, top 10, morosidad, metas, comisiones y rentabilidad real por cliente.

## Roles

| Rol | Acceso principal |
|---|---|
| Cajero | POS, factura y cierre |
| Vendedor | POS, clientes y factura |
| Créditos | Clientes, cartera y factura |
| Gerente | Dashboard, clientes, catálogo, cartera y factura |
| Administrador | Todos los módulos |

## Límites del prototipo

- SAR, QR fiscal y pasarelas bancarias son simulados; no existen conexiones productivas.
- GitHub Pages publica solo el front-end en modo local. El backend completo requiere un servidor Python.
- El acceso abierto es exclusivo para demostración; en producción debe usarse `COAGRO_DEMO_OPEN=0`.
