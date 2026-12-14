# -*- coding: utf-8 -*-
"""Genera GUIA_EXAMEN_EDO_COMPLETA.pdf - partes >= 1 punto."""
import os
import math
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge, Rectangle
from fpdf import FPDF

OUT_DIR = os.path.join(os.path.dirname(__file__), "guia_assets")
os.makedirs(OUT_DIR, exist_ok=True)
PDF_PATH = os.path.join(os.path.dirname(__file__), "GUIA_EXAMEN_EDO_COMPLETA.pdf")
FONT = r"C:\Windows\Fonts\arial.ttf"
FONTB = r"C:\Windows\Fonts\arialbd.ttf"


def fig_reloj():
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Reloj estratégico (Bowman)\nPrecio x Valor percibido", fontsize=14, fontweight="bold")

    # axes
    ax.axhline(0, color="#333", lw=1)
    ax.axvline(0, color="#333", lw=1)
    ax.text(1.25, -0.08, "PRECIO\nALTO", ha="center", fontsize=8)
    ax.text(-1.25, -0.08, "PRECIO\nBAJO", ha="center", fontsize=8)
    ax.text(0.05, 1.22, "VALOR ALTO", ha="left", fontsize=8)
    ax.text(0.05, -1.28, "VALOR BAJO", ha="left", fontsize=8)
    ax.plot(0, 0, "ko", ms=6)
    ax.text(0.08, 0.08, "CENTRO\n(medias)", fontsize=7, color="#444")

    # sectors labels around the clock (angles from east, CCW - but we use custom positions)
    # Based on Capó/tema layout: value up, price right
    labels = [
        (225, "1\nSin filigranas", "#e67e22"),
        (180, "2\nPrecio bajo\n/ costes", "#f39c12"),
        (135, "3\nHíbrida", "#27ae60"),
        (90, "4\nDiferenciación", "#2ecc71"),
        (45, "5\nDif. segmentada", "#1abc9c"),
        (0, "6\nCaro sin valor", "#c0392b"),
        (315, "7\nCaro y malo", "#e74c3c"),
        (270, "8\nMedio y flojo", "#e74c3c"),
    ]
    for ang, text, color in labels:
        rad = math.radians(ang)
        r = 0.85
        x, y = r * math.cos(rad), r * math.sin(rad)
        ax.text(x, y, text, ha="center", va="center", fontsize=7.5, color=color, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=color, alpha=0.92))

    # failure zone hint
    fail = plt.Circle((0.55, -0.35), 0.55, fill=False, linestyle="--", color="#c0392b", lw=1.2)
    ax.add_patch(fail)
    ax.text(0.95, -0.95, "Zona de\nfracaso (6-8)", color="#c0392b", fontsize=8, ha="center")

    # viable arc hint
    ax.text(-0.9, 0.95, "Trayectorias\nviables (1-5)", color="#27ae60", fontsize=8, ha="center")

    path = os.path.join(OUT_DIR, "reloj.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_reloj_ejemplo():
    """SnackBar-style points on one clock."""
    fig, ax = plt.subplots(figsize=(8, 7))
    # price 0 to 5.71 (2x mean ~2.855*2), value 0-100
    prices = {
        "DIA": (0.85, 18),
        "SB Clásica": (1.20, 35),
        "Lay's": (1.45, 62),
        "FitBite": (2.40, 55),
        "SB Protein": (2.80, 78),
        "ProChips": (3.10, 75),
        "Tyrrells": (4.20, 88),
        "SB Reserva": (4.50, 60),
        "Gourmet King": (5.20, 70),
    }
    mean_p = sum(p for p, v in prices.values()) / len(prices)
    ax.set_xlim(0, mean_p * 2)
    ax.set_ylim(0, 100)
    ax.axvline(mean_p, color="#888", ls="--", lw=1)
    ax.axhline(50, color="#888", ls="--", lw=1)
    ax.set_xlabel(f"Precio (€) - media={mean_p:.2f} | eje hasta 2xmedia={mean_p*2:.2f}")
    ax.set_ylabel("Valor percibido (0-100)")
    ax.set_title("Ejemplo: un solo reloj (todas las marcas)\nDesde el centro se proyecta la trayectoria", fontsize=12)

    for name, (p, v) in prices.items():
        is_sb = name.startswith("SB")
        ax.scatter(p, v, s=90 if is_sb else 60, c="#2980b9" if is_sb else "#7f8c8d",
                   zorder=3, edgecolors="black", linewidths=0.5)
        ax.annotate(name, (p, v), textcoords="offset points", xytext=(4, 4), fontsize=7,
                    fontweight="bold" if is_sb else "normal")
        ax.plot([mean_p, p], [50, v], color="#bbb", lw=0.6, zorder=1)

    ax.plot(mean_p, 50, "ko", ms=8, zorder=4)
    ax.text(mean_p + 0.05, 52, "CENTRO", fontsize=8)
    # zone labels
    ax.text(0.3, 85, "3 Híbrida", color="#27ae60", fontsize=8)
    ax.text(mean_p + 0.3, 90, "4-5 Diferenciación", color="#16a085", fontsize=8)
    ax.text(0.3, 10, "1 Sin filigranas", color="#e67e22", fontsize=8)
    ax.text(mean_p + 0.5, 25, "6-8 Fracaso", color="#c0392b", fontsize=8)

    path = os.path.join(OUT_DIR, "reloj_ejemplo.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_bcg():
    fig, ax = plt.subplots(figsize=(8, 7))
    # X: relative share log-like but linear display 10 .. 0.1, strong LEFT
    # We'll plot with transformed x: display_x = -log10(share) so 10->-1, 1->0, 0.1->1
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.axhline(0, color="black", lw=1.5)
    ax.axvline(0, color="black", lw=1.5)
    ax.set_xticks([-1, 0, 1])
    ax.set_xticklabels(["10\nFUERTE", "1", "0,1\nDÉBIL"])
    ax.set_yticks([-1, 0, 1])
    ax.set_yticklabels(["Bajo", "Media\ncrecimiento", "Alto"])
    ax.set_xlabel("Cuota relativa de mercado (mis ventas / ventas del mayor competidor)")
    ax.set_ylabel("Tasa de crecimiento del mercado")
    ax.set_title("Matriz BCG (crecimiento / participación)", fontsize=13, fontweight="bold")

    boxes = [
        (-0.6, 0.6, "ESTRELLA\nMantener liderazgo\n(absorbe ahora)", "#f1c40f"),
        (0.6, 0.6, "NIÑO PROBLEMA\nInvertir para liderar\no abandonar", "#3498db"),
        (-0.6, -0.6, "VACA LECHERA\nRentabilizar\n(genera caja)", "#2ecc71"),
        (0.6, -0.6, "PERRO\nCosechar /\ndesinvertir", "#95a5a6"),
    ]
    for x, y, text, c in boxes:
        ax.add_patch(FancyBboxPatch((x - 0.45, y - 0.45), 0.9, 0.9,
                                    boxstyle="round,pad=0.02", facecolor=c, alpha=0.35, edgecolor=c))
        ax.text(x, y, text, ha="center", va="center", fontsize=9, fontweight="bold")

    # example bubbles
    # share>1 left (negative x), growth high positive y
    examples = [
        (-0.55, -0.5, 0.35, "Vaca\n(ej. masivo)"),
        (0.5, 0.55, 0.22, "Niño\nproblema"),
        (0.05, 0.7, 0.12, "Frontera\ncuota≈1"),
        (0.55, -0.55, 0.15, "Perro"),
    ]
    for x, y, r, lab in examples:
        ax.add_patch(Circle((x, y), r, facecolor="#2c3e50", alpha=0.25, edgecolor="#2c3e50"))
        ax.text(x, y, lab, ha="center", va="center", fontsize=7)

    ax.text(0, -1.35, "Círculo más grande = más peso en facturación | Si se sale del eje -> pegar al borde",
            ha="center", fontsize=8, style="italic")

    path = os.path.join(OUT_DIR, "bcg.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_flujos():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    ax.set_title("Flujos de recursos (idea Capó / profesor)", fontsize=13, fontweight="bold")

    def box(x, y, w, h, text, color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03",
                                    facecolor=color, edgecolor="#333", alpha=0.85))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9, fontweight="bold")

    box(0.3, 1.8, 2.2, 1.4, "VACA\nGenera caja", "#2ecc71")
    box(3.9, 3.2, 2.4, 1.2, "ESTRELLA\nAbsorbe (mantener)", "#f1c40f")
    box(3.9, 0.6, 2.4, 1.2, "NIÑO PROBLEMA\nAbsorbe (invertir\no abandonar)", "#3498db")
    box(7.5, 1.8, 2.2, 1.4, "PERRO\nNo alimentar\n(cosecha)", "#bdc3c7")

    ax.annotate("", xy=(3.9, 3.7), xytext=(2.5, 2.9),
                arrowprops=dict(arrowstyle="->", color="#27ae60", lw=2))
    ax.annotate("", xy=(3.9, 1.2), xytext=(2.5, 2.2),
                arrowprops=dict(arrowstyle="->", color="#27ae60", lw=2))
    ax.text(5, 0.15, "El dinero se mueve libre. Las bolas solo se mueven en HORIZONTAL (cuota).",
            ha="center", fontsize=8, style="italic")

    path = os.path.join(OUT_DIR, "flujos.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_ciclo_bcg():
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.set_title("Ciclo de vida del sector <-> BCG", fontsize=13, fontweight="bold")
    stages = [
        (0.4, "Introducción\n/ Crecimiento", "Crecimiento ALTO\n-> Estrella o\nNiño problema"),
        (3.5, "Madurez", "Crecimiento BAJO\n-> Vaca (si fuerte)\no Perro (si débil)"),
        (6.6, "Declive", "Crec. bajo/negativo\n-> Perro\n(o vaca residual)"),
    ]
    for i, (x, t1, t2) in enumerate(stages):
        ax.add_patch(FancyBboxPatch((x, 2.1), 2.8, 1.4, boxstyle="round,pad=0.03",
                                    facecolor="#ecf0f1", edgecolor="#34495e"))
        ax.text(x + 1.4, 3.1, t1, ha="center", fontsize=9, fontweight="bold")
        ax.text(x + 1.4, 2.5, t2, ha="center", fontsize=7.5)
        if i < 2:
            ax.annotate("", xy=(x + 3.1, 2.8), xytext=(x + 2.8, 2.8),
                        arrowprops=dict(arrowstyle="->", color="#2c3e50", lw=1.5))
    ax.text(5, 0.8, "Tú no subes/bajas la bola en vertical a voluntad: el mercado madura.\n"
                    "Tú te mueves en horizontal ganando o perdiendo CUOTA (con inversión).",
            ha="center", fontsize=8, style="italic")
    path = os.path.join(OUT_DIR, "ciclo.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_organica():
    fig, ax = plt.subplots(figsize=(8, 3.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis("off")
    ax.set_title("Estructura operativa: continuo mecánica <-> orgánica", fontsize=12, fontweight="bold")
    # gradient bar
    for i in range(100):
        ax.add_patch(Rectangle((0.5 + i * 0.09, 1.3), 0.09, 0.7,
                               facecolor=(0.8 - i * 0.004, 0.3 + i * 0.004, 0.3), edgecolor="none"))
    ax.text(0.5, 2.2, "MECÁNICA\n(vertical, reglas, costes)", ha="left", fontsize=8, color="#c0392b")
    ax.text(9.5, 2.2, "ORGÁNICA\n(lateral, flexible, innovación)", ha="right", fontsize=8, color="#27ae60")
    # place UEN
    positions = [("Masivo/Vaca", 1.5), ("Premium", 4.5), ("Artesana/Innovación", 8.0)]
    for name, x in positions:
        ax.plot(x, 1.65, "v", color="black", ms=12)
        ax.text(x, 0.7, name, ha="center", fontsize=8, fontweight="bold")
    ax.text(5, 0.25, "Marca CADA UEN en el continuo (operativa mixta). Grupo = centro.",
            ha="center", fontsize=8, style="italic")
    path = os.path.join(OUT_DIR, "operativa.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_cadena():
    fig, ax = plt.subplots(figsize=(8, 2.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.5)
    ax.axis("off")
    ax.set_title("Tema 8 - Cadena Capó", fontsize=12, fontweight="bold")
    items = ["ESTRATEGIA\n(qué)", "OBJETIVO\n(resultado\nmedible)", "PLAN DE\nACCIÓN", "KPIs /\nCONTROL"]
    colors = ["#3498db", "#9b59b6", "#e67e22", "#27ae60"]
    for i, (t, c) in enumerate(zip(items, colors)):
        x = 0.4 + i * 2.4
        ax.add_patch(FancyBboxPatch((x, 0.5), 2.0, 1.5, boxstyle="round,pad=0.03",
                                    facecolor=c, alpha=0.35, edgecolor=c))
        ax.text(x + 1.0, 1.25, t, ha="center", va="center", fontsize=8, fontweight="bold")
        if i < 3:
            ax.annotate("", xy=(x + 2.25, 1.25), xytext=(x + 2.05, 1.25),
                        arrowprops=dict(arrowstyle="->", color="#333", lw=1.5))
    path = os.path.join(OUT_DIR, "cadena.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


def fig_organigrama():
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.set_title("Ejemplo estructura primaria DIVISIONAL", fontsize=12, fontweight="bold")

    def box(x, y, w, h, text, color="#dfe6e9"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02",
                                    facecolor=color, edgecolor="#2d3436"))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8, fontweight="bold")

    box(3.2, 4.8, 3.6, 0.9, "DIRECCIÓN / MATRIZ\n(estrategia, flujos, sinergias)", "#74b9ff")
    ax.plot([5, 5], [4.8, 4.2], "k-", lw=1)
    ax.plot([1.5, 8.5], [4.2, 4.2], "k-", lw=1)
    for x in [1.5, 3.8, 6.2, 8.5]:
        ax.plot([x, x], [4.2, 3.6], "k-", lw=1)
    box(0.5, 2.6, 2.0, 1.0, "División\nMasivo", "#55efc4")
    box(2.8, 2.6, 2.0, 1.0, "División\nSin alcohol", "#55efc4")
    box(5.2, 2.6, 2.0, 1.0, "División\nPremium", "#55efc4")
    box(7.5, 2.6, 2.0, 1.0, "División\nArtesana", "#55efc4")
    for x0 in [0.5, 2.8, 5.2, 7.5]:
        box(x0, 1.0, 2.0, 1.2, "Prod.\nMkt\nComercial", "#ffeaa7")
        ax.plot([x0 + 1, x0 + 1], [2.6, 2.2], "k-", lw=0.8)
    path = os.path.join(OUT_DIR, "organigrama.png")
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close()
    return path


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Arial", "I", 8)
        self.set_text_color(100)
        self.cell(0, 6, "EDO Prova 2 - Guía completa (partes >= 1 punto) | Método Capó", align="C")
        self.ln(8)

    def footer(self):
        self.set_y(-12)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120)
        self.cell(0, 8, f"Página {self.page_no()}/{{nb}}", align="C")

    def _rx(self):
        self.set_x(self.l_margin)

    def h1(self, text):
        self._rx()
        self.set_font("Arial", "B", 16)
        self.set_text_color(20, 60, 100)
        self.multi_cell(0, 9, text)
        self.ln(2)
        self._rx()

    def h2(self, text):
        self._rx()
        self.set_font("Arial", "B", 13)
        self.set_text_color(40, 80, 120)
        self.multi_cell(0, 8, text)
        self.ln(1)
        self._rx()

    def h3(self, text):
        self._rx()
        self.set_font("Arial", "B", 11)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 7, text)
        self.ln(1)
        self._rx()

    def body(self, text):
        self._rx()
        self.set_font("Arial", "", 10)
        self.set_text_color(20)
        self.multi_cell(0, 5.5, text)
        self.ln(1)
        self._rx()

    def bullet(self, text):
        self._rx()
        self.set_font("Arial", "", 10)
        self.set_text_color(20)
        self.multi_cell(0, 5.5, f"- {text}")
        self._rx()

    def note(self, text):
        self._rx()
        self.set_fill_color(240, 248, 255)
        self.set_font("Arial", "I", 9)
        self.set_text_color(30, 60, 90)
        self.multi_cell(0, 5, text, fill=True)
        self.ln(2)
        self._rx()

    def warn(self, text):
        self._rx()
        self.set_fill_color(255, 243, 224)
        self.set_font("Arial", "B", 9)
        self.set_text_color(120, 60, 0)
        self.multi_cell(0, 5, text, fill=True)
        self.ln(2)
        self._rx()

    def img(self, path, w=170):
        if self.get_y() > 230:
            self.add_page()
        self._rx()
        self.image(path, x=self.l_margin, w=w)
        self.ln(4)
        self._rx()


def build():
    print("Generando gráficos...")
    p_reloj = fig_reloj()
    p_reloj_ej = fig_reloj_ejemplo()
    p_bcg = fig_bcg()
    p_flujos = fig_flujos()
    p_ciclo = fig_ciclo_bcg()
    p_op = fig_organica()
    p_cad = fig_cadena()
    p_org = fig_organigrama()

    pdf = PDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_font("Arial", "", FONT)
    pdf.add_font("Arial", "B", FONTB)
    pdf.add_font("Arial", "I", FONT)

    # PORTADA
    pdf.add_page()
    pdf.ln(30)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(20, 60, 100)
    pdf.multi_cell(0, 12, "Estrategia y Diseno de la Organizacion", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Arial", "B", 14)
    pdf.multi_cell(0, 10, "Guia completa Prova 2 - Partes >= 1 punto", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.ln(8)
    pdf.set_font("Arial", "", 11)
    pdf.set_text_color(40)
    pdf.multi_cell(0, 7, "Como hacerlo segun Capo (temario + objetos de aprendizaje) con graficos, reglas del profesor y ejemplos de examen.", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.ln(10)
    pdf.note("Incluye: Reloj estratégico (~3p) · Matriz BCG (~3p) · Estructura primaria y operativa (~2p) · Objetivo + plan + KPIs (~1p).\nNo incluye océano azul. Los 0,5 puntos (Ansoff, carteras/sinergias, etc.) van aparte.")
    pdf.ln(6)
    pdf.body("Esquema que espera en casi todas las preguntas:\n1) Definición / introducción de la herramienta\n2) Aplicación al caso con datos y dibujo\n3) Conclusión (estrategias / recomendación)")
    pdf.warn("IMPORTANTE: en el examen NO te dice el nombre de la herramienta. Lee las palabras clave del enunciado.")

    # INDICE
    pdf.add_page()
    pdf.h1("Índice")
    for line in [
        "0. Mapa del examen: cómo reconocer cada pregunta",
        "1. Reloj estratégico (estrategia competitiva) - ~3 puntos",
        "2. Matriz BCG (cartera de negocios + flujos) - ~3 puntos",
        "3. Estructura primaria y operativa - ~2 puntos",
        "4. Objetivo estratégico, plan de acción y KPIs - ~1 punto",
        "5. Checklist final de entrega",
    ]:
        pdf.bullet(line)

    # 0 MAPA
    pdf.add_page()
    pdf.h1("0. Mapa del examen: cómo reconocer cada pregunta")
    pdf.h2("Traductor enunciado -> herramienta")
    pdf.body(
        "Si dice «estrategia competitiva… marcas… competidores… herramienta más apropiada… estrategias futuras» "
        "y hay tabla de PRECIO + VALORACIÓN -> RELOJ ESTRATÉGICO.\n\n"
        "Si dice «cartera de negocios… herramienta más apropiada… estrategias futuras… flujos de recursos… unidades de negocio» "
        "y hay crecimientos y cuotas -> MATRIZ BCG.\n\n"
        "Si dice «elige, dibuja y justifica estructura primaria y operativa» -> DISEÑO ORGANIZATIVO (Tema 7).\n\n"
        "Si dice «elige UNA estrategia futura… objetivo estratégico… plan de acción… mecanismos de control» -> "
        "OBJETIVO + PLAN + KPIs (Tema 8 / Capó)."
    )
    pdf.note("Siempre nombra la técnica en la primera frase. El encabezado del examen pide «describir las técnicas, herramientas y conceptos utilizados».")

    # ========== RELOJ ==========
    pdf.add_page()
    pdf.h1("1. Reloj estratégico (~3 puntos)")
    pdf.h2("1.1. Qué es (para entenderlo)")
    pdf.body(
        "El cliente elige mirando dos cosas: el PRECIO (lo que paga) y el VALOR PERCIBIDO "
        "(calidad, marca, sabor, imagen, servicio…). El reloj estratégico (Bowman) coloca cada marca "
        "según esas dos variables y dice cómo está compitiendo.\n\n"
        "Amplía a Porter (liderazgo en costes / diferenciación / enfoque). Porter se queda corto: existen "
        "posiciones híbridas (buena calidad-precio) y posiciones de fracaso (cobras caro sin dar valor)."
    )
    pdf.h2("1.2. Cómo lo pregunta Capó")
    pdf.body(
        "«Realiza un análisis de la estrategia competitiva que siguen las marcas del grupo X respecto a sus "
        "principales competidores, utilizando la herramienta más apropiada, interpretando los resultados y "
        "proponiendo estrategias futuras para cada una de las marcas del grupo.»"
    )
    pdf.warn("El profesor indicó meter TODAS las marcas en UN SOLO reloj (no varios por segmento).")

    pdf.h2("1.3. El dibujo y las 8 trayectorias")
    pdf.img(p_reloj, w=165)

    pdf.h3("Trayectorias viables (1-5)")
    pdf.bullet("1 Sin filigranas: precio muy bajo + valor bajo. Volumen, márgenes finos. Futuro: eficiencia extrema o subir valor hacia 2.")
    pdf.bullet("2 Precio bajo / liderazgo en costes: barato + valor aceptable. Futuro: mantener costes; no hundir el valor.")
    pdf.bullet("3 Híbrida: precio moderado/bajo + valor alto. Calidad-precio. Futuro: mantener; o ir a 4 si quieres más margen.")
    pdf.bullet("4 Diferenciación: precio alto + valor alto (público amplio). Futuro: cuidar el valor (si cae -> 6).")
    pdf.bullet("5 Diferenciación segmentada: muy caro + valor muy alto (nicho). Futuro: proteger nicho; no masificar.")

    pdf.h3("Zona de fracaso (6-8)")
    pdf.bullet("6 Precio alto + valor medio: «caro para lo que es». Futuro: bajar precio o subir valor.")
    pdf.bullet("7 Precio alto + valor bajo: caro y malo. Futuro: reposicionar ya o salir.")
    pdf.bullet("8 Precio medio + valor bajo: ni barato ni bueno. Futuro: bajar precio (1-2) o subir valor (3).")

    pdf.h2("1.4. Cómo construirlo (método Capó EcoVolt)")
    pdf.body(
        "Paso 0 - Definir: «La herramienta más apropiada es el reloj estratégico… precio x valor percibido… ampliación de Porter… trayectorias 1-5 viables y 6-8 de fracaso.»\n\n"
        "Paso 1 - Listar TODAS las marcas de la tabla (grupo + rivales).\n\n"
        "Paso 2 - Precio medio de todas = CENTRO del eje X. Extremos Capó: 0 - media - 2xmedia.\n\n"
        "Paso 3 - Valor: escala del enunciado (0-100 o 0-5). Centro típico = mitad de la escala (50 o 2,5).\n\n"
        "Paso 4 - Colocar cada marca como un punto (precio, valoración).\n\n"
        "Paso 5 - Desde el CENTRO traza una línea hacia cada marca. Donde «sale» hacia el reloj = trayectoria 1-8. "
        "Si en TU dibujo cae al lado del 4, escribes 4 (manda la proyección).\n\n"
        "Paso 6 - Si una marca supera 2xmedia de precio: pégala al EXTREMO DERECHO del eje y anótalo "
        "(misma lógica que BCG: si se sale, sobre el borde).\n\n"
        "Paso 7 - Interpretar cada marca del GRUPO vs rivales.\n\n"
        "Paso 8 - Estrategias futuras = movimientos en el reloj (subir valor, bajar precio, etc.).\n\n"
        "Paso 9 - Conclusión breve."
    )

    pdf.h2("1.5. Ejemplo visual (un solo reloj)")
    pdf.img(p_reloj_ej, w=165)
    pdf.body(
        "En este ejemplo, las marcas del grupo (SB) se interpretan así:\n"
        "- SB Clásica: zona 1 / frontera 1-2 -> subir valor hacia 2-3.\n"
        "- SB Protein: cerca de 4 (según proyección) -> cuidar valor; no caer a 6.\n"
        "- SB Reserva: zona 6 -> bajar precio o subir valor.\n"
        "Las estrategias futuras del examen se centran en las marcas del GRUPO; los rivales sirven para comparar."
    )

    pdf.h2("1.6. Errores típicos")
    pdf.bullet("Hacer Porter sin dibujar precio-valor cuando hay tabla.")
    pdf.bullet("No nombrar «reloj estratégico».")
    pdf.bullet("Interpretar sin proponer estrategias futuras.")
    pdf.bullet("Confundir con BCG (eso es crecimiento y cuota).")

    # ========== BCG ==========
    pdf.add_page()
    pdf.h1("2. Matriz BCG (~3 puntos)")
    pdf.h2("2.1. Qué es")
    pdf.body(
        "En empresas diversificadas hay que gestionar la CARTERA de unidades estratégicas de negocio (UEN). "
        "La matriz de crecimiento-participación (Boston Consulting Group) sitúa cada UEN según:\n"
        "- Tasa de crecimiento del MERCADO (atractivo / necesidad de inversión) - eje vertical.\n"
        "- Cuota RELATIVA de mercado = mis ventas ÷ ventas del MAYOR competidor de ese negocio - eje horizontal.\n\n"
        "Sirve para ver si la cartera está equilibrada y para decidir inversión, mantenimiento o desinversión, "
        "y sobre todo los FLUJOS DE RECURSOS (quién genera caja y quién la absorbe)."
    )
    pdf.h2("2.2. Cómo lo pregunta")
    pdf.body(
        "«Analiza la cartera de negocios del grupo, utilizando la herramienta más apropiada, interpretando los resultados, "
        "proponiendo estrategias futuras y los flujos de recursos para cada una de sus unidades de negocio.»"
    )

    pdf.h2("2.3. El dibujo (ejes estándar del profesor)")
    pdf.img(p_bcg, w=165)
    pdf.body(
        "REGLAS DEL PROFESOR (apuntes de clase):\n"
        "- Respetar valores de ejes; son estándar. Si un punto se SALE del eje -> ponerlo SOBRE el borde.\n"
        "- Cuota relativa = mi cuota / competidor (mis ventas / ventas del líder).\n"
        "- Eje vertical: valor central = MEDIA de los crecimientos del caso. Tasas NEGATIVAS están OK.\n"
        "- Extremos verticales: lo mismo que subes, bajas, y que ENTREN TODOS.\n"
        "- Flujos simples: cómo mover el dinero.\n"
        "- Las BOLAS no se mueven en vertical, solo en HORIZONTAL (ganar/perder cuota).\n"
        "- El DINERO sí se mueve libre entre negocios.\n"
        "- Ciclo de vida: suele ir JUNTO a la BCG (explicar BCG a partir del ciclo de vida)."
    )

    pdf.h2("2.4. Las 4 casillas y estrategias futuras")
    pdf.bullet("ESTRELLA (crecimiento alto + cuota >1): mantener/reforzar inversión para consolidar liderazgo. Absorbe ahora; luego puede ser vaca.")
    pdf.bullet("VACA (crecimiento bajo + cuota >1): rentabilizar / mantener. GENERA caja para el resto.")
    pdf.bullet("NIÑO PROBLEMA (crecimiento alto + cuota <1): invertir para convertirse en líder O abandonar.")
    pdf.bullet("PERRO (crecimiento bajo + cuota <1): reducir inversión, cosechar, desinvertir o nicho. No alimentar con la caja de las vacas.")
    pdf.note("Si cuota ≈ 1 y crecimiento alto -> frontera estrella / niño problema: inversión selectiva para desempatar (>1).")

    pdf.h2("2.5. Flujos de recursos (explícito)")
    pdf.img(p_flujos, w=165)
    pdf.body(
        "Imagina una cuenta común del grupo. Las VACAS meten dinero. Estrellas y niños problema sacan dinero "
        "(inversión). Los perros no deberían comerse esa caja.\n\n"
        "Frase tipo examen: «Los recursos generados por [vaca] se destinan a financiar [niño problema / estrella]. "
        "La UEN [perro] reduce inversión / se cosecha y no absorbe recursos estratégicos.»\n\n"
        "Invertir en un niño problema busca moverlo en HORIZONTAL (subir cuota relativa hacia la izquierda), "
        "no «subir» el crecimiento del mercado."
    )

    pdf.h2("2.6. Ciclo de vida + BCG")
    pdf.img(p_ciclo, w=165)
    pdf.body(
        "Introducción/crecimiento del sector -> crecimiento alto -> estrellas (si fuertes) o niños problema (si débiles).\n"
        "Madurez -> crecimiento bajo -> vacas (fuertes) o perros (débiles).\n"
        "Declive -> crecimiento bajo/negativo -> perros (a veces vaca residual si aún lideras).\n\n"
        "Una estrella bien gestionada, cuando el mercado madura, tiende a volverse VACA. "
        "Un niño problema que no gana cuota, al madurar el mercado, se vuelve PERRO."
    )

    pdf.h2("2.7. Cómo hacerlo paso a paso en el folio")
    pdf.body(
        "1) Definir BCG.\n"
        "2) Listar UEN.\n"
        "3) Tabla: crecimiento, cuota relativa (cálculo), alto/bajo vs media.\n"
        "4) Dibujar matriz; círculos ≈ peso en facturación.\n"
        "5) Interpretar + estrategia por UEN.\n"
        "6) Flujos (flechas o párrafo).\n"
        "7) 2 líneas ciclo de vida (si encaja).\n"
        "8) Conclusión: ¿cartera equilibrada? + limitación (orientativa, estática, solo 2 variables)."
    )

    pdf.h2("2.8. Ejemplo numérico (Mahou, resumen)")
    pdf.body(
        "Media crecimientos (3+17+7+33)/4 = 15%.\n"
        "- Masivo 3%, cuota ~1,55 -> VACA (madurez).\n"
        "- Sin alcohol 17%, cuota 0,67 -> NIÑO PROBLEMA.\n"
        "- Premium 7%, cuota 0,90 -> PERRO frontera.\n"
        "- Artesana 33%, cuota 1 -> frontera estrella/niño problema.\n"
        "Flujos: masivo financia sin alcohol y artesana; premium no absorber en agresivo."
    )

    # ========== ESTRUCTURA ==========
    pdf.add_page()
    pdf.h1("3. Estructura primaria y operativa (~2 puntos)")
    pdf.h2("3.1. Qué pide el enunciado")
    pdf.body(
        "«Elige, dibuja y justifica la estructura primaria y operativa que mejor se ajustaría a las estrategias "
        "a implantar elegidas en los apartados anteriores.»\n\n"
        "Debes LIGARLA a lo que ya propusiste (BCG, diversificación, reloj…)."
    )

    pdf.h2("3.2. Primaria = cajitas del organigrama")
    pdf.body("Responde a la estrategia CORPORATIVA. Tipos (profesor):")
    pdf.bullet("SIMPLE: empresas muy pequeñas; mando directo. Casi nunca en estos casos.")
    pdf.bullet("FUNCIONAL: por departamentos (Prod., Mkt, Finanzas…). Un producto o muy relacionados.")
    pdf.bullet("DIVISIONAL POR PRODUCTOS: productos/UEN muy diferentes -> autonomía por negocio + matriz.")
    pdf.bullet("DIVISIONAL GEOGRÁFICA: por zonas/países.")
    pdf.bullet("MATRICIAL: UEN distintas pero hay que relacionarlas mucho (doble eje función x producto/zona).")
    pdf.note("Con varias UEN en BCG (Mahou, etc.) lo habitual es DIVISIONAL POR PRODUCTOS/SEGMENTOS.")
    pdf.img(p_org, w=165)

    pdf.h2("3.3. Operativa = cómo se trabaja por dentro")
    pdf.body(
        "NO es otro organigrama. Es el estilo de funcionamiento:\n"
        "- MECÁNICA: muchas reglas, tareas especializadas, control vertical (jerarquía), decisiones centralizadas, "
        "poca coordinación lateral. Encaja con costes, volumen, entorno estable (VACAS).\n"
        "- ORGÁNICA: tareas compartidas, comunicación lateral, pocas reglas, decisiones descentralizadas. "
        "Encaja con diferenciación, innovación, mercados que cambian (estrellas / niños problema / artesana)."
    )
    pdf.img(p_op, w=165)
    pdf.body(
        "El profesor: suelen ser MIXTAS. Dibuja el continuo (rectángulo rojo/naranja del temario: vertical vs lateral) "
        "y SITÚA CADA UEN (no solo la empresa entera).\n"
        "- Más a la izquierda = más mecánica (más rojo/vertical).\n"
        "- Más a la derecha = más orgánica (más naranja/lateral).\n"
        "- Centro = mixto."
    )
    pdf.h3("Ejemplo Mahou en el continuo")
    pdf.bullet("Masivo: izquierda (mecánica).")
    pdf.bullet("Sin alcohol: centro.")
    pdf.bullet("Premium: centro-derecha.")
    pdf.bullet("Artesana: derecha (orgánica).")

    pdf.h2("3.4. Estructura de la respuesta")
    pdf.body(
        "1) Definir primaria vs operativa.\n"
        "2) Elegir primaria + por qué + por qué NO las otras.\n"
        "3) Dibujar organigrama.\n"
        "4) Operativa mixta + continuo con cada UEN.\n"
        "5) Conclusión: coherencia estrategia-estructura."
    )

    # ========== PLAN KPIs ==========
    pdf.add_page()
    pdf.h1("4. Objetivo + plan de acción + KPIs (~1 punto)")
    pdf.h2("4.1. Qué pide")
    pdf.body(
        "«Elige UNA estrategia futura de las definidas en las preguntas anteriores. Desarróllala en un objetivo "
        "estratégico y un plan de acción y plantea los mecanismos de control que adoptarías.»\n\n"
        "Es el mismo MÉTODO que la actividad Santander, pero más corto: NO hace falta DAFO ni inventar dos estrategias; "
        "eliges UNA ya definida (muy típico: una de la BCG)."
    )
    pdf.img(p_cad, w=165)

    pdf.h2("4.2. Objetivo estratégico (Capó)")
    pdf.body(
        "Puente entre la estrategia y las acciones. Debe incluir:\n"
        "1) Resultado esperado\n"
        "2) Magnitud del cambio\n"
        "3) Horizonte temporal\n"
        "4) Ámbito de aplicación\n\n"
        "Mal: «mejorar e-bikes».\n"
        "Bien: «pasar de cuota relativa 0,45 a 0,70 en e-bikes en España en 18 meses»."
    )

    pdf.h2("4.3. Plan de acción")
    pdf.body(
        "Traduce el objetivo en actuaciones. Capó: responder a qué, cómo, cuándo, quién y qué recursos.\n"
        "En el examen: TABLA con columnas Acción | Plazo | Responsable | Recursos.\n"
        "El PDF de Capó NO fija un número exacto obligatorio; su ejemplo tiene 8 acciones. "
        "En examen, 5-8 filas es un tamaño práctico suficiente."
    )

    pdf.h2("4.4. Mecanismos de control y KPIs")
    pdf.body(
        "Un KPI mide si avanzas. Capó distingue TRES TIPOS (esto sí es del PDF):\n"
        "- RESULTADO: efecto final (cuota, facturación, valoración, contratos).\n"
        "- PROCESO: si se ejecuta el plan (% acciones en plazo, nº contactos, acuerdos firmados).\n"
        "- APRENDIZAJE/ADAPTACIÓN: capacidad de mejorar (tasa conversión, nº mejoras tras feedback).\n\n"
        "Periodicidad = cada cuánto mides (mensual / trimestral / semestral), NO es el plazo del objetivo.\n\n"
        "Desviaciones: comparar previsto vs real -> (1) continuar (2) ajustar implantación (3) revisar estrategia."
    )
    pdf.warn("Error típico: poner «valoración del cliente» como KPI de PROCESO. Eso es RESULTADO. Proceso = ejecución del plan.")

    pdf.h2("4.5. Ejemplo completo (estrategia BCG)")
    pdf.body(
        "Estrategia elegida: invertir en e-bikes (niño problema) para ganar cuota.\n\n"
        "Objetivo: cuota relativa de 0,45 a >=0,70 en e-bikes en España en 18 meses.\n\n"
        "Plan (resumen): estudio mercado -> rediseño producto -> acuerdos distribución -> campaña -> formación ventas -> revisión trimestral.\n\n"
        "KPIs: resultado (cuota); proceso (% plan en plazo, nº acuerdos); aprendizaje (mejoras producto, conversión).\n\n"
        "Control: cada trimestre previsto/real; si la cuota no sube, ajustar oferta/precio; si el mercado se para o el líder es inalcanzable, revisar estrategia (abandonar)."
    )

    # ========== CHECKLIST ==========
    pdf.add_page()
    pdf.h1("5. Checklist final de entrega")
    pdf.h2("Reloj")
    pdf.bullet("Nombrado + definición")
    pdf.bullet("Un solo mapa; media; 0-media-2xmedia; extremos pegados si se salen")
    pdf.bullet("Trayectorias + futuros de marcas del GRUPO + conclusión")
    pdf.h2("BCG")
    pdf.bullet("Nombrada + UEN + media de crecimiento + cuotas calculadas")
    pdf.bullet("Dibujo + estrategias + FLUJOS + (ciclo de vida) + conclusión")
    pdf.h2("Estructura")
    pdf.bullet("Primaria dibujada y justificada")
    pdf.bullet("Operativa mixta + continuo con CADA UEN")
    pdf.h2("Plan + KPIs")
    pdf.bullet("UNA estrategia + objetivo completo + tabla plan + 3 tipos KPI + desviaciones")

    pdf.ln(8)
    pdf.note(
        "Documentos Capó de apoyo: RELOJ ESTRATÉGICO · MATRIZ BCG · PLANES DE ACCIÓN Y KPIs.\n"
        "Océano azul: NO entra. Los ítems de 0,5 puntos (Ansoff, diversificación, gestora carteras/sinergias, "
        "priorización, liderazgo X/Y, cultura 2-3) conviene tenerlos en ficha corta aparte."
    )

    pdf.output(PDF_PATH)
    print("PDF generado:", PDF_PATH)


if __name__ == "__main__":
    build()
