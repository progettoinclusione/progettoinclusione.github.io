"""Shared booklet PDF generator for the Progetto Inclusione guides."""

import base64
import html
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

import pikepdf

ROOT = Path(__file__).resolve().parent
FONT_DIR = ROOT / "_risorse" / "font"
COVER_DIR = ROOT / "_risorse" / "copertine"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

GUIDES = {
    "Fasi-della-vita-e-lavoro": {
        "mode": "chapters",
        "title": "Fasi della vita e lavoro",
        "cover_title_html": "<b>Fasi della vita</b> e lavoro",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda lungo le fasi della vita, collegati da nastri traslucidi colorati",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Caregiver-carichi-di-cura-e-lutto-nella-vita-quotidiana-e-sul-lavoro": {
        "mode": "chapters",
        "title": "Caregiver, carichi di cura e lutto nella vita quotidiana e sul lavoro",
        "cover_title_html": "<b>Caregiver, carichi di cura e lutto</b><br>nella vita quotidiana e sul lavoro",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda di vicinanza e sostegno reciproco, avvolti da nastri traslucidi verde eucalipto e lavanda",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Neurodivergenze-nella-vita-quotidiana-e-sul-lavoro": {
        "mode": "chapters",
        "title": "Neurodivergenze nella vita quotidiana e sul lavoro",
        "cover_title_html": "<b>Neurodivergenze</b><br>nella vita quotidiana e sul lavoro",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda di menti e ritmi diversi, collegati da nastri traslucidi colorati",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Disabilita-condizioni-invisibili-e-salute-mentale-sul-lavoro": {
        "mode": "chapters",
        "title": "Disabilità, condizioni invisibili e salute mentale sul lavoro",
        "cover_title_html": "<b>Disabilità, condizioni invisibili</b><br>e salute mentale sul lavoro",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda in ascolto paritario, collegati da nastri traslucidi verde petrolio e azzurro",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Corpi-aspetto-fisico-e-stigma-corporeo": {
        "mode": "chapters",
        "title": "Corpi, aspetto fisico e stigma corporeo",
        "cover_title_html": "<b>Corpi, aspetto fisico</b><br>e stigma corporeo",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda di corporature e tratti diversi, collegati da nastri traslucidi terracotta e azzurro",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Genere-identita-orientamenti-e-relazioni": {
        "mode": "glossary",
        "title": "Genere, identità, orientamenti e relazioni",
        "cover_title_html": "<b>Genere, identità</b>,<br>orientamenti e relazioni",
        "cover_alt": "Illustrazione grafica stilizzata con profili monocromatici ardesia-lavanda collegati da nastri traslucidi colorati",
        "expected_toc_count": 12,
        "page_break_titles": set(),
        "toc_items": [
            (1, "Sesso e caratteristiche sessuali"),
            (2, "Identità di genere"),
            (3, "Espressione di genere"),
            (4, "Affermazione di genere"),
            (5, "Orientamento sessuale e romantico"),
            (6, "Altre forme di attrazione"),
            (7, "Modelli relazionali"),
            (8, "Termini trasversali e LGBTQIA+"),
            (9, "Dubbi frequenti, chiariti in breve"),
            (10, "Pronomi e lingua italiana"),
            (11, "Buone pratiche di rispetto"),
            (12, "Fonti e trasparenza editoriale"),
        ],
        "section_pills": {
            "Perché questa guida": "Introduzione",
            "Il punto di partenza: cinque dimensioni distinte": "Modello divulgativo",
            "Dubbi frequenti, chiariti in breve": "Domande comuni",
            "Pronomi e lingua italiana: come orientarsi con naturalezza": "Linguaggio inclusivo",
            "Buone pratiche di rispetto": "Ogni giorno",
            "Fonti e trasparenza editoriale": "Trasparenza e riferimenti",
        },
        "sec_id_map": {
            "1. Sesso e caratteristiche sessuali": "sec-01",
            "2. Identità di genere": "sec-02",
            "3. Espressione di genere": "sec-03",
            "4. Affermazione di genere": "sec-04",
            "5. Orientamento sessuale e orientamento romantico": "sec-05",
            "6. Altre forme di attrazione": "sec-06",
            "7. Modelli relazionali": "sec-07",
            "8. Termini trasversali e acronimo LGBTQIA+": "sec-08",
            "Dubbi frequenti, chiariti in breve": "sec-09",
            "Pronomi e lingua italiana: come orientarsi con naturalezza": "sec-10",
            "Buone pratiche di rispetto": "sec-11",
            "Fonti e trasparenza editoriale": "sec-12",
        },
    },
    "Culture-provenienze-lingue-e-religioni-nella-convivenza-quotidiana": {
        "mode": "chapters",
        "title": "Culture, provenienze, lingue e religioni nella convivenza quotidiana",
        "cover_title_html": "<b>Culture, provenienze, lingue</b><br>e religioni nella convivenza quotidiana",
        "cover_alt": "Illustrazione grafica stilizzata con cinque profili monocromatici ardesia-lavanda in dialogo sereno, intrecciati da nastri traslucidi colorati",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Origine-socioeconomica-istruzione-e-pari-opportunita": {
        "mode": "chapters",
        "title": "Origine socioeconomica, istruzione e pari opportunità",
        "cover_title_html": "<b>Origine socioeconomica</b>,<br>istruzione e pari opportunità",
        "cover_alt": "Illustrazione grafica stilizzata con cinque profili monocromatici ardesia-lavanda riuniti in equilibrio, collegati da nastri traslucidi ocra, oro e blu ardesia",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Accessibilita-pratica-e-comunicazione-chiara": {
        "mode": "chapters",
        "title": "Accessibilità pratica e comunicazione chiara",
        "cover_title_html": "<b>Accessibilità pratica</b><br>e comunicazione chiara",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda in dialogo aperto, collegati da nastri traslucidi melanzana-orchidea, lilla e azzurro chiaro",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Divario-digitale-nuove-tecnologie-e-inclusione-nei-cambiamenti": {
        "mode": "chapters",
        "title": "Divario digitale, nuove tecnologie e inclusione nei cambiamenti",
        "cover_title_html": "<b>Divario digitale</b>,<br>nuove tecnologie e inclusione",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda in scambio reciproco, collegati da nastri traslucidi indaco, pervinca e corallo tenue",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Disaccordo-feedback-e-collaborazione-nei-gruppi-di-lavoro": {
        "mode": "chapters",
        "title": "Disaccordo, feedback e collaborazione nei gruppi di lavoro",
        "cover_title_html": "<b>Disaccordo, feedback</b><br>e collaborazione nei gruppi di lavoro",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda in confronto equilibrato, collegati da nastri traslucidi verde oliva e lavanda",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
    "Confini-rispetto-e-prevenzione-di-molestie-e-comportamenti-ostili": {
        "mode": "chapters",
        "title": "Confini, rispetto e prevenzione di molestie e comportamenti ostili",
        "cover_title_html": "<b>Confini, rispetto e prevenzione</b><br>di molestie e comportamenti ostili",
        "cover_alt": "Illustrazione grafica stilizzata con quattro profili monocromatici ardesia-lavanda in spazio personale equilibrato, collegati da nastri traslucidi verde salvia e azzurro",
        "expected_toc_count": 10,
        "page_break_titles": set(),
    },
}


# ---------- PDF DESTINATION EXTRACTION (2-PASS TOC) ----------

def _parse_pdf_objects(pdf_bytes: bytes) -> dict[int, bytes]:
    objs: dict[int, bytes] = {}
    for m in re.finditer(rb"(\d+)\s+0\s+obj\b(.*?)endobj", pdf_bytes, re.DOTALL):
        objs[int(m.group(1))] = m.group(2)

    for body in list(objs.values()):
        if b"/ObjStm" not in body:
            continue
        sm = re.search(rb"stream\r?\n(.*?)\r?\nendstream", body, re.DOTALL)
        if not sm:
            continue
        header_part = body[:sm.start()]
        n_m = re.search(rb"/N\s+(\d+)", header_part)
        first_m = re.search(rb"/First\s+(\d+)", header_part)
        if not n_m or not first_m:
            continue
        n_objs = int(n_m.group(1))
        first = int(first_m.group(1))
        raw = sm.group(1)
        if b"/FlateDecode" in header_part:
            try:
                raw = zlib.decompress(raw)
            except zlib.error:
                continue
        idx_tokens = raw[:first].decode("latin1").split()
        pairs = [(int(idx_tokens[i * 2]), int(idx_tokens[i * 2 + 1])) for i in range(n_objs)]
        content = raw[first:]
        for k, (sub_num, offset) in enumerate(pairs):
            end = pairs[k + 1][1] if k + 1 < len(pairs) else len(content)
            objs[sub_num] = content[offset:end]
    return objs


def _ordered_page_obj_nums(objs: dict[int, bytes]) -> list[int]:
    pages_roots = [
        num for num, body in objs.items()
        if re.search(rb"/Type\s*/Pages\b", body) and not re.search(rb"/Parent\b", body)
    ]
    if not pages_roots:
        raise RuntimeError("Root /Pages object not found")

    result: list[int] = []

    def walk(node_num: int):
        body = objs.get(node_num, b"")
        if re.search(rb"/Type\s*/Page\b(?!s)", body):
            result.append(node_num)
            return
        km = re.search(rb"/Kids\s*\[(.*?)\]", body, re.DOTALL)
        if not km:
            return
        for ref in re.findall(rb"(\d+)\s+0\s+R", km.group(1)):
            walk(int(ref))

    walk(pages_roots[0])
    return result


def get_pdf_page_count(pdf_path: Path) -> int:
    objs = _parse_pdf_objects(pdf_path.read_bytes())
    return len(_ordered_page_obj_nums(objs))


def get_page_link_dests(pdf_path: Path, page_index_0based: int = 1) -> list[int]:
    objs = _parse_pdf_objects(pdf_path.read_bytes())
    pages = _ordered_page_obj_nums(objs)
    page_map = {obj_num: idx + 1 for idx, obj_num in enumerate(pages)}

    dest_map: dict[str, int] = {}
    for body in objs.values():
        for m in re.finditer(rb"/([^\s/<>\[\]()]+)\s*\[\s*(\d+)\s+0\s+R\s*/(?:XYZ|Fit)", body):
            key = m.group(1).decode("latin1")
            pg = page_map.get(int(m.group(2)), 0)
            if pg:
                dest_map[key] = pg
        if b"/Dests" in body or b"/Names" in body:
            for m in re.finditer(rb"\(([^)]+)\)\s*\[\s*(\d+)\s+0\s+R", body):
                dest_map[m.group(1).decode("latin1")] = page_map.get(int(m.group(2)), 0)
            for m in re.finditer(rb"\(([^)]+)\)\s*(\d+)\s+0\s+R", body):
                target = objs.get(int(m.group(2)), b"")
                tm = re.search(rb"\[\s*(\d+)\s+0\s+R", target)
                if tm:
                    dest_map[m.group(1).decode("latin1")] = page_map.get(int(tm.group(1)), 0)

    target_page_obj = objs[pages[page_index_0based]]
    annots_m = re.search(rb"/Annots\s*\[(.*?)\]", target_page_obj, re.DOTALL)
    if not annots_m:
        ar = re.search(rb"/Annots\s+(\d+)\s+0\s+R", target_page_obj)
        if not ar:
            return []
        annots_raw = objs.get(int(ar.group(1)), b"")
    else:
        annots_raw = annots_m.group(1)

    out: list[int] = []
    for ref in re.findall(rb"(\d+)\s+0\s+R", annots_raw):
        annot = objs.get(int(ref), b"")
        if b"/Link" not in annot:
            continue
        dm = re.search(rb"/Dest\s*\[\s*(\d+)\s+0\s+R", annot)
        if dm:
            out.append(page_map.get(int(dm.group(1)), 0))
            continue
        gm = re.search(rb"/D\s*\[\s*(\d+)\s+0\s+R", annot)
        if gm:
            out.append(page_map.get(int(gm.group(1)), 0))
            continue
        nm = re.search(rb"/(?:Dest|D)\s*\(([^)]+)\)", annot)
        if nm:
            out.append(dest_map.get(nm.group(1).decode("latin1"), 0))
            continue
        nm2 = re.search(rb"/(?:Dest|D)\s*/([^\s/<>\[\]]+)", annot)
        if nm2:
            out.append(dest_map.get(nm2.group(1).decode("latin1"), 0))
            continue
    return out


# ---------- ASSETS & SHARED DESIGN SYSTEM ----------

_LATIN_RANGE = (
    "U+0020-007E, U+00A0-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, "
    "U+0304, U+0308, U+0329, U+2007, U+2009-200B, U+2010-201E, U+2020-2023, U+2026, "
    "U+202F-2033, U+2035, U+2039-203A, U+203C-203F, U+2044, U+2047-204A, U+20AC, U+2122, "
    "U+2190-2193, U+2212, U+2215, U+FEFF"
)
_LATIN_EXT_RANGE = (
    "U+0100-0130, U+0132-0151, U+0154-0181, U+0186, U+018A, U+018D-0190, U+0192-0194, "
    "U+0196-0197, U+019A-019B, U+019E, U+01A0-01A1, U+01AF-01B1, U+01B7, U+01BF-01C3, "
    "U+01CD-01DD, U+01E2-01E7, U+01EA-01EB, U+01EE-01F0, U+01F4-01F5, U+01F7-0201, "
    "U+0204-0205, U+0208-0209, U+020C-020D, U+0218-0220, U+0222-0223, U+0226-0227, "
    "U+0237, U+023A-023E, U+0241-0245, U+0248-0249, U+0250-027B, U+027D-0285, U+0287-0292, "
    "U+0294-0295, U+0298-0299, U+029B-029F, U+02A1-02A8, U+02B0-02B4, U+02B7-02B9, "
    "U+02BD-02C1, U+02C7-02CC, U+02D0-02D9, U+02DB, U+02DD-02DE, U+02E0-02E4, U+02ED, "
    "U+0300, U+0302-0303, U+0305-0307, U+0309-030D, U+030F-0313, U+0315, U+0318-0320, "
    "U+0323-0328, U+032A, U+032C, U+032E-0332, U+0334, U+0337-033D, U+0340, U+0342-0345, "
    "U+034F, U+0357-0358, U+035C, U+035E-035F, U+0361, U+1D25, U+1D2C, U+1D2E, U+1D30-1D31, "
    "U+1D33-1D3A, U+1D3C, U+1D3E-1D43, U+1D47-1D4B, U+1D4D, U+1D4F-1D52, U+1D56-1D58, "
    "U+1D5B, U+1D6F-1D70, U+1D79, U+1D7B, U+1D7F, U+1D9C, U+1DA0, U+1DAC, U+1DAE, U+1DB0, "
    "U+1DBB, U+1DBF, U+1DCD, U+1E02-1E03, U+1E06-1E07, U+1E0A-1E11, U+1E16-1E17, U+1E1E-1E2B, "
    "U+1E32-1E3B, U+1E3E-1E49, U+1E52-1E53, U+1E56-1E63, U+1E66-1E67, U+1E6A-1E6F, "
    "U+1E72-1E73, U+1E7E-1E85, U+1E8E-1E97, U+1E9E-1EF9, U+2070-2071, U+2074-208E, U+20A1, "
    "U+20A3-20A4, U+20A6-20A7, U+20A9, U+20AB, U+20AE, U+20B1-20B2, U+20B5, U+20B8-20BA, "
    "U+20BD, U+2105, U+2113, U+2116-2117, U+211E, U+2120, U+2126, U+212E, U+2150-215E, "
    "U+2189, U+2194-2199, U+21A8, U+21D0-21D3, U+21E7, U+2200, U+2202-2203, U+2206, U+220F, "
    "U+2211, U+2219-221A, U+221E-221F, U+2229, U+222B, U+2236-2237, U+2248, U+2260-2261, "
    "U+2264-2265, U+2302-2303, U+2310, U+2318, U+231C-2321, U+2325-2326, U+232B, U+25A0-25A1, "
    "U+25AA-25AC, U+25B2-25BA, U+25BC-25C4, U+25C6, U+25C9-25CC, U+25CF, U+25D8-25D9, "
    "U+25E6, U+2610-2611, U+2615, U+263A-263C, U+263F-2642, U+2660, U+2663, U+2665-2666, "
    "U+266A-266B, U+2713-2714, U+2717-2718, U+2752, U+275B-2760, U+2764, U+27E6-27E9, "
    "U+2C60-2C62, U+2C65-2C66, U+2C71, U+2C7D, U+2E18, U+2E22-2E25, U+2E3A-2E3B, U+2E52, "
    "U+A71C, U+A722-A725, U+A74E-A74F, U+A75A-A75B, U+A764-A765, U+A779-A787, U+A789, "
    "U+A7AD-A7AE, U+A7B3, U+A7B5, U+A7F2-A7F4, U+AB53, U+AB66-AB67, U+FB00-FB04"
)

_FONT_CSS_CACHE: str | None = None


def build_font_faces() -> str:
    global _FONT_CSS_CACHE
    if _FONT_CSS_CACHE is not None:
        return _FONT_CSS_CACHE
    ttf_dir = FONT_DIR / "ttf"
    blocks = []
    static_faces = [
        ("Source Sans 3", "SourceSans3-Light.ttf", 300, "normal"),
        ("Source Sans 3", "SourceSans3-Regular.ttf", 400, "normal"),
        ("Source Sans 3", "SourceSans3-It.ttf", 400, "italic"),
        ("Source Sans 3", "SourceSans3-Medium.ttf", 500, "normal"),
        ("Source Sans 3", "SourceSans3-Semibold.ttf", 600, "normal"),
        ("Source Sans 3", "SourceSans3-Bold.ttf", 700, "normal"),
        ("Source Sans 3", "SourceSans3-BoldIt.ttf", 700, "italic"),
        ("Source Code Pro", "SourceCodePro-Semibold.ttf", 600, "normal"),
        ("Source Code Pro", "SourceCodePro-SemiboldIt.ttf", 600, "italic"),
    ]
    for family, fname, weight, style in static_faces:
        b64 = base64.b64encode((ttf_dir / fname).read_bytes()).decode("ascii")
        blocks.append(
            f'@font-face {{\n'
            f'  font-family: "{family}";\n'
            f'  src: url("data:font/ttf;base64,{b64}") format("truetype");\n'
            f'  font-weight: {weight};\n'
            f'  font-style: {style};\n'
            f'  font-display: block;\n'
            f'}}'
        )
    _FONT_CSS_CACHE = "\n".join(blocks)
    return _FONT_CSS_CACHE


def img_data_uri(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    mime = "image/jpeg" if path.suffix.lower() in (".jpg", ".jpeg") else "image/png"
    return f"data:{mime};base64,{b64}"


def css_str(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def extract_version(md: str) -> str:
    m = re.search(r"^>\s*\*\*Versione:\*\*\s*(.+)$", md, re.MULTILINE)
    if not m:
        raise RuntimeError("Missing '> **Versione:** ...' line in Markdown source")
    return m.group(1).strip()


def build_bw_overrides_css() -> str:
    return """
:root {
  --ink: #000000;
  --ink-secondary: #1f1f1f;
  --ink-muted: #444444;
  --surface: #ffffff;
  --callout-bg: #ffffff;
  --accent: #111111;
  --accent-deep: #000000;
  --pink-ink: #111111;
  --border: #555555;
  --rule-light: #999999;
  --rule-strong: #111111;
}

.chapter-accent {
  height: 1.5px;
  background: #111111;
}

.book-cover-art-frame {
  border-color: #777777;
  background: #ffffff;
}

.guide-tip,
.needs-card,
.takeaway-box {
  background: #ffffff;
  border-left: none;
  border-right: none;
  border-top: 1.2px solid #222222;
  border-bottom: 1.2px solid #222222;
  border-radius: 0;
  padding: 9px 2px;
}

.needs-card {
  padding: 10px 2px 8px 2px;
}

code.pill-code {
  background: #ffffff;
  color: #111111;
  border: 0.7px solid #555555;
}

.chk-box {
  border-color: #111111;
  background: #ffffff;
}

sup.cite {
  color: #111111;
}

a {
  color: #000000;
  text-decoration-color: #555555;
}
"""


def build_easy_overrides_css() -> str:
    return """
:root {
  --ink: #1d2129;
  --ink-secondary: #2e3440;
  --ink-muted: #525969;
  --surface: #faf7f0;
  --callout-bg: #f1ece0;
  --accent: #24479e;
  --accent-deep: #1a3578;
  --border: rgba(29, 33, 41, 0.25);
  --rule-light: rgba(29, 33, 41, 0.16);
  --rule-strong: #1d2129;
}

@page {
  size: A4;
  margin: 22mm 26mm 24mm 26mm;
  background: #faf7f0;
  @top-left {
    letter-spacing: 0.02em;
  }
  @top-right {
    letter-spacing: 0.02em;
  }
  @bottom-left {
    content: "Progetto Inclusione · Alta leggibilità";
  }
}

@page :first {
  margin: 18mm 20mm 18mm 20mm;
  background: #faf7f0;
}

html, body, .book-cover-inner {
  background: #faf7f0;
  color: #1d2129;
  font-size: 12pt;
  line-height: 1.75;
  letter-spacing: 0.04em;
  word-spacing: 0.14em;
}

.book-cover-art-frame {
  background: #faf7f0;
}

p, li, td, th,
.guide-tip, .needs-card, .takeaway-box,
.faq-a, .glossary-def, .bib-body {
  text-align: left !important;
  hyphens: none !important;
}

.cover-tag,
.book-cover-title,
.book-cover-subtitle {
  text-align: center !important;
}

.cover-tag {
  text-transform: none;
  letter-spacing: 0.03em;
}

.chapter-kicker,
h4.sub-h4,
h4.checklist-card-title {
  text-transform: none;
  letter-spacing: 0.02em;
  font-weight: 700;
}

p {
  margin: 0 0 14px 0;
}

li {
  margin-bottom: 8px;
}

em, i, .book-cover-subtitle {
  font-style: normal;
}

em {
  font-weight: 600;
}

.var {
  font-style: italic;
}

h3 {
  font-size: 13.5pt;
  line-height: 1.38;
  margin-top: 22px;
}

h4.sub-h4,
h4.checklist-card-title {
  font-size: 10.5pt;
}

.toc-page {
  min-height: 245mm;
  gap: 12px;
  font-size: 10pt;
  line-height: 1.38;
  letter-spacing: 0.01em;
  word-spacing: 0.03em;
}

a.toc-link {
  padding: 5.5px 0;
}

.toc-colophon p {
  font-size: 8.2pt;
  line-height: 1.4;
  margin: 0 0 2px 0;
  letter-spacing: 0.01em;
  word-spacing: 0.03em;
}

.toc-colophon p:last-child {
  margin-bottom: 0;
}

table {
  font-size: 9.6pt;
  line-height: 1.5;
  letter-spacing: 0.01em;
  word-spacing: 0.04em;
}

th, td {
  padding: 7px 7px;
}

.bib-body {
  font-size: 9.8pt;
  line-height: 1.58;
}

.glossary-term {
  font-size: 10.5pt;
}

.faq-q {
  font-size: 11.2pt;
  line-height: 1.45;
}
"""


def build_easy_print_overrides_css() -> str:
    return build_easy_overrides_css() + "\n" + build_bw_overrides_css() + """
@page {
  background: #ffffff;
  @bottom-left {
    content: "Progetto Inclusione · Alta leggibilità · Stampa";
  }
}

@page :first {
  background: #ffffff;
}

html, body, .book-cover-inner, .book-cover-art-frame {
  background: #ffffff;
  color: #000000;
}

.guide-tip,
.needs-card,
.takeaway-box {
  padding: 10px 2px;
}
"""


def build_css(font_css: str, header_title: str, header_version: str, *, variant: str = "color") -> str:
    bw = variant == "bw"
    easy = variant == "easy"
    easy_print = variant == "easy-print"
    top_color = "#444444" if (bw or easy_print) else ("#4f5668" if easy else "#656d82")
    bot_left_color = "#333333" if (bw or easy_print) else ("#4b5263" if easy else "#656d82")
    bot_right_color = "#111111" if (bw or easy_print) else ("#1d2129" if easy else "#363d4f")
    extra_css = (
        build_bw_overrides_css() if bw
        else build_easy_overrides_css() if easy
        else build_easy_print_overrides_css() if easy_print
        else ""
    )
    return f"""
{font_css}

:root {{
  --ink: #1a1e28;
  --ink-secondary: #3f4657;
  --ink-muted: #666e83;
  --surface: #ffffff;
  --callout-bg: #f5f7fc;
  --accent: #2c52b5;
  --accent-deep: #1e3d90;
  --pink-ink: #8f2a5f;
  --border: rgba(26, 30, 40, 0.22);
  --rule-light: rgba(26, 30, 40, 0.13);
  --rule-strong: #232938;
  --font-serif: "Source Sans 3", Arial, sans-serif;
  --font-sans: "Source Sans 3", Arial, sans-serif;
}}

@page {{
  size: A4;
  margin: 20mm 19mm 22mm 19mm;
  @top-left {{
    content: {css_str(header_title)};
    font-family: "Source Sans 3", Arial, sans-serif;
    font-size: 7.2pt;
    font-weight: 600;
    letter-spacing: 0.1em;
    color: {top_color};
    border: none;
  }}
  @top-right {{
    content: {css_str(header_version)};
    font-family: "Source Sans 3", Arial, sans-serif;
    font-size: 7.2pt;
    font-weight: 600;
    letter-spacing: 0.1em;
    color: {top_color};
    border: none;
  }}
  @bottom-left {{
    content: "Progetto Inclusione · Guida divulgativa";
    font-family: "Source Sans 3", Arial, sans-serif;
    font-size: 7.8pt;
    color: {bot_left_color};
    border: none;
  }}
  @bottom-right {{
    content: "Pagina " counter(page) " di " counter(pages);
    font-family: "Source Sans 3", Arial, sans-serif;
    font-size: 7.8pt;
    font-weight: 600;
    color: {bot_right_color};
    border: none;
  }}
}}

@page :first {{
  margin: 18mm 20mm 18mm 20mm;
  @top-left {{ content: none; }}
  @top-right {{ content: none; }}
  @bottom-left {{ content: none; }}
  @bottom-right {{ content: none; }}
}}

* {{ box-sizing: border-box; }}

html, body {{
  margin: 0;
  padding: 0;
  font-family: var(--font-sans);
  font-size: 9.7pt;
  line-height: 1.54;
  color: var(--ink);
  background: var(--surface);
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}

/* ---------- FULL-PAGE EDITORIAL COVER (PAGE 1) ---------- */
.book-cover {{
  page-break-after: always;
  break-after: page;
  height: 260mm;
  display: flex;
}}

.book-cover-inner {{
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: #ffffff;
}}

.book-cover-main {{
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 13mm;
}}

.book-cover-top {{
  width: 100%;
  text-align: center;
}}

.cover-tag {{
  margin: 0 0 14px 0;
  font-family: var(--font-sans);
  font-size: 7.8pt;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.16em;
  color: var(--accent-deep);
  text-align: center;
  hyphens: none;
  -webkit-hyphens: none;
}}

.book-cover-title {{
  margin: 0 0 12px 0;
  font-family: var(--font-sans);
  font-size: 31pt;
  line-height: 1.1;
  font-weight: 300;
  color: var(--ink);
  letter-spacing: -0.02em;
  text-align: center;
  hyphens: none;
  -webkit-hyphens: none;
}}

.book-cover-title b {{
  font-weight: 700;
}}

.book-cover-subtitle {{
  margin: 0 auto;
  font-family: var(--font-serif);
  font-style: italic;
  font-size: 10.8pt;
  line-height: 1.46;
  font-weight: 400;
  color: var(--ink-secondary);
  max-width: 88%;
  text-align: center;
  hyphens: none;
  -webkit-hyphens: none;
}}

.book-cover-art-wrap {{
  display: flex;
  align-items: center;
  justify-content: center;
}}

.book-cover-art-frame {{
  width: 148mm;
  height: 148mm;
  border-radius: 3px;
  overflow: hidden;
  border: 0.75px solid var(--rule-light);
  background: #f8f8fb;
}}

.cover-art {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}}

/* ---------- BOOK TABLE OF CONTENTS (PAGE 2) ---------- */
.toc-page {{
  page-break-after: always;
  break-after: page;
  min-height: 252mm;
  display: flex;
  flex-direction: column;
  gap: 18px;
}}

.toc-page-head {{
  margin: 0;
  padding-top: 4mm;
}}

.cover-toc-card {{
  padding: 0;
}}

.toc-list {{
  display: flex;
  flex-direction: column;
  border-top: 0.6px solid var(--rule-light);
}}

a.toc-link {{
  display: flex;
  align-items: baseline;
  gap: 12px;
  padding: 8.5px 0;
  border-bottom: 0.6px solid var(--rule-light);
  text-decoration: none;
  color: var(--ink);
}}

a.toc-link:last-child {{
  border-bottom: 0.6px solid var(--rule-light);
}}

.toc-num {{
  flex: 0 0 24px;
  font-family: var(--font-sans);
  font-size: 8.4pt;
  font-weight: 700;
  color: var(--accent-deep);
  font-variant-numeric: tabular-nums;
}}

.toc-label {{
  flex: 0 1 auto;
  font-family: var(--font-sans);
  font-size: 9.5pt;
  line-height: 1.36;
  color: var(--ink);
  font-weight: 500;
}}

.toc-colophon {{
  margin: auto 0 0 0;
  padding-top: 10px;
  border-top: 0.6px solid var(--rule-light);
}}

.toc-colophon p {{
  margin: 0 0 2.5px 0;
  text-align: left;
  hyphens: none;
  -webkit-hyphens: none;
  font-family: var(--font-sans);
  font-size: 7.7pt;
  line-height: 1.42;
  color: var(--ink-muted);
}}

.toc-colophon p:last-child {{
  margin-bottom: 0;
}}

.toc-dots {{
  flex: 1 1 20px;
  border-bottom: 0.75px dotted rgba(26, 30, 40, 0.28);
  margin: 0 4px;
  transform: translateY(-2px);
}}

.toc-pg {{
  flex: 0 0 22px;
  text-align: right;
  font-family: var(--font-sans);
  font-size: 8.6pt;
  font-weight: 700;
  color: var(--ink);
  font-variant-numeric: tabular-nums;
}}

/* ---------- CHAPTER & SECTION HEADERS ---------- */
.chapter-header {{
  margin: 18px 0 12px 0;
  page-break-inside: avoid;
  break-inside: avoid;
  page-break-after: avoid;
  break-after: avoid;
}}

.chapter-header.page-start {{
  page-break-before: always;
  break-before: page;
  margin-top: 0;
  padding-top: 3mm;
}}

.chapter-header.first-chapter {{
  page-break-before: auto;
  break-before: auto;
  margin-top: 0;
}}

.chapter-kicker {{
  margin: 0 0 5px 0;
  font-family: var(--font-sans);
  font-size: 7.4pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  color: var(--accent-deep);
}}

h2.chapter-title {{
  margin: 0 0 8px 0;
  font-family: var(--font-sans);
  font-size: 18.5pt;
  line-height: 1.18;
  font-weight: 300;
  color: var(--ink);
  letter-spacing: -0.014em;
}}

h2.chapter-title .ch-light {{
  font-weight: 300;
}}

h2.chapter-title b {{
  font-weight: 700;
}}

.chapter-accent {{
  width: 48px;
  height: 1.5px;
  background: var(--rule-strong);
}}

h3 {{
  margin: 15px 0 5px 0;
  font-family: var(--font-serif);
  font-size: 11.4pt;
  line-height: 1.3;
  font-weight: 700;
  color: var(--ink);
  page-break-after: avoid;
  break-after: avoid;
}}

h4.sub-h4 {{
  margin: 12px 0 5px 0;
  font-family: var(--font-sans);
  font-size: 9.2pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent-deep);
  page-break-after: avoid;
  break-after: avoid;
}}

/* ---------- PROSE & LISTS ---------- */
p {{
  margin: 0 0 7.5px 0;
  text-align: justify;
  hyphens: auto;
  -webkit-hyphens: auto;
  orphans: 3;
  widows: 3;
}}

ul, ol {{
  margin: 4px 0 9px 0;
  padding-left: 19px;
}}

li {{
  margin: 0 0 4.2px 0;
  line-height: 1.52;
  text-align: justify;
  hyphens: auto;
  -webkit-hyphens: auto;
}}

li strong {{
  color: var(--ink);
}}

/* Typographic definition lists (glossary-mode guide) */
ul.item-list {{
  list-style: none;
  margin: 4px 0 8px 0;
  padding: 0;
  border-top: 0.6px solid var(--rule-light);
}}

ul.item-list > li {{
  margin: 0;
  padding: 6px 0;
  border-bottom: 0.6px solid var(--rule-light);
  font-family: var(--font-serif);
  font-size: 9pt;
  line-height: 1.48;
  color: var(--ink-secondary);
  text-align: left;
  break-inside: avoid;
}}

ul.item-list > li.has-sub {{
  break-inside: auto;
}}

ul.item-list > li strong {{
  color: var(--ink);
}}

ul.sub-list {{
  list-style: disc;
  margin: 4px 0 1px 0;
  padding-left: 18px;
}}

ul.sub-list li {{
  margin: 0 0 2.5px 0;
  font-size: 8.75pt;
  line-height: 1.44;
  color: var(--ink-secondary);
  text-align: left;
  break-inside: avoid;
}}

ul.sub-list li:last-child {{
  margin-bottom: 0;
}}

/* Numbered typographic list (five dimensions) */
ol.dim-ordered {{
  list-style: none;
  margin: 6px 0 10px 0;
  padding: 0;
  border-top: 0.8px solid var(--border);
}}

ol.dim-ordered li {{
  display: flex;
  align-items: baseline;
  gap: 10px;
  margin: 0;
  padding: 6px 0;
  border-bottom: 0.6px solid var(--rule-light);
  font-family: var(--font-serif);
  font-size: 9.2pt;
  line-height: 1.46;
  text-align: left;
  break-inside: avoid;
}}

.ord-badge {{
  flex: 0 0 20px;
  font-family: var(--font-sans);
  font-size: 8.6pt;
  font-weight: 700;
  color: var(--accent-deep);
  font-variant-numeric: tabular-nums;
}}

.ord-body {{
  flex: 1;
  color: var(--ink-secondary);
}}

.ord-body strong {{
  color: var(--ink);
}}

/* ---------- SOBER EDITORIAL CALLOUTS ---------- */
.guide-tip {{
  margin: 10px 0 11px 0;
  padding: 9px 13px;
  border-radius: 2px;
  background: var(--callout-bg);
  border-left: 2.5px solid var(--accent);
  font-family: var(--font-sans);
  font-size: 8.8pt;
  line-height: 1.48;
  color: var(--ink-secondary);
  text-align: left;
  break-inside: avoid;
}}

.guide-tip strong {{
  color: var(--accent-deep);
}}

.needs-card {{
  margin: 12px 0 11px 0;
  padding: 10px 14px 8px 14px;
  border-radius: 2px;
  background: var(--callout-bg);
  border-left: 2.5px solid var(--accent);
  break-inside: avoid;
}}

.needs-title {{
  margin: 0 0 6px 0;
  font-family: var(--font-sans);
  font-size: 9.4pt;
  font-weight: 700;
  color: var(--accent-deep);
  text-align: left;
}}

.needs-list {{
  margin: 0;
  padding-left: 17px;
  font-family: var(--font-sans);
}}

.needs-list li {{
  font-size: 8.8pt;
  line-height: 1.46;
  margin-bottom: 4px;
  text-align: left;
}}

.takeaway-box {{
  margin: 9px 0 11px 0;
  padding: 9px 13px;
  border-radius: 2px;
  background: var(--callout-bg);
  border-left: 2.5px solid var(--accent);
  font-family: var(--font-serif);
  font-size: 9.2pt;
  line-height: 1.5;
  color: var(--ink);
  text-align: left;
  break-inside: avoid;
}}

/* ---------- BOOKTABS TABLES ---------- */
.table-card {{
  margin: 11px 0 14px 0;
  border-top: 1.4px solid var(--rule-strong);
  border-bottom: 1.2px solid var(--rule-strong);
}}

table {{
  width: 100%;
  border-collapse: collapse;
  font-family: var(--font-sans);
  font-size: 8.1pt;
  line-height: 1.42;
}}

thead {{
  display: table-header-group;
}}

tr {{
  page-break-inside: avoid;
  break-inside: avoid;
}}

th {{
  background: #ffffff;
  color: var(--ink);
  font-weight: 700;
  font-size: 7.7pt;
  letter-spacing: 0.03em;
  text-align: left;
  padding: 7px 8px 6.5px 8px;
  border-bottom: 1px solid var(--rule-strong);
  vertical-align: top;
}}

th:first-child, td:first-child {{
  padding-left: 0;
}}

th:last-child, td:last-child {{
  padding-right: 0;
}}

td {{
  padding: 6px 8px;
  border-bottom: 0.6px solid var(--rule-light);
  vertical-align: top;
  color: var(--ink-secondary);
}}

td strong {{
  color: var(--ink);
}}

tbody tr:last-child td {{
  border-bottom: none;
}}

/* ---------- EDITORIAL CHECKLISTS ---------- */
.checklist-card {{
  margin: 12px 0 13px 0;
  padding: 0;
  break-inside: avoid;
}}

.checklist-card-title {{
  margin: 0 0 6px 0;
  padding-bottom: 3.5px;
  border-bottom: 1px solid var(--border);
  font-family: var(--font-sans);
  font-size: 9pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--accent-deep);
}}

ul.checklist {{
  list-style: none;
  margin: 0;
  padding: 0;
}}

ul.checklist li {{
  display: flex;
  align-items: flex-start;
  gap: 8px;
  margin: 0;
  padding: 4.8px 0;
  border-bottom: 0.6px dashed var(--rule-light);
  font-family: var(--font-sans);
  font-size: 8.8pt;
  line-height: 1.44;
  text-align: left;
  break-inside: avoid;
}}

ul.checklist li:last-child {{
  border-bottom: none;
}}

.chk-box {{
  flex: 0 0 11px;
  width: 11px;
  height: 11px;
  margin-top: 2.5px;
  border-radius: 1.5px;
  border: 1.25px solid var(--accent-deep);
  background: #ffffff;
}}

.chk-text {{
  flex: 1;
}}

/* ---------- GLOSSARY & FAQ ---------- */
.glossary-list {{
  margin: 6px 0 12px 0;
  border-top: 0.8px solid var(--border);
}}

.glossary-card {{
  padding: 6.5px 0;
  border-bottom: 0.6px solid var(--rule-light);
  break-inside: avoid;
}}

.glossary-term {{
  font-family: var(--font-sans);
  font-size: 9.1pt;
  font-weight: 700;
  color: var(--ink);
  margin-bottom: 1px;
}}

.glossary-def {{
  font-family: var(--font-serif);
  font-size: 8.9pt;
  line-height: 1.48;
  color: var(--ink-secondary);
}}

.faq-card {{
  margin: 0;
  padding: 8.5px 0;
  border-bottom: 0.6px solid var(--rule-light);
  break-inside: avoid;
}}

.faq-card:last-of-type {{
  border-bottom: 0.8px solid var(--border);
}}

.faq-q {{
  margin: 0 0 3px 0;
  font-family: var(--font-serif);
  font-size: 9.4pt;
  font-weight: 700;
  line-height: 1.36;
  color: var(--accent-deep);
  text-align: left;
}}

.faq-a {{
  margin: 0;
  font-family: var(--font-serif);
  font-size: 9pt;
  line-height: 1.5;
  color: var(--ink-secondary);
  text-align: justify;
  hyphens: auto;
  -webkit-hyphens: auto;
}}

.faq-a strong {{
  color: var(--ink);
}}

/* ---------- BIBLIOGRAPHY ---------- */
ul.bib-list {{
  list-style: none;
  margin: 4px 0 9px 0;
  padding: 0;
  border-top: 0.6px solid var(--rule-light);
}}

.bib-item {{
  display: flex;
  align-items: baseline;
  gap: 10px;
  padding: 4.8px 0;
  border-bottom: 0.6px solid var(--rule-light);
  break-inside: avoid;
}}

.bib-num {{
  flex: 0 0 22px;
  font-family: var(--font-sans);
  font-size: 7.7pt;
  font-weight: 700;
  color: var(--accent-deep);
  font-variant-numeric: tabular-nums;
}}

.bib-body {{
  flex: 1;
  font-family: var(--font-sans);
  font-size: 8.1pt;
  line-height: 1.42;
  color: var(--ink-secondary);
  overflow-wrap: anywhere;
}}

.bib-body strong {{
  color: var(--ink);
}}

/* ---------- INLINE ELEMENTS ---------- */
code.pill-code {{
  font-family: "Source Code Pro", monospace;
  font-size: 7.1pt;
  font-weight: 600;
  color: var(--pink-ink);
  background: rgba(143, 42, 95, 0.055);
  border: 0.6px solid rgba(143, 42, 95, 0.22);
  padding: 0.5px 3.5px;
  border-radius: 2px;
  overflow-wrap: anywhere;
}}

sup.cite {{
  font-family: var(--font-sans);
  font-size: 6.3pt;
  font-weight: 700;
  color: var(--accent);
  line-height: 0;
  vertical-align: super;
  margin-left: 1px;
}}

i.var {{
  font-style: italic;
}}

a {{
  color: var(--accent-deep);
  text-decoration: underline;
  text-decoration-color: rgba(30, 61, 144, 0.32);
  text-underline-offset: 1.5px;
  overflow-wrap: anywhere;
}}
{extra_css}
"""


# ---------- INLINE & SHARED BLOCK HELPERS ----------

def inline_fmt(text: str, *, allow_citations: bool = False, allow_md_links: bool = False) -> str:
    s = html.escape(text, quote=False)

    if allow_citations:
        s = s.replace("$G_f$", '<i class="var">G</i><sub>f</sub>')
        s = s.replace("$G_c$", '<i class="var">G</i><sub>c</sub>')

    code_slots: list[str] = []

    def repl_code(m):
        idx = len(code_slots)
        code_slots.append(f'<code class="pill-code">{m.group(1)}</code>')
        return f"\x00CODE{idx}\x00"

    s = re.sub(r"`([^`]+)`", repl_code, s)

    link_slots: list[str] = []
    if allow_md_links:
        def repl_md_link(m):
            idx = len(link_slots)
            link_slots.append(f'<a href="{m.group(2)}">{m.group(1)}</a>')
            return f"\x00LINK{idx}\x00"

        s = re.sub(r"\[([^\]]+)\]\((https://[^)\s]+)\)", repl_md_link, s)
    else:
        def repl_url(m):
            url = m.group(1)
            trail = ""
            while url and url[-1] in ".,;:)":
                trail = url[-1] + trail
                url = url[:-1]
            idx = len(link_slots)
            link_slots.append(f'<a href="{url}">{url}</a>')
            return f"\x00LINK{idx}\x00{trail}"

        s = re.sub(r"(https://[^\s<]+)", repl_url, s)

    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)

    if allow_citations:
        s = re.sub(r"\[(\d{1,2})\]", r'<sup class="cite">[\1]</sup>', s)

    for idx, val in enumerate(link_slots):
        s = s.replace(f"\x00LINK{idx}\x00", val)
    for idx, val in enumerate(code_slots):
        s = s.replace(f"\x00CODE{idx}\x00", val)
    return s


def render_cover_page(cfg: dict, cover_path: Path, subtitle: str, version: str) -> str:
    cover_uri = img_data_uri(cover_path)
    return (
        '<section class="book-cover">'
        '<div class="book-cover-inner">'
        '<div class="book-cover-main">'
        '<div class="book-cover-top">'
        '<p class="cover-tag">Progetto Inclusione</p>'
        f'<h1 class="book-cover-title">{cfg["cover_title_html"]}</h1>'
        f'<p class="book-cover-subtitle">{inline_fmt(subtitle)}</p>'
        '</div>'
        '<div class="book-cover-art-wrap">'
        '<div class="book-cover-art-frame">'
        f'<img class="cover-art" src="{cover_uri}" alt="{html.escape(cfg["cover_alt"])}">'
        '</div>'
        '</div>'
        '</div>'
        '</div>'
        '</section>'
    )


def render_toc_page(
    version: str,
    toc_items: list[tuple[int, str]],
    toc_pages: dict[int, int] | None,
) -> str:
    toc_links = "".join(
        f'<a class="toc-link" href="#sec-{idx:02d}">'
        f'<span class="toc-num">{idx:02d}</span>'
        f'<span class="toc-label">{inline_fmt(label)}</span>'
        f'<span class="toc-dots" aria-hidden="true"></span>'
        f'<span class="toc-pg">{toc_pages[idx] if (toc_pages and idx in toc_pages) else ""}</span>'
        f'</a>'
        for idx, label in toc_items
    )
    return (
        '<section class="toc-page">'
        '<header class="toc-page-head">'
        '<div class="chapter-kicker">Sommario</div>'
        '<h2 class="chapter-title"><b>Indice</b></h2>'
        '<div class="chapter-accent" aria-hidden="true"></div>'
        '</header>'
        '<div class="cover-toc-card">'
        f'<nav class="toc-list" aria-label="Indice">{toc_links}</nav>'
        '</div>'
        '<div class="toc-colophon">'
        f'<p><strong>Progetto Inclusione</strong> · A cura di Luca Triferò · Versione {html.escape(version)}</p>'
        '<p>Licenza CC BY-SA 4.0 · <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.it">creativecommons.org/licenses/by-sa/4.0</a></p>'
        '</div>'
        '</section>'
    )


def render_chapter_heading(
    title: str,
    *,
    pill: str | None = None,
    first: bool = False,
    page_break: bool = False,
    sec_id: str | None = None,
    is_chapter_mode: bool = True,
) -> str:
    m = re.match(r"^(\d+)\.\s+(.*)$", title)
    cls_parts = ["chapter-header"]
    if first:
        cls_parts.append("first-chapter")
    if page_break:
        cls_parts.append("page-start")
    id_attr = f' id="{sec_id}"' if sec_id else ""

    if m:
        num = int(m.group(1))
        rest = m.group(2)
        if is_chapter_mode:
            if not id_attr:
                id_attr = f' id="sec-{num:02d}"'
            pill_html = f'<div class="chapter-kicker">Capitolo {num:02d}</div>'
            if ":" in rest:
                left, right = rest.split(":", 1)
                display_html = f'<span class="ch-light">{inline_fmt(left.strip())}:</span> <b>{inline_fmt(right.strip())}</b>'
            elif ". " in rest:
                left, right = rest.split(". ", 1)
                display_html = f'<b>{inline_fmt(left.strip())}.</b> <span class="ch-light">{inline_fmt(right.strip())}</span>'
            else:
                display_html = f'<b>{inline_fmt(rest)}</b>'
        else:
            pill_html = f'<div class="chapter-kicker">Sezione {num:02d}</div>'
            display_html = f'<b>{inline_fmt(rest)}</b>'
    else:
        pill_html = f'<div class="chapter-kicker">{html.escape(pill)}</div>' if pill else ""
        if ":" in title:
            left, right = title.split(":", 1)
            display_html = f'<b>{inline_fmt(left.strip())}:</b> <span class="ch-light">{inline_fmt(right.strip())}</span>'
        elif "," in title and title.startswith("Dubbi frequenti"):
            left, right = title.split(",", 1)
            display_html = f'<span class="ch-light">{inline_fmt(left.strip())},</span> <b>{inline_fmt(right.strip())}</b>'
        else:
            display_html = f'<b>{inline_fmt(title)}</b>'

    return (
        f'<header class="{" ".join(cls_parts)}"{id_attr}>'
        f'{pill_html}'
        f'<h2 class="chapter-title">{display_html}</h2>'
        f'<div class="chapter-accent" aria-hidden="true"></div>'
        f'</header>'
    )


# ---------- GUIDE CONVERTERS ----------

def chapters_md_to_html(md: str, cfg: dict, cover_path: Path, version: str, toc_pages: dict[int, int] | None) -> tuple[str, str, list[tuple[int, str]]]:
    lines = md.splitlines()
    n = len(lines)
    i = 0

    cover_lines: list[str] = []
    while i < n and lines[i].strip() != "---":
        cover_lines.append(lines[i])
        i += 1
    if i < n and lines[i].strip() == "---":
        i += 1

    toc_raw_lines: list[str] = []
    subtitle = ""
    section_mode = "head"
    for cl in cover_lines:
        stripped = cl.strip()
        if not stripped or stripped.startswith("# "):
            continue
        if stripped.startswith("**") and stripped.endswith("**") and section_mode == "head":
            subtitle = stripped[2:-2]
        elif stripped == "## Indice dei capitoli":
            section_mode = "toc"
        elif section_mode == "toc":
            toc_raw_lines.append(stripped)

    toc_items = [(idx, re.sub(r"^\d+\.\s+", "", tl)) for idx, tl in enumerate(toc_raw_lines, start=1)]

    out = [
        render_cover_page(cfg, cover_path, subtitle, version),
        render_toc_page(version, toc_items, toc_pages),
        '<main>',
    ]

    first_chapter = True
    chapter_num = 0
    current_subsection = ""

    def fmt(s: str) -> str:
        return inline_fmt(s, allow_citations=True, allow_md_links=False)

    while i < n:
        stripped = lines[i].strip()
        if not stripped or stripped == "---":
            i += 1
            continue

        if stripped.startswith("## "):
            title = stripped[3:]
            m_ch = re.match(r"^(\d+)\.", title)
            chapter_num = int(m_ch.group(1)) if m_ch else 0
            current_subsection = ""
            out.append(render_chapter_heading(
                title,
                first=first_chapter,
                page_break=not first_chapter,
                is_chapter_mode=True,
            ))
            first_chapter = False
            i += 1
            continue

        if stripped.startswith("### "):
            current_subsection = stripped[4:]
            out.append(f'<h3>{fmt(current_subsection)}</h3>')
            i += 1
            continue

        if stripped.startswith("#### "):
            h4_text = stripped[5:]
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].strip().startswith("- [ ] "):
                out.append('<div class="checklist-card">')
                out.append(f'<h4 class="checklist-card-title">{fmt(h4_text)}</h4>')
                items = []
                i = j
                while i < n and lines[i].strip().startswith("- [ ] "):
                    items.append(
                        f'<li><span class="chk-box" aria-hidden="true"></span>'
                        f'<span class="chk-text">{fmt(lines[i].strip()[6:])}</span></li>'
                    )
                    i += 1
                out.append('<ul class="checklist">' + "".join(items) + '</ul></div>')
                continue
            out.append(f'<h4 class="sub-h4">{fmt(h4_text)}</h4>')
            i += 1
            continue

        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|\s*[-:]+", lines[i + 1].strip()):
            header_cells = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append('<div class="table-card"><table><thead><tr>')
            out.extend(f'<th scope="col">{fmt(hc)}</th>' for hc in header_cells)
            out.append("</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>" + "".join(f"<td>{fmt(c)}</td>" for c in r) + "</tr>")
            out.append("</tbody></table></div>")
            continue

        if stripped.startswith("- "):
            is_bib = (chapter_num == 10) and re.match(r"^- \*\*\[\d+\]", stripped) is not None
            is_glossary = (chapter_num == 9) and current_subsection.startswith("9.1")
            if is_bib:
                out.append('<ul class="bib-list">')
                while i < n and lines[i].strip().startswith("- "):
                    raw = lines[i].strip()[2:]
                    mb = re.match(r"^\*\*\[(\d+)\]\s*(.+)", raw)
                    if mb:
                        num = int(mb.group(1))
                        rest = "**" + mb.group(2)
                        out.append(
                            f'<li class="bib-item"><span class="bib-num">{num:02d}</span>'
                            f'<div class="bib-body">{inline_fmt(rest, allow_citations=False, allow_md_links=False)}</div></li>'
                        )
                    else:
                        out.append(f'<li class="bib-item"><div class="bib-body">{inline_fmt(raw)}</div></li>')
                    i += 1
                out.append('</ul>')
                continue

            if is_glossary:
                out.append('<div class="glossary-list">')
                while i < n and lines[i].strip().startswith("- "):
                    raw = lines[i].strip()[2:]
                    mg = re.match(r"^\*\*(.+?):\*\*\s*(.*)$", raw)
                    if mg:
                        out.append(
                            f'<div class="glossary-card">'
                            f'<div class="glossary-term">{fmt("**" + mg.group(1) + "**")}</div>'
                            f'<div class="glossary-def">{fmt(mg.group(2))}</div>'
                            f'</div>'
                        )
                    else:
                        out.append(f'<div class="glossary-card"><div class="glossary-def">{fmt(raw)}</div></div>')
                    i += 1
                out.append('</div>')
                continue

            if stripped.startswith("- [ ] "):
                items = []
                while i < n and lines[i].strip().startswith("- [ ] "):
                    items.append(
                        f'<li><span class="chk-box" aria-hidden="true"></span>'
                        f'<span class="chk-text">{fmt(lines[i].strip()[6:])}</span></li>'
                    )
                    i += 1
                out.append('<ul class="checklist">' + "".join(items) + '</ul>')
                continue

            items = []
            while i < n and lines[i].strip().startswith("- "):
                items.append(f"<li>{fmt(lines[i].strip()[2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                raw_item = re.sub(r"^\d+\.\s+", "", lines[i].strip())
                items.append(f"<li>{fmt(raw_item)}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith("- ")
                or nxt.startswith("|")
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para_lines.append(nxt)
            i += 1
        joined = " ".join(para_lines)

        if re.match(r"^\*\*Di cosa ha bisogno chi ", joined):
            j = i
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].strip().startswith("- "):
                out.append('<div class="needs-card">')
                out.append(f'<p class="needs-title">{fmt(joined)}</p>')
                items = []
                i = j
                while i < n and lines[i].strip().startswith("- "):
                    items.append(f"<li>{fmt(lines[i].strip()[2:])}</li>")
                    i += 1
                out.append('<ul class="needs-list">' + "".join(items) + '</ul></div>')
                continue

        if (
            joined.startswith("*Nota di sicurezza:*")
            or joined.startswith("*Nota pratica:*")
            or joined.startswith("*Una precisazione sui riferimenti biologici:*")
            or joined.startswith("*Promemoria")
        ):
            out.append(f'<div class="guide-tip">{fmt(joined)}</div>')
            continue

        if chapter_num == 9 and current_subsection.startswith("9.2"):
            mf = re.match(r"^(\*\*\d+\.\s+«.*?»\*\*)\s+(.*)$", joined)
            if mf:
                out.append(
                    f'<div class="faq-card">'
                    f'<p class="faq-q">{fmt(mf.group(1))}</p>'
                    f'<p class="faq-a">{fmt(mf.group(2))}</p>'
                    f'</div>'
                )
                continue

        out.append(f"<p>{fmt(joined)}</p>")

    out.append("</main>")
    return "\n".join(out), subtitle, toc_items


def glossary_md_to_html(md: str, cfg: dict, cover_path: Path, version: str, toc_pages: dict[int, int] | None) -> tuple[str, str, list[tuple[int, str]]]:
    lines = md.splitlines()
    n = len(lines)
    i = 0

    subtitle = ""
    while i < n:
        s = lines[i].strip()
        if not s or s.startswith("# "):
            i += 1
            continue
        if s.startswith("**") and s.endswith("**"):
            subtitle = s[2:-2]
            i += 1
            break
        break

    while i < n:
        s = lines[i].strip()
        if not s or s.startswith("> **Versione:**") or s.startswith("> **Edizione:**"):
            i += 1
            continue
        break

    out = [
        render_cover_page(cfg, cover_path, subtitle, version),
        render_toc_page(version, cfg["toc_items"], toc_pages),
        '<main>',
    ]

    def fmt(s: str) -> str:
        return inline_fmt(s, allow_citations=True, allow_md_links=True)

    current_h2 = ""
    first_section = True
    section_pills = cfg.get("section_pills", {})
    sec_id_map = cfg.get("sec_id_map", {})
    page_break_titles = cfg.get("page_break_titles", set())

    while i < n:
        stripped = lines[i].strip()
        if not stripped or stripped == "---":
            i += 1
            continue

        if stripped.startswith("## "):
            title = stripped[3:].strip()
            current_h2 = title
            out.append(render_chapter_heading(
                title,
                pill=section_pills.get(title),
                first=first_section,
                page_break=(title in page_break_titles),
                sec_id=sec_id_map.get(title),
                is_chapter_mode=False,
            ))
            first_section = False
            i += 1
            continue

        if stripped.startswith("### "):
            out.append(f'<h3>{fmt(stripped[4:].strip())}</h3>')
            i += 1
            continue

        if stripped.startswith("> "):
            qlines = []
            while i < n and lines[i].strip().startswith("> "):
                qlines.append(lines[i].strip()[2:])
                i += 1
            out.append(f'<div class="guide-tip">{fmt(" ".join(qlines))}</div>')
            continue

        if stripped.startswith("- "):
            if current_h2 == "Fonti e trasparenza editoriale":
                out.append('<ul class="bib-list">')
                while i < n and lines[i].strip().startswith("- "):
                    raw = lines[i].strip()[2:]
                    mb = re.match(r"^\*\*\[(\d+)\]\s*(.+?)\*\*\s*(.*)$", raw)
                    if mb:
                        num = int(mb.group(1))
                        org = mb.group(2).rstrip(":")
                        rest = mb.group(3)
                        out.append(
                            f'<li class="bib-item"><span class="bib-num">{num:02d}</span>'
                            f'<div class="bib-body"><strong>{fmt(org)}:</strong> {fmt(rest)}</div></li>'
                        )
                    else:
                        out.append(f'<li class="bib-item"><div class="bib-body">{fmt(raw)}</div></li>')
                    i += 1
                out.append('</ul>')
                continue

            out.append('<ul class="item-list">')
            while i < n and lines[i].startswith("- "):
                item_text = lines[i][2:].strip()
                i += 1
                sub_items = []
                while i < n and lines[i].startswith("  - "):
                    sub_items.append(lines[i][4:].strip())
                    i += 1
                if sub_items:
                    sub_html = '<ul class="sub-list">' + "".join(f'<li>{fmt(si)}</li>' for si in sub_items) + '</ul>'
                    out.append(f'<li class="has-sub">{fmt(item_text)}{sub_html}</li>')
                else:
                    out.append(f'<li>{fmt(item_text)}</li>')
            out.append('</ul>')
            continue

        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            if current_h2 == "Il punto di partenza: cinque dimensioni distinte":
                out.append('<ol class="dim-ordered">')
                for idx, it in enumerate(items, start=1):
                    out.append(f'<li><span class="ord-badge">{idx}</span><span class="ord-body">{fmt(it)}</span></li>')
                out.append('</ol>')
            else:
                out.append('<ol>' + "".join(f'<li>{fmt(it)}</li>' for it in items) + '</ol>')
            continue

        para_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt == "---"
                or nxt.startswith("#")
                or nxt.startswith("> ")
                or nxt.startswith("- ")
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para_lines.append(nxt)
            i += 1
        joined = " ".join(para_lines)

        if current_h2 == "Dubbi frequenti, chiariti in breve":
            mf = re.match(r"^\*\*(.+?\?)\*\*\s*(.*)$", joined)
            if mf:
                out.append(
                    f'<div class="faq-card">'
                    f'<p class="faq-q">{fmt(mf.group(1))}</p>'
                    f'<p class="faq-a">{fmt(mf.group(2))}</p>'
                    f'</div>'
                )
                continue

        if joined.startswith("Tenere distinte queste dimensioni"):
            out.append(f'<p class="takeaway-box">{fmt(joined)}</p>')
            continue

        out.append(f"<p>{fmt(joined)}</p>")

    out.append("</main>")
    return "\n".join(out), subtitle, cfg["toc_items"]


# ---------- PDF/UA-1 ACCESSIBILITY POST-PROCESSING (pikepdf) ----------

_PDF_17_STD_TAGS = {
    "Document", "Part", "Art", "Sect", "Div", "BlockQuote", "Caption", "TOC", "TOCI",
    "Index", "NonStruct", "Private", "H", "H1", "H2", "H3", "H4", "H5", "H6", "P",
    "L", "LI", "Lbl", "LBody", "Table", "TR", "TH", "TD", "THead", "TBody", "TFoot",
    "Span", "Quote", "Note", "Reference", "BibEntry", "Code", "Link", "Annot",
    "Ruby", "RB", "RT", "RP", "Warichu", "WT", "WP", "Figure", "Formula", "Form",
}

_CUSTOM_ROLE_MAP = {
    "Strong": "Span",
    "Em": "Span",
    "Nav": "Part",
    "Main": "Part",
    "Header": "Div",
    "Footer": "Div",
    "Section": "Sect",
    "Article": "Art",
    "Aside": "Sect",
    "Sub": "Span",
    "Sup": "Span",
    "URI": "Link",
}

_BW_COVER_SCRIPT = (
    "<script>(function(){"
    "function conv(img){"
    "if(!img||img.dataset.bwDone)return;"
    "try{"
    "var w=img.naturalWidth,h=img.naturalHeight;if(!w||!h)return;"
    "var c=document.createElement('canvas');c.width=w;c.height=h;"
    "var ctx=c.getContext('2d');"
    "ctx.filter='grayscale(100%) contrast(1.16) brightness(1.04)';"
    "ctx.drawImage(img,0,0,w,h);"
    "img.dataset.bwDone='1';"
    "img.src=c.toDataURL('image/jpeg',0.92);"
    "}catch(e){}"
    "}"
    "var img=document.querySelector('.cover-art');"
    "if(img){if(img.complete)conv(img);else img.addEventListener('load',function(){conv(img);},{once:true});}"
    "})();</script>"
)


def _pdf_date_to_xmp(pdf_date: str) -> str:
    m = re.match(r"D:(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})([+-Z])(\d{2})?'?(\d{2})?'?", pdf_date)
    if not m:
        return ""
    y, mo, d, hh, mm, ss, sign, tzh, tzm = m.groups()
    if sign == "Z":
        return f"{y}-{mo}-{d}T{hh}:{mm}:{ss}Z"
    return f"{y}-{mo}-{d}T{hh}:{mm}:{ss}{sign}{tzh or '00'}:{tzm or '00'}"


def _strip_md_inline(text: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s


def _build_xmp_metadata(title: str, author: str, description: str, xmp_date: str) -> bytes:
    rights = "Creative Commons Attribuzione - Condividi allo stesso modo 4.0 Internazionale (CC BY-SA 4.0)"
    date_tags = ""
    if xmp_date:
        date_tags = (
            f"      <xmp:CreateDate>{html.escape(xmp_date)}</xmp:CreateDate>\n"
            f"      <xmp:ModifyDate>{html.escape(xmp_date)}</xmp:ModifyDate>\n"
        )
    xml_body = (
        '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>\n'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">\n'
        '  <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">\n'
        '    <rdf:Description rdf:about=""\n'
        '        xmlns:dc="http://purl.org/dc/elements/1.1/"\n'
        '        xmlns:xmp="http://ns.adobe.com/xap/1.0/"\n'
        '        xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/"\n'
        '        xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/"\n'
        '        xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#"\n'
        '        xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#">\n'
        '      <dc:title><rdf:Alt><rdf:li xml:lang="x-default">'
        f'{html.escape(title)}</rdf:li></rdf:Alt></dc:title>\n'
        '      <dc:creator><rdf:Seq><rdf:li>'
        f'{html.escape(author)}</rdf:li></rdf:Seq></dc:creator>\n'
        '      <dc:description><rdf:Alt><rdf:li xml:lang="x-default">'
        f'{html.escape(description)}</rdf:li></rdf:Alt></dc:description>\n'
        '      <dc:language><rdf:Bag><rdf:li>it</rdf:li></rdf:Bag></dc:language>\n'
        '      <dc:rights><rdf:Alt><rdf:li xml:lang="x-default">'
        f'{html.escape(rights)}</rdf:li></rdf:Alt></dc:rights>\n'
        f'{date_tags}'
        '      <pdfuaid:part>1</pdfuaid:part>\n'
        '      <pdfaExtension:schemas>\n'
        '        <rdf:Bag>\n'
        '          <rdf:li rdf:parseType="Resource">\n'
        '            <pdfaSchema:schema>PDF/UA Universal Accessibility Schema</pdfaSchema:schema>\n'
        '            <pdfaSchema:namespaceURI>http://www.aiim.org/pdfua/ns/id/</pdfaSchema:namespaceURI>\n'
        '            <pdfaSchema:prefix>pdfuaid</pdfaSchema:prefix>\n'
        '            <pdfaSchema:property>\n'
        '              <rdf:Seq>\n'
        '                <rdf:li rdf:parseType="Resource">\n'
        '                  <pdfaProperty:name>part</pdfaProperty:name>\n'
        '                  <pdfaProperty:valueType>Integer</pdfaProperty:valueType>\n'
        '                  <pdfaProperty:category>internal</pdfaProperty:category>\n'
        '                  <pdfaProperty:description>Indicates, which part of ISO 14289 standard is followed</pdfaProperty:description>\n'
        '                </rdf:li>\n'
        '              </rdf:Seq>\n'
        '            </pdfaSchema:property>\n'
        '          </rdf:li>\n'
        '        </rdf:Bag>\n'
        '      </pdfaExtension:schemas>\n'
        '    </rdf:Description>\n'
        '  </rdf:RDF>\n'
        '</x:xmpmeta>\n'
        '<?xpacket end="w"?>'
    )
    raw = xml_body.encode("utf-8")
    ET.fromstring(xml_body.split("?>", 1)[1].rsplit("<?xpacket", 1)[0].strip())
    assert "Producer" not in xml_body and "CreatorTool" not in xml_body and "HeadlessChrome" not in xml_body
    return raw


def _collect_parent_tree(node, mapping: dict[int, tuple[pikepdf.Array, int]]):
    if "/Nums" in node:
        nums = node["/Nums"]
        for i in range(0, len(nums), 2):
            key = int(nums[i])
            mapping[key] = (nums, i + 1)
    if "/Kids" in node:
        for kid in node["/Kids"]:
            _collect_parent_tree(kid, mapping)


def _normalize_li_structure(pdf: pikepdf.Pdf) -> int:
    """Wrap non-Lbl/LBody direct children of /LI inside /LBody and keep /ParentTree in sync."""
    st = pdf.Root.StructTreeRoot
    parent_tree: dict[int, tuple[pikepdf.Array, int]] = {}
    if "/ParentTree" in st:
        _collect_parent_tree(st["/ParentTree"], parent_tree)

    def set_pt_mcid(pg_obj, mcid: int, target_el):
        if pg_obj is None or "/StructParents" not in pg_obj:
            return
        sp = int(pg_obj["/StructParents"])
        entry = parent_tree.get(sp)
        if not entry:
            return
        nums_arr, val_idx = entry
        val = nums_arr[val_idx]
        if isinstance(val, pikepdf.Array) and 0 <= mcid < len(val):
            val[mcid] = target_el

    def set_pt_objr(obj_ref, target_el):
        if obj_ref is None or "/StructParent" not in obj_ref:
            return
        sp = int(obj_ref["/StructParent"])
        entry = parent_tree.get(sp)
        if not entry:
            return
        nums_arr, val_idx = entry
        nums_arr[val_idx] = target_el

    fixed_count = 0

    def walk(el):
        nonlocal fixed_count
        if not isinstance(el, pikepdf.Dictionary):
            return
        k_val = el.get("/K")
        if k_val is None:
            return

        if el.get("/S") == pikepdf.Name.LI:
            items = list(k_val) if isinstance(k_val, pikepdf.Array) else [k_val]
            lbl_items = []
            body_items = []
            for item in items:
                if (
                    isinstance(item, pikepdf.Dictionary)
                    and item.get("/Type") not in (pikepdf.Name.MCR, pikepdf.Name.OBJR)
                    and item.get("/S") in (pikepdf.Name.Lbl, pikepdf.Name.LBody)
                ):
                    lbl_items.append(item)
                else:
                    body_items.append(item)

            if body_items:
                lbody_dict = pikepdf.Dictionary(
                    Type=pikepdf.Name.StructElem,
                    S=pikepdf.Name.LBody,
                    P=el,
                    K=pikepdf.Array(body_items) if len(body_items) > 1 else body_items[0],
                )
                lbody = pdf.make_indirect(lbody_dict)
                has_bare_mcid = False
                li_pg = el.get("/Pg")
                for item in body_items:
                    if isinstance(item, int):
                        has_bare_mcid = True
                        set_pt_mcid(li_pg, item, lbody)
                    elif isinstance(item, pikepdf.Dictionary):
                        itype = item.get("/Type")
                        if itype == pikepdf.Name.MCR:
                            set_pt_mcid(item.get("/Pg", li_pg), int(item["/MCID"]), lbody)
                        elif itype == pikepdf.Name.OBJR:
                            set_pt_objr(item.get("/Obj"), lbody)
                        else:
                            item["/P"] = lbody
                if has_bare_mcid and li_pg is not None:
                    lbody["/Pg"] = li_pg
                    del el["/Pg"]
                el["/K"] = pikepdf.Array(lbl_items + [lbody]) if lbl_items else lbody
                fixed_count += 1
                for item in lbl_items:
                    walk(item)
                walk(lbody)
                return

        if isinstance(k_val, pikepdf.Array):
            for item in k_val:
                walk(item)
        elif isinstance(k_val, pikepdf.Dictionary):
            walk(k_val)

    walk(st)
    return fixed_count


def _mark_untagged_as_artifacts(pdf: pikepdf.Pdf, page) -> int:
    """Wrap any untagged drawing/text operations outside BDC/BMC in /Artifact BMC ... EMC."""
    art_start = pikepdf.ContentStreamInstruction([pikepdf.Name.Artifact], pikepdf.Operator("BMC"))
    art_end = pikepdf.ContentStreamInstruction([], pikepdf.Operator("EMC"))
    path_ops = {"m", "l", "c", "v", "y", "h", "re", "W", "W*"}
    paint_ops = {"S", "s", "f", "F", "f*", "B", "B*", "b", "b*"}

    instrs = list(pikepdf.parse_content_stream(page))
    out: list = []
    path_buf: list = []
    depth = 0
    i = 0
    n = len(instrs)
    wrapped = 0

    def flush_path_raw():
        if path_buf:
            out.extend(path_buf)
            path_buf.clear()

    while i < n:
        inst = instrs[i]
        op_str = str(inst.operator)
        if depth > 0:
            out.append(inst)
            if op_str in ("BDC", "BMC"):
                depth += 1
            elif op_str == "EMC":
                depth -= 1
            i += 1
            continue

        # depth == 0
        if op_str in ("BDC", "BMC"):
            flush_path_raw()
            out.append(inst)
            depth = 1
            i += 1
            continue

        if op_str == "BT":
            flush_path_raw()
            bt_buf = [inst]
            i += 1
            while i < n:
                sub = instrs[i]
                bt_buf.append(sub)
                i += 1
                if str(sub.operator) == "ET":
                    break
            out.append(art_start)
            out.extend(bt_buf)
            out.append(art_end)
            wrapped += 1
            continue

        if op_str in path_ops:
            path_buf.append(inst)
            i += 1
            continue

        if op_str in paint_ops:
            out.append(art_start)
            out.extend(path_buf)
            path_buf.clear()
            out.append(inst)
            out.append(art_end)
            wrapped += 1
            i += 1
            continue

        if op_str == "n":
            flush_path_raw()
            out.append(inst)
            i += 1
            continue

        if op_str in ("Do", "sh"):
            flush_path_raw()
            out.append(art_start)
            out.append(inst)
            out.append(art_end)
            wrapped += 1
            i += 1
            continue

        flush_path_raw()
        out.append(inst)
        i += 1

    flush_path_raw()
    if wrapped > 0:
        page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))
    return wrapped


def enhance_pdf_accessibility(
    pdf_path: Path,
    *,
    title: str,
    subtitle: str,
    version: str,
    toc_items: list[tuple[int, str]],
    dests: list[int],
) -> None:
    clean_subtitle = _strip_md_inline(subtitle)
    assert "*" not in clean_subtitle, f"{pdf_path.name}: leftover * in metadata subtitle: {clean_subtitle!r}"
    author = "Luca Triferò"
    keywords = f"Progetto Inclusione, guida divulgativa, versione {version}, CC BY-SA 4.0"

    sec_map = {f"sec-{idx:02d}": f"Vai a {idx:02d}. {label}" for idx, label in toc_items}

    with pikepdf.open(pdf_path, allow_overwriting_input=True) as pdf:
        # A. Normalize /LI children into /Lbl + /LBody (ISO 14289-1 7.2 test 20)
        li_fixed = _normalize_li_structure(pdf)

        # B. Wrap untagged content streams as /Artifact (ISO 14289-1 7.1 test 3)
        art_total = 0
        for page in pdf.pages:
            art_total += _mark_untagged_as_artifacts(pdf, page)

        # C. Populate /Contents on every /Link annotation (ISO 14289-1 7.18.1 & 7.18.5)
        link_fixed = 0
        for page in pdf.pages:
            annots = page.get("/Annots")
            if not annots:
                continue
            for annot in annots:
                if annot.get("/Subtype") != pikepdf.Name.Link:
                    continue
                if "/Dest" in annot:
                    dest_key = str(annot["/Dest"]).lstrip("/")
                    annot["/Contents"] = sec_map.get(dest_key, f"Vai alla sezione {dest_key}")
                elif "/A" in annot and "/URI" in annot["/A"]:
                    uri = str(annot["/A"]["/URI"])
                    annot["/Contents"] = f"Collegamento esterno: {uri}"
                else:
                    annot["/Contents"] = "Collegamento interno"
                link_fixed += 1

        # D. Collect non-standard structure tags for /RoleMap
        non_std_tags: set[str] = set()

        def scan_tags(el):
            if not isinstance(el, pikepdf.Dictionary):
                return
            if el.get("/Type") == pikepdf.Name.StructElem and "/S" in el:
                tag = str(el["/S"]).lstrip("/")
                if tag not in _PDF_17_STD_TAGS:
                    non_std_tags.add(tag)
            k_val = el.get("/K")
            if isinstance(k_val, pikepdf.Array):
                for item in k_val:
                    scan_tags(item)
            elif isinstance(k_val, pikepdf.Dictionary):
                scan_tags(k_val)

        st = pdf.Root.StructTreeRoot
        scan_tags(st)
        if non_std_tags:
            rm = pikepdf.Dictionary()
            for tag in sorted(non_std_tags):
                rm[f"/{tag}"] = pikepdf.Name(f"/{_CUSTOM_ROLE_MAP.get(tag, 'Span')}")
            st["/RoleMap"] = rm

        # E. Build /Outlines bookmark tree
        outline_entries = [("Indice", pdf.pages[1].obj)] + [
            (f"{idx:02d}. {label}", pdf.pages[dest_pg - 1].obj)
            for (idx, label), dest_pg in zip(toc_items, dests)
        ]
        outlines_root = pdf.make_indirect(pikepdf.Dictionary(Type=pikepdf.Name.Outlines))
        ol_nodes = []
        for ol_title, pg_obj in outline_entries:
            ol_nodes.append(pdf.make_indirect(pikepdf.Dictionary(
                Title=ol_title,
                Parent=outlines_root,
                Dest=pikepdf.Array([pg_obj, pikepdf.Name.Fit]),
            )))
        for k, node in enumerate(ol_nodes):
            if k > 0:
                node["/Prev"] = ol_nodes[k - 1]
            if k < len(ol_nodes) - 1:
                node["/Next"] = ol_nodes[k + 1]
        outlines_root["/First"] = ol_nodes[0]
        outlines_root["/Last"] = ol_nodes[-1]
        outlines_root["/Count"] = len(ol_nodes)
        pdf.Root["/Outlines"] = outlines_root

        # F. Clean /Info (no /Creator or /Producer) and attach PDF/UA-1 XMP
        orig_cdate = str(pdf.docinfo.get("/CreationDate", ""))
        orig_mdate = str(pdf.docinfo.get("/ModDate", ""))
        for key in list(pdf.docinfo.keys()):
            del pdf.docinfo[key]
        pdf.docinfo["/Title"] = title
        pdf.docinfo["/Author"] = author
        pdf.docinfo["/Subject"] = clean_subtitle
        pdf.docinfo["/Keywords"] = keywords
        if orig_cdate:
            pdf.docinfo["/CreationDate"] = orig_cdate
        if orig_mdate:
            pdf.docinfo["/ModDate"] = orig_mdate

        xmp_date = _pdf_date_to_xmp(orig_cdate) if orig_cdate else ""
        xmp_raw = _build_xmp_metadata(title, author, clean_subtitle, xmp_date)
        xmp_stream = pdf.make_stream(xmp_raw)
        xmp_stream["/Type"] = pikepdf.Name.Metadata
        xmp_stream["/Subtype"] = pikepdf.Name.XML
        pdf.Root["/Metadata"] = xmp_stream

        # G. Ensure catalog flags
        pdf.Root["/Lang"] = "it"
        if "/MarkInfo" not in pdf.Root:
            pdf.Root["/MarkInfo"] = pikepdf.Dictionary(Marked=True)
        else:
            pdf.Root["/MarkInfo"]["/Marked"] = True
        if "/ViewerPreferences" not in pdf.Root:
            pdf.Root["/ViewerPreferences"] = pikepdf.Dictionary(DisplayDocTitle=True)
        else:
            pdf.Root["/ViewerPreferences"]["/DisplayDocTitle"] = True

        # Full rewrite removes superseded HeadlessChrome/Skia objects completely
        pdf.save(pdf_path)

    # Self-check on final rewritten binary
    final_bytes = pdf_path.read_bytes()
    assert b"HeadlessChrome" not in final_bytes, f"{pdf_path.name}: HeadlessChrome bytes leaked"
    assert b"Skia/PDF" not in final_bytes, f"{pdf_path.name}: Skia/PDF bytes leaked"
    assert b"Consolas" not in final_bytes, f"{pdf_path.name}: proprietary Consolas font embedded"
    with pikepdf.open(pdf_path) as chk:
        assert bool(chk.Root.MarkInfo.Marked) is True
        assert str(chk.Root.Lang) == "it"
        assert bool(chk.Root.ViewerPreferences.DisplayDocTitle) is True
        assert "/Creator" not in chk.docinfo and "/Producer" not in chk.docinfo
        assert "/Metadata" in chk.Root and "/Outlines" in chk.Root
        if non_std_tags:
            assert "/RoleMap" in chk.Root.StructTreeRoot
        has_fig_alt = False
        def find_fig(el):
            nonlocal has_fig_alt
            if has_fig_alt or not isinstance(el, pikepdf.Dictionary):
                return
            if el.get("/S") == pikepdf.Name.Figure and "/Alt" in el:
                has_fig_alt = True
                return
            kv = el.get("/K")
            if isinstance(kv, pikepdf.Array):
                for it in kv: find_fig(it)
            elif isinstance(kv, pikepdf.Dictionary):
                find_fig(kv)
        find_fig(chk.Root.StructTreeRoot)
        assert has_fig_alt, f"{pdf_path.name}: missing /Figure with /Alt"
    print(
        f"[{pdf_path.name}] PDF/UA-1 pass: LBody={li_fixed} | Artifacts={art_total} | "
        f"Links={link_fixed} | RoleMap={sorted(non_std_tags)} | Bookmarks={len(ol_nodes)} | XMP={len(xmp_raw)}B"
    )


# ---------- RENDERING & VALIDATION ----------

def render_pdf(html_path: Path, pdf_path: Path):
    cmd = [
        EDGE,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True)


def validate_body(slug: str, body: str):
    visible = re.sub(r"<[^>]+>", "", body)
    visible_no_urls = re.sub(r"https?://\S+", "", visible)

    leftover_dollars = body.count("$")
    leftover_asterisks = body.count("*")
    leftover_md_links = len(re.findall(r"\]\(", body))
    has_em = "\u2014" in visible
    has_en = "\u2013" in visible
    straight_apos_count = visible_no_urls.count("'")
    forbidden_match = re.search(
        r"\b(?:blalia|parlacon|telegram|bignami)\b|capitoli/|strumento vivo|fase successiva",
        visible_no_urls,
        re.IGNORECASE,
    )

    print(
        f"[{slug}] checks: '$':{leftover_dollars} '*':{leftover_asterisks} "
        f"'](':{leftover_md_links} EmDash:{has_em} EnDash:{has_en} "
        f"StraightApos:{straight_apos_count} Forbidden:{bool(forbidden_match)}"
    )
    assert leftover_dollars == 0, f"{slug}: unconverted $ marker"
    assert leftover_asterisks == 0, f"{slug}: unconverted * marker"
    assert leftover_md_links == 0, f"{slug}: unconverted markdown link"
    assert not has_em and not has_en, f"{slug}: forbidden em/en dash"
    assert straight_apos_count == 0, f"{slug}: found {straight_apos_count} straight apostrophes in visible prose"
    assert not forbidden_match, f"{slug}: found forbidden term '{forbidden_match.group(0)}'"


def build_guide(slug: str, *, variant: str = "color"):
    cfg = GUIDES[slug]
    guide_dir = ROOT / slug
    src_md = guide_dir / f"{slug}.md"
    suffix_map = {
        "color": ".pdf",
        "bw": "-stampa-bn.pdf",
        "easy": "-alta-leggibilita.pdf",
        "easy-print": "-alta-leggibilita-stampa.pdf",
    }
    out_pdf = guide_dir / f"{slug}{suffix_map[variant]}"
    cover_path = COVER_DIR / f"{slug}.jpg"
    if not src_md.exists():
        raise FileNotFoundError(src_md)
    if not cover_path.exists():
        raise FileNotFoundError(cover_path)

    md = src_md.read_text(encoding="utf-8")
    version = extract_version(md)
    if variant in ("easy", "easy-print"):
        header_title = cfg["title"]
        header_version = f"Versione {version}"
    else:
        header_title = cfg["title"].upper()
        header_version = f"VERSIONE {version.replace(', ', ' · ').upper()}"
    css = build_css(build_font_faces(), header_title, header_version, variant=variant)
    converter = chapters_md_to_html if cfg["mode"] == "chapters" else glossary_md_to_html

    def make_html(toc_pages: dict[int, int] | None) -> tuple[str, str, str, list[tuple[int, str]]]:
        body, subtitle, toc_items = converter(md, cfg, cover_path, version, toc_pages)
        clean_subtitle = _strip_md_inline(subtitle)
        bw_script = _BW_COVER_SCRIPT if variant in ("bw", "easy-print") else ""
        full = (
            '<!doctype html><html lang="it"><head><meta charset="utf-8">'
            '<meta name="author" content="Luca Triferò">'
            f'<meta name="description" content="{html.escape(clean_subtitle)}">'
            f'<title>{html.escape(cfg["title"])}</title>'
            f'<style>{css}</style></head><body>{body}{bw_script}</body></html>'
        )
        return body, full, subtitle, toc_items

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = Path(tmpdir) / f"{slug}-{variant}.html"

        # Pass 1: discover real destination pages for every TOC entry
        _, full_p1, _, _ = make_html(toc_pages=None)
        tmp_html.write_text(full_p1, encoding="utf-8", newline="\n")
        render_pdf(tmp_html, out_pdf)
        dests = get_page_link_dests(out_pdf, page_index_0based=1)
        expected = cfg["expected_toc_count"]
        print(f"[{slug}:{variant}] pass 1 TOC dests ({len(dests)}/{expected}): {dests}")
        if len(dests) != expected or any(p < 3 for p in dests):
            raise RuntimeError(f"{slug}:{variant}: unexpected TOC destinations on page 2: {dests}")
        toc_pages = {idx + 1: p for idx, p in enumerate(dests)}

        # Pass 2: inject real page numbers and render final PDF
        body_p2, full_p2, subtitle, toc_items = make_html(toc_pages=toc_pages)
        tmp_html.write_text(full_p2, encoding="utf-8", newline="\n")
        render_pdf(tmp_html, out_pdf)

    validate_body(f"{slug}:{variant}", body_p2)
    total_pages = get_pdf_page_count(out_pdf)
    dests_final = get_page_link_dests(out_pdf, page_index_0based=1)
    assert dests_final == dests, f"{slug}:{variant}: TOC page numbers shifted on pass 2 ({dests} -> {dests_final})"
    enhance_pdf_accessibility(
        out_pdf,
        title=cfg["title"],
        subtitle=subtitle,
        version=version,
        toc_items=toc_items,
        dests=dests_final,
    )
    size_kb = out_pdf.stat().st_size / 1024
    print(f"[{slug}:{variant}] DONE -> {out_pdf.name} | {total_pages} pages | {size_kb:.1f} KB | TOC: {toc_pages}")


def main():
    args = sys.argv[1:]
    flags = {a for a in args if a.startswith("--")}
    unknown_flags = flags - {"--color", "--bw", "--easy", "--easy-print"}
    if unknown_flags:
        raise SystemExit(f"Unknown flag(s): {sorted(unknown_flags)}. Allowed: --color, --bw, --easy, --easy-print")
    targets = [a for a in args if not a.startswith("--")] or list(GUIDES.keys())
    unknown = [t for t in targets if t not in GUIDES]
    if unknown:
        raise SystemExit(f"Unknown guide(s): {unknown}. Available: {list(GUIDES.keys())}")
    variants = []
    if "--color" in flags:
        variants.append("color")
    if "--bw" in flags:
        variants.append("bw")
    if "--easy" in flags:
        variants.append("easy")
    if "--easy-print" in flags:
        variants.append("easy-print")
    if not variants:
        variants = ["color", "bw", "easy", "easy-print"]
    for slug in targets:
        for variant in variants:
            build_guide(slug, variant=variant)


if __name__ == "__main__":
    main()
