ARCHIVO = "tareas.txt"

def cargar_tareas():
    """Lee las tareas dentro de un archivo. Devuelve una lista"""
    tareas=[]
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if not linea:
                    continue
                # 1| texto
                estado, texto = linea.split("|", 1)
                tareas.append({
                    "Tarea": texto,
                    "hecha": estado == "1"
                })
    except FileNotFoundError:
        print("No existe el archivo de tareas")
    return tareas

def agregar_tarea(tareas, texto):
    tareas.append({
        "Tarea": texto,
        "hecha": False
    })

def guardar_tareas(tareas):
    """Guardar las tareas en un archivo."""
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
       for tarea in tareas:
           estado = "1"  if tarea["hecha"] else "0"
           archivo.write(f"{estado}|{tarea['Tarea']}\n")

def marcar_completada(tareas):
    """Marcar tarea como completada"""
    mostrar_tareas(tareas)
    posicion = int (input("Ingrese el numero de posicion de la tarea que se quiere completar: "))-1
    if posicion < len(tareas):
        for tarea in tareas:
            #if posicion == tareas[posicion]:
            if tareas[posicion]["hecha"] == False:
                tareas[posicion]["hecha"] = True
                print("Tarea completada")
            else:
                print("La tarea ya está marcada como completada")                
            break
    else:
        print("El numero de posicion de la tarea no existe.")
    

def mostrar_tareas(tareas):
    """Mostrar tareas"""
    n = 1    
    if not tareas:
        print("No hay tareas almacenadas en la lista.")
        return
    else:
        print("Lista de tareas:")
        for tarea in tareas:
            estado = "x" if tarea["hecha"] else ""
            print(f"{n}) [{estado}] {tarea['Tarea']}")
            n=n+1   
    



    
