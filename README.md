# Python Learning Path

Bienvenido a tu repositorio de aprendizaje de Python. Este proyecto está diseñado para guiarte desde los conceptos básicos hasta temas avanzados mediante ejercicios prácticos y pruebas automáticas.

## Cómo empezar

1.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Ver tu progreso**:
    ```bash
    python main.py dashboard
    ```
    Esto abrirá una página web donde podrás ver tus ejercicios y su estado.

3.  **Resolver un ejercicio**:
    - Navega a la carpeta `exercises/`.
    - Abre el archivo del ejercicio (ej: `ex01_hello.py`).
    - Sigue las instrucciones en los comentarios y escribe tu código.
    - Verifica tu solución ejecutando:
      ```bash
      python main.py check exercises/level_01_basics/ex01_hello.py
      ```
      (O usa el botón de verificar en el dashboard web).

4.  **Guardar tu progreso en GitHub**:
    ```bash
    python main.py sync
    ```

## Estructura

- `exercises/`: Aquí es donde trabajarás.
- `src/`: Código fuente del sistema de aprendizaje (no necesitas modificar esto).
- `main.py`: Tu herramienta principal de control.
