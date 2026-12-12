# Automatización del proyecto

## Gestor de paquetes y dependencias
Actualmente gestion-contenedores utiliza módulos de la biblioteca estándar de python y no tiene dependencias externas.

### Criterios de elección
- Que utilice [pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) para declarar dependencias del proyecto.
- Conservar las versiones resueltas de las dependencias para preparar el entorno de forma reproducible.
- Poder trabajar con la versión de Python requerida por el proyecto.
- Tener en cuenta el coste de instalar las herramientas necesarias y la posibilidad de utilizar un mismo gestor para las dependencias y las tareas.

### ¿Cómo realizo las pruebas?
Para estudiar las herramientas no necesito usar contenedores, porque ya dispongo del entorno necesario en WSL. En mi caso tengo uv instalado, y además puedo comprobar directamente si las herramientas preparan el entorno del proyecto y permiten utilizar la versión de Python que este necesita.

Como mi proyecto actualmente no tiene dependencias externas, en lugar de comparar tiempos de descarga de paquetes me centro en comprobar qué herramienta me permite gestionar correctamente el entorno del proyecto y trabajar con pyproject.toml.

### Alternativas
#### uv
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en uv.lock.

En mi proyecto compruebo que:
- uv está disponible.
- uv lock --check valida el estado del fichero de bloqueo.
- uv sync --locked prepara el entorno sin modificar las versiones fijadas.
- uv run --no-sync python --version utiliza Python 3.14.10, que es la versión requerida por el proyecto.

[Captura de comprobación con uv](capturas/uv-dependencias.png).

#### PDM
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en pdm.lock. Además, también permite definir tareas, por lo que puede servirme tanto para dependencias como para automatización.

En una copia temporal del proyecto compruebo que:
- PDM está disponible.
- pdm lock --check valida el fichero de bloqueo.
- pdm sync --no-self prepara el entorno.
- pdm run python --version utiliza Python 3.14.10.

[Captura de comprobación con PDM](capturas/pdm-dependencias.png).

#### Poetry
Permite gestionar las dependencias del proyecto mediante pyproject.toml y guardar las versiones en poetry.lock. También permite crear entornos virtuales y empaquetar el proyecto.

#### Hatch
Permite declarar las dependencias en pyproject.toml, gestionar entornos y definir tareas.

#### Pixi
Permite declarar dependencias en pyproject.toml y guardar versiones en pixi.lock. También permite gestionar paquetes de otros lenguajes y ejecutar tareas.

### Elección gestor de paquetes y dependencias
Tras revisar las alternativas, las herramientas que mejor encajan con mi proyecto son uv y PDM, porque ambas trabajan con pyproject.toml y permiten preparar el entorno utilizando la versión de Python que necesita el proyecto.
Mi elección final es uv. La razón principal es que ya es la herramienta que estoy utilizando en el proyecto, genera el fichero uv.lock y permite preparar el entorno con uv sync --locked y ejecutar el Python del proyecto con uv run. Como actualmente el proyecto no tiene dependencias externas, no necesito cambiar a una herramienta más grande ni añadir complejidad innecesaria.
Además, aunque PDM también podría servirme, uv resulta suficiente para la gestión de paquetes y dependencias en el estado actual del proyecto.

## Gestor de tareas
Para comprobar que la sintaxis de mi código es correcta hay que ejecutar los comandos manualmente. Necesito poder realizar esta comprobación mediante una misma orden.

### Criterios de elección
- Tiempo que añade la herramienta al comprobar la sintaxis del código, ya que esta comprobación se realizará cada vez que se hagan cambios.
- Necesidad de instalar herramientas adicionales.
- Posibilidad de aprovechar el fichero pyproject.toml para definir las tareas.
Para comparar los tiempos de ejecución utilizaré directamente los fuentes de mi proyecto desde WSL.

### Alternativas

#### GNU Make
GNU Make permite definir las tareas en un fichero Makefile. En mi entorno de trabajo ya está instalado, por lo que no necesito instalar ninguna herramienta adicional.

#### Just
Just es una herramienta pensada para ejecutar tareas que se definen en un fichero llamado justfile. Al igual que Make necesita un fichero adicional.

#### Poe the Poet
Poe the Poet permite definir las tareas dentro de pyproject.toml, me interesa porque podría aprovechar el mismo fichero que utilizo para gestionar las dependencias.

#### Taskipy
Taskipy permite definir tareas dentro de pyproject.toml al igual que Poe the Poet.

#### Duty
Duty me resulta interesante porque permite definir las tareas directamente en Python dentro de un fichero llamado duties.py.

#### PDM
PDM permite gestionar las dependencias y definir tareas dentro de pyproject.toml sin necesitar otro gestor.

### Comprobación sobre los fuentes

Para comparar Make y Poe utilizo Python 3.14.10 y compruebo la sintaxis de los fuentes de mi proyecto.
- Sin gestor de tareas: 1,000 s.
- Con Make: 0,434 s.
- Con Poe: 0,394 s.

[Captura de la comparación](capturas/comparacion-make-poe.png).

Los tiempos obtenidos presentan variabilidad y no me permiten determinar qué herramienta es más rápida.
También he probado PDM sobre una copia de los fuentes de mi proyecto, definiendo la tarea check dentro de pyproject.toml. Obtengo un código de salida 0.

[Captura de la comprobación con PDM](capturas/pdm-comprobacion.png).

### Comparación de la preparación del entorno

Para comparar uv junto con Poe frente a PDM utilizo dos copias temporales de mi proyecto. Las herramientas y Python ya están
instalados.

| Comprobación | uv + Poe | PDM |
| --- | --- | --- |
| Preparación del entorno | 0,059 s | 1,341 s |
| Comprobación de sintaxis | 0,393 s | 0,364 s |

- [Prueba con uv y Poe](capturas/uv-poe-preparacion.png).
- [Prueba con PDM](capturas/pdm-preparacion.png).

Con uv la preparación del entorno ha tardado menos en esta prueba.
Con PDM he incluido también la selección del intérprete de Python.
En la comprobación de sintaxis la diferencia es de 29 ms.
Estos tiempos son orientativos y no incluyen la instalación de
las herramientas.

### Elección
He elegido Poe the Poet porque es el gestor de tareas que menos tiempo ha tardado en instalarse teniendo uv disponible con 1,200 s.
Aunque Make y Just tardan menos en ejecutar check, Poe me permite aprovechar el fichero pyproject.toml que utilizaré para gestionar las dependencias.
Me interesa reducir el tiempo de preparación de los futuros contenedores y tener las dependencias y las tareas definidas en un mismo fichero.

### Comprobación del funcionamiento de las tareas
Una vez que tengo configurados uv y Poe the Poet, compruebo que la instalaciónde dependencias y comprobación de sintaxis funcionan correctamente.

#### Comprobación con código correcto 
Ejecuto poe install paar preparar el entorno y después compruebo la sintaxis mediantet poe check.
Utilizo echo $? para conocer el código de salida. Obtengo un 0 por lo que ha terminado correctamente.
[Captura de comprobación correcta](capturas/check-final-correcto.png)

#### Comprobación con un error de sintaxis
Para comprobar que la tarea detecta errores, creo un fichero con un error de sintaxis, al ejecutar poe check obtengo un SyntaxError y un código de salida 1 indicando que ha fallado.
[Captura detección del error](capturas/check-final-error-sintaxis.png)

#### Comprobación tras eliminar el error
Elimino el fichero con error de sintaxis y vuelvo a ejecutar poe check. Obtengo de nuevo un código de salida 0. 
[Captura de la comprobación tras eliminar el error](capturas/check-final-recuperado.png)

### Comprobación desde un entorno limpio
Para verificar que las instrucciones del README son suficientes utilizo un contenedor nuevo. Descargo el repositorio e instalo las herramientas siguiendo las insrrucciones del README. Después ejecuto poe install y poe check, obteniendo un código de salida 0. De esta forma compruebo que puedo preparar el entorno y comprobar la sintaxis sin depender de la configuración de mi ordenador.
[Comprobación desde un entorno limpio](capturas/comprobacion-entorno-limpio.png).