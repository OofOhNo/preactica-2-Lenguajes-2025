
import csv
import os
import json
from datetime import datetime
from collections import defaultdict, Counter

#nombre del archivo
archivo = 'actividad_2.csv'

#inicializacion de contadores
conteo_dias = Counter()
conteo_campeones = Counter()
conteo_finde = Counter()
resumen = defaultdict(lambda: defaultdict(int))

#primera y ultima fecha para despues sacar cuantos dias pasaron
primera_fecha = None
ultima_fecha = None

#procesamiento del archivo
with open(archivo, newline='', encoding='utf-8') as f:
    lector = csv.DictReader(f)
    for fila in lector:

        #timestamp convertido a algo manejable
        fecha = datetime.strptime(fila['timestamp'], '%Y-%m-%d %H:%M:%S')
        dia_semana = fecha.strftime('%A').lower()
        campeon = fila['campeon']

        #registramos la primera fecha una vez y la ultima se va actualizando
        if primera_fecha is None:
            primera_fecha = fecha
        ultima_fecha = fecha

        #contadores
        conteo_dias[dia_semana] += 1
        conteo_campeones[campeon] += 1
        resumen[dia_semana][campeon] += 1

        #si es finde lo contamos aparte
        if dia_semana in ('saturday', 'sunday'):
            conteo_finde[campeon] += 1


#analizacion de datos ya contados
max_sesiones = max(conteo_dias.values())
dias_mas_sesiones = [d for d, c in conteo_dias.items() if c == max_sesiones]

dias_transcurridos = (ultima_fecha - primera_fecha).days

campeon_mas_entreno = max(conteo_campeones, key=conteo_campeones.get)
promedio_dia = sum(conteo_dias.values()) / len(conteo_dias)

campeon_finde = max(conteo_finde, key=conteo_finde.get) if conteo_finde else None


#carpeta para guardar las salidas
os.makedirs('salida', exist_ok=True)


#archivo csv con cantidad de entrenamientos por campeon
with open('salida/entrenamientos_por_campeon.csv', 'w', newline='', encoding='utf-8') as f:
    escritor = csv.writer(f)
    escritor.writerow(['campeon', 'cantidad'])
    for c, n in conteo_campeones.items():
        escritor.writerow([c, n])


#json
json_data = {
    'total_registros': sum(conteo_dias.values()),
    'dias': resumen
}

with open('salida/resumen.json', 'w', encoding='utf-8') as f:
    json.dump(json_data, f, indent=4)


#muestra de lo pedidio
print('dias con mas sesiones:', dias_mas_sesiones)
print('dias transcurridos entre primer y ultimo entrenamiento:', dias_transcurridos)
print('campeon que mas entreno:', campeon_mas_entreno)
print('promedio de entrenamientos por dia:', round(promedio_dia, 2))
print('campeon que mas entrena fines de semana:', campeon_finde)
