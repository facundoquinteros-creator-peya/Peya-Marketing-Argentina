---
name: peya-plus-brand
description: Estética, look & feel y generación de presentaciones en Google Slides y PowerPoint para PedidosYa Plus. Usar siempre que se creen o diseñen decks ejecutivos de Plus, análisis de suscriptores Plus, unit economics de órdenes Plus vs No Plus, o impacto del programa Plus en partners y categorías gastronómicas.
---

# PedidosYa Plus — Estética y Decks Ejecutivos

Esta skill define la identidad visual oficial, los patrones de diapositivas y el flujo automatizado de generación de presentaciones para **PedidosYa Plus**.

A diferencia de la marca general de PedidosYa (rojo institucional `#FA0050`), la identidad de **PedidosYa Plus** se apoya en el **Violeta Realeza (`#410997`)**, pastillas en **Lavanda (`#EDE0FF`)**, tipografía **`Outfit`** y el patrón central de comparativa **"Orden No Plus vs Orden Plus"**.

---

## 1. Tokens de Diseño Esenciales

| Elemento | Hex | Uso en Diapositivas |
| :--- | :--- | :--- |
| **Plus Violet (Hero)** | `#410997` | Color insignia. Barras de métricas Plus, portadas, títulos destacados, píldoras activas. |
| **Deep Ink** | `#100423` | Tinta oscura para títulos, números grandes de KPI y texto principal. |
| **Lavender Tint** | `#EDE0FF` | Fondo de tags/pastillas (`NOVIEMBRE SIN PLUS`, `UNIT ECONOMICS`) y fila de GPO. |
| **Non-Plus Gray** | `#B9B4BF` | Barra de comparación para usuarios No Plus / benchmark de categoría. |
| **Surface Card** | `#F9F8FA` | Fondo suave de tarjetas y contenedores de métricas. |
| **Uplift Green** | `#34A853` | Píldora de ganancia porcentual (`+18%`, `+11 pp`, `+12%`). |
| **Muted Violet Gray** | `#6F6A78` | Subtítulos, aclaraciones de muestra y leyendas. |
| **Tipografía** | `Outfit` | Headings, valores de KPI y tablas (limpia, moderna, geométrica). |

Para especificaciones completas de RGB y jerarquías tipográficas, consultar [references/tokens.md](references/tokens.md).

---

## 2. Los 5 Patrones de Diapositivas

1. **Portada Institucional:** Tarjeta central en Violeta Plus `#410997` con título en 36pt blanco y tag de partner en Lavanda `#EDE0FF`.
2. **Resumen Ejecutivo / Agenda:** 3 tarjetas horizontales con numeración (1, 2, 3), píldora de tema en lavanda y conclusión ejecutiva en tinta `#100423`.
3. **Comparativa de Valor (No Plus vs Plus):** 4 tarjetas verticales con barra gris (`#B9B4BF`) vs barra violeta (`#410997`) y badge verde (`#34A853`) de uplift encima.
4. **Tabla de Unit Economics:** Comparación fila a fila (`AFV`, comisiones, fees, costos, incentivos) con la fila de **GPO** destacada en fondo `#EDE0FF` y texto violeta bold.
5. **Separador de Sección / Anexos:** Fondo blanco limpio con título centrado en 32pt.

Para ver el diseño detallado de cada patrón, consultar [references/slide_patterns.md](references/slide_patterns.md).

---

## 3. Flujo de Generación Automatizado

Para crear una presentación completa y subirla a Google Slides:

### Paso 1: Generar el archivo PPTX con `build_plus_deck.py`
El script empaquetado en `scripts/build_plus_deck.py` contiene todas las funciones modulares para construir las diapositivas con las proporciones panorámicas 16:9 (`13.333 in x 7.5 in`) y los tokens exactos:

```python
from scripts.build_plus_deck import (
    init_plus_deck,
    add_cover_slide,
    add_agenda_slide,
    add_comparison_cards_slide,
    add_economics_slide,
    add_section_divider
)

prs = init_plus_deck()
add_cover_slide(prs, "Impacto de PedidosYa Plus", subtitle="Performance y Economics", partner_name="Rapanui")
add_agenda_slide(prs, "Resumen Ejecutivo", items=[...])
add_comparison_cards_slide(prs, "Su mejor usuario es Plus", "Promedio últimos 12 meses", metrics=[...])
add_economics_slide(prs, "Economics de una orden Plus vs No Plus", "Análisis de rentabilidad", rows=[...])
prs.save("presentacion_plus.pptx")
```

### Paso 2: Subir y Convertir a Google Slides con `upload_to_slides.cjs`
Ejecutar el script que sube el archivo a Google Drive, lo convierte a Google Slides nativo y asigna permisos al dominio `@pedidosya.com`:

```bash
node scripts/upload_to_slides.cjs <archivo.pptx> "<Titulo de la Presentacion>"
```

### Paso 3: Devolver el Enlace al Usuario
Compartir siempre la URL con el parámetro de cuenta corporativa para evitar conflictos de login múltiple:
`https://docs.google.com/presentation/d/<id>/edit?authuser=facundo.quinteros@pedidosya.com`
