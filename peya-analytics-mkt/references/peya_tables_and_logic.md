# Referencia de Tablas y Lógica de Negocio de PedidosYa (MKT/BigQuery)

Este documento de referencia contiene la estructura detallada de datos, clústeres, particiones, reglas de joins y lógica de negocio corporativa para el ecosistema de datos de PedidosYa.

---

## 1. Matriz de Decisión de Tablas (Analytics Routing)

Usa esta matriz para seleccionar la combinación óptima de tablas según el requerimiento:

| Análisis / Métrica Requerida | Tabla Principal (Fact / Core) | Tablas Complementarias (Joins) |
| :--- | :--- | :--- |
| **Órdenes, GMV, Cancelaciones, Frecuencia** | `peya-bi-tools-pro.il_core.fact_orders` | `il_core.dim_partner`, `il_payments.fact_payments_data` |
| **Métodos de Pago, Transacciones, Cobros** | `peya-bi-tools-pro.il_payments.fact_payments_data` | `il_core.fact_orders`, `cl_payments.card_bin` |
| **Atributos de Locales, Marcas, Franquicias y Darkstores** | `peya-bi-tools-pro.il_core.dim_partner` | `peya-argentina.automated_tables_reports.partners_peya_arg` |
| **Sesiones, Funnel Perseus, CVR** | `peya-bi-tools-pro.il_sessions.fact_perseus_sessions` | `il_sessions.perseus_fact_partner_funnel`, `il_core.dim_partner` |
| **Status Usuario Argentina (Acq/React/Existing)** | `peya-bi-tools-pro.il_core.fact_orders` | `peya-datamarts-pro.dm_onboarding.orders_objectives` |
| **Hit Deals / ILD en Vertical Food** | `peya-bi-tools-pro.il_core.fact_orders` | `peya-datamarts-pro.dm_onboarding.orders_objectives` (`flag_campaign_deal = 1`) o `peya-argentina.automated_tables_reports.acq_react_arg` |
| **Hit Deals / ILD en Groceries / QC / Dmarts** | `peya-bi-tools-pro.il_core.fact_orders` | `peya-food-and-groceries.automated_tables_reports.qc_CRM_order` (`is_hit_order = TRUE`), `partners_aaa_snapshot` |
| **Suscripciones Plus, Cancelaciones, Retención** | `peya-bi-tools-pro.il_loyalty.loyalty_subscription_historical` | `il_core.fact_orders`, `il_growth.agg_user_lifecycle` |
| **NPS, Experiencia y CSAT** | `peya-bi-tools-pro.automated_tables_reports.Relational_NPS_Survey_Monitor` | `il_core.fact_orders`, `peya-argentina.automated_tables_reports.partners_peya_arg` |
| **Share Competencia** | `peya-bi-tools-pro.automated_tables_reports.share_competencia_AR` | N/A |

---

## 2. Tablas Clave, Clústeres y Llaves Obligatorias

Aplica siempre los filtros de partición, clústeres o llaves principales en las primeras CTEs:

* **`peya-bi-tools-pro.il_core.fact_orders`**:
  * **Partición**: `DATE(registered_date)`
  * **Clúster**: `country_id`, `order_status`
* **`peya-bi-tools-pro.il_sessions.fact_perseus_sessions`**:
  * **Partición**: `partition_date`
  * **Clúster**: `country_id`
* **`peya-bi-tools-pro.il_payments.fact_payments_data`**:
  * **Partición**: `DATE(created_at)`
  * **Key de Join**: `purchase.order_id`
* **`peya-bi-tools-pro.il_core.dim_partner`**:
  * **Tipo**: Tabla Dimensión (sin fecha)
  * **Primary Key**: `partner_id`
  * **Filtros directos**: `country_id`, `business_type_id`, `is_darkstore`
* **`peya-datamarts-pro.dm_onboarding.orders_objectives`**:
  * **Tipo**: Tabla de objetivos de usuarios y estatus
  * **Primary Key**: `order_id` / `cust_id`
* **`peya-food-and-groceries.automated_tables_reports.qc_CRM_order`**:
  * **Tipo**: Tabla específica para atribución de Hit / ILD en Groceries, Dmarts y Supermercados
  * **Key de Join**: `order_id`

---

## 3. Reglas Obligatorias de Joins de Referencia

### 1. Órdenes con Partners
```sql
FROM `peya-bi-tools-pro.il_core.fact_orders` fo
LEFT JOIN `peya-bi-tools-pro.il_core.dim_partner` dp  
  ON fo.restaurant.id = dp.partner_id
```

### 2. Órdenes con Datos de Pago
```sql
FROM `peya-bi-tools-pro.il_core.fact_orders` fo
LEFT JOIN `peya-bi-tools-pro.il_payments.fact_payments_data` pay  
  ON fo.order_id = pay.purchase.order_id
```

### 3. Sesiones con Funnel y Partner
```sql
FROM `peya-bi-tools-pro.il_sessions.fact_perseus_sessions` s
LEFT JOIN `peya-bi-tools-pro.il_sessions.perseus_fact_partner_funnel` fp  
  ON s.session_sk = fp.session_sk 
  AND DATE(fp.date) BETWEEN ini AND fin
LEFT JOIN `peya-bi-tools-pro.il_core.dim_partner` dp  
  ON dp.partner_id = fp.partner_id
```

### 4. Órdenes con Status de Usuario Argentina (vía orders_objectives)
```sql
FROM `peya-bi-tools-pro.il_core.fact_orders` fo
LEFT JOIN `peya-datamarts-pro.dm_onboarding.orders_objectives` oo   
  ON fo.order_id = oo.order_id
```

### 5. Hit Deals en Groceries / QC / Dmarts (vía qc_CRM_order)
```sql
FROM `peya-bi-tools-pro.il_core.fact_orders` fo
LEFT JOIN `peya-food-and-groceries.automated_tables_reports.qc_CRM_order` r   
  ON r.order_id = fo.order_id
```

---

## 4. Lógica de Verticales y Reglas de Negocio Corporativas

### Regla de AtribuciÃ³n de Hit Deals / ILD por Vertical
* **En FOOD (`business_type_id IN (1,7)`):** La fuente oficial de Hit Deals se extrae cruzando con `peya-datamarts-pro.dm_onboarding.orders_objectives` usando la condición `oo.flag_campaign_deal = 1` (o mediante `automated_tables_reports.acq_react_arg`).
* **En GROCERIES / QC / DMARTS (`business_type_id = 2` o `is_darkstore = TRUE`):** La fuente OBLIGATORIA para identificar Hit Deals es la tabla `peya-food-and-groceries.automated_tables_reports.qc_CRM_order`, filtrando únicamente por `r.is_hit_order = TRUE`. 
  * **REGLA CRÍTICA:** NUNCA utilices `orders_objectives.flag_campaign_deal` para medir Hit de Groceries/QC/Dmarts.

### Categorización Supermercados AAA & AA
```sql
CASE  
  WHEN dp.business_type_id = 2  
  AND dp.franchise.franchise_name IN (  
     SELECT franchise_name  
     FROM `peya-argentina.automated_tables_reports.franchise_qc_central`  
     WHERE franchise_name != 'The Food Market'  
  )  
  THEN 'Supermarkets AAA & AA'  
END
```

### Criterio Filtro Groceries
```sql
WHERE dp.business_type_id = 2  
AND (  
  dp.franchise.franchise_name IN (  
     SELECT franchise_name  
     FROM `peya-argentina.automated_tables_reports.franchise_qc_central`  
     WHERE franchise_name != 'The Food Market'  
  )  
  OR dp.is_darkstore = TRUE  
)
```

### Cálculo de AFV Real (Average Financial Value / Ticket Promedio)
Debe calcularse siempre como el volumen financiero total dividido la cantidad de órdenes:
```sql
SAFE_DIVIDE(
  SUM(COALESCE(total_amount, 0) + COALESCE(discount_paid_by_company, 0) + COALESCE(shipping_amount, 0) - COALESCE(shipping_amount_no_discount, 0)), 
  COUNT(DISTINCT order_id)
)
```

### Comparativa vs. Benchmark (Eventos/Días Clave)
Cuando se pida evaluar fechas específicas vs. un benchmark (ej. L4W), crea una CTE con un `CASE WHEN`:
```sql
CASE 
  WHEN registered_date = 'YYYY-MM-DD' THEN 'Acción X' 
  WHEN registered_date BETWEEN [Inicio_L4W] AND [Fin_L4W] THEN 'Benchmark' 
END AS grouping_type
```
Calcula promedios diarios dividiendo por la cantidad de días del agrupamiento (`COUNT(DISTINCT date)`).

---

## 5. Queries de Referencia Oficiales

### Referencia 1: Sesiones por Vertical (Estructura WBR)
```sql
DECLARE fin DATE DEFAULT CURRENT_DATE() - 1;
DECLARE ini DATE DEFAULT DATE_SUB(fin, INTERVAL 1 DAY);

WITH orders_base AS (
  SELECT
    o.user.id AS user_id,
    p.business_type_id,
    p.is_darkstore,
    p.franchise.franchise_name
  FROM `peya-bi-tools-pro.il_core.fact_orders` o  
  LEFT JOIN `peya-bi-tools-pro.il_core.dim_partner` p
    ON o.restaurant.id = p.partner_id
  WHERE o.order_status = "CONFIRMED"
    AND p.country_id = 3
    AND o.registered_date >= DATE('2024-01-01')
), qc_flags AS (
  SELECT
    user_id,
    MAX(CASE WHEN is_darkstore = TRUE THEN 1 ELSE 0 END) AS is_dmart,
    MAX(CASE 
      WHEN business_type_id = 2 
        AND is_darkstore = FALSE 
        AND franchise_name IN (
          SELECT franchise_name 
          FROM `peya-argentina.automated_tables_reports.franchise_qc_central` 
          WHERE franchise_name != "The Food Market"
        ) 
      THEN 1 ELSE 0 END) AS is_smk,
    MAX(CASE WHEN business_type_id = 12 THEN 1 ELSE 0 END) AS is_kioscos,
    MAX(CASE WHEN business_type_id NOT IN (1,7,9,11) THEN 1 ELSE 0 END) AS is_groceries,
    MAX(CASE WHEN business_type_id NOT IN (1,7,9,11) AND is_darkstore = FALSE THEN 1 ELSE 0 END) AS is_ls
  FROM orders_base
  GROUP BY user_id
), sessions_base AS (
  SELECT
    DATE_TRUNC(s.partition_date, WEEK(MONDAY)) AS date,
    s.user_id,
    s.session_sk,
    dp.business_type_id,
    dp.is_darkstore
  FROM `peya-bi-tools-pro.il_sessions.fact_perseus_sessions` s
  LEFT JOIN `peya-bi-tools-pro.il_sessions.perseus_fact_partner_funnel` fp
    ON s.session_sk = fp.session_sk AND DATE(fp.date) BETWEEN ini AND fin
  LEFT JOIN `peya-bi-tools-pro.il_core.dim_partner` dp
    ON dp.partner_id = fp.partner_id
  WHERE s.partition_date BETWEEN ini AND fin
    AND s.country_id = 3
)
SELECT * FROM sessions_base LIMIT 100; -- Simplificado para referencia
```
