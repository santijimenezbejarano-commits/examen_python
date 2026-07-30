import json
import os
from datetime import datetime

archivo = "evaluaciones.json"

# Cargar evaluaciones desde el archivo
def cargar_evaluaciones():
    if os.path.exists(archivo):
        try:
            with open(archivo, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Error: El archivo JSON está corrupto. Se creará uno nuevo.")
            return []
    return []

# Guardar evaluaciones en el archivo
def guardar_evaluaciones(evaluaciones):
    try:
        with open(archivo, "w") as f:
            json.dump(evaluaciones, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Error al guardar las evaluaciones: {e}")

# Registrar una nueva evaluación
def registrar_evaluacion(evaluaciones):
    print("\n"+"="*50)
    print("="*3+" Ingrese los datos de la evaluación "+"="*3)
    print("="*50 + "\n")
    
    while True:
        estudiante = input("Nombre del estudiante: ").strip().title()
        if estudiante.replace(" ", "").isalpha():
            break
        else:
            print("El nombre del estudiante solo debe contener letras y no puede estar vacío.")
                        
    while True:
        instructor = input("Nombre del instructor: ").strip().title()
        if instructor.replace(" ", "").isalpha():
            break
        else:
            print("El nombre del instructor solo debe contener letras y no puede estar vacío.")
            
    
    while True:
        fecha = input("Fecha (YYYY-MM-DD): ").strip()
        try:
            # Validar que la fecha esté en el formato correcto
            datetime.strptime(fecha, "%Y-%m-%d")
            break
        except ValueError:
            print("Formato de fecha incorrecto. Por favor, use el formato YYYY-MM-DD.")
    
    while True:
        try:
            calificacion = float(input("Calificación (0-100): ").strip())
            if 0 <= calificacion <= 100:
                break
            else:
                print("La calificación debe estar entre 0 y 100.")
        except ValueError:
            print("Por favor, ingrese un número válido para la calificación.")
    
    nueva_evaluacion = {
        "estudiante": estudiante,
        "instructor": instructor,
        "fecha": fecha,
        "calificacion": calificacion
    }
    evaluaciones.append(nueva_evaluacion)
    guardar_evaluaciones(evaluaciones)
    print("Evaluación registrada correctamente.")

# Consultar evaluaciones por estudiante
def consultar_evaluaciones(evaluaciones):
    ver_antes = input("¿Deseas ver la lista de citas antes de buscar? (S/N): ").strip().lower()
    valida_respuesta = ver_antes in ['s', 'n']
    while not valida_respuesta:
        print("Respuesta inválida. Por favor, ingrese 'S' para sí o 'N' para no.")
        ver_antes = input("¿Deseas ver la lista de citas antes de buscar? (S/N): ").strip().lower()
        valida_respuesta = ver_antes in ['s', 'n']
    if ver_antes == 's':    
        if evaluaciones:
            print("\nLista de evaluaciones registradas:")
            for e in evaluaciones:
                print(f"- {e['fecha']} | Estudiante: {e['estudiante']}")
                print("\n")
        else:
            print("No hay evaluaciones registradas.")
            print("\n")
            
    estudiante = input("Ingrese el nombre del estudiante o enter para cancelar: ").strip()
    if not estudiante:
        print("Consulta cancelada.")
        print("\n")
        return
    evaluaciones_estudiante = [e for e in evaluaciones if e["estudiante"].lower() == estudiante.lower()]
    if evaluaciones_estudiante:
        print(f"\nEvaluaciones de {estudiante}:")
        for e in evaluaciones_estudiante:
            print(f"- {e['fecha']} | Instructor: {e['instructor']} | Calificación: {e['calificacion']}")
            print("\n")
    else:
        print(f"No se encontraron evaluaciones para el estudiante {estudiante}.")
        print("\n")
        
def calcular_promedio_general(evaluaciones):
    ver_antes = input("¿Deseas ver la lista de citas antes de calcular el promedio? (S/N): ").strip().lower()
    valida_respuesta = ver_antes in ['s', 'n']
    while not valida_respuesta: 
        print("Respuesta inválida. Por favor, ingrese 'S' para sí o 'N' para no.")
        ver_antes = input("¿Deseas ver la lista de citas antes de calcular el promedio? (S/N): ").strip().lower()
        valida_respuesta = ver_antes in ['s', 'n']
    if ver_antes == 's':    
        if evaluaciones:
            print("\nLista de evaluaciones registradas:")
            for e in evaluaciones:
                print(f"- {e['fecha']} | Estudiante: {e['estudiante']} | Calificación: {e['calificacion']}")
                print("\n")
        else:
            print("No hay evaluaciones registradas.")
            print("\n")
    if evaluaciones:
        promedio = sum(e["calificacion"] for e in evaluaciones) / len(evaluaciones)
        print(f"Promedio general de calificaciones: {promedio:.2f}")
        print("\n")
    else:
        print("No hay evaluaciones registradas para calcular el promedio.")
        print("\n")

# Menú principal
def menu():
    evaluaciones = cargar_evaluaciones()
    
    while True:
        print("="*50)
        print("="*8+"SISTEMA DE EVALUACIONES DRIVESAFE"+"="*9)
        print("="*50)
        print("1. Registrar nueva evaluación")
        print("2. Consultar evaluaciones por estudiante")
        print("3. Calcular promedio general")
        print("4. Salir")
        print("="*50+"\n")
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_evaluacion(evaluaciones)
        elif opcion == "2":
            consultar_evaluaciones(evaluaciones)
        elif opcion == "3":
            calcular_promedio_general(evaluaciones)
        elif opcion == "4":
            print("="*50)
            print("="*7+"Saliendo del sistema. ¡Hasta luego!"+"="*8)
            print("="*50)
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    menu()