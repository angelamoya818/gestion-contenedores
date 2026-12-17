# Automatización del proyecto

## Gestor de dependencias

### Requisitos
- Que utilice [pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) para declarar dependencias del proyecto.

### Criterios de elección
- Tiempo de instalación del gestor, porque en los siguientes objetivos habrá que trabajar con contenedores en los que puede ser necesario instalarlo desde cero. Cuanto menos tarde en instalarse menos tardarán en prepararse estos entornos.
- Tiempo de ejecución de la instalación de dependencias, porque es necesario para preparar el proyecto en nuevos entornos. Lo que pasa es que ahora mismo mi proyecto no tiene dependencias externas, así que voy a medir cuánto tarda cada gestor en comprobar que no hay nada que instalar.

### ¿Cómo realizo las pruebas?
- Para realizar las pruebas utilizo Ubuntu 24.04 mediante WSL. Como ya tengo los gestores instalados en mi ordenador, voy a utilizar una carpeta distinta para cada uno dentro de mi directorio de usuario para que las instalaciones que ya tengo no interfieran en las pruebas.
Para cada gestor voy a investigar las distintas formas de instalarlo e intentar encontrar la más rápida. Para medir cuánto tarda en descargarse e instalarse utilizo time y me quedo con el valor real, que indica el tiempo que ha pasado desde que comienza la instalación hasta que termina.
- Para medir el tiempo de ejecución de la instalación de dependencias voy a utilizar [Hyperfine](https://github.com/sharkdp/hyperfine), que me permite ejecutar varias veces una misma orden y obtener el tiempo medio. Realizaré 3 ejecuciones previas y 10 mediciones con cada gestor. Utilizaré copias del proyecto con los entornos ya preparados para evitar incluir en la medición el tiempo que tarda cada gestor en crearlos.

### Alternativas

#### uv
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en uv.lock. También permite gestionar versiones de Python y crear entornos virtuales.
Para instalar uv he visto que puedo hacerlo mediante pip, pipx o utilizando su [instalador oficial](https://docs.astral.sh/uv/getting-started/installation/). He utilizado su instalador oficial porque descarga el programa ya compilado y no tengo que instalar ninguna herramienta adicional.

#### PDM
Permite declarar las dependencias en pyproject.toml y guardar las versiones resueltas en pdm.lock. También permite gestionar versiones de Python y crear entornos virtuales.
Para instalar PDM he visto que puedo utilizar el instalador mediante Python o descargar el programa ya compilado mediante su [instalador oficial](https://pdm-project.org/latest/). He utilizado esta segunda opción para evitar tener que instalar las dependencias del propio gestor por separado también.

#### Poetry
Permite gestionar las dependencias del proyecto mediante pyproject.toml y guardar las versiones en poetry.lock. También permite crear entornos virtuales.
Al igual que en los otros gestores que estudé anteriormente la instalación de Poetry se puede hacer mediante pipx o utilizando su [instalador oficial](https://python-poetry.org/docs/). He utilizado el instalador porque ya tengo Python instalado y así evito tener que instalar pipx. También he desactivado la caché de pip para que no reutilice paquetes descargados anteriormente.

#### Hatch
Permite declarar las dependencias en pyproject.toml, gestionar entornos de Python y guardar las versiones resueltas en pylock.toml.
De nuevo he optado por utilizar el programa ya compilado para evitar instalar herramientas adicionales. En este caso lo he descargado directamente siguiendo las instrucciones de su [documentación oficial](https://hatch.pypa.io/latest/install/) y lo he descomprimido en la carpeta correspondiente.

#### Pixi
Permite declarar dependencias en pyproject.toml y guardar versiones en pixi.lock. También permite gestionar paquetes de otros lenguajes  y preparar entornos.
Otra vez he utilizado su [instalador oficial](https://pixi.sh/latest/installation/).

### Tiempo de instalación de los gestores

| Gestor | Versión | Tiempo de instalación | Captura |
| --- | --- | ---: | --- |
| uv | 0.13.12 | 2,412 s | [Prueba](capturas/uv-instalacion.png) |
| PDM | 2.29.8 | 15,112 s | [Prueba](capturas/pdm-instalacion.png) |
| Poetry | 2.5.3 | 12,462 s | [Prueba](capturas/poetry-instalacion.png) |
| Hatch | 1.18.2 | 0,918 s | [Prueba](capturas/hatch-instalacion.png) |
| Pixi | 0.86.0 | 2,674 s | [Prueba](capturas/pixi-instalacion.png) |

### Tiempo de ejecución de la instalación de dependencias

Como ya tengo los entornos preparados y mi proyecto no tiene dependencias externas, compruebo cuánto tarda cada gestor en realizar esta operación cuando no hay nada nuevo que instalar. Excluyo la instalación del propio proyecto.

| Gestor | Tiempo medio | Desviación típica | Captura |
| --- | ---: | ---: | --- |
| uv | 6,6 ms | 0,6 ms | [Prueba](capturas/uv-tiempo-dependencias.png) |
| PDM | 386,1 ms | 12,3 ms | [Prueba](capturas/pdm-tiempo-dependencias.png) |
| Poetry (primera prueba) | 653,7 ms | 80,2 ms | [Prueba](capturas/poetry-tiempo-dependencias-1.png) |
| Poetry (segunda prueba) | 693,4 ms | 129,7 ms | [Prueba](capturas/poetry-tiempo-dependencias-2.png) |
| Hatch | No medido | — | [Prueba](capturas/hatch-tiempo-dependencias.png) |
| Pixi | 52,9 ms | 10,7 ms | [Prueba](capturas/pixi-tiempo-dependencias.png) |

Al realizar la prueba con Poetry Hyperfine me avisó que había valores atípicos. Al realizar la prueba de nuevo para comprobar si volvía a pasar me ha aparecido el mismo aviso. Como los tiempos varían bastante  puesto ambas mediciones.
En el caso de Hatch no he podido realizar la medición, al ejecutar hatch dep lock me indica que no hay dependencias y no genera el fichero pylock.toml. Al intentar ejecutar hatch dep sync me pide ese fichero, por lo que no he podido realizar la misma prueba que con los demás gestores.
Para Pixi he especificado la versión de Python 3.14.10 para utilizar la misma que en las demás pruebas. Tenemos en cuenta que Pixi tambien gestiona Python como una dependencia del entorno.

### Conclusiones estudio gestor de dependencias
Hatch es el gestor que menos ha tardado en instalarse, seguido de uv y Pixi, aunque la diferencia era muy pequeña. Y Poetry y PDM han tardado más de 12 segundos en instalarse.
En cuanto al tiempo de ejecución de la instalación de dependencias, uv es el que menos ha tardado, seguido de Pixi. Tenemos que tener en cuenta que actualmente mi proyecto no tiene dependencias externas, por lo que estos resultados pueden cambiar cuando las tenga.
Por los resultados obtenidos, me decantaría por uv. Pero antes de tomar una decisión definitiva voy a estudiar los gestores de tareas porque algunas de las herramientas que he probado permiten gestionar tanto las dependencias como las tareas del proyecto.

## Gestor de tareas

### Criterios de elección
- Tiempo de instalación del gestor, por el mismo motivo que en los gestores de dependencias ya que puede ser necesario instalarlo desde cero en los siguientes objetivos.
- Tiempo que añade el gestor al comprobar la sintaxis del código, porque es una tarea que voy a realizar cada vez que haga cambios en mi proyecto.
- Posibilidad de aprovechar el fichero pyproject.toml que utilizo para gestionar las dependencias del proyecto para que pueda mantener la configuración de las dependencias y las tareas en un mismo fichero.

### ¿Cómo realizo las pruebas?
Para medir el tiempo de instalación utilizo el mismo procedimiento que con los gestores de dependencias. En el caso de PDM, Hatch y Pixi voya coger las mediciones que ya he realizado anteriormente.
Para comprobar cuanto tiempo añade cada gestor a la ejecución de la tarea check, primero voy a medir cuánto tarda Python en comprobar la sintaxis de los fuentes de mi proyecto directamente y después realizaré la misma comprobación utilizando cada gestor.
Al igual que en las pruebas anteriores utilizaré Hyperfine con 3 ejecuciones de calentamiento y 10 mediciones, utilizando Python 3.14.10 en todos los casos.

### Alternativas

#### GNU Make
Necesita otra herramienta para gestionar las dependencias de Python.
Como ya tengo Make instalado en Ubuntu, he descargado el paquete mediante apt y lo he descomprimido en una carpeta dentro de mi directorio de usuario. Así puedo medir cuánto tarda en descargarse y extraerse sin modificar la instalación que ya tengo y aprovechando las bibliotecas que tiene instaladas Ubuntu.
Aunque GNU Make ha obtenido buenos resultados en las pruebas necesita un fichero propio para definir las tareas como yo ya utilizo pyproject.toml para gestionar las dependencias del proyecto, me interesa aprovecharlo también para definir las tareas y evitar mantener otro fichero de configuración para la automatización.

#### Poe the Poet
Poe the Poet permite definir las tareas dentro de pyproject.toml y trabajar conjuntamnete con uv.
Para instalar Poe the Poet he utilizado uv quw es una de las opciones que ofrece su [documentación oficial](https://poethepoet.natn.io/installation.html) y es uno de los gestores de dependencias que estoy estudiando. He desactivado la caché para evitar que se reutilicen paquetes descargados anteriormente.

#### PDM
PDM permite gestionar las dependencias y definir tareas dentro de pyproject.toml sin necesitar otro gestor.

#### Hatch
Permite gestionar entornos de Python y definir tareas asociadas a ellos.

#### Pixi
Permite gestionar dependencias y ejecutar tareas dentro de los entornos que prepara.

#### Taskipy
Taskipy permite definir las tareas del proyecto dentro de pyproject.toml. Al igual que con Poe the Poet he utilizado uv para instalarlo y he desactivado la caché para que no reutilice paquetes descargados anteriormente.
[Documentación oficial](https://pypi.org/project/taskipy/).

### Tiempo de instalación de los gestores de tareas

| Gestor | Versión | Tiempo de instalación | Captura |
| --- | --- | ---: | --- |
| GNU Make | 4.3 | 0,555 s | [Prueba](capturas/make-instalacion.png) |
| PDM | 2.29.8 | 15,112 s | [Prueba](capturas/pdm-instalacion.png) |
| Hatch | 1.18.2 | 0,918 s | [Prueba](capturas/hatch-instalacion.png) |
| Pixi | 0.86.0 | 2,674 s | [Prueba](capturas/pixi-instalacion.png) |
| Poe the Poet | 0.49.0 | 0,519 s | [Prueba](capturas/poe-instalacion.png) |
| Taskipy | 1.14.1 | 1,349 s | [Prueba](capturas/taskipy-instalacion.png) |

### Tiempo de ejecución de la tarea check

He comprobado cuánto tarda Python en comprobar la sintaxis de los fuentes de mi proyecto sin utilizar ningún gestor de tareas. Utilizo este tiempo como referencia para calcular cuánto tiempo añade cada gestor.
Antes de realizar las pruebas con los gestores de tareas he medido cuánto tarda Python en comprobar la sintaxis de los fuentes de mi proyecto directamente obteniendo un tiempo medio de 34,5 ms.
[Comprobación de sintaxis sin gestor de tareas](capturas/check-sin-gestor.png).
En la columna tiempo añadido resto estos 34,5 ms al tiempo medio de ejecución de cada gestor. De esta forma puedo comprobar cuánto tiempo adicional supone utilizar cada herramienta porque  el tiempo que tarda Python en comprobar la sintaxis lo tendría igualmente.

| Gestor | Tiempo medio | Desviación típica | Tiempo añadido | Captura |
| --- | ---: | ---: | ---: | --- |
| GNU Make | 35,9 ms | 2,5 ms | 1,4 ms | [Prueba](capturas/check-make.png) |
| Poe the Poet | 95,6 ms | 3,2 ms | 61,1 ms | [Prueba](capturas/check-poe.png) |
| PDM | 334,7 ms | 24,1 ms | 300,2 ms | [Prueba](capturas/check-pdm.png) |
| Hatch | 148,2 ms | 9,6 ms | 113,7 ms | [Prueba](capturas/check-hatch.png) |
| Pixi | 154,3 ms | 218,9 ms | 119,8 ms | [Prueba](capturas/check-pixi.png) |
| Taskipy | 127,3 ms | 9,9 ms | 92,8 ms | [Prueba](capturas/check-taskipy.png) |

Al igual que con Poetry Hyperfine ha detectado valores atípicos al realizar la prueba con Pixi. He decidido conservar los resultados obtenidos aunque tendré en cuenta la elevada desviación típica a la hora de comparar los tiempos.

### Conclusiones estudio gestor de tareas
Poe the Poet y GNU Make son los gestores que menos han tardado en instalarse aunque hay que tener en cuenta que para instalar Poe the Poet ya tenía instalado uv.
En cuanto al tiempo de ejecución de la tarea check GNU Make es el que menos tiempo añade respecto a comprobar la sintaxis directamente con Python con una diferencia de 1,4 ms seguido de Poe the Poet y Taskipy.
Aunque GNU Make ha obtenido mejores resultados en la ejecución de check he decidido aprovechar el fichero pyproject.toml que ya utilizo para gestionar las dependencias y definir también las tareas del proyecto, evitando mantener otro fichero de configuración.
Entre las alternativas que me permiten hacerlo, Poe the Poet es el que menos ha tardado en instalarse con uv disponible y en ejecutar la tarea check.

### Comparación conjunta
Una vez estudiados los gestores de dependencias y de tareas por separado voy a comparar las distintas opciones teniendo en cuenta que algunos de los gestores que he probado permiten hacer ambas cosas.
Para GNU Make, Poe the Poet y Taskipyu utilizo uv como gestor de dependencias porque es el que mejores resultados ha obtenido en la ejecución de la instalación de dependencias y uno de los que menos ha tardado en instalarse.
Para calcular el tiempo de instalación de estas dos combinaciones sumo los tiempos que he obtenido anteriormente al instalar cada herramienta por separado.

| Gestores | Tiempo de instalación | Tiempo de ejecución de la instalación de dependencias | Tiempo de ejecución de check |
| --- | ---: | ---: | ---: |
| uv + GNU Make | 2,967 s | 6,6 ms | 35,9 ms |
| uv + Poe the Poet | 2,931 s | 6,6 ms | 95,6 ms |
| uv + Taskipy | 3,761 s | 6,6 ms | 127,3 ms |
| PDM | 15,112 s | 386,1 ms | 334,7 ms |
| Hatch | 0,918 s | No medido | 148,2 ms |
| Pixi | 2,674 s | 52,9 ms | 154,3 ms |

Los tiempos de instalación incluyen la descarga de las herramientas, por lo que pueden variar. En el caso de GNU Make he medido la descarga y extracción del paquete aprovechando las bibliotecas que ya tenía instaladas en Ubuntu.

### Elección
Finalmente me decanto por uv como gestor de dependencias y Poe the Poet como gestor de tareas.
Aunque PDM, Hatch y Pixi me permiten gestionar las dependencias y las tareas con una misma herramienta viendo los resultados obtenidos no considero que utilizar dos gestores suponga un inconveniente como para descartarlos.
Hatch es el que menos ha tardado en instalarse pero no he podido realizar la misma comprobación de dependencias que con el resto de gestores y tarda mas en ejecutar la tarea check. Con Pixi el tiempo de instalación es parecido al de uv junto con Poe the Poet, pero he obtenido tiempos medios mayores en las otras dos pruebas.
Entre utilizar uv con Taskipy o con Poe the Poet ambos me permiten aprovechar pyproject.toml, pero con Poe the Poet he obtenido menores tiempos tanto de instalación como de ejecución.
Respecto a GNU Make, aunque supone un ahorro de 59,7 ms al ejecutar check prefiero mantener la configuración de las tareas y las dependencias en un mismo fichero.
Teniendo en cuenta que actualmente mi proyecto no tiene dependencias externas, volveré a valorar esta decisión si al incorporarlas cambian las necesidades del proyecto.

### Comprobación del funcionamiento de las tareas

#### Comprobación desde una copia limpia del proyecto
Para comprobar que las tareas funcionan he utilizado una copia de los archivos del repositorio sin incluir el entorno virtual que ya tenía en mi ordenador.
He ejecutado make install para preparar el entorno y después make check para comprobar la sintaxis de los fuentes. Mediante echo $? he comprobado que la tarea ha terminado correctamente al obtener un código de salida 0.

[Comprobación de la instalación y la sintaxis](capturas/make-entorno-limpio.png).

#### Comprobación con un error de sintaxis
Para comprobar que la tarea detecta los errores he creado un fichero temporal con un error de sintaxis dentro de gestion_contenedores. Al ejecutar make check se muestra el error y obtengo un código de salida distinto de 0.

[Comprobación con un error de sintaxis](capturas/make-check-error.png).

#### Comprobación después de eliminar el error
He eliminado el fichero temporal y he vuelto a ejecutar make check. En este caso vuelvo a obtener un código de salida 0.

[Comprobación después de eliminar el error](capturas/make-check-recuperado.png).