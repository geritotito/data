import csv
import os
from datetime import datetime

archivo_inventario = 'Inventario de libros global.csv'
archivo_prestamos = 'prestamos.csv'

def registrar_movimiento(codigo, nombre_maestro, accion):
    
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    cabecera = ['CODIGO', 'MAESTRO', 'FECHA', 'ACCION']
    
    
    existe = os.path.isfile(archivo_prestamos)
    
    with open(archivo_prestamos, mode='a', encoding='latin-1', newline='') as f:
        writer = csv.writer(f)
        if not existe:
            writer.writerow(cabecera)
        writer.writerow([codigo, nombre_maestro, fecha, accion])

def obtener_ultimo_estado(codigo):
    
    if not os.path.isfile(archivo_prestamos):
        return "DISPONIBLE"
    
    with open(archivo_prestamos, mode='r', encoding='latin-1') as f:
        registros = list(csv.reader(f))
        
        for fila in reversed(registros):
            if fila[0] == codigo:
                return fila[3]
    return "DISPONIBLE"

def sistema_custodia():
    print("\n" + "="*40)
    print("   SISTEMA DE CUSTODIA - DIALECTA")
    print("="*40)
    print("1. PRESTAR LIBRO (Salida)")
    print("2. DEVOLVER LIBRO (Entrada)")
    print("3. SALIR")
    
    opcion = input("\nSelecciona una opción (1-3): ")

    if opcion == "3":
        return False

    codigo = input("Escribe el CÓDIGO del libro: ").strip().upper()
    estado = obtener_ultimo_estado(codigo)

    if opcion == "1":
        if estado == "PRESTADO":
            print(f"\n❌ ERROR: El libro {codigo} ya está prestado.")
        else:
            maestro = input(f"¿A qué maestro se le entrega el libro {codigo}?: ")
            registrar_movimiento(codigo, maestro, "PRESTADO")
            print(f"\n✅ REGISTRO EXITOSO: {codigo} entregado a {maestro}.")

    elif opcion == "2":
        if estado == "PRESTADO":
            registrar_movimiento(codigo, "SISTEMA", "DEVUELTO")
            print(f"\n✅ DEVOLUCIÓN EXITOSA: El libro {codigo} está de vuelta.")
        else:
            print(f"\n🤔 AVISO: El libro {codigo} ya figuraba como disponible.")
    
    else:
        print("\nOcurrió un error en la selección.")
    
    return True


while sistema_custodia():
    input("\nPresiona Enter para continuar...")