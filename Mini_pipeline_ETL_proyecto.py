# Formato: "id_venta | producto | categoria | precio_unitario | cantidad"
ventas_crudas = [
"  1001 | Laptop Pro 15 | Electronica | 1250.00 | 1 ",
"1002|mouse inalambrico|ELECTRONICA|-25.50|2",
"1003|Teclado Mecanico|accesorios|85.00|0",
"1004|Monitor 27 pulgadas|Electronica|None|1",
"1005|Silla Ergonomica|Muebles|310.00|2",
"1006|  mouse INALAMBRICO |electronica|25.50|3",
"1007|Webcam HD|Accesorios|45.00|-1",
"1008|Escritorio Elevable|MUEBLES|450.00|1",
"1009|Hub USB-C|Accesorios||4",
"1010|Laptop Pro 15|Electronica|1250.00|2",
"1011|auriculares bluetooth|ACCESORIOS|60.00|2",
"1012|Silla Ergonomica|muebles|310.00|1"
]

#ventas_limpias = ventas_crudas.split('|').strip().title()
'''
def split_by_value(ventas_crudas, delimiter):
   # Initialize two lists: 
    # result will store the final split sublists
    result, temp = [], []
    
    # Iterate over each item in the input list 'a'
    for item in ventas_crudas:
        if item == delimiter:
          
          # If the item is the delimiter, append the accumulated temp list to result
            result.append(temp)
            temp = []
        else:
            temp.append(item)
    result.append(temp)
    return result
ventas_limpias = split_by_value(ventas_crudas, '|')
print(ventas_limpias)
'''
ventas_limpias = [venta.split('|') for venta in ventas_crudas]

ventas_limpias = [
    [campo.strip() for campo in venta]
    for venta in ventas_limpias
]

ventas_limpias = [
    [campo.title() if i in (1, 2) else campo
     for i, campo in enumerate(venta)]
    for venta in ventas_limpias
]
print(ventas_limpias)

ventas_result = []
ventas_descart = []
for venta in ventas_limpias:
    if any(campo in ('None', '') or float(campo) < 0
       for campo in venta[3:]):
        ventas_descart.append(venta)
    else:
        ventas_result.append(venta)
print(f'Ventas descartadas: {len(ventas_descart)} | Ventas result: {ventas_result}')

ingreso_total = 0

for venta in ventas_result:
    precio = float(venta[3])
    cantidad = int(venta[4])

    ingreso_total += precio * cantidad
print("Ingreso total:", ingreso_total)

ticket_promedio = ingreso_total / len(ventas_result)
print("Ticket promedio:", ticket_promedio)

ingresos_productos = {}

for venta in ventas_result:
    producto = venta[1]
    precio = float(venta[3])
    cantidad = int(venta[4])

    ingresos = precio * cantidad

    if producto in ingresos_productos:
        ingresos_productos[producto] += ingresos
    else:
        ingresos_productos[producto] = ingresos

producto_top = max(ingresos_productos, key=ingresos_productos.get)

print("Producto con mayores ingresos:", producto_top)
print("Ingresos generados:", ingresos_productos[producto_top])