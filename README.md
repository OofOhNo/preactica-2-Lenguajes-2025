# preactica-2-Lenguajes-2025

readme

esto procesa un archivo llamado actividad_2.csv que contiene registros de entrenamientos de campeones de league of legends con su fecha y hora. el objetivo es analizar la informacion sin cargar todo el archivo en memoria, trabajando linea por linea y generando resultados y archivos de salida.

que hace el programa

1 lee el archivo solo una vez
2 convierte el timestamp en una fecha util para sacar el dia de la semana
3 cuenta cuantas sesiones hubo por dia de la semana
4 cuenta cuantas veces entreno cada campeon
5 identifica cual es el campeon que mas entreno
6 calcula cuantos dias pasaron entre el primer y ultimo entrenamiento registrado
7 calcula el promedio de entrenamientos por dia
8 identifica quien entreno mas durante sabados y domingos
9 crea una carpeta llamada salida
10 dentro de salida guarda
    un archivo csv con campeon y cantidad de entrenamientos
    un archivo json con un resumen por cada dia indicando cuantos entrenamientos tuvo cada campeon

requisitos para correrlo

python 3 instalado
el archivo actividad_2.csv debe estar en la misma carpeta que el script
no hace falta instalar librerias externas, todo es parte de la libreria estandar

como ejecutarlo

abrir una terminal o consola
moverse hasta la carpeta donde esta el archivo .py usando cd
ejecutar
python nombre_del_script.py
cuando termina, revisar la carpeta salida, ahi se veran los dos archivos generados
