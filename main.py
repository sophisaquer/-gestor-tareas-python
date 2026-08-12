"""Gestor de tareas simple desarrollado en Python."""
# Versión de desarrollo

def cargar_tareas():
    try:
        with open("tareas.txt", "r", encoding="utf-8") as archivo:
            return [linea.strip() for linea in archivo if linea.strip()]

    except FileNotFoundError:
        return []

tareas = cargar_tareas()

def mostrar_menu():
    print("\n=== GESTOR DE TAREAS ===")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Eliminar tarea")
    print("4. Salir")

def agregar_tarea():
    tarea = input("Ingrese una tarea nueva: ").strip()

    if tarea == "":
        print("La tarea no debe estar vacía.")
        return

    tareas.append(tarea)
    print("Tarea agregada correctamente.")

def ver_tareas():
    if len(tareas) == 0:
        print("No se encuentran tareas.")
    else:
        print(f"\nTareas ({len(tareas)}):")
        for i, tarea in enumerate(tareas, start=1):
            print(f"{i}. {tarea}")


def eliminar_tarea():
    ver_tareas()

    if len(tareas) > 0:
        try:
            numero = int(input("Número de tarea a eliminar: "))

            if 1 <= numero <= len(tareas):
                tarea_eliminada = tareas.pop(numero - 1)
                print(f'Se eliminó: "{tarea_eliminada}"')
            else:
                print("Número inválido.")

        except ValueError:
            print("Tiene que ingresar un número.")


while True:
    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_tarea()

    elif opcion == "2":
        ver_tareas()

    elif opcion == "3":
        eliminar_tarea()

    elif opcion == "4":
        print("Programa terminado.")
        break

    else:
        print("Opción inválida.")