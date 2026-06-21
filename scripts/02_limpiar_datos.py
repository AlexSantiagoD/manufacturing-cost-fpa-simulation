import pandas as pd
import numpy as np

print("Iniciando proceso de limpieza de datos...")

# 1. Cargar los datos
df_mat = pd.read_csv('data/materia_prima_sucia.csv')
df_mo = pd.read_csv('data/mano_obra_sucia.csv')

# ==========================================
# LIMPIEZA: TABLA DE MATERIA PRIMA
# ==========================================
# A. Tratar valores nulos (Imputación con la mediana)
mediana_costo = df_mat['Costo_Material'].median()
df_mat['Costo_Material'] = df_mat['Costo_Material'].fillna(mediana_costo)

# B. Corregir valores absurdos (Costo negativo)
df_mat['Costo_Material'] = df_mat['Costo_Material'].apply(lambda x: abs(x) if x < 0 else x)

# C. Estandarizar fechas a formato datetime
df_mat['Fecha'] = pd.to_datetime(df_mat['Fecha']).dt.date

# ==========================================
# LIMPIEZA: TABLA DE MANO DE OBRA
# ==========================================
# A. Forzar la conversión de 'Costo_Hora' a numérico (los errores se vuelven NaN)
df_mo['Costo_Hora'] = pd.to_numeric(df_mo['Costo_Hora'], errors='coerce')

# B. Llenar los NaN generados con el costo estándar ($15.50)
df_mo['Costo_Hora'] = df_mo['Costo_Hora'].fillna(15.50)

# C. Calcular el Costo Total de Mano de Obra
df_mo['Costo_Total_MO'] = df_mo['Horas_Trabajadas'] * df_mo['Costo_Hora']

# ==========================================
# EXPORTAR DATOS LIMPIOS
# ==========================================
df_mat.to_csv('data/materia_prima_limpia.csv', index=False)
df_mo.to_csv('data/mano_obra_limpia.csv', index=False)

print("¡Limpieza terminada! Archivos listos para la base de datos SQL.")
