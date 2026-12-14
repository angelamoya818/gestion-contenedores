# Automatización del proyecto

## Gestor de dependencias

### Requisitos
- Que utilice [pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) para declarar dependencias del proyecto.
- Conservar las versiones resueltas de las dependencias para preparar el entorno de forma reproducible.
- Poder trabajar con la versión de Python requerida por el proyecto.

### Criterios de elección
- Espacio que ocupa el gestor una vez instalado ya que no todos los usuarios tienen la misma capacidad de almacenamiento.
- Tiempo necesario para preparar el entorno del proyecto.

### ¿Cómo realizo las pruebas?
Para estudiar las herramientas utilizo WSL porque ya dispongo del entorno necesario y puedo realizar las pruebas directamente sobre el proyecto o copias temporales de este.
Como mi proyecto actualmente no tiene dependencias externas, en lugar de comparar tiempos de descarga de paquetes me centro en comprobar qué herramienta me permite gestionar correctamente el entorno del proyecto y utilizar la versión de Python que necesita.
Para medir el espacio que ocupan lso gestores una vez instalados utilizo du -sk y para medir el tiempo para preparar el entorno uso time.

### Alternativas
#### uv
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en uv.lock.
También permite gestionar versiones de Python y crear entornos virtuales.

#### PDM
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en pdm.lock. 
También permite gestionar versiones de Python y crear entornos virtuales.

#### Poetry
Permite gestionar las dependencias del proyecto mediante pyproject.toml y guardar las versiones en poetry.lock. También permite crear entornos virtuales.

#### Hatch
Permite declarar las dependencias en pyproject.toml, gestionar entornos de Python y guardar las versiones resueltas en pylock.toml.

#### Pixi
Permite declarar dependencias en pyproject.toml y guardar versiones en pixi.lock. También permite gestionar paquetes de otros lenguajes  y preparar entornos.

### Comprobación de los requisitos

#### uv
He comprobado que puedo preparar el entorno de mi proyecto con uv y utilizar Python 3.14.10.

[Captura de comprobación con uv](capturas/uv-dependencias.png).

#### PDM
He realizado la comprobación sobre una copia de mi proyecto y he podido preparar el entorno utilizando Python 3.14.10.

[Captura de comprobación con PDM](capturas/pdm-dependencias.png).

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

Para comparar uv frente a PDM utilizo dos copias temporales de mi proyecto. Las herramientas y Python ya están instaladas.

| Gestor | Tiempo de preparación del entorno |
| --- | ---: |
| uv | 0,059 s |
| PDM | 1,341 s |

- [Prueba con uv](capturas/uv-poe-preparacion.png).
- [Prueba con PDM](capturas/pdm-preparacion.png).

Con uv la preparación del entorno ha tardado menos en esta prueba.
Con PDM he incluido también la selección del intérprete de Python.
Estos tiempos son orientativos y no incluyen la instalación de
las herramientas.

### Conclusiones estudio gestor de dependencias
Tras ver las alternativas PDM y uv son los gestores que menos espacio ocupan, pero no considero que las diferencias de almacenamiento sean lo suficientemente grandes como para descartar el resto de herramientas.
Tanto uv como PDM me han permitido preparar el entorno del proyecto y trabajar con Python 3.14. Aunque con uv he obtenido un tiempo de preparación menor, las pruebas no se han realizado exactamente en las mismas condiciones.
Por ahora voy a mantener uv, pero tendré en cuenta que PDM también permite
automatizar tareas sin instalar otro gestor. Tomaré la decisión definitiva tras estudiar los gestores de tareas, ya que me interesa
reducir la cantidad de herramientas necesarias para el proyecto.

## Gestor de tareas

### Requisitos
- Poder definir y ejecutar las tareas del proyecto mediante una misma orden.

### Criterios de elección
- Tiempo que añade la herramienta al comprobar la sintaxis del código, ya que esta comprobación se realizará cada vez que se hagan cambios.
- Necesidad de instalar herramientas adicionales, quiero reducir herramientas que instalar y mantener.
- Espacio que ocupan las herramientas adicionales que necesitemos incorporar. 

### ¿Cómo realizo las pruebas?
Para comparar los tiempos de ejecución utilizo directamente los fuentes de mi proyecto desde WSL. Utilizo time para medir lo que tarda cada gestor en ejecutar la tarea check y du -sk para medir el espacio ocupado por las herramientas.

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
También he probado PDM, Hatch y Pixi sobre copias de los fuentes de mi proyecto, definiendo la tarea check dentro de pyproject.toml. En los tres casos obtengo un código de salida 0.
Para las pruebas utilizo Python 3.14.10 excepto con Pixi, que utiliza Python 3.14.11.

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

### Conclusiones estudio gestor de tareas
Hatch es el gestor con el que he obtenido el menor tiempo de ejecución, pero todos los gestores que he probado tardan menos de medio segundo en comprobar la sintaxis de los fuentes de mi proyecto. No considero que las diferencias de tiempo obtenidas sean lo suficientemente grandes como para elegir una herramienta frente a otra, teniendo en cuenta además las diferencias en las condiciones de las pruebas. 
El espacio que supone incorporar Poe tampoco me parece demasiado elevado, tendré en cuenta el número de herramientas que necesito instalar y mantener para gestionar tanto las dependencias como las tareas del proyecto.

## Elección de las herramientas

### Comparación conjunta
Una vez estudiados los gestores de dependencias y los gestores de tareas, comparo las distintas combinaciones de herramientas.
Me interesa reducir el número de gestores que tengo que instalar
y mantener para trabajar con mi proyecto.

| Gestores | Número de gestores | Espacio (KiB) | Tiempo de check |
| --- | ---: | ---: | ---: |
| uv + Poe | 2 | 43024 | 0,394 s |
| uv + Make | 2 | No medido | 0,434 s |
| PDM | 1 | 35964 | 0,364 s |
| Hatch | 1 | 82416 | 0,228 s |
| Pixi | 1 | 72452 | 0,415 s |

### Elección
Tras realizar las pruebas no considero que las diferencias de espacio ocupado y tiempo de ejecución sean suficientemente grandes como para determinar la elección de las herramientas. Le doy más importancia al número de gestores que necesito instalar y mantener para trabajar con mi proyecto.
PDM, Hatch y Pixi me permiten gestionar las dependencias y las tareas con una misma herramienta. Me decanto por PDM porque he podido comprobar que cumple los requisitos que había establecido para el gestor de dependencias y que permite automatizar la comprobación de sintaxis de mi proyecto, además de ser la configuración que menos espacio ocupa de las
que he medido.

### Comprobación del funcionamiento de las tareas
Ya con PDM instalado compruebo que la instalación de dependencias y la comprobación de sintaxis funcionan bien.

### Comprobación con código correcto
Ejecuto pdm run install para preparar el entorno y después compruebo la sintaxis mediante pdm run check. Utilizo echo $? para conocer el código de salida. Obtengo un 0 por lo que ha terminado correctamente.

[Captura de comprobación correcta](capturas/pdm-check-correcto.png).

#### Comprobación con un error de sintaxis
Para comprobar que la tarea detecta errores, creo un fichero con un error de sintaxis. Al ejecutar pdm run check obtengo un SyntaxError y un código de salida 1 indicando que ha fallado.

[Captura detección del error](capturas/pdm-check-error.png).

#### Comprobación tras eliminar el error
Elimino el fichero con error de sintaxis y vuelvo a ejecutar pdm run check. Obtengo de nuevo un código de salida 0.

[Captura de la comprobación después de eliminar el error](capturas/pdm-check-recuperado.png).

### Comprobación desde un entorno limpio
Para verificar que las instrucciones del README son suficientes utilizo una copia del repositorio y un directorio personal temporal en WSL.
Al intentar instalar PDM con el instalador inicial obtengo un error porque no encuentra un ejecutable para la versión seleccionada. Utilizo el instalador mediante Python y modifico las instrucciones del README.
Después preparo el entorno y ejecuto pdm run check, obteniendo un código de salida 0. De esta forma compruebo que puedo realizar estas operaciones.

[Comprobación desde un entorno limpio](capturas/pdm-entorno-limpio.png).