# Automatización del proyecto

## Gestor de paquetes y dependencias

### Requisitos
- Que utilice [pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) para declarar dependencias del proyecto.
- Conservar las versiones resueltas de las dependencias para preparar el entorno de forma reproducible.
- Poder trabajar con la versión de Python requerida por el proyecto.S

### Criterios de elección
- Espacio que ocupa el gestor una vez instalado ya que no todos los usuarios tienen la misma capacidad de almacenamiento.
- Número de herramientas que hay que instalar y mantener para gestionar las dependencias y automatizar las tareas del proyecto.
- Tiempo necesario para preparar el entorno del proyecto.
- Tiempo de instalación del gestor, a esto le doy menos importancia porque la instalación no se realiza cada vez que se trabaja con el proyecto (siempre que la diferencia no sea súper grande).

### ¿Cómo realizo las pruebas?
Para estudiar las herramientas no uso ya contenedores como hacia antes, porque ya dispongo del entorno necesario en WSL. En mi caso tengo uv instalado, y además puedo comprobar directamente si las herramientas preparan el entorno del proyecto y permiten utilizar la versión de Python que este necesita.

Como mi proyecto actualmente no tiene dependencias externas, en lugar de comparar tiempos de descarga de paquetes me centro en comprobar qué herramienta me permite gestionar correctamente el entorno del proyecto y trabajar con pyproject.toml.

### Alternativas
#### uv
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en uv.lock.
He comprobado que puedo preparar el entorno de mi proyecto con uv y utilizar Python 3.14.10.

[Captura de comprobación con uv](capturas/uv-dependencias.png).

#### PDM
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en pdm.lock. Además, también permite definir tareas sin instalar otro gestor.
He realizado la comprobación sobre una copia de mi proyecto y he podido preparar el entorno utilizando Python 3.14.10.

[Captura de comprobación con PDM](capturas/pdm-dependencias.png).

#### Poetry
Permite gestionar las dependencias del proyecto mediante pyproject.toml y guardar las versiones en poetry.lock. También permite crear entornos virtuales y empaquetar el proyecto.

#### Hatch
Permite declarar las dependencias en pyproject.toml, gestionar entornos y definir tareas.

#### Pixi
Permite declarar dependencias en pyproject.toml y guardar versiones en pixi.lock. También permite gestionar paquetes de otros lenguajes y ejecutar tareas.

### Espacio ocupado
Utilizo du -sk para medir el espacio ocupado por los gestores una vez instalados en WSL.

| Gestor | Versión | Espacio (KiB) |
| --- | --- | ---: |
| uv (incluyendo uvx) | 0.13.12 | 38420 |
| PDM | 2.29.8 | 35964 |
| Poetry | 2.5.3 | 67504 |
| Hatch | 1.18.2 | 82416 |
| Pixi | 0.86.0 | 72452 |

- [Medición de uv y PDM](capturas/espacio-uv-pdm.png).
- [Medición de Poetry y Hatch](capturas/espacio-poetry-hatch.png).
- [Medición de Pixi](capturas/espacio-pixi.png).

El espacio que ocupaban los gestores me parecía un aspecto importante a considerar. PDM y uv son los gestores que ocupan menos espacio. Como ninguno de los gestores supera los 81 MiB y viendo las diferencias que tienen no creo que esto sea suficiente para descartar ninguna alternativa.

### Comparación de la preparación del entorno

Para comparar uv junto con Poe frente a PDM utilizo dos copias temporales de mi proyecto. Las herramientas y Python ya están
instalados.

| Comprobación | uv + Poe | PDM |
| --- | --- | --- |
| Preparación del entorno | 0,059 s | 1,341 s |

- [Prueba con uv y Poe](capturas/uv-poe-preparacion.png).
- [Prueba con PDM](capturas/pdm-preparacion.png).

Con uv la preparación del entorno ha tardado menos en esta prueba.
Con PDM he incluido también la selección del intérprete de Python.
Estos tiempos son orientativos y no incluyen la instalación de
las herramientas.

### Elección gestor de paquetes y dependencias
Tras ver las alternativas PDM y uv son los gestores que
menos espacio ocupan, pero no considero que las diferencias
de almacenamiento sean lo suficientemente grandes como
para descartar el resto de herramientas.
Tanto uv como PDM me han permitido preparar el entorno del proyecto
y trabajar con Python 3.14. Aunque con uv he obtenido un tiempo
de preparación menor, las pruebas no se han realizado exactamente
en las mismas condiciones.
Por ahora voy a mantener uv, pero tendré en cuenta que PDM también permite
automatizar tareas sin instalar otro gestor. Tomaré la decisión
definitiva tras estudiar los gestores de tareas, ya que me interesa
reducir la cantidad de herramientas necesarias para el proyecto.

## Gestor de tareas
Para comprobar que la sintaxis de mi código es correcta hay que ejecutar los comandos manualmente. Necesito poder realizar esta comprobación mediante una misma orden.

### Criterios de elección
- Tiempo que añade la herramienta al comprobar la sintaxis del código, ya que esta comprobación se realizará cada vez que se hagan cambios.
- Necesidad de instalar herramientas adicionales, quiero reducir herramientas que instalar y mantener.
- Espacio que ocupan las herramientas adicionales que necesitemos incorporar.
Para comparar los tiempos de ejecución utilizaré directamente los fuentes de mi proyecto desde WSL.

### Alternativas

#### GNU Make
Necesita otra herramienta para gestionar las dependencias de Python.

#### Poe the Poet
Poe the Poet permite definir las tareas dentro de pyproject.toml y trabajar conjuntamnete con uv.

#### PDM
PDM permite gestionar las dependencias y definir tareas dentro de pyproject.toml sin necesitar otro gestor.

#### Hatch
Permite gestionar entornos de Python y definir tareas asociadas a ellos.

#### Pixi
Permite gestionar dependencias y ejecutar tareas dentro de los entornos que prepara.

### Comprobación sobre los fuentes

Para comparar Make y Poe utilizo Python 3.14.10 y compruebo la sintaxis de los fuentes de mi proyecto.

También he probado PDM sobre una copia de los fuentes de mi proyecto, definiendo la tarea check dentro de pyproject.toml. Obtengo un código de salida 0.

| Gestor | Tiempo de ejecución |
| --- | ---: |
| Sin gestor de tareas | 1,000 s |
| GNU Make | 0,434 s |
| Poe the Poet | 0,394 s |
| PDM | 0,364 s |
| Hatch | 0,228 s |
| Pixi | 0,415 s |

- [Captura de la comparación](capturas/comparacion-make-poe.png).
- [Captura de la comprobación con PDM](capturas/pdm-comprobacion.png).
- [Prueba con PDM](capturas/pdm-preparacion.png).
- [Comprobación con Hatch](capturas/hatch-comprobacion.png).
- [Comprobación con Pixi](capturas/pixi-comprobacion.png).

Estos tiempos son orientativos y no determina qué herramienta es más rapida de forma habitual.

### Espacio ocupado y herramientas adicionales
Para conocer el espacio que supone incorporar Poe como gestor de tareas utilizo du -sk y obtengo 4604 KiB.
[Medición del espacio ocupado por Poe](capturas/espacio-poe.png).

Utilizo también las mediciones que he realizado anteriormente
de los gestores de dependencias.

| Gestores | Número de gestores | Espacio (KiB) |
| --- | ---: | ---: |
| uv + Poe | 2 | 43024 |
| PDM | 1 | 35964 |
| Hatch | 1 | 82416 |
| Pixi | 1 | 72452 |

### Elección
Mantengo Poe the Poet porque me permite definir las tareas en
el mismo fichero pyproject.toml que utilizo para las dependencias.
Aunque PDM permite gestionar las dependencias y las tareas con
una sola herramienta, en las pruebas realizadas no he observado
una ventaja relevante al comprobar la sintaxis.
Como ya tengo configurado uv y he comprobado que funciona
correctamente junto con Poe, prefiero mantener esta configuración
sin tener que modificar la gestión de dependencias del proyecto.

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