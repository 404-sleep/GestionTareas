def generar_reporte(tareas):
    total = len(tareas)

    print("REPORTE DE TAREAS")
    print("-----------------")
    print(f"Total de tareas: {total}")


if __name__ == "__main__":
    tareas = ["Estudiar Git", "Preparar informe"]
    generar_reporte(tareas)