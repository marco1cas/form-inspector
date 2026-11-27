# Form Inspector

**Laboratorio educativo local para observar y analizar los datos que un formulario envía a un servidor HTTP en Python.**

## Objetivo
Demostrar, de forma práctica y segura, cómo un formulario HTML envía datos a un servidor local y cómo se pueden inspeccionar usando las DevTools del navegador.

## Requisitos
- Python 3.x (probado con 3.10+)
- No hay dependencias externas. Solo se usa la biblioteca estándar (`http.server`).

## Ejecución
1. Abre una terminal en la carpeta del proyecto.
2. Inicia el servidor:
   ```bash
   python python servidor.py examples/formulario.html
   ```
--- POST recibido ---
Cuerpo recibido: nombre=Ana&email=ana%40ejemplo.com&comentario=Hola
Campos interpretados: {'nombre': ['Ana'], 'email': ['ana@ejemplo.com'], 'comentario': ['Hola']}
