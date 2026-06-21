-- ====================================================================
-- PROYECTO: OPTIMIZACIÓN DE COSTOS DE MANUFACTURA
-- OBJETIVO: Unificar costos reales, traer costos estándar y calcular desviaciones.
-- ====================================================================

-- Eliminar la vista si ya existe para evitar errores de duplicación
DROP VIEW IF EXISTS vista_analisis_costos;

-- Crear Vista que unifica la información
CREATE VIEW vista_analisis_costos AS
SELECT 
    mp.ID_Transaccion,
    mp.Fecha,
    mp.Producto,
    mp.Proveedor,
    
    -- Costos Reales extraídos de las tablas transaccionales
    ROUND(mp.Costo_Material, 2) AS Costo_Real_Material,
    ROUND(mo.Costo_Total_MO, 2) AS Costo_Real_Mano_Obra,
    ROUND(mp.Costo_Material + mo.Costo_Total_MO, 2) AS Costo_Real_Total,
    
    -- Costos Estándar traídos de nuestra tabla de dimensión
    dp.Costo_Estandar_Material,
    dp.Costo_Estandar_MO,
    ROUND(dp.Costo_Estandar_Material + dp.Costo_Estandar_MO, 2) AS Costo_Estandar_Total,
    
    -- Cálculos de Variaciones o Desviaciones Financieras (Real vs Estándar)
    -- Un valor positivo significa que gastamos MÁS de lo planeado (Iniciativa de ahorro necesaria)
    ROUND(mp.Costo_Material - dp.Costo_Estandar_Material, 2) AS Variacion_Material,
    ROUND(mo.Costo_Total_MO - dp.Costo_Estandar_MO, 2) AS Variacion_Mano_Obra,
    ROUND((mp.Costo_Material + mo.Costo_Total_MO) - (dp.Costo_Estandar_Material + dp.Costo_Estandar_MO), 2) AS Variacion_Total

FROM fact_materia_prima mp
INNER JOIN fact_mano_obra mo 
    ON mp.ID_Transaccion = mo.ID_Transaccion
INNER JOIN dim_productos dp 
    ON mp.Producto = dp.Producto;

-- ====================================================================
-- CONSULTAS DE VERIFICACIÓN (Para asegurar que la vista funciona)
-- ====================================================================
-- 1. Ver los primeros 10 registros de la vista consolidada
-- SELECT * FROM vista_analisis_costos LIMIT 10;

-- 2. Análisis Agrupado: ¿Qué producto tiene mayor desviación de costos acumulada?
-- SELECT 
--     Producto,
--     SUM(Costo_Real_Total) AS Total_Real,
--     SUM(Costo_Estandar_Total) AS Total_Estandar,
--     SUM(Variacion_Total) AS Desviacion_Acumulada
-- FROM vista_analisis_costos
-- GROUP BY Producto;
