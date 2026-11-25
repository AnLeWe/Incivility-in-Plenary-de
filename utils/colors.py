# utils/colors.py
#
# Project-wide color scheme and figure style for NormErosionGerParl.
#
# Usage in a notebook (after sys.path points at the repo root):
#     from utils.colors import apply_style, save_figure, figsize, PERIOD_COLORS, ...
#     apply_style()                      # once per kernel: Latin Modern, thesis sizes, chrome
#     fig, ax = plt.subplots(figsize=figsize("full", 0.55))
#     ...
#     save_figure(fig, "topic_model_coherence_by_k", title="Topic coherence by number of topics")
#     # -> figures/<name>.pdf and .png, title in a 0.8 cm band on top (cut off in the thesis)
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
# Anchors, blue ramp and greys: personal brand, blue family (the brand's
# default for analytical work):
#   PRIMARY    #5A88D4  cornflower      first series, highlights
#   SECONDARY  #1E3755  deep navy       second series (same hue, darker: greyscale-safe)
#   ACCENT     #B07888  Altrosa         reference marks only (AfD entry line, thresholds),
#                                        not a data category: it is close to Tol rose
#   gov        #124180  steel blue      government benches in party plots
#   ramp       sky blue #B0D2F5 -> cornflower -> deep navy, interpolated in OKLab
#   greys      dark warm #2A1F1A (text) mixed with white via shade()
# Pair distances to Tol muted checked in OKLab Delta E (normal vision and simulated
# colour blindness).
# Thesis figures use a white background; the brand's cream is for slides and web.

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
    "gov":  "#124180",  # Government/executive: brand steel blue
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

# ── Sequential ramp (brand blue family) ──────────────────────────────────────
# OKLab interpolation: 100 = sky blue #B0D2F5, 450 = cornflower #5A88D4, 700 = deep navy
# #1E3755. Lightness falls monotonically (0.85 at 100 to 0.33 at 700).
SEQ_BLUES = {
    100: "#b0d2f5",
    150: "#a3c7f1",
    200: "#97bdec",
    250: "#8ab2e7",
    300: "#7ea8e3",
    350: "#729dde",
    400: "#6693d9",
    450: "#5a88d4",
    500: "#4d77b9",
    550: "#41669f",
    600: "#355685",
    650: "#29466d",
    700: "#1e3755",
}

# ── Anchors (brand) ──────────────────────────────────────────────────────────
PRIMARY = "#5A88D4"     # cornflower: first series, highlights
SECONDARY = "#1E3755"   # deep navy: second series in two-way comparisons
ACCENT = "#B07888"      # Altrosa: reference marks only, not a data category (close to Tol rose)
# Old names, kept so existing notebooks run. New code uses PRIMARY / SECONDARY / ACCENT.
NAVY = PRIMARY
GOLD = SECONDARY

# ── Chart chrome ──────────────────────────────────────────────────────────────
# Greys = brand dark warm #2A1F1A mixed with white (shade 0.3 / 0.5 / 0.7 / 0.85).
# Contrast on white: ink_primary 16.0, ink_secondary 6.0, ink_muted 3.2.
CHROME = {
    "surface_light":  "#ffffff",   # thesis figures are white
    "surface_dark":   "#2a1f1a",
    "ink_primary":    "#2a1f1a",   # brand dark warm
    "ink_secondary":  "#6a625f",
    "ink_muted":      "#948f8c",
    "gridline":       "#dfdddd",
    "baseline":       "#bfbcba",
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
# Thesis: scrreprt 11pt, A4, themeKonstanz.sty sets geometry with 3 cm side margins, so
# \textwidth = 426.8 pt = 15.0 cm (thesis-latex/main.log). Body font Computer Modern 10.95 pt;
# Latin Modern (below) is its digitized version. Figure text 10 pt = caption size (\small).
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
        # Even steps from darkest (-0.35: families merge below) to lightest (+0.55: a bar fades
        # on white). The widest spread gives the largest distances, within and across families
        # (OKLab dE adjacent members >= 6.3, nearest pair of two families 4.1: light teal vs
        # light green). Both are below 15, so color marks the family; labels name the area.
        darkest, lightest, m = -0.35, 0.55, len(areas)
        amounts = [darkest + (lightest - darkest) * i / max(m - 1, 1) for i in range(m)]
        out.update({area: shade(base, a) for area, a in zip(areas, amounts)})
    assert len(out) == len(AREA_ORDER), "every area needs a color"
    return out


# ── Topic types, libraries, candidate K ──────────────────────────────────────
# One question for topic types: is it policy content or not. Non-policy types are greys.
TOPIC_TYPE_COLORS = {
    "policy":        PRIMARY,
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

LIB_COLORS = {"gensim": PRIMARY, "sklearn": SECONDARY}
K_COLORS = {80: PRIMARY, 60: SECONDARY}       # final K and the alternative candidate


def k_color(k):
    """Color for a number of topics: the two candidates get the anchors, other K grey."""
    return K_COLORS.get(int(k), CHROME["ink_muted"])


# ── Colormaps ────────────────────────────────────────────────────────────────
def seq_cmap(name="seq_blues"):
    """Sequential colormap from SEQ_BLUES (heatmaps, agreement matrices)."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list(name, [SEQ_BLUES[k] for k in sorted(SEQ_BLUES)])


def div_cmap(name="div_navy_burgundy"):
    """Diverging colormap deep navy -> cornflower -> light grey -> Altrosa -> mid burgundy
    (differences, e.g. post minus pre shares). Both poles are brand colors."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list(name, [SEQ_BLUES[700], PRIMARY, CHROME["gridline"], ACCENT, "#7D2538"])


# ── Matplotlib style ─────────────────────────────────────────────────────────
# The thesis is set in Latin Modern (LaTeX's default); TeX Live ships it as OpenType.
LM_GLOB = "/usr/local/texlive/*/texmf-dist/fonts/opentype/public/lm/lmroman10-*.otf"
THESIS_FONT = "Latin Modern Roman"

# Categorical cycle for lines with no semantic palette: the two blue anchors, then three
# Tol muted hues (rose, green, olive). Kept short on purpose: more than five lines in one
# plot -> small multiples or grey + highlight. Tol indigo and wine are left out (too close
# to deep navy), teal too (too close to rose and olive under CVD).
PROP_CYCLE = [PRIMARY, SECONDARY, "#CC6677", "#117733", "#999933"]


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
        "savefig.bbox": "standard",        # save the full page: sizes stay exact (title band, \textwidth)
        "savefig.pad_inches": 0.02,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


# ── Saving ───────────────────────────────────────────────────────────────────
FIGURES_DIR = Path(__file__).resolve().parent.parent / "figures"


# Height of the title band on top of every saved figure. The thesis cuts it off with one
# fixed trim: \thesisfig in thesis-latex/main.tex uses the same 0.8cm. Change both or neither.
TITLE_BAND_CM = 0.8
# Empty margin beyond the outermost ticks, as a share of the axis range (both ends).
AXIS_BUFFER = 0.03


def _visible_texts(fig):
    """All non-empty visible text on the figure (titles, labels, tick labels, legends, annotations)."""
    from matplotlib.text import Text
    fig.canvas.draw()   # tick labels exist only after a draw
    return [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]


def _check_labels(fig):
    """Raise if any visible text contains "_": variable names do not belong in thesis figures."""
    bad = sorted({t.get_text() for t in _visible_texts(fig) if "_" in t.get_text()})
    if bad:
        raise ValueError(f"Text with underscores (variable names?) in the figure: {bad}. Use English words.")


def _check_tick_overlap(fig):
    """Raise if neighbouring tick labels on one axis overlap.

    Horizontal labels: their boxes must not overlap along the axis. Tilted labels are parallel
    strips, one text line high: they overlap when the distance between neighbouring ticks,
    measured across the strips (tick gap x sin(angle)), is less than the font size.
    """
    import math
    problems = []
    for ax in fig.axes:
        for which, axis in (("x", ax.xaxis), ("y", ax.yaxis)):
            labels = [t for t in axis.get_ticklabels() if t.get_visible() and t.get_text().strip()]
            i = 0 if which == "x" else 1
            labels.sort(key=lambda t: t.get_transform().transform(t.get_position())[i])   # by tick
            for a, b in zip(labels, labels[1:]):
                angle = math.radians(a.get_rotation() % 180)
                if which == "x" and math.sin(angle) > 0.01:
                    gap = abs(a.get_transform().transform(a.get_position())[0]
                              - b.get_transform().transform(b.get_position())[0])
                    clash = gap * math.sin(angle) < a.get_fontsize() * fig.dpi / 72
                else:
                    ea, eb = a.get_window_extent(), b.get_window_extent()
                    clash = (eb.x0 < ea.x1) if which == "x" else (eb.y0 < ea.y1)
                if clash:
                    problems.append(f"{a.get_text()!r} and {b.get_text()!r}")
    if problems:
        raise ValueError(f"Tick labels overlap: {', '.join(problems)}. "
                         "Use fewer ticks, shorter labels, or a wider figure.")


def _is_categorical(axis):
    """True for axes whose ticks are categories: string data, or ticks set with labels
    (ax.set_yticks(positions, labels) gives a FixedLocator with a FuncFormatter or FixedFormatter)."""
    from matplotlib.category import StrCategoryConverter
    from matplotlib.ticker import FixedFormatter, FixedLocator, FuncFormatter
    get_conv = getattr(axis, "get_converter", None)
    conv = get_conv() if get_conv else axis.converter
    labelled = (isinstance(axis.get_major_locator(), FixedLocator)
                and isinstance(axis.get_major_formatter(), (FixedFormatter, FuncFormatter)))
    return isinstance(conv, StrCategoryConverter) or labelled


def _trim_axis(ax, which):
    """Ticks enclose the data, AXIS_BUFFER beyond them, spine from first to last tick.

    Skipped for category axes (spine keeps full length) and axes with images. No buffer on a
    side where the data ends on a sticky edge (bars at 0). Limits set by hand are kept; then only
    the spine is cut to the outermost ticks inside them.
    """
    import numpy as np
    import matplotlib.dates as mdates
    axis = ax.xaxis if which == "x" else ax.yaxis
    spines = ("bottom", "top") if which == "x" else ("left", "right")
    if ax.images or _is_categorical(axis):
        return
    lo_data, hi_data = ax.dataLim.intervalx if which == "x" else ax.dataLim.intervaly
    if not (np.isfinite(lo_data) and np.isfinite(hi_data)) or lo_data == hi_data:
        return
    log = axis.get_scale() == "log"
    locator = axis.get_major_locator()
    autoscale = ax.get_autoscalex_on() if which == "x" else ax.get_autoscaley_on()

    if autoscale:
        if log:   # whole decades: the log locator may skip decades on wide ranges
            ticks = 10.0 ** np.arange(np.floor(np.log10(lo_data)), np.ceil(np.log10(hi_data)) + 1)
        elif isinstance(locator, mdates.DateLocator):
            ticks = locator.tick_values(mdates.num2date(lo_data), mdates.num2date(hi_data))
        else:
            ticks = locator.tick_values(lo_data, hi_data)
        ticks = np.asarray(ticks, dtype=float)
        below, above = ticks[ticks <= lo_data], ticks[ticks >= hi_data]
        lo_tick = below.max() if below.size else lo_data
        hi_tick = above.min() if above.size else hi_data
        sticky = {s for a in ax.get_children() for s in (a.sticky_edges.x if which == "x" else a.sticky_edges.y)}
        if log:
            span = np.log10(hi_tick) - np.log10(lo_tick)
            lo = lo_tick if lo_tick in sticky else lo_tick / 10 ** (AXIS_BUFFER * span)
            hi = hi_tick if hi_tick in sticky else hi_tick * 10 ** (AXIS_BUFFER * span)
        else:
            span = hi_tick - lo_tick
            lo = lo_tick if lo_tick in sticky else lo_tick - AXIS_BUFFER * span
            hi = hi_tick if hi_tick in sticky else hi_tick + AXIS_BUFFER * span
        keep = ticks[(ticks >= lo_tick) & (ticks <= hi_tick)]
        (ax.set_xlim if which == "x" else ax.set_ylim)(lo, hi)
        (ax.set_xticks if which == "x" else ax.set_yticks)(keep)   # freeze: same ticks as computed
        if isinstance(locator, mdates.DateLocator):   # fixed ticks lose the auto format: "2010", not "2010-01-01"
            axis.set_major_formatter(mdates.ConciseDateFormatter(locator))
        bounds = (lo_tick, hi_tick)
    else:
        lo, hi = sorted(ax.get_xlim() if which == "x" else ax.get_ylim())
        inside = [t for t in (ax.get_xticks() if which == "x" else ax.get_yticks()) if lo <= t <= hi]
        if len(inside) < 2:
            return
        bounds = (min(inside), max(inside))
    for s in spines:
        ax.spines[s].set_bounds(*bounds)


TICK_ROTATION = 45   # degrees, for dates and category names (states) on the x axis


def _tilt_x_labels(ax):
    """Dates and category names on the x axis at TICK_ROTATION, right end at the tick."""
    import matplotlib.dates as mdates
    date = isinstance(ax.xaxis.get_major_formatter(),
                      (mdates.AutoDateFormatter, mdates.ConciseDateFormatter, mdates.DateFormatter))
    if date or _is_categorical(ax.xaxis):   # tick_params holds for ticks created later, too
        ax.tick_params(axis="x", labelrotation=TICK_ROTATION, labelrotation_mode="xtick")


def _add_title_band(fig, title):
    """Make the figure TITLE_BAND_CM taller and put `title` in that band, left-aligned, one line.

    The plot area keeps the size given to plt.subplots(figsize=...), so after the thesis trims
    the band the figure is exactly the requested size.
    """
    if "\n" in title:
        raise ValueError("The title must be one line: the thesis trims a band of fixed height.")
    if getattr(fig, "_thesis_title", None) is not None:   # saved before: replace the title only
        fig._thesis_title.set_text(title)
    else:
        w, h = fig.get_size_inches()
        band = TITLE_BAND_CM * CM
        fig.set_size_inches(w, h + band)
        fig.set_layout_engine("constrained")
        fig.get_layout_engine().set(rect=(0, 0, 1, h / (h + band)))
        fig._thesis_title = fig.text(0.0, 1 - (band / 2) / (h + band), title, ha="left", va="center")
    fig.canvas.draw()
    if fig._thesis_title.get_window_extent().width > fig.bbox.width:
        raise ValueError(f"The title is wider than the figure, shorten it: {title!r}")
    # The band holds the title only, so the thesis cut removes nothing else. Constrained layout
    # makes room for a y label's width, not its length: a label longer than the axes sticks out.
    band_bottom = fig.bbox.height - TITLE_BAND_CM * CM * fig.dpi
    intruders = [(t.get_text(), (t.get_window_extent().y1 - band_bottom) / fig.dpi / CM)
                 for t in _visible_texts(fig) if t is not fig._thesis_title]
    intruders = [f"{text!r} by {cm:.2f} cm" for text, cm in intruders if cm > 0.01]
    if intruders:
        raise ValueError(f"Text reaches into the title band: {', '.join(intruders)}. "
                         "Shorten it, break it onto two lines, or make the figure taller.")


def save_figure(fig, name, title, formats=("pdf", "png"), directory=None):
    """Write figures/<name>.<ext> for each format (PDF for the thesis, PNG for notes and slides).

    `name`: snake_case, carries the main parameters, no extension,
    e.g. "topic_model_coherence_by_k_sample20".
    `title`: one line of English words, shown in a TITLE_BAND_CM band on top. The thesis cuts the
    band off (\\thesisfig in main.tex) and uses its own caption.
    Before saving: numeric axes are trimmed (ticks enclose the data, AXIS_BUFFER beyond them,
    spines from first to last tick), dates and category names on the x axis are tilted by
    TICK_ROTATION, and an error is raised for text with "_", text inside the title band,
    and overlapping tick labels.
    The full page is saved (no tight cropping), so the saved size is figsize + the title band.
    Returns the written paths.
    """
    for ax in fig.axes:
        if getattr(ax, "_colorbar", None) is None:
            _trim_axis(ax, "x")
            _trim_axis(ax, "y")
            _tilt_x_labels(ax)
    _add_title_band(fig, title)
    _check_labels(fig)
    _check_tick_overlap(fig)
    directory = Path(directory) if directory else FIGURES_DIR
    directory.mkdir(parents=True, exist_ok=True)
    paths = []
    for ext in formats:
        path = directory / f"{name}.{ext}"
        fig.savefig(path, bbox_inches=None)
        paths.append(path)
    return paths
