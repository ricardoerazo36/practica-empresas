import pandas as pd
from sqlalchemy import create_engine

# 1. Configuración de la conexión
# PostgreSQL: 'postgresql://usuario:password@localhost/nombre_db'
engine = create_engine('postgresql://postgres:Rem0306005*@localhost/practicaEmpresas')

archivo_csv = 'data/database.csv'
nombre_tabla = 'datos_importados'
tamaño_bloque = 10000 # Ajusta según tu RAM

# 2. Carga por bloques
try:
    for i, chunk in enumerate(pd.read_csv(archivo_csv, chunksize=tamaño_bloque)):
        # El primer bloque crea la tabla (replace), los demás añaden datos (append)
        modo = 'replace' if i == 0 else 'append'
        
        chunk.to_sql(nombre_tabla, engine, if_exists=modo, index=False)
        print(f"Bloque {i+1} cargado: {(i+1) * tamaño_bloque} filas procesadas...")

    print("--- ¡Carga completada con éxito! ---")

except Exception as e:
    print(f"Error durante la carga: {e}")

from sqlalchemy import inspect

# Usando el mismo 'engine' que creamos antes
inspector = inspect(engine)
print(inspector.get_table_names())

# Leer las primeras 10 filas de la tabla
df_preview = pd.read_sql(f'SELECT * FROM {nombre_tabla} LIMIT 10', engine)

# Mostrar columnas y datos
print(df_preview)