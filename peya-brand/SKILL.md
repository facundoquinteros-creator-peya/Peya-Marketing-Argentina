---
name: peya-brand
description: "Estetica PedidosYa para dashboards y reportes HTML: header de marca con la barra roja y el logo oficial, paleta, tipografia, tokens de color, estilo de tablas y KPIs, y paleta para graficos. Usar SIEMPRE que haya que armar un HTML, dashboard, reporte visual o web app de Apps Script para PedidosYa, o cuando pidan 'que quede lindo', 'ponele el branding', 'estilo PeYa'."
---

# Estetica PedidosYa — dashboards internos

Todo dashboard interno de PeYa arranca con el **header de marca**. No es decoracion:
hace que el tablero se lea como oficial y no como un HTML suelto que alguien mando por chat.

## Regla 1 — El header va siempre, y va primero

Primer elemento dentro de `<body>`. Barra roja full-width, logo oficial en blanco a la
izquierda, bajada a la derecha.

```html
<div class="brandbar">
  <div class="brand">
    <svg class="logo-svg" viewBox="0 .1 153.6 34.6" xmlns="http://www.w3.org/2000/svg" fill="#ffffff" role="img" aria-label="PedidosYa"><path d="m91.1 9.3c-1.3 0-2.3 1-2.3 2.4 0 1.1.7 1.7 1.8 1.7 1.3 0 2.3-1 2.3-2.4 0-1-.6-1.7-1.8-1.7zm-4.1.6c0-.1-.1-.1-.2-.1h-2.9c-.1 0-.2.1-.3.2 0 0-1.1 5.6-1.2 5.9-.7-1.3-2.2-2.1-3.9-2.1-3.5 0-6.1 2.8-6.1 6.7 0 3.2 1.9 5.4 4.8 5.4 1.4 0 2.6-.6 3.5-1.6-.1.3-.1.6-.2.9 0 .1 0 .2.1.2 0 .1.1.1.2.1h2.9c.1 0 .2-.1.3-.2l3.1-15.3zm-5.6 10c-.1.4-.2.8-.4 1.1s-.4.7-.7.9c-.3.3-.6.5-.9.6-.6.3-1.4.3-2 0-.3-.1-.5-.3-.7-.5s-.3-.5-.4-.8-.1-.6-.1-1 .1-.9.3-1.3.4-.8.7-1.1.6-.5 1-.7.8-.3 1.2-.3.7.1 1 .2.5.3.7.6c.2.2.3.5.4.9 0 .6 0 1-.1 1.4zm10.2-4.8h-3c-.1 0-.2.1-.3.2l-2 10c0 .1 0 .1.1.2s.1.1.2.1h3c.1 0 .2-.1.3-.2l2-10c0-.1 0-.1-.1-.2-.1 0-.2-.1-.2-.1zm-43.6 9.6c.3-1.4.9-4.4.9-4.4h3.5c4 0 6.6-2.2 6.6-5.6 0-3-2.1-4.9-5.6-4.9h-6c-.1 0-.2.1-.3.2l-3 15.2c0 .1 0 .2.1.2 0 .1.1.1.2.1h2.7c-.1.1.7.1.9-.8zm4.5-7.7h-3c0-.1.8-3.8.8-4h2.8c1.3 0 2.1.6 2.1 1.7-.1 1.5-1 2.3-2.7 2.3zm61.3-3.1c-3.9 0-6.8 2.8-6.8 6.7 0 3.3 2.3 5.4 5.8 5.4 3.9 0 6.8-2.8 6.8-6.7-.1-3.3-2.3-5.4-5.8-5.4zm-.8 8.7c-1.5 0-2.4-.8-2.4-2.2 0-1.8 1.2-3 2.9-3 1.5 0 2.4.8 2.4 2.2 0 1.7-1.2 3-2.9 3zm-5.6-12.7c0-.1-.1-.1-.2-.1h-2.9c-.1 0-.2.1-.3.2 0 0-1.1 5.6-1.2 5.9-.7-1.3-2.2-2.1-3.9-2.1-3.5 0-6.1 2.8-6.1 6.7 0 3.2 1.9 5.4 4.8 5.4 1.4 0 2.6-.6 3.5-1.6-.1.3-.1.6-.2.9 0 .1 0 .2.1.2 0 .1.1.1.2.1h2.9c.1 0 .2-.1.3-.2l3.1-15.3s-.1 0-.1-.1zm-5.5 10c-.1.4-.2.8-.4 1.1s-.4.7-.7.9c-.3.3-.6.5-.9.6-.6.3-1.4.3-2 0-.3-.1-.5-.3-.7-.5s-.3-.5-.4-.8-.1-.6-.1-1 .1-.9.3-1.3.4-.8.7-1.1.6-.5 1-.7.8-.3 1.2-.3.7.1 1 .2.5.3.7.6c.2.2.3.5.4.9-.1.6-.1 1-.1 1.4zm27.2-5.1c-1.5-.7-3.1-1-4.5-.9-2.5.2-3.9 1.7-3.7 3.9.1 1.3.9 2.3 2.3 3.1l1.6.8c.6.3.7.5.7.7 0 .5-.5.6-.8.6-1 .1-2.2-.3-3.5-1.1h-.2c-.1 0-.1.1-.2.1l-1.3 2.2c-.1.1 0 .3.1.3 1.6 1.1 3.4 1.6 5.2 1.4 2.8-.2 4.2-1.7 4-4-.1-1.4-.8-2.3-2.3-3.1l-1.4-.7c-.8-.5-.9-.6-.9-.8 0-.1 0-.5.8-.6s1.8.2 2.8.7h.2c.1 0 .1-.1.1-.1l1-2.3c.2 0 .1-.2 0-.2zm15.7-4.5c0-.1-.1-.2-.2-.2h-4.1c-.1 0-.2 0-.2.1 0 0-4.1 5.8-4.4 6.3-.1-.5-2.1-6.2-2.1-6.2 0-.1-.1-.2-.3-.2h-3.6c-.1 0-.2 0-.2.1-.1.1-.1.2 0 .3l3.8 9.6-1.1 5.6c0 .1 0 .2.1.2.1.1.1.1.2.1h2.9c.4 0 .7-.3.8-.6l1-5.2 7.5-9.7c-.1 0-.1-.1-.1-.2zm8.7 4.3c0-.1-.1-.1-.2-.1h-2.8c-.1 0-.2.1-.2.2 0 0-.1.5-.2.9-.6-.8-1.6-1.2-2.6-1.3-.9-.1-1.8.1-2.6.4-2.8 1.1-4.6 3.8-4.6 6.8 0 2.6 1.7 4.4 4.3 4.5 1.4.1 2.6-.4 3.7-1.3-.1.3-.1.6-.2.9 0 .1 0 .1.1.2 0 .1.1.1.2.1h2.8c.1 0 .2-.1.2-.2l2.2-10.9c-.1 0-.1-.1-.1-.2zm-4.4 5.6c-.1.4-.2.8-.4 1.1s-.4.6-.7.9l-.9.6c-.6.3-1.4.3-1.9 0-.3-.1-.5-.3-.7-.5s-.3-.4-.4-.7-.1-.6-.1-1 .1-.8.3-1.2.4-.7.7-1 .6-.5.9-.7c.4-.2.7-.2 1.1-.2.3 0 .7.1.9.2.3.1.5.3.7.5s.3.5.4.9c.2.3.2.7.1 1.1zm-83.2-6.3c-3.9 0-6.7 2.8-6.7 6.7 0 3.3 2.3 5.4 5.9 5.4 1.6 0 3-.4 4.4-1.4.1-.1.1-.3 0-.4l-1.8-1.8c-.1-.1-.2-.1-.3 0-.8.4-1.5.6-2.3.6-1.7 0-2.6-.8-2.6-2.1h8.1c.1 0 .2-.1.3-.2.2-.8.3-1.4.3-2.1-.1-2.9-2.1-4.7-5.3-4.7zm-3 4.5c.5-1.3 1.5-1.9 2.9-1.9 1.5 0 2.2.7 2.2 2-.2-.1-4.9-.1-5.1-.1zm-39-18.3h-23.3c-.4 0-.6.2-.6.6v3.3c0 3.7 2.6 5.7 7.3 5.7h16.7c1.8 0 3.2 1.4 3.2 3.2s-1.4 3.2-3.2 3.2h-18.8c-.3 0-.5.2-.6.4l-4.3 17.5c0 .2 0 .4.1.5s.3.2.5.2h5.9c2.2 0 3.3-1.8 3.5-2.8l1.7-6.3h11.9c7 0 12.8-5.7 12.8-12.8 0-7-5.7-12.7-12.8-12.7z"/></svg>
  </div>
  <div class="brand-tag">Logs &amp; Ops · Argentina<br>SUBTITULO DEL DASHBOARD</div>
</div>
```

El logo es **SVG inline, un solo `<path>`**, sin dependencias externas. Se recolorea con
`fill`. Nunca linkear una imagen: en Apps Script y en los artifacts las externas no cargan.

## Regla 2 — Tokens

```css
:root{
  --peya-rojo:#FA0050; --peya-rojo-osc:#d6004a; --peya-rojo-claro:#FFE5EE;
  --tinta:#1a1a2e; --tinta-suave:#5a5a72; --tinta-tenue:#8b8ba7;
  --fondo:#f6f7fb; --panel:#ffffff; --borde:#e6e8f0;
  --ok:#00A98F; --alerta:#FF8A00; --mal:#E8003C;
  --radio:12px; --sombra:0 1px 3px rgba(20,20,50,.08), 0 6px 18px rgba(20,20,50,.05);
}
body{ margin:0; background:var(--fondo); color:var(--tinta);
      font-family:'Roboto',-apple-system,'Segoe UI',sans-serif; }
```

## Regla 3 — CSS base del header y los paneles

```css
.brandbar{ display:flex; align-items:center; justify-content:space-between; gap:16px;
  background:linear-gradient(90deg,var(--peya-rojo),var(--peya-rojo-osc));
  padding:13px 22px; color:#fff; box-shadow:0 2px 8px rgba(250,0,80,.25); }
.brand{ display:flex; align-items:center; gap:12px; }
.logo-svg{ height:26px; width:auto; display:block; }
.brand-tag{ font-size:12px; opacity:.92; font-weight:600; text-align:right; line-height:1.35; }
@media(max-width:600px){ .brand-tag{ display:none; } }

.wrap{ max-width:1240px; margin:0 auto; padding:22px 18px 60px; }
.panel{ background:var(--panel); border:1px solid var(--borde); border-radius:var(--radio);
  box-shadow:var(--sombra); padding:18px 20px; margin-bottom:18px; }
.panel h2{ margin:0 0 4px; font-size:15px; letter-spacing:.02em; text-transform:uppercase;
  color:var(--tinta-suave); }

/* KPIs */
.kpis{ display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:14px; }
.kpi{ background:var(--panel); border:1px solid var(--borde); border-radius:var(--radio);
  box-shadow:var(--sombra); padding:16px 18px; }
.kpi .lbl{ font-size:11px; text-transform:uppercase; letter-spacing:.07em;
  color:var(--tinta-tenue); font-weight:700; }
.kpi .val{ font-size:30px; font-weight:800; line-height:1.15; margin-top:6px;
  font-variant-numeric:tabular-nums; }
.kpi .sub{ font-size:12px; color:var(--tinta-suave); margin-top:2px; }
.kpi.malo .val{ color:var(--mal); }

/* Tablas */
table{ width:100%; border-collapse:collapse; font-size:13px; }
th{ text-align:left; font-size:11px; text-transform:uppercase; letter-spacing:.06em;
  color:var(--tinta-tenue); border-bottom:2px solid var(--borde); padding:8px 10px; }
td{ padding:8px 10px; border-bottom:1px solid var(--borde);
  font-variant-numeric:tabular-nums; }
tbody tr:hover{ background:var(--peya-rojo-claro); }
td.num, th.num{ text-align:right; }
.tabla-scroll{ overflow-x:auto; }          /* obligatorio: la pagina no scrollea al costado */
```

## Regla 4 — Colores con significado

- **Rojo `#FA0050` = la marca**, no "malo". Usalo para el header, acentos y la serie
  principal. No pintes de rojo cada numero que baja.
- **Semaforo:** `--ok` verde, `--alerta` ambar, `--mal` rojo oscuro. Solo cuando hay
  un umbral definido.
- **Paleta para graficos** (categorias, en este orden):
  `#FA0050`, `#2B3A8F`, `#00A98F`, `#FF8A00`, `#7A5AF8`, `#00A3E0`, `#B23A6E`.
- **Grises para el contexto**: el baseline o el promedio siempre en `#c9ccd8`, fino,
  para que la serie que importa se lea sola.

## Regla 5 — Numeros en formato argentino

Punto para miles, coma para decimales: `43.610 ordenes`, `82,27%`.

```javascript
const n = x => x.toLocaleString('es-AR');
const p = x => x.toLocaleString('es-AR',{minimumFractionDigits:1, maximumFractionDigits:1}) + '%';
```

Y siempre `font-variant-numeric: tabular-nums` en las celdas numericas, para que las
columnas queden alineadas.

## Regla 6 — Lo que NO se hace

- Nada de CDNs externos en Apps Script salvo Chart.js/Google Charts ya vendorizados.
- Nada de emojis como iconos de KPI.
- Nada de tablas de mas de 15 filas sin scroll propio.
- Nada de graficos de torta con mas de 4 categorias.
- **Nunca un grafico de torta para los motivos de Seamless**: una orden puede tener
  varios motivos, no suman 100%.