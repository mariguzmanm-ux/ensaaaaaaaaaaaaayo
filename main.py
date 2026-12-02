juegos = []

def validar_texto(texto):
    return len(texto.strip()) > 0

def validar_precio(precio):
    return precio > 0

def menu():
    while True:
        print("\n--- GESTIÓN DE VIDEOJUEGOS ---")
        print("1. Agregar juego")
        print("2. Buscar juego por código")
        print("3. Actualizar precio")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("Función agregar pendiente...")
        elif opcion == "2":
            print("Función buscar pendiente...")
        elif opcion == "3":
            print("Función actualizar pendiente...")
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

menu()