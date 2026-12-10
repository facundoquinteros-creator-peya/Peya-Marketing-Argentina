# Peya-Marketing-Argentina
Repositorio de Proyectos, Skills & Agentes para el equipo de Marketing y Analytics de PedidosYa.

---

## 📦 Skills Disponibles para Gemini CLI

| Skill | Archivo Empaquetado | Descripción |
| :--- | :--- | :--- |
| **peya-plus-brand** | [`peya-plus-brand.skill`](peya-plus-brand.skill) | **Estética, look & feel y generación de Google Slides para PedidosYa Plus.** Paleta oficial (Violeta `#410997`, Lavanda `#EDE0FF`, Tinta `#100423`), fuente `Outfit`, comparativas de valor "No Plus vs Plus" con badges de uplift verde y tablas de Unit Economics (GPO). Incluye scripts para crear PPTX panorámicos 16:9 y subirlos automáticamente a Google Drive como Google Slides nativos. |
| **peya-brand** | [`peya-brand.skill`](peya-brand.skill) | **Estética PedidosYa para dashboards y reportes HTML / Apps Script.** Header de marca full-width con barra roja institucional (`#FA0050`) y logo oficial SVG inline, tokens de color, KPIs y tablas formateadas para Argentina. |
| **peya-analytics-mkt** | [`peya-analytics-mkt.skill`](peya-analytics-mkt.skill) | **Data Engineering & Analytics para Google BigQuery y Python.** Consultas optimizadas a `il_core`, métricas de incentivos (`order_incentives`), cohortes de retención y buenas prácticas de SQL corporativo. |

---

## 🚀 Cómo Descargar e Instalar una Skill

Para que cualquier integrante del equipo pueda utilizar estas skills en su **Gemini CLI**:

### Opción 1: Instalación directa desde el archivo `.skill`
1. Cloná o descargá el repositorio en tu máquina:
   ```bash
   git clone https://github.com/facundoquinteros-creator-peya/Peya-Marketing-Argentina.git
   cd Peya-Marketing-Argentina
   ```
2. Instalá la skill que necesites a nivel de usuario:
   ```bash
   gemini skills install peya-plus-brand.skill --scope user
   ```
3. En tu sesión de Gemini CLI, recargá las skills:
   ```bash
   /skills reload
   ```
4. Verificá que esté activa ejecutando:
   ```bash
   /skills list
   ```

### Opción 2: Uso del código fuente
También podés explorar o modificar el código fuente de cada skill dentro de su respectiva carpeta (`peya-plus-brand/`, `peya-brand/`, etc.), donde se encuentran las guías en `SKILL.md`, tokens en `references/` y los generadores en `scripts/`.
