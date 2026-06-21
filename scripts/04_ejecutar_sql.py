import sqlite3

print("Conectando a la base de datos para ejecutar transformaciones...")

# 1. Conectarnos a la base de datos que ya existe
conn = sqlite3.connect('manufactura_costos.db')
cursor = conn.cursor()

# 2. Leer tu archivo SQL
# Asegúrate de que la ruta coincida con donde guardaste tu archivo .sql
ruta_sql = 'sql/transformacion_costos.sql' 

try:
    with open(ruta_sql, 'r', encoding='utf-8') as archivo_sql:
        script_sql = archivo_sql.read()
        
    # 3. Ejecutar todo el script SQL de un jalón
    cursor.executescript(script_sql)
    conn.commit()
    print("¡Transformaciones ejecutadas y Vista creada con éxito!")

except FileNotFoundError:
    print(f"Error: No se encontró el archivo en la ruta '{ruta_sql}'. Revisa que la carpeta se llame 'sql'.")

finally:
    conn.close()