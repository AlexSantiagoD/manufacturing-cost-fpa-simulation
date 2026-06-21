import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Configuración inicial
np.random.seed(42)
num_registros = 500
productos = ['Producto_A', 'Producto_B', 'Producto_C']

# 1. Generar Fechas (con algunos duplicados intencionales)
fechas = [datetime(2026, 5, 1) + timedelta(days=random.randint(0, 30)) for _ in range(num_registros)]

# 2. Datos de Materia Prima (con valores nulos)
df_materiales = pd.DataFrame({
    'ID_Transaccion': range(1, num_registros + 1),
    'Fecha': fechas,
    'Producto': np.random.choice(productos, num_registros),
    'Costo_Material': np.random.normal(120, 15, num_registros), # Costo promedio 120
    'Proveedor': np.random.choice(['Prov_X', 'Prov_Y', 'Prov_Z'], num_registros)
})
# Inyectar errores: Valores nulos y un costo negativo imposible
df_materiales.loc[10:20, 'Costo_Material'] = np.nan 
df_materiales.loc[50, 'Costo_Material'] = -500.0

# 3. Datos de Mano de Obra (con tipos de datos incorrectos)
df_mano_obra = pd.DataFrame({
    'ID_Transaccion': range(1, num_registros + 1),
    'Horas_Trabajadas': np.random.normal(8, 1.5, num_registros),
    'Costo_Hora': ['15.50' if i % 5 != 0 else 'Error_TyP0' for i in range(num_registros)] # Strings mezclados con texto
})

# Exportar a la carpeta data
df_materiales.to_csv('data/materia_prima_sucia.csv', index=False)
df_mano_obra.to_csv('data/mano_obra_sucia.csv', index=False)

print("¡Archivos sucios generados con éxito en la carpeta /data!")

