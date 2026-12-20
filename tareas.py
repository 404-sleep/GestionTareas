def mostrar_tareas(tareas):
    print("Lista de tareas:")

    for numero, tarea in enumerate(tareas, start=1):
        print(f"{numero}. {tarea}")


def agregar_tarea(tareas, nueva_tarea):
    tareas.append(nueva_tarea)


def eliminar_tarea(tareas, numero):
    if 1 <= numero <= len(tareas):
        tareas.pop(numero - 1)
        print("Tarea eliminada correctamente.")
    else:
        print("Numero de tarea no valido.")


if __name__ == "__main__":
    tareas = ["Estudiar Git", "Preparar el informe"]

    agregar_tarea(tareas, "Realizar cinco commits")

    mostrar_tareas(tareas)

    eliminar_tarea(tareas, 1)

    mostrar_tareas(tareas)