# 📝 Manual del Sistema de Gestión de Tareas

Este documento explica el funcionamiento técnico y la estructura del proyecto desarrollado en Python.

## 📂 Estructura de Archivos
El proyecto está organizado de la siguiente manera:

*   **src/**: Carpeta que contiene el código fuente (`main.py` y `functions.py`).
*   **docs/**: Carpeta con la documentación del sistema (donde se encuentra este archivo).
*   **README.md**: Descripción general del proyecto en la raíz.

## ⚙️ Funcionalidades del Sistema

1.  **Registro de Tareas**: Permite ingresar un título, descripción y nivel de prioridad (alta, media, baja).
2.  **Listado Completo**: Muestra todas las tareas registradas con su ID único, estado (pendiente/completada) y prioridad.
3.  **Búsqueda Flexible**: Permite localizar tareas específicas buscando por su número de ID o por palabras clave en el título.
4.  **Actualización**: Opción para cambiar el título de una tarea existente o marcar su estado como "completada".
5.  **Eliminación**: Borrado definitivo de tareas mediante su ID.

## 🛠️ Detalles Técnicos
*   **Lenguaje**: Python 3.x
*   **Interfaz**: Línea de comandos (CLI).
*   **Persistencia**: En esta versión, los datos se mantienen en memoria volátil (se pierden al cerrar el programa).

## 🚀 Cómo ejecutar el programa
Desde la raíz del proyecto, abre una terminal y escribe:
```bash
cd src
python main.py