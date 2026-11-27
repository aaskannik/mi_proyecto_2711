# OBJETIVO DE NEGOCIO
Transformar un registro de ventas lleno de errores de captura en un reporte fiable para calcular los ingresos reales de la tienda.

## QUÉ DEBE HACER TU CÓDIGO (GUÍA DE TRABAJO)

**DATASET SIMULADO (PYTHON PURO)**
*Nivel: Inicial / Intermedio*

## Limpiar y estructurar: 

Recorrer cada línea de texto, separar los campos por el símbolo |, eliminar espacios sobrantes y unificar mayúsculas/minúsculas.

## Validar calidad: 

Descartar los registros que tengan precios vacíos (None o sin valor), precios negativos o cantidades menores o iguales a cero, llevando la cuenta de cuántos registros se eliminaron.

## Calcular indicadores: 

Con los datos limpios, sumar el ingreso total (precio * cantidad), calcular el ticket promedio por venta válida e identificar qué producto generó más dinero