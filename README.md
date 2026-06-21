# 🏭 Pipeline ETL & FP&A Simulator: Optimización de Costos de Manufactura

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-0072C6?style=for-the-badge&logo=microsoft&logoColor=white)

> **Visualización Ejecutiva y Motor de Simulación Financiera para la Detección de Sobrecostos en Piso de Producción.**

---

## 📌 Resumen Ejecutivo

En la industria de la manufactura, el desfase entre el **Costo Estándar** (presupuestado) y el **Costo Real** (ejecutado) suele diluir los márgenes de ganancia sin que la dirección pueda detectarlo a tiempo. 

Este proyecto resuelve dicho problema mediante un **End-to-End Analytics Pipeline**:
1. **Ingesta y limpieza** de datos transaccionales de materia prima y mano de obra.
2. **Modelado Relacional** (Esquema Estrella) en SQLite.
3. **Cálculo de Variaciones Financieras** automatizado vía Vistas SQL.
4. **Dashboard de FP&A** (*Financial Planning & Analysis*) con un motor de simulación de riesgo inflacionario en Power BI.

---

## 📊 Arquitectura del Proyecto

### 1. Stack Tecnológico
* **Orquestación & Limpieza:** Python (`pandas`, `numpy`).
* **Almacenamiento:** SQLite3 (Base de datos portable).
* **Transformación:** SQL puro (DDL, DML, Cruces relacionales).
* **BI & Data Viz:** Power BI Desktop + DAX Avanzado.

---

## 💡 Hallazgos Clave del Negocio (Caso Práctico)

Al analizar la base de datos de producción con un costo real acumulado de **$124,000 USD**, el modelo detectó lo siguiente:

* **Desviación Global:** Sobrecosto neto de **+$2,000 USD** por encima del presupuesto estándar `(🔴 SOBRECOSTO)`.
* **Foco Rojo (Materia Prima):** El **Producto_B** y el **Producto_A** son los principales destructores de margen, acumulando la totalidad de las desviaciones negativas.
* **Amortiguador Operativo:** El **Producto_C** operó con un alto nivel de eficiencia, generando un ahorro que mitigó el impacto global.
* **Auditoría Transaccional:** Se detectó un *outlier* en el piso de producción (Transacción en el rango de los \$600 USD) que duplicó su costo estándar esperado, sugiriendo un desperdicio anómalo de material o un error de captura en planta.
* **Test de Estrés Inflacionario:** Un aumento proyectado del **5.00%** en el costo de los proveedores impactará directamente al flujo de caja con **-$3,000 USD** adicionales.

---

## 🖥️ Vista Previa del Dashboard

![Dashboard de Costos de Manufactura](assets/dashboard_preview.png)

*(Nota: Archivo nativo `.pbix` y versión estática en `.pdf` disponibles en la carpeta `/dashboard` de este repositorio).*

---

## ⚙️ Estructura del Repositorio

```text
📁 manufacturing-cost-fpa-simulation/
│
├── 📁 data/                  # Datasets raw y limpios (.csv)
├── 📁 sql/                   # Scripts DDL y Vistas de transformación (.sql)
├── 📁 scripts/               # Scripts de Python para ETL e inserción (.py)
├── 📁 dashboard/             # Archivo .pbix de Power BI + Resumen en PDF
├── 📁 assets/                # Imágenes y recursos para la documentación
│
├── 📄 manufactura_costos.db  # Base de datos SQLite (100% replicable)
└── 📄 README.md              # Documentación principal
