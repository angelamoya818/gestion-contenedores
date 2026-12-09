# Automatización del proyecto

## Gestor de paquetes y dependencias
Actualmente gestion-contenedores utiliza módulos de la biblioteca estándar de python y no tiene dependencias externas.

### Criterios de elección
-Que utilice [pyproject.toml](https://packaging.python.org/en/latest/specifications/pyproject-toml/) para declarar dependencias del proyecto.
-Permite la preparación reproducible del entorno cuando se incorporen dependencias externas.
-Minimizar el tiempo de instalación de la herramienta, ya que será necesario prepararla en los futuros entornos de integración continua.

### ¿Cómo realizo las pruebas?
Para comparar las herramientas parto de una imagen de Docker con Python 3.14 y curl. Realizo 3 instalaciones de cada herramienta en contenedores nuevos, utilizando el método de instalación que indica su documentación oficial. 
Me quedo con la mediana de los tres tiempos porque la velocidad de descarga puede variar entre pruebas.

### Alternativas
#### uv
Permite declarar las dependencias en pyproject.toml y conservar antiguas resueltas en las dependencias en uv.lock.
Para instalarlo he usado el comando que aparece en su [documentación oficial](https://docs.astral.sh/uv/getting-started/installation/):
curl -LsSf https://astral.sh/uv/install.sh | sh
He ejecutado este comando en tres contenedores nuevos y he obtenido estos tiempos:
- [Primera instalación](capturas/uv-oficial-1.png): 1,631 s.
- [Segunda instalación](capturas/uv-oficial-2.png): 1,266 s.
- [Tercera instalación](capturas/uv-oficial-3.png): 2,079 s.
Mediana: 1,631 s. Versión utilizada: 0.13.10.

#### PDM
Permite declarar las dependencias en pyproject.toml y guarda versiones resueltas en pdm.lock. También permite definir y ejecutar tareas, algo que tendré en cuenta cuando estudie los gestores de tareas. 
Para instalarlo he usado el comando que aparece en su [documentación oficial](https://pdm-project.org/latest/#installation):
curl -sSL https://pdm-project.org/install.sh | bash
- [Primera instalación](capturas/pdm-oficial-1.png): 16,911 s.
- [Segunda instalación](capturas/pdm-oficial-2.png): 14,332 s.
- [Tercera instalación](capturas/pdm-oficial-3.png): 14,898 s.
Mediana: 14,898 s. Versión utilizada: 2.29.7.

#### Poetry
Permite gestionar las dependencias del proyecto mediante pyproject.toml y guarda las versiones de las liberías en poetry.lock. También permite crear entornos virtuales y empaquetar el proyecto. 
Para instalarlo he utilizado el comando que aparece en su [documentación oficial](https://python-poetry.org/docs/#installation):
curl -sSL https://install.python-poetry.org | python3 -
- [Primera instalación](capturas/poetry-oficial-1.png): 15,199 s.
- [Segunda instalación](capturas/poetry-oficial-2.png): 15,977 s.
- [Tercera instalación](capturas/poetry-oficial-3.png): 19,480 s.
Mediana: 15,977 s. Versión utilizada: 2.5.2.

#### Hatch
Permite declarar las dependencias en pyproject.toml, gestionar los entornos y definir tareas. Sigiendo las indicaciones de su [documentación oficial](https://hatch.pypa.io/latest/install/#standalone-binaries) he descargado el programa ya compilado para Linux, lo he descomprimido y he comprobado que funciona.
Tambien he incluido dentro del tiempo de instalación la primera ejecución de hatch --help para comprobar que la herramienta está lista para utilizarse. En las herramientas anteriores, la comprobación de la versión se hizo fuera del tiempo medido. 
- [Primera instalación](capturas/hatch-oficial-1.png): 5,637 s.
- [Segunda instalación](capturas/hatch-oficial-2.png): 4,176 s.
- [Tercera instalación](capturas/hatch-oficial-3.png): 4,339 s.
Mediana: 4,339 s. Versión utilizada: 1.18.2.

#### Pixi
Permite declarar las dependencias en pyproject.toml y guaradar las versiones en pixi.lock. A diferencia de otras herramientas permite gestionar tanto paquetes de Python como paquetes de otros lenguajes y también ejecutar tareas. 
Para ejecutarlo he utilizado el comando que aparece en su [documentación oficial](https://pixi.prefix.dev/latest/installation/):
curl -fsSL https://pixi.sh/install.sh | sh
- [Primera instalación](capturas/pixi-oficial-1.png): 4,987 s.
- [Segunda instalación](capturas/pixi-oficial-2.png): 2,942 s.
- [Tercera instalación](capturas/pixi-oficial-3.png): 5,319 s.
Mediana: 4,987 s. Versión utilizada: 0.85.0.

### Elección gestor de paquetes y dependencias
Tras consultar la documentación de las cinco herramientas, he visto que todas permiten utilizar pyproject.toml y conservar versiones de las dependencias. Como ahora mismo mi proyecto no utiliza librerías externas el criterio por el que puedo decidir es el tiempo que tardan en instalarse. 
Mi elección final es uv, ya que hah obtenido una mediana de 1,631 s, frente a los 4,339 s de Hatch, 4,987 s de Pixi, los 14,898 s de PDM y los 15,977 s de Poetry. Aunque Pixi permita gestionar paquetes de otros lenguajes como no necesito actualmente esa funcionalidad porque esta desarrollado únicamnete en Python mantendré uv.

## Gestor de tareas
Para comprobar que la sintaxis de mi código es correcta hay que ejecutar los comandos manualmente. Necesito poder realizar esta comprobación mediante una misma orden.

### Criterios de elección
- Tiempo de instalación de la herramienta, ya que más adelante tendré que preparar el proyecto en contenedores.
- Tiempo que añade la herramienta al comprobar la sintaxis del código ya que esta comprobación se realizará cada vez que se hagan cambios.
Como ya he decidido uv como gestor de dependencias tambien me interesa estudiar herramientas que permitan aprovechar el fichero pyproject.toml para definir tareas. 
Para comparar los tiempos de ejecución primero mediré lo que tarda la comprobación de sintaxis sin utilizar ningún gestor de tareas.
Para la elección del gestor de tareas voy a dar más importancia al tiempo de instalación y a la posibilidad de aprovechar el mismo fichero de configuración que al tiempo adicional de ejecución de check, siempre que este no suponga una demora significativa. Así reduzco el número de ficheros de configuración y facilito la preparación del entorno.

### Medición sin gestor de tareas
Antes de probar herraminetas, quiero saber cuánto tarda Python en comprobar la sintaxis directamente. 
Para ello he usado py_compile sobre el fichero dataclasses.py. Utilizaré este fichero en todas las pruebas para poder comparar los tiempos en las mismas condiciones. Realizo 10 ejecuciones en un contenedor Python 3.14.1o. El tiempo total obtenido es de 0,808 por lo que cada comprbación tarda 80,8 ms.
- [Captura medición](capturas/check-sin-gestor.png)

### Alternativas
#### GNU Make
GNU Make permite definir las tareas en un fichero Makefile. Como no estaba instalado en la imagen Docker que utilizo, lo intslae mediante el [paquete de Debian](https://packages.debian.org/stable/make?pow_referer=):
apt-get update && apt-get install -y make
- [Instalación](capturas/make-instalacion.png): 6,805 s. Versión 4.4.1.
- [Ejecución de check](capturas/make-check.png): las diez ejecuciones tardan 0,729 s.
Como en esta primera prueba el tiempo obtenido era menor que el de la ejecución sin gestor, he repetido ambas mediciones dentro del mismo contenedor.
- Sin gestor: 0,691 s en total, con una media de 69,1 ms.
- Con Make: 0,757 s en total, co n una media de 75,7 ms.
Make añade aproximadamente 6,6 ms a cada comprobación.
[Captura de la comprobación](capturas/make-comparacion.png).

#### Just
Just es una herramienta pensada paar ejecutar tereas que se definen en un fichero llamado justfile. 
Para instalarlo he utilizado el comando que aparece en su [documentación oficial](https://just.systems/man/en/pre-built-binaries.html):
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to /usr/local/bin
-[Instalación](capturas/just-instalacion.png): 2,327 s. Versión 1.59.0.
-[Primera comparación](capturas/just-comparacion.png): Primera comparación: las diez ejecuciones sin gestor tardan 0,601 s y con Just tardan 0,489 s.
Como el tiempo utilizado con Just era menor que sin utilizarlo h erepetido la prueba cambiando el orden de ejecución.
-[Segunda comparación](capturas/just-comparacion2.png): las diez ejecuciones sin gestor tardan 0,442 s y con Just tardan 0,504 s.
En la segunda prueba Just añade 6,2 ms por ejecución. La diferencia entre las dos pruebas no permite determinar con precisión el tiempo adicional que introduce la herramienta.

#### Poe the Poet
Poe the Poet permite definir las tearas dentro de pyproject.toml, me interesa porque podría aprovechar el mismo fichero que utlizaré para gestionar las dependencias. 
Sigiendo su [documentación oficial](https://poethepoet.natn.io/installation.html) he utilizado el siguiente comando para instalarlo:
uv tool install poethepoet
He utilizado la opción executor = "simple" para ejecutar directamente el comando de Python sin preparar otro entorno.
-[Instalación](capturas/poe-instalacion.png): 1,200 s. Versión 0.49.0.
-[Comparación](capturas/poe-comparacion.png): las diez ejecuciones sin gestor tardan 0,441 s y con Poe tardan 1,346 s.
Poe añade como 90,5 ms en cada comprobación.

#### Taskipy
Taskipy permite definir tareas dentro de pyproject.toml al igual que Poe the Poet. 
Para instalarlo he utilizado uv, que es el gestor que he elegido para mi proyecto:
uv tool install taskipy
-[Instalación](capturas/taskipy-instalacion.png): 1,862 s. Versión 1.14.1.
-[Comparación](capturas/taskipy-comparacion.png): las diez ejecuciones sin gestor tardan 0,744 s y con Taskipy tardan 1,670 s.
Taskipy añade 92,6 ms a cada comprobación. 

#### Duty
Duty me resulta interesante porque permite definir las tareas directamente en Python dentro de un fixhero llamado duties.py.
Siguendo la [documentación oficial](https://pawamoy.github.io/duty/#installation), lo he instalado utilizando uv:
uv tool install duty
-[Instalación](capturas/duty-instalacion.png): 1,466 s. Versión 1.10.1.
-[Comparación](capturas/duty-comparacion.png): las diez ejecuciones sin gestor tardan 0,642 s y con Duty tardan 1,958 s.
Duty añade aproximadamente 131,6 ms a cada comprobación. Al igual que en Poe y Taskipy no he incluido la instalación de uv en el tiempo. 

### Cómo realizo las pruebas
Para cada gestor de tareas realizo una instalación en un contenedor nuevo. espués ejecuto diez veces la tarea check y calculo la media. Comparo este resultado con el tiempo que tarda la comprobación sin utilizar el gestor, dentro del mismo contenedor.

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