# Algoritmo: Sistema de Apoyo para Estudiantes
# Objetivo: Ayudar en la organización de tareas y control de estrés escolar

# Variables globales para controlar el flujo
max_tareas = 10
lista_tareas = []
lista_materias = []
nombre_estudiante = ""
estudiante_registrado = False

opcion_menu = 0

print("=========================================")
print("  BIENVENIDO AL SISTEMA DE APOYO  ")
print("=========================================")
print("")

while opcion_menu != 5:
    print("-----------------------------------------")
    print("             MENÚ PRINCIPAL             ")
    print("-----------------------------------------")
    print("1. Registrar Estudiante")
    print("2. Registrar Nueva Tarea")
    print("3. Consultar Pendientes")
    print("4. Evaluar Estado Emocional (Estrés)")
    print("5. Salir del Programa")
    print("-----------------------------------------")
    
    # Manejo básico de entrada
    entrada = input("Elige una opción: ")
    if entrada.isdigit():
        opcion_menu = int(entrada)
    else:
        opcion_menu = 0  # Fuerza a que caiga en opción no válida si meten letras
        
    if opcion_menu == 1:
        if not estudiante_registrado:
            nombre_estudiante = input("Ingresa el nombre completo del estudiante: ")
            estudiante_registrado = True
            print("¡Estudiante registrado con éxito!")
        else:
            print("Ya existe un estudiante registrado:", nombre_estudiante)
            
        print("")
        input("Presione Enter para continuar...")

    elif opcion_menu == 2:
        if estudiante_registrado:
            if len(lista_tareas) < max_tareas:
                materia = input("Ingresa el nombre de la materia: ")
                tarea = input("Ingresa la descripción de la tarea: ")
                
                lista_materias.append(materia)
                lista_tareas.append(tarea)
                print("¡Tarea guardada exitosamente!")
            else:
                print(f"¡Alerta! Has alcanzado el límite máximo de tareas ({max_tareas}).")
        else:
            print("Primero debes registrar al estudiante en la opción 1.")
            
        print("")
        input("Presione Enter para continuar...")

    elif opcion_menu == 3:
        if estudiante_registrado:
            print(f"=== TAREAS PENDIENTES DE: {nombre_estudiante} ===")
            if len(lista_tareas) == 0:
                print("¡Felicidades! No tienes tareas pendientes por el momento.")
            else:
                for i in range(len(lista_tareas)):
                    print(f"Tarea #{i + 1}")
                    print(f"  Materia:     {lista_materias[i]}")
                    print(f"  Descripción: {lista_tareas[i]}")
                    print("-----------------------------------")
        else:
            print("Primero debes registrar al estudiante en la opción 1.")
            
        print("")
        input("Presione Enter para continuar...")

    elif opcion_menu == 4:
        if estudiante_registrado:
            print("=== DETECCIÓN DE ESTRÉS ===")
            print("¿Cómo te sientes hoy respecto a tus cargas escolares?")
            print("Ingresa un valor del 1 al 10 (1: Relajado, 10: Estrés alto):")
            
            entrada_nivel = input()
            if entrada_nivel.isdigit():
                nivel = int(entrada_nivel)
                
                if 1 <= nivel <= 10:
                    print("")
                    print("Resultado del diagnóstico:")
                    if nivel <= 4:
                        print("-> Nivel: Estrés bajo")
                        print("Recomendación: Vas por excelente camino.")
                    elif nivel <= 7:
                        print("-> Nivel: Estrés moderado")
                        print("Recomendaciones:")
                        print(" * Organiza tus tareas por prioridad.")
                        print(" * Toma descansos de 10 minutos.")
                    else:
                        print("-> Nivel: Estrés alto")
                        print("Recomendaciones urgentes:")
                        print(" * Es momento de parar un poco y dormir mejor.")
                        print(" * Considera pedir apoyo a tus compañeros.")
                else:
                    print("Valor inválido. Debe ser entre 1 y 10.")
            else:
                print("Por favor, introduce un número entero válido.")
        else:
            print("Primero debes registrar al estudiante en la opción 1.")
            
        print("")
        input("Presione Enter para continuar...")

    elif opcion_menu == 5:
        print("Gracias por usar el Sistema de Apoyo Estudiantes.")
        print('"Un estudiante organizado tiene más oportunidades de alcanzar sus metas."')

    else:
        print("Opción no válida. Elige una opción del 1 al 5.")
        print("")
        input("Presione Enter para continuar...")