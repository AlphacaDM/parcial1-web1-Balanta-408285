productos = []
trabajadores = []

def agregar_producto():
    nombre = input("Nombre del producto: ")
    cantidad_inicial = int(input("Cantidad en inventario: "))
    precio = float(input("Precio por unidad: "))
    cantidad_vendida = int(input("Cantidad vendida hoy: "))
    ingresos = cantidad_vendida * precio
    inventario_restante = cantidad_inicial - cantidad_vendida

    productos.append({
        "nombre": nombre,
        "cantidad_inicial": cantidad_inicial,
        "precio": precio,
        "cantidad_vendida": cantidad_vendida,
        "inventario_restante": inventario_restante,
        "ingresos": ingresos
    })

def contratar_trabajador():
    nombre = input("Nombre del trabajador: ")
    pago_hora = float(input("Pago por hora: "))
    horas = float(input("Horas trabajadas hoy: "))
    pago_total = pago_hora * horas

    trabajadores.append({
        "nombre": nombre,
        "pago_hora": pago_hora,
        "horas": horas,
        "pago_total": pago_total
    })

def mostrar_balance():
    print("\n===== Resumen del Día =====\n")

    print("--- Productos ---")
    total_ingresos = 0
    for p in productos:
        print(f"\nProducto: {p['nombre']}")
        print(f"Precio: ${p['precio']:.2f}")
        print(f"Inventario inicial: {p['cantidad_inicial']}")
        print(f"Vendidos: {p['cantidad_vendida']}")
        print(f"Inventario restante: {p['inventario_restante']}")
        print(f"Ingresos: ${p['ingresos']:.2f}")
        total_ingresos += p['ingresos']

    print("\n--- Trabajadores ---")
    total_nomina = 0
    for t in trabajadores:
        print(f"\nNombre: {t['nombre']}")
        print(f"Pago por hora: ${t['pago_hora']:.2f}")
        print(f"Horas trabajadas: {t['horas']}")
        print(f"Total a pagar: ${t['pago_total']:.2f}")
        total_nomina += t['pago_total']

    ganancia_neta = total_ingresos - total_nomina

    print("\n--- Balance Final ---")
    print(f"Total Ingresos: ${total_ingresos:.2f}")
    print(f"Total Nómina: ${total_nomina:.2f}")
    print(f"Ganancia Neta: ${ganancia_neta:.2f}")

def iniciar():
    while True:
        print("\nSelecciona una opción:")
        print("1. Agregar producto")
        print("2. Contratar trabajador")
        print("3. Terminar día")
        opcion = input("Opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            contratar_trabajador()
        elif opcion == "3":
            break

    mostrar_balance()

iniciar()
