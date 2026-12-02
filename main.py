juegos = []

def validar_texto(texto):
    return len(texto.strip()) > 0

def validar_precio(precio):
    return precio > 0

def buscar_juego(codigo):
    for i in range(len(juegos)):
        if juegos[i]["codigo"].lower() == codigo.lower():
            return i
    return -1

def agregar_juego():
    codigo = input("Ingrese código del juego: ").strip()
    if not validar_texto(codigo):
        print("Error: El código no puede estar vacío.")
        return

    if buscar_juego(codigo) != -1:
        print("Error: Ya existe un juego con ese código.")
        return

    titulo = input("Ingrese título del juego: ").strip()
    if not validar_texto(titulo):
        print("Error: El título no puede estar vacío.")
        return

    try:
        precio = int(input("Ingrese precio del juego: "))
    except ValueError:
        print("Error: El precio debe ser un número entero.")
        return

    if not validar_precio(precio):
        print("Error: El precio debe ser mayor a 0.")
        return

    juegos.append({
        "codigo": codigo,
        "titulo": titulo,
        "precio": precio
    })
    print("Juego agregado correctamente.")

def menu():
    while True:
        print("\n--- GESTIÓN DE VIDEOJUEGOS ---")
        print("1. Agregar juego")
        print("2. Buscar juego por código")
        print("3. Actualizar precio")
        print("4. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            agregar_juego()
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