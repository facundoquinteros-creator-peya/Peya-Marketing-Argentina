"""
build_plus_deck.py - Generador de Presentaciones con Estética Oficial PedidosYa Plus
Look & Feel extraído de la identidad corporativa de PedidosYa Plus (Outfit, Violeta #410997, Tinta #100423).
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# =============================================================================
# DESIGN TOKENS - PEDIDOSYA PLUS BRAND
# =============================================================================
C_PLUS_VIOLET = RGBColor(65, 9, 151)     # #410997 Hero Brand Violet
C_DEEP_INK    = RGBColor(16, 4, 35)      # #100423 Primary Text / Numbers
C_LAVENDER    = RGBColor(237, 224, 255)  # #EDE0FF Pills / Tags / Highlights
C_NON_PLUS    = RGBColor(185, 180, 191)  # #B9B4BF Non-Plus Benchmark Gray
C_CARD_BG     = RGBColor(249, 248, 250)  # #F9F8FA Soft Surface Card
C_WHITE       = RGBColor(255, 255, 255)  # #FFFFFF Clean White
C_GREEN_UP    = RGBColor(52, 168, 83)    # #34A853 Uplift Pill Green
C_MUTED       = RGBColor(111, 106, 120)  # #6F6A78 Muted Violet Gray
C_BORDER      = RGBColor(230, 226, 235)  # #E6E2EB Card Outline
C_PEYA_RED    = RGBColor(254, 0, 97)     # #FE0061 Accent Brand Red

FONT_MAIN = 'Outfit'

def init_plus_deck():
    """Inicializa presentación en formato panorámico 16:9 con layout en blanco."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def _blank_slide(prs, bg_color=C_WHITE):
    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = bg_color
    bg.line.fill.background()
    return slide

def add_header(slide, title_text, category_tag=None, right_tag="PedidosYa Plus"):
    """Agrega cabecera elegante típica de Plus: Tag violeta, título en tinta oscura y tag derecho."""
    # Tag opcional
    top_offset = Inches(0.4)
    if category_tag:
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.4), Inches(2.2), Inches(0.32))
        pill.fill.solid()
        pill.fill.fore_color.rgb = C_LAVENDER
        pill.line.fill.background()
        
        tf_p = pill.text_frame
        tf_p.word_wrap = False
        p_tag = tf_p.paragraphs[0]
        p_tag.alignment = PP_ALIGN.CENTER
        p_tag.text = category_tag.upper()
        p_tag.font.name = FONT_MAIN
        p_tag.font.size = Pt(9)
        p_tag.font.bold = True
        p_tag.font.color.rgb = C_PLUS_VIOLET
        top_offset = Inches(0.85)

    # Título
    tb = slide.shapes.add_textbox(Inches(0.8), top_offset, Inches(9.5), Inches(0.6))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = FONT_MAIN
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = C_DEEP_INK

    # Tag derecho
    if right_tag:
        tb_r = slide.shapes.add_textbox(Inches(10.0), Inches(0.4), Inches(2.5), Inches(0.5))
        tf_r = tb_r.text_frame
        pr = tf_r.paragraphs[0]
        pr.alignment = PP_ALIGN.RIGHT
        pr.text = right_tag
        pr.font.name = FONT_MAIN
        pr.font.size = Pt(13)
        pr.font.bold = True
        pr.font.color.rgb = C_PLUS_VIOLET

def add_cover_slide(prs, main_title, subtitle="Usuarios & Economics", partner_name="PedidosYa Plus", year="2026"):
    """Slide 1: Portada institucional con tarjeta protagonista en Violeta Realeza #410997."""
    slide = _blank_slide(prs, C_CARD_BG)
    
    # Gran tarjeta central en Violeta Plus
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.7), Inches(11.733), Inches(6.1))
    card.fill.solid()
    card.fill.fore_color.rgb = C_PLUS_VIOLET
    card.line.fill.background()

    # Text box
    tb = slide.shapes.add_textbox(Inches(1.8), Inches(2.0), Inches(9.8), Inches(3.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p_partner = tf.paragraphs[0]
    p_partner.text = partner_name.upper()
    p_partner.font.name = FONT_MAIN
    p_partner.font.size = Pt(13)
    p_partner.font.bold = True
    p_partner.font.color.rgb = C_LAVENDER
    p_partner.space_after = Pt(14)

    p_main = tf.add_paragraph()
    p_main.text = main_title
    p_main.font.name = FONT_MAIN
    p_main.font.size = Pt(36)
    p_main.font.bold = True
    p_main.font.color.rgb = C_WHITE
    p_main.space_after = Pt(12)

    p_sub = tf.add_paragraph()
    p_sub.text = subtitle
    p_sub.font.name = FONT_MAIN
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = RGBColor(220, 205, 245)
    p_sub.space_after = Pt(28)

    p_year = tf.add_paragraph()
    p_year.text = f"{year} · MARKETING BI & ECONOMICS"
    p_year.font.name = FONT_MAIN
    p_year.font.size = Pt(11)
    p_year.font.bold = True
    p_year.font.color.rgb = C_WHITE

    return slide

def add_agenda_slide(prs, title="Resumen Ejecutivo", items=None):
    """Slide 2: Resumen / Hallazgos en tarjetas horizontales numeradas."""
    slide = _blank_slide(prs, C_WHITE)
    add_header(slide, title, category_tag="SÍNTESIS")

    if not items:
        items = [
            {"pill": "NOVIEMBRE SIN PLUS", "text": "Al suspender la participación en Plus, la brecha de crecimiento saltó negativamente en órdenes y share."},
            {"pill": "LO QUE PLUS LE DABA", "text": "Los usuarios Plus representaban casi la mitad del volumen y mostraban mayor gasto y recurrencia."},
            {"pill": "RENTABILIDAD Y ECONOMICS", "text": "El margen y GPO de una orden Plus iguala o supera la rentabilidad promedio de una orden No Plus."}
        ]

    card_y = Inches(1.8)
    card_h = Inches(1.5)
    card_gap = Inches(0.28)

    for i, item in enumerate(items):
        top = card_y + i * (card_h + card_gap)
        
        # Tarjeta contenedor
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top, Inches(11.733), card_h)
        card.fill.solid()
        card.fill.fore_color.rgb = C_CARD_BG
        card.line.color.rgb = C_BORDER
        card.line.width = Pt(1)

        # Número (1, 2, 3)
        tb_num = slide.shapes.add_textbox(Inches(1.1), top + Inches(0.25), Inches(0.7), Inches(0.9))
        p_num = tb_num.text_frame.paragraphs[0]
        p_num.text = str(i + 1)
        p_num.font.name = FONT_MAIN
        p_num.font.size = Pt(32)
        p_num.font.bold = True
        p_num.font.color.rgb = C_MUTED

        # Píldora de tag
        pill_w = Inches(2.6)
        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.0), top + Inches(0.22), pill_w, Inches(0.32))
        pill.fill.solid()
        pill.fill.fore_color.rgb = C_LAVENDER
        pill.line.fill.background()
        p_p = pill.text_frame.paragraphs[0]
        p_p.alignment = PP_ALIGN.CENTER
        p_p.text = item.get("pill", f"PILAR {i+1}").upper()
        p_p.font.name = FONT_MAIN
        p_p.font.size = Pt(9.5)
        p_p.font.bold = True
        p_p.font.color.rgb = C_PLUS_VIOLET

        # Texto del insight
        tb_txt = slide.shapes.add_textbox(Inches(2.0), top + Inches(0.62), Inches(10.0), Inches(0.7))
        tf_t = tb_txt.text_frame
        tf_t.word_wrap = True
        pt = tf_t.paragraphs[0]
        pt.text = item.get("text", "")
        pt.font.name = FONT_MAIN
        pt.font.size = Pt(13)
        pt.font.color.rgb = C_DEEP_INK

    return slide

def add_comparison_cards_slide(prs, title, subtitle_context, metrics=None):
    """
    Slide 3: Comparativa 'No Plus vs Plus' con barras paralelas y badge verde de Uplift.
    Layout extraído de la diapositiva 15 de la presentación de Rapanui.
    """
    slide = _blank_slide(prs, C_WHITE)
    add_header(slide, title, category_tag="COMPARATIVA DE VALOR")

    # Subtítulo contextual
    tb_sub = slide.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(11.733), Inches(0.35))
    psub = tb_sub.text_frame.paragraphs[0]
    psub.text = subtitle_context
    psub.font.name = FONT_MAIN
    psub.font.size = Pt(11)
    psub.font.color.rgb = C_MUTED

    if not metrics:
        metrics = [
            {"title": "Retención M1", "no_plus": "23%", "plus": "34%", "uplift": "+11 pp"},
            {"title": "Órdenes por mes", "no_plus": "1,28", "plus": "1,43", "uplift": "+12%"},
            {"title": "Ticket promedio (EUR)", "no_plus": "€11,3", "plus": "€11,8", "uplift": "+5%"},
            {"title": "Gasto mensual (EUR)", "no_plus": "€14,4", "plus": "€16,9", "uplift": "+18%"}
        ]

    card_w = Inches(2.72)
    card_h = Inches(5.1)
    card_gap = Inches(0.28)
    left_start = Inches(0.8)
    top_pos = Inches(1.85)

    for i, m in enumerate(metrics):
        left = left_start + i * (card_w + card_gap)
        
        # Tarjeta base
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top_pos, card_w, card_h)
        card.fill.solid()
        card.fill.fore_color.rgb = C_CARD_BG
        card.line.color.rgb = C_BORDER
        card.line.width = Pt(1)

        # Título de métrica
        tb_m = slide.shapes.add_textbox(left + Inches(0.2), top_pos + Inches(0.2), card_w - Inches(0.4), Inches(0.4))
        p_m = tb_m.text_frame.paragraphs[0]
        p_m.text = m["title"]
        p_m.font.name = FONT_MAIN
        p_m.font.size = Pt(12)
        p_m.font.bold = True
        p_m.font.color.rgb = C_DEEP_INK

        # Badge de Uplift en Verde
        up_w = Inches(1.1)
        up_h = Inches(0.4)
        up_left = left + (card_w - up_w) / 2
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, up_left, top_pos + Inches(0.8), up_w, up_h)
        badge.fill.solid()
        badge.fill.fore_color.rgb = C_GREEN_UP
        badge.line.fill.background()
        p_b = badge.text_frame.paragraphs[0]
        p_b.alignment = PP_ALIGN.CENTER
        p_b.text = m["uplift"]
        p_b.font.name = FONT_MAIN
        p_b.font.size = Pt(11)
        p_b.font.bold = True
        p_b.font.color.rgb = C_WHITE

        # Columnas comparativas
        col_w = Inches(0.85)
        base_y = top_pos + Inches(4.3)

        # Columna No Plus (Gris #B9B4BF)
        col1_left = left + Inches(0.35)
        col1_h = Inches(1.8)
        bar1 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col1_left, base_y - col1_h, col_w, col1_h)
        bar1.fill.solid()
        bar1.fill.fore_color.rgb = C_NON_PLUS
        bar1.line.fill.background()

        tb_v1 = slide.shapes.add_textbox(col1_left - Inches(0.2), base_y - col1_h - Inches(0.42), col_w + Inches(0.4), Inches(0.35))
        pv1 = tb_v1.text_frame.paragraphs[0]
        pv1.alignment = PP_ALIGN.CENTER
        pv1.text = str(m["no_plus"])
        pv1.font.name = FONT_MAIN
        pv1.font.size = Pt(14)
        pv1.font.bold = True
        pv1.font.color.rgb = C_DEEP_INK

        tb_lbl1 = slide.shapes.add_textbox(col1_left - Inches(0.2), base_y + Inches(0.12), col_w + Inches(0.4), Inches(0.3))
        plbl1 = tb_lbl1.text_frame.paragraphs[0]
        plbl1.alignment = PP_ALIGN.CENTER
        plbl1.text = "No Plus"
        plbl1.font.name = FONT_MAIN
        plbl1.font.size = Pt(10)
        plbl1.font.color.rgb = C_MUTED

        # Columna Plus (Violeta #410997)
        col2_left = left + Inches(1.5)
        col2_h = Inches(2.4)
        bar2 = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, col2_left, base_y - col2_h, col_w, col2_h)
        bar2.fill.solid()
        bar2.fill.fore_color.rgb = C_PLUS_VIOLET
        bar2.line.fill.background()

        tb_v2 = slide.shapes.add_textbox(col2_left - Inches(0.2), base_y - col2_h - Inches(0.42), col_w + Inches(0.4), Inches(0.35))
        pv2 = tb_v2.text_frame.paragraphs[0]
        pv2.alignment = PP_ALIGN.CENTER
        pv2.text = str(m["plus"])
        pv2.font.name = FONT_MAIN
        pv2.font.size = Pt(15)
        pv2.font.bold = True
        pv2.font.color.rgb = C_PLUS_VIOLET

        tb_lbl2 = slide.shapes.add_textbox(col2_left - Inches(0.2), base_y + Inches(0.12), col_w + Inches(0.4), Inches(0.3))
        plbl2 = tb_lbl2.text_frame.paragraphs[0]
        plbl2.alignment = PP_ALIGN.CENTER
        plbl2.text = "Plus"
        plbl2.font.name = FONT_MAIN
        plbl2.font.size = Pt(10)
        plbl2.font.bold = True
        plbl2.font.color.rgb = C_PLUS_VIOLET

    return slide

def add_economics_slide(prs, title, subtitle_context, rows=None):
    """
    Slide 4: Economics de una orden Plus vs No Plus con fila destacada de GPO en Lavanda.
    Layout extraído de la diapositiva 3 de la presentación de Rapanui.
    """
    slide = _blank_slide(prs, C_WHITE)
    add_header(slide, title, category_tag="UNIT ECONOMICS")

    if not rows:
        rows = [
            ("AFV (Ticket promedio)", "€12,98", "€13,76", False),
            ("Comisión Partner (12%)", "€1,56", "€1,65", False),
            ("Plus Partner Fee", "€0,00", "€0,45", False),
            ("Plus Subscription Fee", "€0,00", "€0,36", False),
            ("Delivery Fee Cobrado", "€0,88", "€0,06", False),
            ("Costos de Envío & Pagos", "-€2,09", "-€2,13", False),
            ("Incentivos / Descuentos", "-€0,25", "-€0,15", False),
            ("GPO (Ganancia por Orden)", "€0,67", "€0,85", True)
        ]

    start_y = Inches(1.8)
    row_h = Inches(0.55)
    row_gap = Inches(0.08)

    # Cabecera de columnas
    tb_h1 = slide.shapes.add_textbox(Inches(5.0), Inches(1.35), Inches(3.2), Inches(0.35))
    ph1 = tb_h1.text_frame.paragraphs[0]
    ph1.alignment = PP_ALIGN.CENTER
    ph1.text = "Orden No Plus"
    ph1.font.name = FONT_MAIN
    ph1.font.size = Pt(12)
    ph1.font.bold = True
    ph1.font.color.rgb = C_MUTED

    tb_h2 = slide.shapes.add_textbox(Inches(8.5), Inches(1.35), Inches(3.2), Inches(0.35))
    ph2 = tb_h2.text_frame.paragraphs[0]
    ph2.alignment = PP_ALIGN.CENTER
    ph2.text = "Orden Plus"
    ph2.font.name = FONT_MAIN
    ph2.font.size = Pt(12)
    ph2.font.bold = True
    ph2.font.color.rgb = C_PLUS_VIOLET

    for i, (concept, val_no, val_plus, is_highlight) in enumerate(rows):
        top = start_y + i * (row_h + row_gap)
        bg_col = C_LAVENDER if is_highlight else C_CARD_BG

        # Columna Concepto
        box_c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top, Inches(4.0), row_h)
        box_c.fill.solid()
        box_c.fill.fore_color.rgb = bg_col
        box_c.line.fill.background()
        pc = box_c.text_frame.paragraphs[0]
        pc.text = concept
        pc.font.name = FONT_MAIN
        pc.font.size = Pt(11)
        pc.font.bold = is_highlight
        pc.font.color.rgb = C_PLUS_VIOLET if is_highlight else C_DEEP_INK

        # Columna No Plus
        box_n = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.0), top, Inches(3.2), row_h)
        box_n.fill.solid()
        box_n.fill.fore_color.rgb = bg_col
        box_n.line.fill.background()
        pn = box_n.text_frame.paragraphs[0]
        pn.alignment = PP_ALIGN.CENTER
        pn.text = val_no
        pn.font.name = FONT_MAIN
        pn.font.size = Pt(12)
        pn.font.bold = is_highlight
        pn.font.color.rgb = C_DEEP_INK

        # Columna Plus
        box_p = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.5), top, Inches(3.2), row_h)
        box_p.fill.solid()
        box_p.fill.fore_color.rgb = bg_col
        box_p.line.fill.background()
        pp = box_p.text_frame.paragraphs[0]
        pp.alignment = PP_ALIGN.CENTER
        pp.text = val_plus
        pp.font.name = FONT_MAIN
        pp.font.size = Pt(12)
        pp.font.bold = True
        pp.font.color.rgb = C_PLUS_VIOLET if is_highlight else C_DEEP_INK

    return slide

def add_section_divider(prs, title, subtitle=""):
    """Slide separador de sección minimalista."""
    slide = _blank_slide(prs, C_WHITE)
    tb = slide.shapes.add_textbox(Inches(1.5), Inches(2.8), Inches(10.3), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_MAIN
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = C_DEEP_INK

    if subtitle:
        p.space_after = Pt(10)
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(16)
        p2.font.color.rgb = C_MUTED

    return slide

def generate_sample_deck(output_path="demo_plus_presentation.pptx"):
    prs = init_plus_deck()
    add_cover_slide(prs, "Impacto y Rendimiento de PedidosYa Plus", subtitle="Análisis de Retención, Economics y Crecimiento de Partners", partner_name="Rapanui · Caso Plus")
    add_agenda_slide(prs, "Resumen Ejecutivo de Rendimiento")
    add_comparison_cards_slide(prs, "Su mejor usuario es Plus: vuelve más y gasta +18%", "Promedio últimos 12 meses analizados en PedidosYa Argentina")
    add_economics_slide(prs, "Economics de una orden Plus vs No Plus", "Análisis financiero comparativo de margen y rentabilidad")
    add_section_divider(prs, "Anexo & Doble Click", "Profundización por locales, tramos de ticket y dinámica competitiva")
    prs.save(output_path)
    print(f"✅ Presentación Plus generada con éxito en: {output_path}")
    return output_path

if __name__ == "__main__":
    out = "demo_plus_presentation.pptx"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    generate_sample_deck(out)
