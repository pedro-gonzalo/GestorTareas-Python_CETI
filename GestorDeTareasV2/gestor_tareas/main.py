from  tareas import cargar_tareas, agregar_tarea, guardar_tareas, marcar_completada, mostrar_tareas


def mostrar_menu():
    print("\n=== GESTOR DE TAREAS ===")
    print("1. Agregar tareas")
    print("2. Listar tareas")
    print("3. Marcar tarea como completada")
    print("4. Salir (guardando)")

def main():
    lista_tareas = cargar_tareas()

    while True:
        print(lista_tareas)
        mostrar_menu()
        opcion = input("Elige una opcion: ")
        try:
            opcion = int(opcion)
        except ValueError:
            print("Opcion no valida.")
            continue
        if opcion == 1:
            texto = input("Nueva tarea: ")
            agregar_tarea(lista_tareas, texto)
            print("-"*30)
            print("Tarea agregada.")
            print("-"*30)
            pass
        elif opcion == 2:
            print("-"*30)
            mostrar_tareas(lista_tareas)
            print("-"*30)
            pass
        elif opcion==3:
            print("-"*30)
            marcar_completada(lista_tareas)
            print("-"*30)
            pass
        elif opcion==4:
            print("-"*30)
            guardar_tareas(lista_tareas)
            print("Tareas guardadas")
            print("-"*30)
            break
        else:
            print ("La opcion no es valida.")

main()
    


    


