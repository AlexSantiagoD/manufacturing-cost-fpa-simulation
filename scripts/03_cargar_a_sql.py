import pandas as pd
import sqlite3

print("Conectando a la base de datos SQLite...")
# Esto creará un archivo llamado 'manufactura_costos.db' en tu carpeta
conn = sqlite3.connect('manufactura_costos.db')
cursor = conn.cursor()

# 1. Cargar los CSV limpios que generamos antes
df_mat = pd.read_csv('data/materia_prima_limpia.csv')
df_mo = pd.read_csv('data/mano_obra_limpia.csv')

# 2. Enviar los datos a tablas SQL
df_mat.to_sql('fact_materia_prima', conn, if_exists='replace', index=False)
df_mo.to_sql('fact_mano_obra', conn, if_exists='replace', index=False)

# 3. Crear una tabla de Dimensión de Productos (Catálogo) con Costos Estándar
# Esto es vital para las mejores prácticas de modelado en Power BI (Esquema Estrella)
cursor.execute('''
CREATE TABLE IF NOT EXISTS dim_productos (
    Producto TEXT PRIMARY KEY,
    Costo_Estandar_Material REAL,
    Costo_Estandar_MO REAL
)
''')

# Insertar costos estándar de referencia para calcular varianzas después
costos_estandar = [
    ('Producto_A', 120.0, 124.0), # (Producto, Mat_Estandar, MO_Estandar)
    ('Producto_B', 115.0, 124.0),
    ('Producto_C', 125.0, 124.0)
]

cursor.executemany('''
INSERT OR REPLACE INTO dim_productos (Producto, Costo_Estandar_Material, Costo_Estandar_MO)
VALUES (?, ?, ?)
''', costos_estandar)

conn.commit()
conn.close()

print("¡Base de datos 'manufactura_costos.db' creada y poblada con éxito!")