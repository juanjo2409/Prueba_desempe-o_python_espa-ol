tareas = []
PRIORIDADES = ("alta", "media", "baja")
contador_id = 1

def registrar_tarea(titulo, descripcion, prioridad):
    global contador_id
    if prioridad not in PRIORIDADES:
        return "Prioridad no válida, por favor ingrese una prioridad válida (alta/media/baja)."
    
    nueva_tarea = {
        "id": contador_id,
        "titulo": titulo,
        "descripcion": descripcion,
        "prioridad": prioridad,
        "estado": "pendiente"
    }
    tareas.append(nueva_tarea)
    contador_id += 1
    return f"Tarea '{titulo}' registrada con el ID {nueva_tarea['id']}."

def obtener_todas_las_tareas():
    return tareas

def buscar_por_criterio(criterio, valor):
    resultados = []
    for t in tareas:
        if criterio == "id" and str(t["id"]) == str(valor):
            resultados.append(t)
        elif criterio == "titulo" and valor.lower() in t["titulo"].lower():
            resultados.append(t)
    return resultados

def actualizar_tarea(id_tarea, nuevo_titulo=None, nuevo_estado=None):
    for t in tareas:
        if t["id"] == id_tarea:
            if nuevo_titulo: 
                t["titulo"] = nuevo_titulo
            if nuevo_estado: 
                t["estado"] = nuevo_estado
            return True
    return False

def eliminar_tarea(id_tarea):
    global tareas
    longitud_inicial = len(tareas)
    tareas = [t for t in tareas if t["id"] != id_tarea]
    return len(tareas) < longitud_inicial