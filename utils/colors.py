# utils/colors.py
#
# Project-wide color scheme and figure style for NormErosionGerParl.
#
# Usage in a notebook (after sys.path points at the repo root):
#     from utils.colors import apply_style, save_figure, figsize, PERIOD_COLORS, ...
#     apply_style()                      # once per kernel: Latin Modern, thesis sizes, chrome
#     fig, ax = plt.subplots(figsize=figsize("full", 0.55))
#     ...
#     save_figure(fig, "topic_model_coherence_by_k")   # figures/<name>.pdf and .png
#
# NSC type palette: Paul Tol's "muted" qualitative scheme — established in
# academic data visualization, CVD-safe by design, print-friendly.
# Reference: https://personal.sron.nl/~pault/#sec:qualitative
#
# Party palette: German political convention colors (CDU=black, SPD=red, etc.).
# Convention overrides CVD-safety — LABELS ARE MANDATORY on every mark.
# FDP's gold (#C89A00) is a real-world party-convention color, not a style pick —
# it stays fixed regardless of the brand anchors below.
#
# Brand anchors from Anna's global dataviz skill (categorical slots 1 and 4):
#   NAVY  #2a78d6  — government/executive, brand highlight
#   GOLD  #eda100  — general accent

import glob
import warnings
from pathlib import Path

# ── NSC event types (Tol muted) ──────────────────────────────────────────────
# Order matches Paul Tol's recommended sequence for maximum CVD separation.
# Always pair with visible direct labels.

NSC_TYPE_COLORS = {
    # Primary types (by frequency)
    "Beifall":      "#117733",  # green  — applause (positive)
    "Zwischenruf":  "#332288",  # indigo — general interjection (neutral/serious)
    "Zuruf":        "#CC6677",  # rose   — verbal call-out (attention)
    "Heiterkeit":   "#DDCC77",  # sand   — amusement (light/warm)
    "Zustimmung":   "#44AA99",  # teal   — agreement (calm)
    "Unruhe":       "#999933",  # olive  — disorder (murky)
    "Widerspruch":  "#882255",  # wine   — opposition (dark)
    "Ausruf":       "#88CCEE",  # cyan   — exclamation (open)
    # Aliases / compound types → nearest semantic slot
    "Lachen":       "#DDCC77",  # = Heiterkeit slot
    "Gelächter":    "#DDCC77",  # = Heiterkeit slot
    "Gegenruf":     "#882255",  # = Widerspruch slot
    "Unmut":        "#999933",  # = Unruhe slot
    "Wortmeldung":  "#44AA99",  # = Zustimmung/procedural slot
    "Glocke":       "#DDDDDD",  # Tol pale grey — bell/procedure (non-interjection)
    # Non-interjection types (filtered in analysis but kept for completeness)
    "glocke":       "#DDDDDD",
    "Prozedural":   "#DDDDDD",
    "mislabelled":  "#DDDDDD",
    "noise":        "#DDDDDD",
    "unknown":      "#DDDDDD",
}

# Tol muted slot order (use this sequence when building a legend or scale)
NSC_TYPE_ORDER = [
    "Beifall", "Zwischenruf", "Zuruf", "Heiterkeit",
    "Zustimmung", "Unruhe", "Widerspruch", "Ausruf",
]

# ── Party / affiliation colors ────────────────────────────────────────────────
# Convention-based. LABELS MANDATORY — no CVD guarantee as a full set.

AFFILIATION_COLORS = {
    # Institutional (anchor colors)
    "gov":  "#2a78d6",  # Government/executive — brand navy (dataviz skill slot 1)
    "pre":  "#3A3A3A",  # Presiding officer — dark gray
    "ind":  "#808080",  # Independent / fraktionslos
    "oth":  "#B8B8B8",  # Other / unspecified
    # Major parties (StateParl canonical codes)
    "cdu":  "#2A2A2A",  # CDU — near-black (party convention)
    "csu":  "#0076B6",  # CSU — Bavarian blue
    "spd":  "#E3001B",  # SPD — official red
    "grn":  "#46962B",  # GRÜNE — official green
    "fdp":  "#C89A00",  # FDP — official party gold (convention, not style)
    "lin":  "#BE3064",  # LINKE — magenta-red
    "pds":  "#BE3064",  # PDS — same as LINKE (historical predecessor)
    "afd":  "#009DE0",  # AfD — official light blue
    "bsw":  "#6B2E9E",  # BSW — purple
    # Minor parties
    "pir":  "#F35B1C",  # PIRATEN — orange
    "frw":  "#4A8B6F",  # Freie Wähler — teal (official orange conflicts with FDP)
    "ssw":  "#002147",  # SSW — dark navy
    "npd":  "#5C1A1A",  # NPD — very dark maroon
    "bag":  "#808080",  # other minor parties
    "bbr":  "#808080",
    # Canonical party name aliases (long form)
    "CDU":          "#2A2A2A",
    "CSU":          "#0076B6",
    "SPD":          "#E3001B",
    "GRÜNE":        "#46962B",
    "FDP":          "#C89A00",
    "LINKE":        "#BE3064",
    "AfD":          "#009DE0",
    "BSW":          "#6B2E9E",
    "PIRATEN":      "#F35B1C",
    "FW":           "#4A8B6F",
    "SSW":          "#002147",
    "FRAKTIONSLOS": "#808080",
}

# Affiliation display order (for legends)
AFFILIATION_ORDER = [
    "gov", "pre",
    "cdu", "csu", "spd", "grn", "fdp", "lin", "pds", "afd", "bsw",
    "pir", "frw", "ssw", "npd",
    "ind", "oth",
]

# ── Sequential ramp (Blues — Anna's global dataviz skill) ────────────────────
SEQ_BLUES = {
    100: "#cde2fb",
    150: "#b7d3f6",
    200: "#9ec5f4",
    250: "#86b6ef",
    300: "#6da7ec",
    350: "#5598e7",
    400: "#3987e5",
    450: "#2a78d6",
    500: "#256abf",
    550: "#1c5cab",
    600: "#184f95",
    650: "#104281",
    700: "#0d366b",
}

# ── Anchor / brand (dataviz skill categorical slots 1 & 4) ────────────────────
NAVY = "#2a78d6"   # primary — government, headings, key highlights
GOLD = "#eda100"   # secondary — general accent (FDP keeps its own convention gold above)

# ── Chart chrome ──────────────────────────────────────────────────────────────
CHROME = {
    "surface_light":  "#fcfcfb",
    "surface_dark":   "#1a1a19",
    "ink_primary":    "#0b0b0b",
    "ink_secondary":  "#52514e",
    "ink_muted":      "#898781",
    "gridline":       "#e1e0d9",
    "baseline":       "#c3c2b7",
}


def nsc_type_color(nsc_type: str, fallback: str = "#DDDDDD") -> str:
    """Return the hex color for an nsc_type value (or fallback if unknown)."""
    return NSC_TYPE_COLORS.get(nsc_type, fallback)


def affiliation_color(affiliation: str, fallback: str = "#808080") -> str:
    """Return the hex color for an affiliation code (or fallback if unknown)."""
    return AFFILIATION_COLORS.get(affiliation, fallback)


# ═════════════════════════════════════════════════════════════════════════════
# Thesis figures (added 2026-11-14). Everything below is shared by the topic
# model, the TOP change detection and the analysis notebooks, so that appendix
# figures use one font, one set of sizes and one meaning per color.
# ═════════════════════════════════════════════════════════════════════════════

# ── Dimensions ───────────────────────────────────────────────────────────────
# Thesis template: scrreprt 12pt, A4, KOMA typearea; \textwidth = 426.8 pt = 15.0 cm.
# Figures are made at their final size, so font sizes in the PDF are the real ones.
CM = 1 / 2.54
TEXT_WIDTH_CM = 15.0
FIG_FULL = TEXT_WIDTH_CM * CM     # inches
FIG_HALF = 7.2 * CM               # two figures side by side with a 0.6 cm gap


def figsize(width="full", ratio=0.6):
    """(width, height) in inches. width: "full", "half" or a number in cm; ratio = height / width."""
    if width == "full":
        w = FIG_FULL
    elif width == "half":
        w = FIG_HALF
    else:
        w = float(width) * CM
    return (w, w * ratio)


# ── Before / after AfD entry ─────────────────────────────────────────────────
# Same hue, two lightness levels: survives greyscale print and color-vision
# deficiency, and does not borrow a party hue (AfD stays "#009DE0" in party plots).
PERIOD_COLORS = {"pre": SEQ_BLUES[200], "post": SEQ_BLUES[600]}
PERIOD_LABELS = {"pre": "Before AfD entry", "post": "After AfD entry"}

# ── States ───────────────────────────────────────────────────────────────────
# 16 categories get no hue legend. Default: grey lines with direct labels; where
# states must be told apart, order them by AfD entry year on the Blues ramp
# (state_colors), because entry year is the design variable of the thesis.
STATE_NAMES = {
    "bw": "Baden-Württemberg", "by": "Bavaria", "be": "Berlin", "bb": "Brandenburg",
    "hb": "Bremen", "hh": "Hamburg", "he": "Hesse", "mv": "Mecklenburg-Vorpommern",
    "ni": "Lower Saxony", "nw": "North Rhine-Westphalia", "rp": "Rhineland-Palatinate",
    "sl": "Saarland", "sn": "Saxony", "st": "Saxony-Anhalt", "sh": "Schleswig-Holstein",
    "th": "Thuringia",
}


def state_colors(entry_year, fallback=None):
    """Ordinal colors for states by AfD entry year (earliest entry = darkest).

    entry_year: mapping state code -> year, e.g.
        dates = pd.read_csv(f"{DATA_ROOT}/processed/afd_entry_dates.csv", parse_dates=["entry_date"])
        state_colors(dates.set_index("state")["entry_date"].dt.year)
    States without a year get `fallback` (default: CHROME["ink_muted"]).
    """
    fallback = fallback or CHROME["ink_muted"]
    years = sorted(set(int(y) for y in entry_year.values()))
    steps = sorted(SEQ_BLUES)[::-1]                      # 700 (dark) ... 100 (light)
    if len(years) > 1:
        picks = [steps[round(i * (len(steps) - 1) / (len(years) - 1))] for i in range(len(years))]
    else:
        picks = [steps[0]]
    by_year = dict(zip(years, picks))
    out = {s: SEQ_BLUES[by_year[int(y)]] for s, y in entry_year.items()}
    for s in STATE_NAMES:
        out.setdefault(s, fallback)
    return out


# ── Policy areas (broad scheme from Landtag committee names, 22 areas) ───────
# 22 distinct hues are unreadable. Each area belongs to one of five families;
# the family carries the hue (Tol muted), members differ in lightness. In plots
# that show all areas, order bars by AREA_ORDER and label them directly; color
# then marks the family. Keys are the German scheme names used in the saved
# assignment files; English names live in the labels notebook (BROAD_EN).
AREA_FAMILIES = {
    "Institutions and law": [
        "Inneres und Kommunales", "Recht und Justiz", "Verfassung und Parlament",
        "Öffentlicher Dienst", "Europa und Bund",
    ],
    "Economy and finance": ["Finanzen und Haushalt", "Wirtschaft", "Arbeit", "Digitalisierung"],
    "Social policy": [
        "Soziales", "Gesundheit und Pflege", "Familie, Kinder und Jugend",
        "Gleichstellung", "Integration und Migration",
    ],
    "Education and culture": ["Bildung", "Wissenschaft und Forschung", "Kultur und Medien", "Sport"],
    "Environment and infrastructure": [
        "Umwelt, Klima und Energie", "Landwirtschaft und Ernährung",
        "Verbraucherschutz", "Verkehr, Bauen und Wohnen",
    ],
}
AREA_FAMILY_COLORS = {
    "Institutions and law":           "#332288",  # indigo
    "Economy and finance":            "#44AA99",  # teal
    "Social policy":                  "#CC6677",  # rose
    "Education and culture":          "#999933",  # olive
    "Environment and infrastructure": "#117733",  # green
}
AREA_FAMILY_OF = {area: fam for fam, areas in AREA_FAMILIES.items() for area in areas}
AREA_ORDER = [area for areas in AREA_FAMILIES.values() for area in areas]


def shade(hex_color, amount):
    """Mix a color with white (amount > 0) or black (amount < 0). amount in [-1, 1]; 0 returns the color."""
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    target = 255 if amount > 0 else 0
    t = abs(amount)
    mix = [round(c + (target - c) * t) for c in (r, g, b)]
    return "#{:02x}{:02x}{:02x}".format(*mix)


def area_colors():
    """One color per policy area: the family hue, members as shades, in AREA_FAMILIES order.

    Returns a dict area (German name) -> hex. Members of one family must stay
    tellable from each other on white paper and still read as one family.
    """
    out = {}
    for family, areas in AREA_FAMILIES.items():
        base = AREA_FAMILY_COLORS[family]
        # TODO(human): choose the lightness spread for the m = len(areas) members of this family.
        # Fill `amounts` with one value in [-1, 1] per area (same order as `areas`), to be passed
        # to shade(base, amount): negative darkens, positive lightens, 0 keeps the family hue.
        # Points to decide: the darkest step (hues of different families start to merge
        # below about -0.35), the lightest step (above about +0.55 a bar vanishes on white),
        # and whether the first area of each family keeps the pure hue.
        amounts = [0.0] * len(areas)
        out.update({area: shade(base, a) for area, a in zip(areas, amounts)})
    assert len(out) == len(AREA_ORDER), "every area needs a color"
    return out


# ── Topic types, libraries, candidate K ──────────────────────────────────────
# One question for topic types: is it policy content or not. Non-policy types are greys.
TOPIC_TYPE_COLORS = {
    "policy":        NAVY,
    "procedural":    CHROME["ink_secondary"],
    "state":         CHROME["ink_muted"],
    "generic":       CHROME["baseline"],
    "artefact":      "#DDDDDD",
    "mixed-unclear": "#DDDDDD",
}
TOPIC_TYPE_HATCH = {"artefact": "///", "mixed-unclear": "..."}
TOPIC_TYPE_LABELS = {
    "policy": "Policy", "procedural": "Procedure", "state": "State or region",
    "generic": "Generic debate language", "artefact": "Artefact", "mixed-unclear": "Mixed or unclear",
}

LIB_COLORS = {"gensim": NAVY, "sklearn": GOLD}
K_COLORS = {80: NAVY, 60: GOLD}       # final K and the alternative candidate


def k_color(k):
    """Color for a number of topics: the two candidates get the anchors, other K grey."""
    return K_COLORS.get(int(k), CHROME["ink_muted"])


# ── Colormaps ────────────────────────────────────────────────────────────────
def seq_cmap(name="seq_blues"):
    """Sequential colormap from SEQ_BLUES (heatmaps, agreement matrices)."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list(name, [SEQ_BLUES[k] for k in sorted(SEQ_BLUES)])


def div_cmap(name="div_navy_gold"):
    """Diverging colormap NAVY -> light grey -> GOLD (differences, e.g. post minus pre shares)."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list(name, [SEQ_BLUES[600], NAVY, CHROME["gridline"], GOLD, "#a86f00"])


# ── Matplotlib style ─────────────────────────────────────────────────────────
# The thesis is set in Latin Modern (LaTeX's default); TeX Live ships it as OpenType.
LM_GLOB = "/usr/local/texlive/*/texmf-dist/fonts/opentype/public/lm/lmroman10-*.otf"
THESIS_FONT = "Latin Modern Roman"

# Categorical cycle for lines with no semantic palette: anchors first, then Tol muted.
PROP_CYCLE = [NAVY, GOLD, "#117733", "#CC6677", "#332288", "#44AA99", "#999933", "#882255"]


def apply_style(font=THESIS_FONT, base_size=10):
    """Set matplotlib defaults for thesis figures. Call once per kernel, before plotting.

    Latin Modern Roman from TeX Live (falls back to any installed serif with a warning),
    body `base_size` pt, ticks one point smaller, white background, no top or right
    spine, horizontal gridlines only, PDF text kept as text (fonttype 42).
    """
    import matplotlib
    from matplotlib import font_manager
    from cycler import cycler

    files = sorted(glob.glob(LM_GLOB))
    for path in files[-4:]:            # newest TeX Live: regular, bold, italic, bold italic
        font_manager.fontManager.addfont(path)
    installed = {f.name for f in font_manager.fontManager.ttflist}
    if font not in installed:
        warnings.warn(f"{font!r} not found (looked in {LM_GLOB}); using a serif fallback")
    matplotlib.rcParams.update({
        "font.family": "serif",
        "font.serif": [font, "TeX Gyre Termes", "Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "cm",          # Computer Modern math matches Latin Modern
        "font.size": base_size,
        "axes.titlesize": base_size,
        "axes.labelsize": base_size,
        "xtick.labelsize": base_size - 1,
        "ytick.labelsize": base_size - 1,
        "legend.fontsize": base_size - 1,
        "legend.title_fontsize": base_size - 1,
        "legend.frameon": False,
        "axes.titlelocation": "left",
        "axes.titleweight": "normal",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": CHROME["baseline"],
        "axes.linewidth": 0.8,
        "axes.labelcolor": CHROME["ink_primary"],
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "grid.color": CHROME["gridline"],
        "grid.linewidth": 0.6,
        "xtick.color": CHROME["ink_secondary"],
        "ytick.color": CHROME["ink_secondary"],
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "axes.prop_cycle": cycler(color=PROP_CYCLE),
        "lines.linewidth": 1.4,
        "lines.markersize": 4,
        "patch.linewidth": 0.5,
        "hatch.linewidth": 0.5,
        "figure.figsize": figsize("full", 0.6),
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "figure.dpi": 110,                 # screen
        "savefig.dpi": 300,                # PNG export
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


# ── Saving ───────────────────────────────────────────────────────────────────
FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"   # organization rule 4: plots go to figures/


def save_figure(fig, name, formats=("pdf", "png"), directory=None):
    """Write figures/<name>.<ext> for each format (PDF for the thesis, PNG for notes and slides).

    `name`: snake_case, carries the main parameters (organization rule 8), no extension,
    e.g. "topic_model_coherence_by_k_sample20". Returns the written paths.
    """
    directory = Path(directory) if directory else FIGURES_DIR
    directory.mkdir(parents=True, exist_ok=True)
    paths = []
    for ext in formats:
        path = directory / f"{name}.{ext}"
        fig.savefig(path)
        paths.append(path)
    return paths
