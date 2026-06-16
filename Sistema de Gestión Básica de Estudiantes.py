def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ").strip()
    
    # Validación de la edad
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                break
            else:
                print("Error: La edad debe ser mayor que 0. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número entero válido para la edad.")
            
    # Validación de Nota 1
    while True:
        try:
            n1 = float(input("Ingrese nota 1: "))
            if 0 <= n1 <= 5:
                break
            else:
                print("Error: La nota debe estar entre 0 y 5. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número válido para la nota.")

    # Validación de Nota 2
    while True:
        try:
            n2 = float(input("Ingrese nota 2: "))
            if 0 <= n2 <= 5:
                break
            else:
                print("Error: La nota debe estar entre 0 y 5. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número válido para la nota.")

    # Validación de Nota 3
    while True:
        try:
            n3 = float(input("Ingrese nota 3: "))
            if 0 <= n3 <= 5:
                break
            else:
                print("Error: La nota debe estar entre 0 y 5. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número válido para la nota.")

    return nombre, edad, n1, n2, n3


def menu():
    # Lista para almacenar los datos de todos los estudiantes en memoria
    lista_estudiantes = []
    
    total_estudiantes = 0
    suma_promedios_grupo = 0

    while True:
        print("\n===== SISTEMA DE ESTUDIANTES EXPANDIDO =====")
        print("1. Registrar estudiante")
        print("2. Ver todos los estudiantes registrados")
        print("3. Buscar estudiante por nombre")
        print("4. Ver la nota final más alta del grupo")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            nombre, edad, n1, n2, n3 = registrar_estudiante()
            promedio = calcular_promedio(n1, n2, n3)
            estado = evaluar_estado(promedio)
            
            # Guardar en la lista como un diccionario
            estudiante = {
                "nombre": nombre,
                "edad": edad,
                "promedio": promedio,
                "estado": estado
            }
            lista_estudiantes.append(estudiante)
            
            total_estudiantes += 1
            suma_promedios_grupo += promedio
            
            print(f"\nPromedio del estudiante: {round(promedio, 2)}")
            print(f"Estado académico: {estado}")
            
        elif opcion == "2":
            print("\n===== ESTUDIANTES REGISTRADOS =====")
            if not lista_estudiantes:
                print("No hay estudiantes registrados todavía.")
            else:
                for est in lista_estudiantes:
                    print(f"Nombre: {est['nombre']} | Edad: {est['edad']} | Promedio: {round(est['promedio'], 2)} | Estado: {est['estado']}")
                    
        elif opcion == "3":
            print("\n===== BUSCAR ESTUDIANTE =====")
            if not lista_estudiantes:
                print("No hay estudiantes en el sistema.")
            else:
                busqueda = input("Ingrese el nombre a buscar: ").strip().lower()
                encontrado = False
                for est in lista_estudiantes:
                    if est['nombre'].lower() == busqueda:
                        print(f"\n¡Encontrado!")
                        print(f"Nombre: {est['nombre']}\nEdad: {est['edad']}\nPromedio: {round(est['promedio'], 2)}\nEstado: {est['estado']}")
                        encontrado = True
                        break
                if not encontrado:
                    print("Estudiante no encontrado.")
                    
        elif opcion == "4":
            print("\n===== NOTA MÁS ALTA =====")
            if not lista_estudiantes:
                print("No hay estudiantes registrados.")
            else:
                # Busca el estudiante con el promedio máximo
                mejor_estudiante = max(lista_estudiantes, key=lambda x: x['promedio'])
                print(f"El estudiante con mejor rendimiento es {mejor_estudiante['nombre']} con un promedio de {round(mejor_estudiante['promedio'], 2)} ({mejor_estudiante['estado']}).")

        elif opcion == "5":
            print("\n===== RESUMEN FINAL OBLIGATORIO =====")
            print(f"Total de estudiantes registrados: {total_estudiantes}")
            
            if total_estudiantes > 0:
                promedio_general = suma_promedios_grupo / total_estudiantes
                print(f"Promedio general del grupo: {round(promedio_general, 2)}")
            else:
                print("Promedio general del grupo: 0.0")
                
            print("\nPrograma finalizado.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


# Ejecutar el programa
menu()