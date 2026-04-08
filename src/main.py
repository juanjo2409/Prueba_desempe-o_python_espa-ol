from funciones import *

def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN DE TAREAS ---")
    print("1. Registrar tarea")
    print("2. Ver todas las tareas")
    print("3. Buscar tarea")
    print("4. Actualizar tarea")
    print("5. Eliminar tarea")
    print("6. Salir")

def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        
        try:
            if opcion == "1":
                titulo = input("Título: ")
                descripcion = input("Descripción: ")
                prioridad = input("Prioridad (alta/media/baja): ")
                mensaje = registrar_tarea(titulo, descripcion, prioridad)
                print(mensaje)

            elif opcion == "2":
                lista_tareas = obtener_todas_las_tareas()
                if not lista_tareas:
                    print("No se encontraron tareas.")
                for t in lista_tareas:
                    print(f"[{t['id']}] [{t['titulo']}] [{t['prioridad']}] [{t['estado']}]")

            elif opcion == "3":
                criterio = input("Buscar por (id/titulo): ")
                valor = input("Valor a buscar: ")
                encontrados = buscar_por_criterio(criterio, valor)
                if not encontrados:
                    print("No se encontraron coincidencias.")
                for t in encontrados: 
                    print(t)

            elif opcion == "4":
                id_a_modificar = int(input("ID de la tarea a modificar: "))
                nuevo_titulo = input("Nuevo título (deje vacío para mantener el actual): ")
                nuevo_estado = input("Nuevo estado (pendiente/completada): ")
                if actualizar_tarea(id_a_modificar, nuevo_titulo if nuevo_titulo else None, nuevo_estado if nuevo_estado else None):
                    print("Tarea actualizada con éxito.")
                else:
                    print("ID no encontrado. Por favor, ingrese un ID válido.")

            elif opcion == "5":
                id_a_eliminar = int(input("ID de la tarea a eliminar: "))
                if eliminar_tarea(id_a_eliminar):
                    print("Tarea eliminada con éxito.")
                else:
                    print("Tarea no encontrada.")

            elif opcion == "6":
                print("Saliendo...")
                break
            else:
                print("Opción no válida.")

        except ValueError:
            print("Entrada no válida. Por favor, ingrese un valor numérico donde sea necesario.")

if __name__ == "__main__":
    ejecutar()