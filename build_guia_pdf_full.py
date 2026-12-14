# -*- coding: utf-8 -*-
"""Guia EDO Prova 2 COMPLETA: primero >=1p, luego 0.5p. Muy detallada."""
import os
import math
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from fpdf import FPDF

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "guia_assets")
os.makedirs(OUT, exist_ok=True)
PDF_PATH = os.path.join(BASE, "GUIA_EDO_EXAMEN_TOTAL.pdf")
FONT = r"C:\Windows\Fonts\arial.ttf"
FONTB = r"C:\Windows\Fonts\arialbd.ttf"


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.tight_layout()
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def make_charts():
    # Reloj
    fig, ax = plt.subplots(figsize=(7.5, 7.5))
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Reloj estrategico\nPrecio x Valor percibido", fontsize=13, fontweight="bold")
    ax.axhline(0, color="#333", lw=1)
    ax.axvline(0, color="#333", lw=1)
    ax.text(1.2, -0.1, "PRECIO\nALTO", ha="center", fontsize=8)
    ax.text(-1.2, -0.1, "PRECIO\nBAJO", ha="center", fontsize=8)
    ax.text(0.05, 1.2, "VALOR ALTO", fontsize=8)
    ax.text(0.05, -1.25, "VALOR BAJO", fontsize=8)
    ax.plot(0, 0, "ko", ms=6)
    labels = [
        (225, "1 Sin filigranas", "#e67e22"),
        (180, "2 Precio bajo", "#f39c12"),
        (135, "3 Hibrida", "#27ae60"),
        (90, "4 Diferenciacion", "#2ecc71"),
        (45, "5 Dif. segmentada", "#1abc9c"),
        (0, "6 Caro sin valor", "#c0392b"),
        (315, "7 Caro y malo", "#e74c3c"),
        (270, "8 Medio y flojo", "#e74c3c"),
    ]
    for ang, text, color in labels:
        rad = math.radians(ang)
        x, y = 0.82 * math.cos(rad), 0.82 * math.sin(rad)
        ax.text(x, y, text, ha="center", va="center", fontsize=7, color=color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=color, alpha=0.92))
    p_reloj = save(fig, "reloj.png")

    # BCG
    fig, ax = plt.subplots(figsize=(7.5, 6.5))
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.axhline(0, color="black", lw=1.5)
    ax.axvline(0, color="black", lw=1.5)
    ax.set_xticks([-1, 0, 1])
    ax.set_xticklabels(["10 FUERTE", "1", "0.1 DEBIL"])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels(["Bajo", "Media", "Alto"])
    ax.set_xlabel("Cuota relativa (mis ventas / ventas del mayor competidor)")
    ax.set_ylabel("Crecimiento del mercado")
    ax.set_title("Matriz BCG", fontsize=13, fontweight="bold")
    for x, y, t, c in [
        (-0.6, 0.6, "ESTRELLA\nMantener liderazgo", "#f1c40f"),
        (0.6, 0.6, "NINO PROBLEMA\nInvertir o abandonar", "#3498db"),
        (-0.6, -0.6, "VACA\nRentabilizar (genera)", "#2ecc71"),
        (0.6, -0.6, "PERRO\nCosechar/salir", "#95a5a6"),
    ]:
        ax.add_patch(FancyBboxPatch((x - 0.45, y - 0.45), 0.9, 0.9, boxstyle="round,pad=0.02",
                                    facecolor=c, alpha=0.35, edgecolor=c))
        ax.text(x, y, t, ha="center", va="center", fontsize=8, fontweight="bold")
    p_bcg = save(fig, "bcg.png")

    # Flujos
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.set_title("Flujos de recursos", fontsize=12, fontweight="bold")

    def box(x, y, w, h, text, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03",
                                    facecolor=color, edgecolor="#333", alpha=0.85))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8, fontweight="bold")

    box(0.3, 1.8, 2.2, 1.3, "VACA\nGenera caja", "#2ecc71")
    box(3.9, 3.1, 2.4, 1.2, "ESTRELLA\nAbsorbe", "#f1c40f")
    box(3.9, 0.5, 2.4, 1.2, "NINO PROBLEMA\nAbsorbe", "#3498db")
    box(7.5, 1.8, 2.2, 1.3, "PERRO\nNo alimentar", "#bdc3c7")
    ax.annotate("", xy=(3.9, 3.6), xytext=(2.5, 2.8), arrowprops=dict(arrowstyle="->", color="#27ae60", lw=2))
    ax.annotate("", xy=(3.9, 1.1), xytext=(2.5, 2.1), arrowprops=dict(arrowstyle="->", color="#27ae60", lw=2))
    ax.text(5, 0.15, "Dinero libre. Bolas solo horizontal (cuota).", ha="center", fontsize=8, style="italic")
    p_flujos = save(fig, "flujos.png")

    # Ciclo
    fig, ax = plt.subplots(figsize=(7.5, 3.5))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3.5)
    ax.set_title("Ciclo de vida <-> BCG", fontsize=12, fontweight="bold")
    for i, (x, t1, t2) in enumerate([
        (0.3, "Crecimiento", "Estrella / Nino problema"),
        (3.5, "Madurez", "Vaca / Perro"),
        (6.7, "Declive", "Perro (o vaca residual)"),
    ]):
        ax.add_patch(FancyBboxPatch((x, 1.5), 2.8, 1.5, boxstyle="round,pad=0.03",
                                    facecolor="#ecf0f1", edgecolor="#34495e"))
        ax.text(x + 1.4, 2.5, t1, ha="center", fontsize=9, fontweight="bold")
        ax.text(x + 1.4, 1.9, t2, ha="center", fontsize=8)
        if i < 2:
            ax.annotate("", xy=(x + 3.15, 2.2), xytext=(x + 2.85, 2.2),
                        arrowprops=dict(arrowstyle="->", lw=1.5))
    ax.text(5, 0.5, "Tu mueves la bola en HORIZONTAL (cuota). El mercado madura solo.",
            ha="center", fontsize=8, style="italic")
    p_ciclo = save(fig, "ciclo.png")

    # Organigrama
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.set_title("Estructura primaria DIVISIONAL (ejemplo)", fontsize=12, fontweight="bold")

    def ob(x, y, w, h, text, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02",
                                    facecolor=color, edgecolor="#2d3436"))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7.5, fontweight="bold")

    ob(3.2, 4.8, 3.6, 0.85, "MATRIZ / Direccion general", "#74b9ff")
    ax.plot([5, 5], [4.8, 4.2], "k-")
    ax.plot([1.5, 8.5], [4.2, 4.2], "k-")
    for x in [1.5, 3.8, 6.2, 8.5]:
        ax.plot([x, x], [4.2, 3.55], "k-")
    for i, name in enumerate(["Masivo", "Sin alcohol", "Premium", "Artesana"]):
        x = 0.5 + i * 2.4
        ob(x, 2.5, 2.0, 1.0, f"Division\n{name}", "#55efc4")
        ob(x, 0.9, 2.0, 1.2, "Prod / Mkt\nComercial", "#ffeaa7")
        ax.plot([x + 1, x + 1], [2.5, 2.1], "k-", lw=0.8)
    p_org = save(fig, "organigrama.png")

    # Operativa
    fig, ax = plt.subplots(figsize=(7.5, 3))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis("off")
    ax.set_title("Operativa: mecanica <-> organica (situar CADA UEN)", fontsize=11, fontweight="bold")
    for i in range(100):
        ax.add_patch(Rectangle((0.5 + i * 0.09, 1.3), 0.09, 0.7,
                               facecolor=(0.8 - i * 0.004, 0.3 + i * 0.004, 0.3), edgecolor="none"))
    ax.text(0.5, 2.2, "MECANICA", fontsize=9, color="#c0392b", fontweight="bold")
    ax.text(9.5, 2.2, "ORGANICA", fontsize=9, color="#27ae60", fontweight="bold", ha="right")
    for name, x in [("Masivo", 1.6), ("Premium", 5), ("Artesana", 8.2)]:
        ax.plot(x, 1.65, "v", color="black", ms=11)
        ax.text(x, 0.7, name, ha="center", fontsize=8, fontweight="bold")
    p_op = save(fig, "operativa.png")

    # Cadena
    fig, ax = plt.subplots(figsize=(7.5, 2.3))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.3)
    ax.axis("off")
    ax.set_title("Cadena Capo Tema 8", fontsize=11, fontweight="bold")
    items = ["ESTRATEGIA", "OBJETIVO", "PLAN", "KPIs"]
    colors = ["#3498db", "#9b59b6", "#e67e22", "#27ae60"]
    for i, (t, c) in enumerate(zip(items, colors)):
        x = 0.5 + i * 2.35
        ax.add_patch(FancyBboxPatch((x, 0.5), 2.0, 1.3, boxstyle="round,pad=0.03",
                                    facecolor=c, alpha=0.35, edgecolor=c))
        ax.text(x + 1.0, 1.15, t, ha="center", fontsize=9, fontweight="bold")
        if i < 3:
            ax.annotate("", xy=(x + 2.2, 1.15), xytext=(x + 2.05, 1.15),
                        arrowprops=dict(arrowstyle="->", lw=1.5))
    p_cad = save(fig, "cadena.png")

    # Priorizacion
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis("off")
    ax.set_title("Matriz de priorizacion (importancia x urgencia)", fontsize=12, fontweight="bold")
    cells = [
        (0.5, 4.2, "IMPORTANCIA ALTA\nURGENCIA BAJA\n-> Vigilancia\n(Comité, medio plazo)", "#ffeaa7"),
        (5.2, 4.2, "IMPORTANCIA ALTA\nURGENCIA ALTA\n-> PRIORITARIAS\n(Implantar YA)", "#55efc4"),
        (0.5, 0.8, "IMPORTANCIA BAJA\nURGENCIA BAJA\n-> No implantar", "#dfe6e9"),
        (5.2, 0.8, "IMPORTANCIA BAJA\nURGENCIA ALTA\n-> Delegar\n(niveles operativos)", "#fab1a0"),
    ]
    for x, y, t, c in cells:
        ax.add_patch(FancyBboxPatch((x, y), 4.2, 3.0, boxstyle="round,pad=0.03",
                                    facecolor=c, edgecolor="#2d3436", alpha=0.9))
        ax.text(x + 2.1, y + 1.5, t, ha="center", va="center", fontsize=8, fontweight="bold")
    ax.text(5, 7.5, "URGENCIA ->", ha="center", fontsize=9)
    ax.text(0.2, 4, "IMPORTANCIA", fontsize=8, rotation=90, va="center")
    p_prio = save(fig, "priorizacion.png")

    # Ansoff
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis("off")
    ax.set_title("Matriz de Ansoff (direcciones)", fontsize=12, fontweight="bold")
    ax.text(5, 6.5, "PRODUCTOS ->", ha="center", fontsize=9)
    ax.text(0.3, 3.5, "MERCADOS", fontsize=8, rotation=90, va="center")
    cells = [
        (1.2, 3.5, "Penetracion\n(mismo prod.\nmismo mercado)", "#55efc4"),
        (5.5, 3.5, "Desarrollo de\nproductos", "#74b9ff"),
        (1.2, 0.6, "Desarrollo de\nmercados", "#ffeaa7"),
        (5.5, 0.6, "Diversificacion", "#fab1a0"),
    ]
    ax.text(2.8, 6.0, "Actuales", ha="center", fontsize=8)
    ax.text(7.2, 6.0, "Nuevos", ha="center", fontsize=8)
    ax.text(0.7, 4.8, "Actuales", fontsize=8)
    ax.text(0.7, 2.0, "Nuevos", fontsize=8)
    for x, y, t, c in cells:
        ax.add_patch(FancyBboxPatch((x, y), 3.5, 2.2, boxstyle="round,pad=0.03",
                                    facecolor=c, edgecolor="#2d3436"))
        ax.text(x + 1.75, y + 1.1, t, ha="center", va="center", fontsize=9, fontweight="bold")
    p_ansoff = save(fig, "ansoff.png")

    return dict(reloj=p_reloj, bcg=p_bcg, flujos=p_flujos, ciclo=p_ciclo,
                org=p_org, op=p_op, cad=p_cad, prio=p_prio, ansoff=p_ansoff)


class PDF(FPDF):
    def header(self):
        if self.page_no() <= 1:
            return
        self.set_font("Arial", "I", 8)
        self.set_text_color(110)
        self.set_x(self.l_margin)
        self.cell(0, 6, "EDO Prova 2 - Guia TOTAL (Capo) | Primero >=1p, luego 0.5p", align="C")
        self.ln(7)

    def footer(self):
        self.set_y(-12)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120)
        self.cell(0, 8, f"Pagina {self.page_no()}/{{nb}}", align="C")

    def _rx(self):
        self.set_x(self.l_margin)

    def h1(self, t):
        self._rx()
        self.set_font("Arial", "B", 15)
        self.set_text_color(20, 60, 100)
        self.multi_cell(0, 8, t)
        self.ln(2)
        self._rx()

    def h2(self, t):
        self._rx()
        self.set_font("Arial", "B", 12)
        self.set_text_color(40, 80, 120)
        self.multi_cell(0, 7, t)
        self.ln(1)
        self._rx()

    def h3(self, t):
        self._rx()
        self.set_font("Arial", "B", 10.5)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 6, t)
        self.ln(1)
        self._rx()

    def body(self, t):
        self._rx()
        self.set_font("Arial", "", 10)
        self.set_text_color(20)
        self.multi_cell(0, 5.3, t)
        self.ln(1.5)
        self._rx()

    def bullet(self, t):
        self._rx()
        self.set_font("Arial", "", 10)
        self.set_text_color(20)
        self.multi_cell(0, 5.3, f"- {t}")
        self._rx()

    def note(self, t):
        self._rx()
        self.set_fill_color(232, 245, 253)
        self.set_font("Arial", "I", 9)
        self.set_text_color(25, 55, 90)
        self.multi_cell(0, 5, t, fill=True)
        self.ln(2)
        self._rx()

    def warn(self, t):
        self._rx()
        self.set_fill_color(255, 243, 220)
        self.set_font("Arial", "B", 9)
        self.set_text_color(120, 60, 0)
        self.multi_cell(0, 5, t, fill=True)
        self.ln(2)
        self._rx()

    def exam(self, t):
        self._rx()
        self.set_fill_color(235, 255, 235)
        self.set_font("Arial", "I", 9)
        self.set_text_color(20, 80, 40)
        self.multi_cell(0, 5, "ENUNCIADO TIPO: " + t, fill=True)
        self.ln(2)
        self._rx()

    def img(self, path, w=168):
        if self.get_y() > 220:
            self.add_page()
        self._rx()
        self.image(path, x=self.l_margin, w=w)
        self.ln(3)
        self._rx()


def build():
    print("Graficos...")
    g = make_charts()
    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=14)
    pdf.add_font("Arial", "", FONT)
    pdf.add_font("Arial", "B", FONTB)
    pdf.add_font("Arial", "I", FONT)

    # PORTADA
    pdf.add_page()
    pdf.ln(25)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(20, 60, 100)
    pdf.multi_cell(0, 11, "EDO - Guia TOTAL de examen (Prova 2)", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Arial", "B", 13)
    pdf.multi_cell(0, 8, "Como hacerlo segun Capo, con casuisticas y ejemplos (Mahou)", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.ln(8)
    pdf.set_font("Arial", "", 11)
    pdf.set_text_color(40)
    pdf.multi_cell(0, 6, "PARTE A: preguntas que valen mas (>=1 punto)\nPARTE B: preguntas que valen menos (~0.5 puntos)\n\nEsquema fijo Capo: definir -> aplicar al caso con datos/dibujo -> concluir.", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.ln(8)
    pdf.note("Oceano azul NO entra. El examen suele mantener reloj, BCG, estructura y plan+KPIs; los 0.5 pueden cambiar.")
    pdf.warn("En el examen casi nunca dice el nombre de la herramienta. Tu debes reconocerla y NOMBRARLA.")

    # INDICE
    pdf.add_page()
    pdf.h1("Indice")
    pdf.h2("PARTE A - Muchos puntos")
    for t in [
        "A0. Como reconocer cada pregunta",
        "A1. Reloj estrategico (~3p)",
        "A2. Matriz BCG + flujos + ciclo de vida (~3p)",
        "A3. Estructura primaria y operativa (~2p)",
        "A4. Objetivo + plan de accion + KPIs (~1p)",
    ]:
        pdf.bullet(t)
    pdf.h2("PARTE B - Pocos puntos (~0.5)")
    for t in [
        "B1. Ansoff + metodos de desarrollo",
        "B2. Gestora de carteras vs sinergias",
        "B3. Que es una UEN",
        "B4. Estrategia competitiva vs ventaja competitiva",
        "B5. Matriz de priorizacion",
        "B6. Liderazgo X/Y + factores + cuadro",
        "B7. Cultura vs estrategia (opciones 2 y 3)",
        "Checklist final",
    ]:
        pdf.bullet(t)

    # ========== PARTE A ==========
    pdf.add_page()
    pdf.h1("PARTE A - Preguntas que valen mas")
    pdf.body(
        "Estas son las que el profesor dijo que suele MANTENER: reloj, BCG, estructura y plan+KPIs. "
        "Aqui tienes que dibujar, calcular e interpretar. Llevate tiempo. "
        "Siempre: 1) definicion 2) aplicacion 3) conclusion."
    )

    pdf.h2("A0. Traductor: enunciado -> herramienta")
    pdf.bullet("Estrategia competitiva + marcas + competidores + precio/valoracion -> RELOJ")
    pdf.bullet("Cartera + UEN + crecimiento/cuotas + flujos -> BCG")
    pdf.bullet("Elige, dibuja, justifica primaria y operativa -> ESTRUCTURA")
    pdf.bullet("Una estrategia futura + objetivo + plan + control -> PLAN + KPIs")

    # ---- RELOJ ----
    pdf.add_page()
    pdf.h1("A1. Reloj estrategico (~3 puntos)")
    pdf.exam(
        "Realiza un analisis de la estrategia competitiva que siguen las marcas del grupo respecto a sus "
        "principales competidores, utilizando la herramienta mas apropiada, interpretando los resultados y "
        "proponiendo estrategias futuras para cada una de las marcas del grupo."
    )

    pdf.h2("Que es (en cristiano)")
    pdf.body(
        "Cuando compras una cerveza o un snack, miras dos cosas: cuanto cuesta (PRECIO) y cuanto 'vale' para ti "
        "(VALOR PERCIBIDO: calidad, marca, sabor, imagen). El reloj estrategico coloca cada marca en un mapa con "
        "esas dos variables y te dice COMO esta compitiendo.\n\n"
        "Amplia a Porter (barato / distinto / nicho). Porter no explica bien las marcas con buena calidad-precio "
        "(hibridas) ni las que cobran caro sin dar valor (fracaso)."
    )

    pdf.h2("El dibujo y las 8 trayectorias")
    pdf.img(g["reloj"])
    pdf.h3("Viables (1-5)")
    pdf.bullet("1 Sin filigranas: muy barato + poco valor. Solo volumen y costes minimos. Futuro: eficiencia extrema O subir valor hacia 2.")
    pdf.bullet("2 Precio bajo / costes: barato + valor aceptable. Futuro: mantener costes; no dejar caer el valor.")
    pdf.bullet("3 Hibrida: precio moderado/bajo + valor alto. Calidad-precio. Futuro: mantener; o ir a 4 si quieres mas margen.")
    pdf.bullet("4 Diferenciacion: precio alto + valor alto (mucho publico). Futuro: cuidar el valor (si baja -> 6).")
    pdf.bullet("5 Dif. segmentada: muy caro + valor muy alto (nicho). Futuro: proteger nicho; no masificar.")
    pdf.h3("Fracaso (6-8)")
    pdf.bullet("6 Caro + valor medio: 'caro para lo que es'. Futuro: bajar precio o subir valor.")
    pdf.bullet("7 Caro + valor bajo: caro y malo. Futuro: reposicionar o salir.")
    pdf.bullet("8 Precio medio + valor bajo: ni barato ni bueno. Futuro: bajar precio o subir valor.")

    pdf.h2("Como hacerlo en el examen (metodo Capo)")
    pdf.body(
        "1) Primera frase: nombrar RELOJ ESTRATEGICO (precio x valor; ampliation de Porter; 1-5 vs 6-8).\n"
        "2) UN SOLO reloj con TODAS las marcas (asi lo indico el profesor).\n"
        "3) Precio medio de toda la tabla = CENTRO del eje X. Extremos Capo: 0 -- media -- 2x media.\n"
        "4) Valor: escala del enunciado. Centro tipico = mitad (50/100 o 2.5/5).\n"
        "5) Colocar puntos. Desde el CENTRO, raya hacia cada marca = trayectoria.\n"
        "6) Si precio > 2x media: pegar al EXTREMO DERECHO y anotarlo.\n"
        "7) Interpretar marcas del GRUPO vs rivales.\n"
        "8) Estrategias futuras = movimientos en el reloj, marca a marca del grupo.\n"
        "9) Conclusion."
    )
    pdf.warn("Manda TU dibujo: si Protein cae al lado del 4, escribes 4 (o frontera 3-4 cerca de 4). No pelees con la teoria contra el grafico.")

    pdf.h2("Casuisticas frecuentes")
    pdf.bullet("Precio bajo + valor bajo -> 1 (o 1-2 si el valor no es tan malo).")
    pdf.bullet("Precio ~ media + valor alto -> 3 o frontera 3-4 (mira el angulo desde el centro).")
    pdf.bullet("Precio alto + valor alto -> 4; si es extremo nicho -> 5.")
    pdf.bullet("Precio alto + valor flojo -> 6 (tipico Casimiro / Reserva).")
    pdf.bullet("NO confundir 8 con 1: el 8 tiene precio MEDIO, no muy bajo.")

    pdf.h2("Ejemplo Mahou (resumen de respuesta)")
    pdf.body(
        "Definicion del reloj + un mapa con todas las cervezas.\n"
        "Mahou Clasica: zona 1/1-2 (poco valor) -> subir valor hacia 2-3.\n"
        "San Miguel: mejor valor, cerca 2 -> reforzar.\n"
        "Mahou Sin / SM 0.0: hibrida fuerte (3) -> mantener.\n"
        "Maestra / 1516: diferenciacion (4) -> cuidar valor.\n"
        "Casimiro: caro respecto a su valor (6) -> subir valor o ajustar precio.\n"
        "Conclusion: fuertes en 0.0; flaquean Clasica y Casimiro."
    )

    # ---- BCG ----
    pdf.add_page()
    pdf.h1("A2. Matriz BCG (~3 puntos)")
    pdf.exam(
        "Analiza la cartera de negocios del grupo, utilizando la herramienta mas apropiada, interpretando "
        "los resultados, proponiendo estrategias futuras y los flujos de recursos para cada UEN."
    )

    pdf.h2("Que es")
    pdf.body(
        "La empresa no es un solo negocio: es una CARTERA de UEN. La BCG (crecimiento/participacion) pregunta:\n"
        "1) El MERCADO crece mucho o poco?\n"
        "2) Somos mas grandes o mas pequenos que el rival principal de ESE negocio?\n\n"
        "Con eso decides donde invertir, mantener o salir, y COMO MOVER EL DINERO entre negocios."
    )
    pdf.img(g["bcg"])

    pdf.h2("Calculos (obligatorios)")
    pdf.body(
        "Crecimiento: % del sector (el texto lo da). Media de esos % = linea horizontal. "
        "Por encima = alto; por debajo = bajo. Negativos OK.\n\n"
        "Cuota relativa = mis ventas / ventas del mayor competidor.\n"
        ">1 fuerte (izquierda) | <1 debil (derecha) | =1 en la raya.\n"
        "Eje tipico 10 -- 1 -- 0.1. Si se sale del eje: PEGAR AL BORDE.\n"
        "Extremos verticales: simetricos y que entren todos."
    )

    pdf.h2("Casillas y estrategias futuras")
    pdf.bullet("ESTRELLA (alto + >1): mantener liderazgo / seguir invirtiendo. Absorbe ahora.")
    pdf.bullet("VACA (bajo + >1): rentabilizar. GENERA caja.")
    pdf.bullet("NINO PROBLEMA (alto + <1): invertir para ser lider O abandonar.")
    pdf.bullet("PERRO (bajo + <1): cosechar / desinvertir / sin inversion / nicho.")
    pdf.note("Fronteras: cuota~1 y crecimiento alto -> frontera estrella/nino: inversion selectiva para desempatar.")

    pdf.h2("Flujos (esto pide el enunciado SI O SI)")
    pdf.img(g["flujos"])
    pdf.body(
        "La vaca mete dinero en la cuenta comun. Estrellas y ninos problema sacan dinero. El perro no se alimenta.\n\n"
        "Frase Capo: 'Los recursos generados por [vaca] financian [nino problema/estrella]. [Perro] reduce inversion.'\n\n"
        "PROFESOR: las bolas solo se mueven en HORIZONTAL (cuota). El dinero se mueve LIBRE. "
        "Tu no 'subes' el crecimiento del mercado con dinero; ganas cuota."
    )

    pdf.h2("Ciclo de vida + BCG")
    pdf.img(g["ciclo"])
    pdf.body(
        "Crecimiento del sector -> estrellas / ninos problema.\n"
        "Madurez -> vacas / perros.\n"
        "Declive -> perros (crecimiento bajo o negativo).\n"
        "Una estrella, al madurar el mercado, tiende a vaca. Un nino problema sin cuota, al madurar, se vuelve perro."
    )

    pdf.h2("Pasos en el folio")
    pdf.body(
        "Definir BCG -> UEN -> tabla (crecimiento, cuota, casilla) -> dibujo (circulos = peso facturacion) -> "
        "estrategias -> flujos -> 2 lineas ciclo de vida -> conclusion (equilibrada? + limitacion: orientativa/estatica)."
    )

    pdf.h2("Ejemplo Mahou")
    pdf.body(
        "Media (3+17+7+33)/4=15%.\n"
        "Masivo 3% cuota~1.55 -> VACA (madurez).\n"
        "Sin alcohol 17% cuota 0.67 -> NINO PROBLEMA.\n"
        "Premium 7% cuota 0.9 -> PERRO frontera.\n"
        "Artesana 33% cuota 1 -> frontera estrella/nino.\n"
        "Flujos: masivo financia sin alcohol y artesana."
    )

    # ---- ESTRUCTURA ----
    pdf.add_page()
    pdf.h1("A3. Estructura primaria y operativa (~2 puntos)")
    pdf.exam(
        "Elige, dibuja y justifica la estructura primaria y operativa que mejor se ajustaria a las "
        "estrategias a implantar de los apartados anteriores."
    )

    pdf.h2("Primaria = cajitas")
    pdf.body(
        "Como partes la empresa. Responde a la estrategia CORPORATIVA.\n"
        "- SIMPLE: muy pequena. Casi nunca aqui.\n"
        "- FUNCIONAL: por departamentos. Un producto o muy relacionados.\n"
        "- DIVISIONAL productos: UEN distintas (lo habitual con BCG).\n"
        "- DIVISIONAL geografica: por paises/zonas.\n"
        "- MATRICIAL: dos ejes a la vez (funcion x producto/zona), hay que relacionar mucho."
    )
    pdf.img(g["org"])
    pdf.body(
        "Justifica: varias UEN + diversificacion -> divisional. Di por que NO funcional/simple. "
        "La matriz asigna flujos BCG y sinergias; cada division opera su mercado."
    )

    pdf.h2("Operativa = como se trabaja dentro")
    pdf.body(
        "No es otro organigrama. Es el estilo dia a dia.\n\n"
        "MECANICA: muchas reglas, tareas especializadas, mando vertical, decisiones arriba, poca lateralidad. "
        "Sirve para costes, volumen, mercado estable (VACAS).\n\n"
        "ORGANICA: pocas reglas, tareas compartidas, comunicacion lateral, decisiones mas abajo. "
        "Sirve para innovacion, diferenciacion, mercados que cambian.\n\n"
        "El profesor: suelen ser MIXTAS. Dibuja el continuo (rojo vertical / naranja lateral) y marca CADA UEN."
    )
    pdf.img(g["op"])
    pdf.body(
        "Mahou: masivo a la izquierda (mecanica); artesana a la derecha (organica); premium/sin alcohol en medio.\n"
        "Conclusion: estrategia y estructura coherentes."
    )

    # ---- PLAN KPIs ----
    pdf.add_page()
    pdf.h1("A4. Objetivo + plan + KPIs (~1 punto)")
    pdf.exam(
        "Elige UNA estrategia futura de las definidas antes. Desarrollala en un objetivo estrategico y un "
        "plan de accion y plantea los mecanismos de control que adoptarias."
    )
    pdf.img(g["cad"])
    pdf.body(
        "Es el mismo metodo que Santander, pero mas corto: NO DAFO; eliges UNA estrategia ya definida "
        "(muy tipico: una de la BCG, ej. invertir en nino problema)."
    )

    pdf.h2("Objetivo (4 piezas Capo)")
    pdf.body(
        "Resultado + magnitud + plazo + ambito.\n"
        "Mal: mejorar e-bikes.\n"
        "Bien: pasar de cuota relativa 0.45 a 0.70 en e-bikes en Espana en 18 meses."
    )

    pdf.h2("Plan de accion")
    pdf.body(
        "Tabla: Accion | Plazo | Responsable | Recursos.\n"
        "Responde que / cuando / quien / con que. Capo no fija un numero exacto; su ejemplo tiene 8; en examen 5-8 bastan."
    )

    pdf.h2("Control = KPIs (3 tipos Capo)")
    pdf.bullet("RESULTADO: cuota, facturacion, valoracion, contratos.")
    pdf.bullet("PROCESO: % plan en plazo, contactos, acuerdos firmados.")
    pdf.bullet("APRENDIZAJE: conversion, nº mejoras tras feedback.")
    pdf.body(
        "Periodicidad = cada cuanto mides (mensual/trimestral/semestral), no el plazo del objetivo.\n"
        "Desviaciones: continuar / ajustar implantacion / revisar estrategia."
    )
    pdf.warn("Valoracion del cliente es RESULTADO, no proceso.")

    pdf.h2("Ejemplo Mahou/BCG")
    pdf.body(
        "Estrategia: invertir en sin alcohol (nino problema) para ganar cuota.\n"
        "Objetivo: subir cuota relativa de 0.67 hacia >1 o al menos 0.85 en 24 meses en Espana.\n"
        "Plan: estudio, producto, acuerdos, campana, revision trimestral.\n"
        "KPIs: resultado (cuota), proceso (% plan), aprendizaje (conversion).\n"
        "Control trimestral previsto/real."
    )

    # ========== PARTE B ==========
    pdf.add_page()
    pdf.h1("PARTE B - Preguntas que valen menos (~0.5)")
    pdf.body(
        "El profesor dijo que a veces CAMBIA estas. Son cortas: definir + aplicar + concluir. "
        "No te enrolles como en el reloj. Abajo: como lo preguntaria Capo y como responder con Mahou."
    )

    # B1 Ansoff
    pdf.h2("B1. Direccion (Ansoff) + metodos")
    pdf.exam("Indica la direccion y metodos de desarrollo seguidos por la empresa cuando entra en...")
    pdf.img(g["ansoff"])
    pdf.body(
        "DIRECCION = hacia donde (productos x mercados). Mercado = geografia O tipo de cliente.\n"
        "- Penetracion: mismo prod + mismo mercado.\n"
        "- Desarrollo productos: prod nuevo + mercado actual.\n"
        "- Desarrollo mercados: mismo prod + mercado nuevo.\n"
        "- Diversificacion: nuevo + nuevo. Relacionada (vinculo) / no relacionada.\n\n"
        "METODOS: interno (propio) / externo (compra/%) / alianza (colaboracion sin absorber).\n"
        "Pueden combinarse."
    )
    pdf.h3("Ejemplo Mahou artesana")
    pdf.body(
        "Direccion: diversificacion relacionada (horizontal) o desarrollo de productos (elige una y justifica).\n"
        "Metodos: externo (Founders/La Salve/Nomada) + interno (Casimiro Mahou).\n"
        "Conclusion: acceso rapido a capacidades + marca propia."
    )

    # B2
    pdf.h2("B2. Gestora de carteras vs sinergias")
    pdf.exam(
        "Explica empresa matriz como gestora de carteras y como gestora de sinergias, "
        "indicando cual deberia seguir esta empresa."
    )
    pdf.body(
        "CARTERAS: matriz como inversor; UEN autonomas; poca relacion; entra/sale por rentabilidad; sede ligera.\n"
        "SINERGIAS: valor ENTRE UEN (marca, logistica, I+D, canales); mas coordinacion.\n\n"
        "Si mismo sector/marca/canales -> sinergias. Si conglomerado financiero -> carteras.\n"
        "Siempre define AMBAS, elige una con 'deberia', cierra."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body(
        "Misma industria cervecera, marcas y Cervecera Independiente -> deberia ser gestora de SINERGIAS. "
        "Una logica pura de carteras desaprovecharia marca y distribucion comunes."
    )

    # B3
    pdf.h2("B3. Que es una UEN")
    pdf.exam("Identifica las UEN del grupo / explica que es una UEN.")
    pdf.body(
        "UEN = parte de la organizacion con un MERCADO DIFERENCIADO.\n"
        "Se identifica si cambian: productos/servicios, tipos de clientes, competidores.\n"
        "La estrategia competitiva se formula por UEN."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body("Masivo, sin alcohol, premium, artesana (producto, cliente y rivales distintos).")

    # B4
    pdf.h2("B4. Estrategia competitiva vs ventaja competitiva")
    pdf.exam("Explica la diferencia e ilustralo con el caso.")
    pdf.body(
        "VENTAJA: caracteristica que te pone por encima del rival (rendimiento superior). Fuentes Porter: costes o diferenciacion.\n"
        "ESTRATEGIA COMPETITIVA: como compites para lograr/sostener esa ventaja (Porter + reloj).\n"
        "Ventaja = por que ganas. Estrategia = que haces."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body(
        "Ventaja en sin alcohol: alto valor a precio contenido. Estrategia: trayectoria hibrida (3) del reloj para mantenerla. "
        "Casimiro: sin ventaja clara -> estrategia de reposicionamiento para CREAR ventaja."
    )

    # B5
    pdf.add_page()
    pdf.h2("B5. Matriz de priorizacion")
    pdf.exam("Prioriza las estrategias a implantar con la herramienta adecuada.")
    pdf.img(g["prio"])
    pdf.body(
        "No se implanta todo a la vez. Importancia x urgencia:\n"
        "- Alta/Alta: prioritarias (Comite, ya).\n"
        "- Alta/Baja: vigilancia (medio plazo).\n"
        "- Baja/Alta: delegar operativas.\n"
        "- Baja/Baja: no implantar.\n"
        "Coloca 3-4 estrategias del caso y di cuales van al plan de accion primero."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body(
        "Prioritarias: invertir sin alcohol; reposicionar Casimiro.\n"
        "Vigilancia: rentabilizar masivo.\n"
        "Menor prioridad: ajustes premium. El plan+KPIs sale de las prioritarias."
    )

    # B6
    pdf.h2("B6. Liderazgo: X/Y + organizativos + cuadro")
    pdf.exam(
        "Indica factores individuales y organizativos del liderazgo y que estilo encaja con la estrategia/estructura."
    )
    pdf.body(
        "INDIVIDUALES (McGregor):\n"
        "- Teoria X (autoritario): la gente evita el trabajo -> ordenar, controlar, sancionar.\n"
        "- Teoria Y (participativo): autocontrol y creatividad -> confianza, participacion.\n\n"
        "ORGANIZATIVOS: naturaleza del grupo, de las tareas, poder del lider (condicionados por operativa mecanica/organica).\n\n"
        "CUADRO: continuo desde 'el mando decide y comunica' hasta 'subordinados actuan dentro de limites'.\n"
        "Mecanica/vaca -> mas izquierda (mas X). Organica/innovacion -> mas derecha (mas Y).\n"
        "Hay que ADAPTAR el estilo a las circunstancias."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body(
        "Masivo: mas mando/X. Artesana: mas Y/participativo. Con operativa mixta, liderazgo mixto por division."
    )

    # B7
    pdf.h2("B7. Cultura vs estrategia")
    pdf.exam("Que harias si estrategia y cultura no cuadran? Alternativas y recomendacion.")
    pdf.body(
        "Cultura = como se hacen las cosas aqui. Puede tumbar una buena estrategia.\n\n"
        "1) Ignorar la cultura - peligroso / inaceptable si hay incongruencia seria.\n"
        "2) Cambiar la cultura para que encaje con la estrategia - lento, consume recursos.\n"
        "3) Tratar obstaculos culturales cambiando el PLAN de implantacion (sin tirar la estrategia).\n"
        "4) Cambiar la estrategia para adaptarla a la cultura - menos ambicion.\n\n"
        "PROFESOR: ideal 2 y 3; 1 y 4 son muy radicales."
    )
    pdf.h3("Ejemplo Mahou")
    pdf.body(
        "Si la cultura es muy 'masiva' y la estrategia apuesta por artesana: no ignorar (1) ni tirar la apuesta por comodidad (4). "
        "Corto plazo: opcion 3 (equipos aparte, Cervecera Independiente). Medio plazo: opcion 2 (cultura mas innovadora en esas UEN)."
    )

    # CHECKLIST
    pdf.add_page()
    pdf.h1("Checklist final")
    pdf.h2("Muchos puntos")
    pdf.bullet("Reloj: nombre, un mapa, media, 2xmedia, trayectorias, futuros grupo, conclusion")
    pdf.bullet("BCG: nombre, media, cuotas, dibujo, estrategias, FLUJOS, ciclo vida, conclusion")
    pdf.bullet("Estructura: primaria dibujada + operativa mixta con CADA UEN en el continuo")
    pdf.bullet("Plan: UNA estrategia, objetivo 4 piezas, tabla, 3 tipos KPI, desviaciones")
    pdf.h2("Pocos puntos")
    pdf.bullet("Ansoff+metodo / carteras-sinergias / UEN / ventaja vs estrategia / priorizacion / X-Y / cultura 2-3")
    pdf.note("Documentos Capo: Reloj, Matriz BCG, Planes de accion y KPIs. Oceano azul fuera.")

    pdf.output(PDF_PATH)
    print("OK:", PDF_PATH)


if __name__ == "__main__":
    build()
