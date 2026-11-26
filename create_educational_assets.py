import os
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = r"C:\Users\helle\.gemini\antigravity\scratch\surringsapp\assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

FONT_REG = "C:/Windows/Fonts/segoeui.ttf"
FONT_BOLD = "C:/Windows/Fonts/segoeuib.ttf"

def get_font(size, bold=False):
    try:
        return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)
    except:
        return ImageFont.load_default()

# ==============================================================================
# 1. GENERER SURRINGSBÅNDSMÆRKAT (DS/EN 12195-2)
# ==============================================================================
def generate_strap_label():
    W, H = 1040, 680
    img = Image.new("RGB", (W, H), color="#0f172a")
    draw = ImageDraw.Draw(img)

    # Baggrundskort
    draw.rounded_rectangle([(15, 15), (W - 15, H - 15)], radius=16, fill="#131e33", outline="#1e293b", width=2)

    # Titelbjælke foroven
    draw.text((40, 32), "OFFICIELT SURRINGSBÅNDSMÆRKAT (DS/EN 12195-2)", fill="#38bdf8", font=get_font(20, True))
    draw.text((40, 60), "Standardmærkning for 50 mm polyester-surringsbånd (PES)", fill="#94a3b8", font=get_font(14))

    # Selve det blå mærkat (Placeret centralt/venstre)
    lx, ly, lw, lh = 50, 100, 480, 530
    draw.rounded_rectangle([(lx, ly), (lx + lw, ly + lh)], radius=8, fill="#1d4ed8", outline="#60a5fa", width=2)

    # Hvid header-stribe på mærkatet
    draw.rectangle([(lx + 2, ly + 2), (lx + lw - 2, ly + 46)], fill="#1e40af")
    draw.text((lx + 20, ly + 12), "DS / EN 12195-2", fill="#ffffff", font=get_font(18, True))
    draw.text((lx + lw - 140, ly + 14), "CE  -  PRO", fill="#93c5fd", font=get_font(14, True))

    # Mærkat-indhold (Klassiske standardfelter)
    y = ly + 60
    draw.text((lx + 20, y), "SURRINGSKAPACITET (LC):", fill="#93c5fd", font=get_font(13, True))
    y += 22
    draw.text((lx + 20, y), "• LC = 2.500 daN (Lige træk)", fill="#ffffff", font=get_font(16, True))
    y += 24
    draw.text((lx + 20, y), "• LC = 5.000 daN (I omkreds/bugt)", fill="#ffffff", font=get_font(16, True))

    y += 36
    draw.line([(lx + 20, y), (lx + lw - 20, y)], fill="#3b82f6", width=1)
    y += 12

    draw.text((lx + 20, y), "FORSPÆNDINGSKRAFT (S_TF / S_HF):", fill="#93c5fd", font=get_font(13, True))
    y += 22
    draw.text((lx + 20, y), "• S_TF = 300 daN  (Forspænding)", fill="#fde047", font=get_font(16, True))
    y += 24
    draw.text((lx + 20, y), "• S_HF = 50 daN   (Standard håndkraft)", fill="#fde047", font=get_font(15, True))

    y += 36
    draw.line([(lx + 20, y), (lx + lw - 20, y)], fill="#3b82f6", width=1)
    y += 12

    draw.text((lx + 20, y), "MATERIALE & ELASTICITET:", fill="#93c5fd", font=get_font(13, True))
    y += 22
    draw.text((lx + 20, y), "• Materiale: 100% PES (Polyester)", fill="#6ee7b7", font=get_font(15, True))
    y += 22
    draw.text((lx + 20, y), "• Båndets forlængelse: < 7% ved LC", fill="#ffffff", font=get_font(14))

    y += 34
    draw.line([(lx + 20, y), (lx + lw - 20, y)], fill="#3b82f6", width=1)
    y += 12

    # Advarselsfelt
    draw.rounded_rectangle([(lx + 15, y), (lx + lw - 15, y + 44)], radius=4, fill="#b91c1c", outline="#f87171", width=1)
    draw.text((lx + 25, y + 12), "⚠️ IKKE TIL LØFT  /  NOT FOR LIFTING!", fill="#ffffff", font=get_font(14, True))
    y += 54

    # Tekniske data & sporbarhed
    draw.text((lx + 20, y), "Total længde: 0,5 m + 9,5 m | Bredde: 50 mm", fill="#bfdbfe", font=get_font(12))
    y += 18
    draw.text((lx + 20, y), "Serie / Batch: 2026-EU7489  |  Fremstillet: 2026", fill="#93c5fd", font=get_font(11))

    # ====================
    # CALLOUT-BOKSE (HØJRE SIDE)
    # ====================
    cx = 570
    callouts = [
        {
            "badge": "1. SURRINGSKAPACITET (LC)",
            "color": "#38bdf8",
            "bg": "#0c4a6e",
            "desc": "LC (Lashing Capacity) er den tilladte trækstyrke.\n• 2.500 daN ved direkte diagonalkæde eller grime.\n• 5.000 daN når båndet lægges dobbelt rundt om lasten.\n(Brudstyrken er altid mindst det dobbelte: 2:1)",
            "y": 105
        },
        {
            "badge": "2. FORSPÆNDING (S_TF)",
            "color": "#facc15",
            "bg": "#713f12",
            "desc": "S_TF er den klemkraft, skralden efterlader.\n• Det er UDELUKKENDE S_TF (og IKKE LC),\nder må medregnes ved overfaldssurring!\n• S_HF = 50 daN er standard håndkraft på håndtaget.",
            "y": 240
        },
        {
            "badge": "3. BLÅT MÆRKAT = 100% POLYESTER",
            "color": "#34d399",
            "bg": "#064e3b",
            "desc": "Blå farve betyder 100% Polyester (PES).\n• Tåler syre, men svækkes af stærke baser.\n• Forlængelse < 7% sikrer at båndet ikke giver sig.\n(Brun/hvid = Polyamid, Grøn = Polypropylen).",
            "y": 380
        },
        {
            "badge": "4. FORBUD MOD LØFT & KASSATION",
            "color": "#f87171",
            "bg": "#450a0a",
            "desc": "Surringsbånd må ALDRIG bruges som hejsekæde.\nHvis mærkaten mangler, er flænset eller ulæselig,\ner båndet lovmæssigt KASSERET og må ikke bruges!",
            "y": 510
        }
    ]

    for c in callouts:
        cy = c["y"]
        # Badge
        draw.rounded_rectangle([(cx, cy), (cx + 420, cy + 28)], radius=4, fill=c["bg"], outline=c["color"], width=1)
        draw.text((cx + 12, cy + 5), c["badge"], fill=c["color"], font=get_font(12, True))

        # Tekstboks
        draw.rounded_rectangle([(cx, cy + 32), (cx + 420, cy + 115)], radius=6, fill="#1e293b", outline="#334155", width=1)
        draw.text((cx + 12, cy + 40), c["desc"], fill="#e2e8f0", font=get_font(12))

        # Piledetalje mod venstre
        draw.line([(cx - 10, cy + 20), (cx, cy + 20)], fill=c["color"], width=2)

    out_path = os.path.join(ASSETS_DIR, "en12195_2_strap_label.jpg")
    img.save(out_path, quality=95)
    print("Gemte:", out_path)

# ==============================================================================
# 2. GENERER SURRINGSKÆDEMÆRKE (DS/EN 12195-3)
# ==============================================================================
def generate_chain_tag():
    W, H = 1040, 680
    img = Image.new("RGB", (W, H), color="#0f172a")
    draw = ImageDraw.Draw(img)

    # Baggrundskort
    draw.rounded_rectangle([(15, 15), (W - 15, H - 15)], radius=16, fill="#131e33", outline="#1e293b", width=2)

    # Titelbjælke foroven
    draw.text((40, 32), "OFFICIEL METALPLAKETTE FOR SURRINGSKÆDE (DS/EN 12195-3)", fill="#f59e0b", font=get_font(20, True))
    draw.text((40, 60), "Klasse 8 (Grade 80) rektangulært identifikationsmærke for 8 mm kæde", fill="#94a3b8", font=get_font(14))

    # Kædestykke bag metalplaketten (Kædeled)
    def draw_chain_link(cx, cy, rw=28, rh=46):
        draw.rounded_rectangle([(cx - rw, cy - rh), (cx + rw, cy + rh)], radius=16, fill="#334155", outline="#64748b", width=5)

    # Tegn et par kædeled
    for y_link in range(120, 620, 80):
        draw_chain_link(120, y_link)

    # Selve den rektangulære stålplakette (Klasse 8 = firkantet)
    tx, ty, tw, th = 170, 120, 350, 480
    # Stålfarve gradient-effekt
    draw.rounded_rectangle([(tx, ty), (tx + tw, ty + th)], radius=12, fill="#475569", outline="#94a3b8", width=3)
    draw.rounded_rectangle([(tx + 6, ty + 6), (tx + tw - 6, ty + th - 6)], radius=8, fill="#334155", outline="#64748b", width=1)

    # Kædehuller i plaketten
    draw.ellipse([(tx + 20, ty + 20), (tx + 40, ty + 40)], fill="#0f172a", outline="#94a3b8", width=2)
    draw.ellipse([(tx + tw - 40, ty + 20), (tx + tw - 20, ty + 40)], fill="#0f172a", outline="#94a3b8", width=2)

    # Stansemærker / Tekst på stålpladen
    y = ty + 60
    draw.text((tx + 24, y), "DS / EN 12195-3", fill="#f8fafc", font=get_font(20, True))
    y += 32
    draw.text((tx + 24, y), "KLASSE 8  (GRADE 80)", fill="#fbbf24", font=get_font(16, True))
    y += 34
    draw.line([(tx + 20, y), (tx + tw - 20, y)], fill="#64748b", width=1)
    y += 18

    draw.text((tx + 24, y), "KÆDEDIMENSION:", fill="#94a3b8", font=get_font(13, True))
    y += 20
    draw.text((tx + 24, y), "Ø 8 mm", fill="#ffffff", font=get_font(26, True))
    y += 36
    draw.line([(tx + 20, y), (tx + tw - 20, y)], fill="#64748b", width=1)
    y += 18

    draw.text((tx + 24, y), "SURRINGSKAPACITET (LC):", fill="#94a3b8", font=get_font(13, True))
    y += 20
    draw.text((tx + 24, y), "40 kN  (4.000 daN)", fill="#38bdf8", font=get_font(22, True))
    y += 36
    draw.line([(tx + 20, y), (tx + tw - 20, y)], fill="#64748b", width=1)
    y += 18

    draw.text((tx + 24, y), "FORSPÆNDINGSKRAFT (S_TF):", fill="#94a3b8", font=get_font(13, True))
    y += 20
    draw.text((tx + 24, y), "1.500 daN", fill="#fde047", font=get_font(20, True))
    y += 36
    draw.line([(tx + 20, y), (tx + tw - 20, y)], fill="#64748b", width=1)
    y += 18

    # Stanset forbudsadvarsel
    draw.rounded_rectangle([(tx + 18, y), (tx + tw - 18, y + 40)], radius=4, fill="#b91c1c", outline="#f87171", width=1)
    draw.text((tx + 30, y + 10), "⛔ KUN SURRING  /  LASHING ONLY", fill="#ffffff", font=get_font(13, True))
    y += 50

    draw.text((tx + 24, y), "Sporbarhed: CE • 2026-CH8 • BATCH 482", fill="#94a3b8", font=get_font(11))

    # ====================
    # CALLOUT-BOKSE (HØJRE SIDE)
    # ====================
    cx = 560
    chain_callouts = [
        {
            "badge": "1. KLASSE 8 STÅL & REKTANGULÆR FORM",
            "color": "#f59e0b",
            "bg": "#713f12",
            "desc": "Klasse 8 (Grade 80) er legeret, hærdet kvalitetsstål.\n• Kendetegnes ved den REKTANGULÆRE metalplakette.\n(Klasse 10 kæder har en ottekantet/rund plakette).\n• Sikrer høj brudstyrke og modstand mod slid.",
            "y": 105
        },
        {
            "badge": "2. KÆDEDIMENSION (Ø 8 mm)",
            "color": "#38bdf8",
            "bg": "#0c4a6e",
            "desc": "Angiver det nominelle tværsnit på kædens led.\n• 8 mm er standard lastbilkæden til entreprenørmaskiner.\n• Giver den perfekte balance mellem høj styrke\nog håndtérbar vægt for chaufføren.",
            "y": 240
        },
        {
            "badge": "3. KAPACITET LC = 40 kN (4.000 daN)",
            "color": "#34d399",
            "bg": "#064e3b",
            "desc": "1 kN svarer til ca. 100 kg (100 daN).\n• LC = 40 kN betyder 4.000 daN tilladt arbejdsbelastning.\n• 4 kæder i krydssurring sikrer typisk op til 20 ton\nmaskiner mod side- og bagudskræfter jf. EN 12195-1.",
            "y": 380
        },
        {
            "badge": "4. FORBUD MOD LØFT (HEJSEARBEJDE)",
            "color": "#f87171",
            "bg": "#450a0a",
            "desc": "Stansen »KUN SURRING« betyder forbud mod løft.\nLøftekæder (EN 818-4) kræver højere sikkerhedsfaktorer\n(4:1) og krogspærrer. Surringskæder må ALDRIG\nanvendes som krankæder!",
            "y": 510
        }
    ]

    for c in chain_callouts:
        cy = c["y"]
        draw.rounded_rectangle([(cx, cy), (cx + 440, cy + 28)], radius=4, fill=c["bg"], outline=c["color"], width=1)
        draw.text((cx + 12, cy + 5), c["badge"], fill=c["color"], font=get_font(12, True))

        draw.rounded_rectangle([(cx, cy + 32), (cx + 440, cy + 115)], radius=6, fill="#1e293b", outline="#334155", width=1)
        draw.text((cx + 12, cy + 40), c["desc"], fill="#e2e8f0", font=get_font(12))

        draw.line([(cx - 10, cy + 20), (cx, cy + 20)], fill=c["color"], width=2)

    out_path = os.path.join(ASSETS_DIR, "en12195_3_chain_tag.jpg")
    img.save(out_path, quality=95)
    print("Gemte:", out_path)

if __name__ == "__main__":
    generate_strap_label()
    generate_chain_tag()
    print("Alle originale grafikker er genereret med succes!")
