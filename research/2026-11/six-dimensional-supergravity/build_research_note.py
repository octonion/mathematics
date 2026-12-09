#!/usr/bin/env python3
"""Build the research note using ReportLab and vector MathText glyphs.

The arithmetic checkers in this directory need only Python's standard library.
Regenerating this PDF additionally requires reportlab and matplotlib.
"""
from pathlib import Path
import hashlib
import io
import re

import matplotlib
matplotlib.use("Agg")
from matplotlib import mathtext, font_manager
from matplotlib.font_manager import FontProperties
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Flowable, KeepTogether,
)

ROOT = Path(__file__).resolve().parent
PDF = ROOT / "sugra_research_note.pdf"
FONTDIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
for name, filename in [
    ("Body", "STIXGeneral.ttf"), ("BodyBold", "STIXGeneralBol.ttf"),
    ("BodyItalic", "STIXGeneralItalic.ttf"),
    ("Sans", "DejaVuSans.ttf"), ("SansBold", "DejaVuSans-Bold.ttf"),
    ("Mono", "DejaVuSansMono.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, str(FONTDIR / filename)))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="BodyBold", italic="BodyItalic")
matplotlib.rcParams["mathtext.fontset"] = "stix"
PARSER = mathtext.MathTextParser("path")
BLUE = colors.HexColor("#183b56")
INK = colors.HexColor("#18212b")
GRAY = colors.HexColor("#566475")
PALE = colors.HexColor("#edf3f8")
RULE = colors.HexColor("#c9d6e2")
STYLES = {
    "body": ParagraphStyle("body", fontName="Body", fontSize=10.8, leading=14.3,
                           textColor=INK, spaceAfter=7),
    "small": ParagraphStyle("small", fontName="Body", fontSize=9.1, leading=11.8,
                            textColor=GRAY, spaceAfter=6),
    "title": ParagraphStyle("title", fontName="SansBold", fontSize=22, leading=27,
                            textColor=BLUE, spaceAfter=13),
    "h1": ParagraphStyle("h1", fontName="SansBold", fontSize=16, leading=20,
                         textColor=BLUE, spaceAfter=12),
    "h2": ParagraphStyle("h2", fontName="SansBold", fontSize=11, leading=15,
                         textColor=BLUE, spaceBefore=7, spaceAfter=6),
    "label": ParagraphStyle("label", fontName="Sans", fontSize=9, leading=12,
                            textColor=GRAY, spaceAfter=7),
    "table": ParagraphStyle("table", fontName="Body", fontSize=9.7, leading=12.2,
                            textColor=INK),
    "th": ParagraphStyle("th", fontName="SansBold", fontSize=8.4, leading=11,
                         textColor=colors.white),
    "code": ParagraphStyle("code", fontName="Mono", fontSize=8.3, leading=11,
                           textColor=INK, spaceAfter=6),
}
STORY = []


class Math(Flowable):
    """Draw MathText's actual vector glyphs directly into ReportLab."""
    def __init__(self, expression, size=12.1, gap=8):
        super().__init__()
        expression = re.sub(r"\\frac([0-9])([0-9])", r"\\frac{\1}{\2}", expression)
        expression = expression.replace(r"\boxed", "")
        expression = expression.replace(r"\mathsf T", r"\mathsf{T}")
        expression = expression.replace(r"\pmod{1}", r"\quad(\mathrm{mod}\ 1)")
        self.parsed = PARSER.parse("$" + expression + "$", dpi=72,
                                   prop=FontProperties(size=size))
        self.gap = gap
        self.scale = 1.0
        self.spaceBefore = 1
        self.spaceAfter = 4

    def wrap(self, available_width, available_height):
        self.scale = min(1.0, available_width / max(self.parsed.width, 1))
        self.width = available_width
        self.height = self.parsed.height * self.scale + self.gap
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.translate((self.width - self.parsed.width * self.scale) / 2, self.gap / 2)
        c.scale(self.scale, self.scale)
        c.setFillColor(INK)
        for font, size, charcode, x, y in self.parsed.glyphs:
            path = str(font.fname)
            name = "M" + hashlib.sha1(path.encode()).hexdigest()[:12]
            if name not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont(name, path))
            c.setFont(name, size)
            c.drawString(x, y + self.parsed.depth, chr(charcode))
        for x, y, width, height in self.parsed.rects:
            c.rect(x, y + self.parsed.depth, width, height, fill=1, stroke=0)
        c.restoreState()


def para(text, style="body"):
    text = normalize_subscripts(text)
    STORY.append(Paragraph(text, STYLES[style]))


def eq(text, size=12.1):
    STORY.append(Math(text, size=size))


def heading(text, level=1):
    para(text, "h1" if level == 1 else "h2")


def normalize_subscripts(text):
    translation = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
    return re.sub("[₀₁₂₃₄₅₆₇₈₉]+", lambda m: "<sub>" + m.group().translate(translation) + "</sub>", text)


def table(rows, widths):
    data = [[Paragraph(normalize_subscripts(str(cell)), STYLES["th" if i == 0 else "table"])
             for cell in row] for i, row in enumerate(rows)]
    t = Table(data, colWidths=widths, hAlign="LEFT", repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PALE]),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, RULE),
    ]))
    STORY.append(t)
    STORY.append(Spacer(1, 9))


def newpage():
    STORY.append(PageBreak())


def footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setStrokeColor(RULE)
    canvas.line(46, 41, w - 46, 41)
    canvas.setFont("Sans", 7.6)
    canvas.setFillColor(GRAY)
    canvas.drawString(46, 28, "6d supergravity | exact certificates and stated physical assumptions")
    canvas.drawRightString(w - 46, 28, str(doc.page))
    canvas.restoreState()


# PAGE 1
para("RESEARCH NOTE  /  26 NOVEMBER 2026", "label")
para("Exact certificates for<br/>six-dimensional supergravity", "title")
para("Continuation of the investigation of arXiv:2507.20949", "label")
para("<b>Main outcome.</b> There is a short, coordinate-independent exclusion certificate for the pure E<sub>8</sub> × E<sub>8</sub> spectrum with 26 tensor multiplets, conditional on the classified BPS-cone and gravitational-effectivity assumptions. A stronger cone argument gives a family of bounds for disjoint exceptional gauge factors. Separately, an exact lattice theorem identifies the sharp H-charge threshold of the repeated eleven-dimensional embedding.")
table([
    ["Result", "Status and scope"],
    ["E<sub>8</sub><super>2</super>, T = 26 excluded",
     "Exact linear contradiction under the stated BPS-generator and gravitational-effectivity inputs. A corollary/application of existing nef and Zariski ideas; priority is not claimed."],
    ["Mixed exceptional tensor bound",
     "Exact conditional theorem using the full BPS cone and the black-string inclusion; no charged hypermultiplets."],
    ["H-charge feasibility iff ℓ ≥ 134",
     "Unconditional arithmetic theorem for the explicit repeated embedding. It does not certify a populated BPS state or a full tensor cone."],
    ["Global-anomaly audit",
     "A printed arithmetic inconsistency and a refinement-descent obstruction are exact. Their physical implications require the lattice-valued anomaly framework."],
], [155, 348])
heading("What is, and is not, a new contribution", 2)
para("Kim-Xu [4] already develops the lattice Zariski framework in 2026. In particular, its method readily implies the E<sub>8</sub><super>2</super> tensor bound once the pure-gauge data are inserted. The credible contribution is a reusable certificate formulation, the mixed exceptional inequalities, and exact lattice cuts with explicit scope. A complete priority review and expert scrutiny are still needed before calling any of these a publication result.")
para("The supplied programs verify arithmetic and exhibit witnesses. They do not prove completeness of a physical BPS spectrum. No commercial-solver benchmark or remote computation on the user's Ryzen 5950X was performed.")
heading("Conventions", 2)
eq(r"x\cdot y=x^0y^0-\sum_{a=1}^{T}x^ay^a,\qquad b_0^2=9-T.")
para("K denotes the closed real cone of populated BPS string charges. Its dual uses the Lorentzian pairing: K* consists of vectors pairing nonnegatively with K. C<sub>+</sub> is the future causal cone. Local anomaly cancellation, gravitational effectivity, full-cone consistency, and ultraviolet completion are distinct requirements.")

# PAGE 2
newpage()
heading("1. An integer certificate for E₈² at T = 26")
para("Take no charged hypermultiplets and gauge algebra E<sub>8</sub> × E<sub>8</sub>. The anomaly pairings are")
eq(r"b_i^2=-12,\quad b_0\cdot b_i=-10,\quad b_1\cdot b_2=0,\quad b_0^2=9-T.")
para("The local gravitational anomaly allows T = 26 with H<sub>0</sub> = 15. Define the integer functional")
eq(r"L=6b_0-5(b_1+b_2).", size=15)
para("Assume the complete boundary-generator catalog and the usual current algebras. An E-string has current budget 8 and M-strings have only an SU(2) flavor algebra available for gauging. For E<sub>8</sub>,")
eq(r"c(k)=\frac{248k}{k+30},\qquad c(1)=8,\quad c(2)=\frac{31}{2},\quad c(3)=\frac{248}{11}.")
para("Thus an E-string meets at most one E<sub>8</sub> factor, at level one; an M-string meets neither. Including the two critical null possibilities gives the complete audit below. Here B = b<sub>1</sub> + b<sub>2</sub>.")
table([
    ["Generator C", "Restriction", "L · C"],
    ["Gauge instanton b<sub>i</sub>", "Anomaly pairings", "0"],
    ["E-string", "b<sub>0</sub>C = 1; BC ≤ 1", "6 − 5BC ≥ 1"],
    ["M-string", "b<sub>0</sub>C = BC = 0", "0"],
    ["H-type null", "b<sub>0</sub>C = 2; BC ≤ 2", "12 − 5BC ≥ 2"],
    ["Type-II null", "b<sub>0</sub>C = BC = 0", "0"],
], [135, 205, 163])
para("The H-type row follows because total E<sub>8</sub> level at least three costs more than 20: the minimal possibilities are a level-three current, levels two plus one, or three level-one currents. The type-II budget is too small for E<sub>8</sub>. At T = 26 the cited generator classification already reduces to the first three rows.")
para("Therefore L is nonnegative on K. If a positive multiple of b<sub>0</sub> is a populated BPS charge, then b<sub>0</sub> belongs to K and L·b<sub>0</sub> must be nonnegative. Instead,")
eq(r"L\cdot b_0=6(9-26)-5(-20)=-2<0.", size=14)
para("This is the contradiction. It uses neither a special lattice basis nor a numerical cutoff. The gravitational-effectivity input is the one used in the lattice Zariski construction [4]; it is stronger than local anomaly cancellation. The T = 26 question appears explicitly in [2, §4.4].")
heading("Relation to the canonical residual class", 2)
eq(r"P=\frac{L}{6}=b_0-\frac56(b_1+b_2),\qquad P^2=P\cdot b_0=9-T+\frac{50}{3}.")
para("Hence T ≤ floor(77/3) = 25. The known T = 25 realization cited in [2] has H<sub>0</sub> = 44. The argument supplies a necessary upper bound; it does not classify all theories below it.")

# PAGE 3
newpage()
heading("2. A stronger mixed exceptional bound")
para("Consider disjoint factors with no charged hypermultiplets,")
eq(r"G=E_8^{n_8}\times E_7^{n_7}\times E_6^{n_6}\times F_4^{n_F}.")
para("For each factor write b<sub>i</sub><super>2</super> = −m<sub>i</sub> and b<sub>0</sub>b<sub>i</sub> = 2 − m<sub>i</sub>. The relevant constants are")
table([
    ["Group", "m", "c(1)", "c(2)", "m − 4"],
    ["E₈", "12", "8", "31/2", "8"],
    ["E₇", "8", "7", "133/10", "4"],
    ["E₆", "6", "6", "78/7", "2"],
    ["F₄", "5", "26/5", "104/11", "1"],
], [120, 70, 100, 113, 100])
para("Every level-one cost exceeds 4 and every level-two cost exceeds 8. Consequently each E-string can meet at most one factor in this list, at level one. M-strings meet none. For T &gt; 1, [3] excludes independent H-type null generators; the type-II exception has b<sub>0</sub> = 0 and is incompatible with these pairings. Thus")
eq(r"q=b_0-\sum_i b_i,\qquad q\cdot b_i=2,\quad q\cdot E\geq0,\quad q\cdot M=0.")
para("This shows q belongs to K*. The bound is trivial for T ≤ 1. To control q<super>2</super>, use the additional black-string input that the timelike part of K* ∩ C<sub>+</sub> lies in K and is nonempty [2, §2.4].")
heading("Cone lemma", 2)
para("Suppose q ∈ K* were spacelike. Choose allowed future-timelike J. Then qJ ≥ 0 and x(t) = J + tq remains in K*. At t* = −qJ/q<super>2</super>,")
eq(r"q\cdot x(t_*)=0,\qquad x(t_*)^2=J^2-\frac{(q\cdot J)^2}{q^2}>0.")
para("Just beyond t*, x(t) remains future timelike but qx(t) &lt; 0. The black-string input puts x(t) in K, contradicting q ∈ K*. Therefore every dual vector has nonnegative norm.")
eq(r"0\leq q^2=9-T+8n_8+4n_7+2n_6+n_F.", size=13.5)
eq(r"\boxed{T\leq9+8n_8+4n_7+2n_6+n_F}", size=14)
eq(r"\boxed{H_0\geq12+16n_8+17n_7+20n_6+23n_F}", size=12.8)
para("The second inequality follows by substituting the first into H<sub>0</sub> = 273 + V − 29T. Positive-norm BPS charges are allowed as non-extremal combinations. The proof requires coverage of the actual cone generators, rather than population of every numerical charge candidate.")

# PAGE 4
newpage()
heading("3. Consequences and optimization structure")
heading("A constraint beyond the single-string central-charge budget", 2)
para("For T &gt; 1 in the sector above, any populated H-string f satisfies")
eq(r"0\leq q\cdot f=2-\sum_i f\cdot b_i,\qquad \sum_i f\cdot b_i\leq2.", size=13)
para("This is stronger than the bare current-budget test for smaller exceptional algebras. Three level-one F<sub>4</sub> currents cost 78/5 = 15.6, below even a 16-unit budget, but would give qf = −1. The full-cone assumptions exclude this pattern. Factors orthogonal to f are not counted by this inequality.")
heading("Linear search for an effectivity certificate", 2)
para("Let G<sub>ij</sub> = b<sub>i</sub>b<sub>j</sub> and u<sub>i</sub> = b<sub>0</sub>b<sub>i</sub>. Search for coefficients a and the residual vector P(a) = b<sub>0</sub> − Σa<sub>i</sub>b<sub>i</sub>. A sufficient catalog of generator inequalities is")
eq(r"u-Ga\geq0,\qquad a\cdot k\leq1\ (E\mathrm{-patterns}),\qquad a\cdot m\leq0\ (M\mathrm{-patterns}).")
para("Add null-generator rows when they can occur. Minimize")
eq(r"P(a)\cdot b_0=(9-T)-a\cdot u.")
para("A negative optimum gives a separating functional against gravitational effectivity. Rational reconstruction and exact verification of every catalog row turn the numerical output into a mathematical certificate. For pure E<sub>8</sub>, the constraints are 5/6 ≤ a<sub>i</sub> ≤ 1; the linear objective selects 5/6 and reproduces L above.")
para("For the stronger norm test, minimize P(a)<super>2</super> = 9 − T − 2a·u + a<super>T</super>Ga over the same valid region. When G is negative definite this is concave minimization. It needs a global method or certified vertex enumeration; an ordinary convex optimizer is not a global certificate for that task.")
heading("Why the G₂–SU(2) block needs completion data", 2)
para("A universal gauge-only ansatz with coefficients x on G<sub>2</sub> and y on SU(2) faces the following necessary rows:")
eq(r"3x-y\geq1,\qquad 2y-x\geq0,\qquad y\leq0.")
para("The last row covers an allowed M-string coupled to SU(2). The rows are inconsistent: x ≤ 2y implies 3x − y ≤ 5y ≤ 0. Thus a gauge-only functional cannot handle all such local patterns. The model must include ungauged M-string completion charges, or use justified LST templates that constrain those patterns. This is a concrete modeling obstruction, not a failure of numerical solver strength.")
para("For SU(2) and G<sub>2</sub>, the current central charge tends to a finite limit below 20 as the level grows. A 20-unit budget alone therefore does not supply a finite level cutoff. Proven intersection bounds or a separate analytic argument are required.")

# PAGE 5
newpage()
heading("4. Exact H-charge threshold for the repeated block")
para("The previous embedding uses ℓ disjoint spatial copies of the following six-by-eleven matrix B in the odd unimodular lattice I<sub>1,11ℓ</sub>. The row order is E<sub>8</sub>, F<sub>4</sub>, G<sub>2</sub>, SU(2), G<sub>2</sub>, SU(2). All gauge vectors have temporal component zero, and b<sub>0</sub> = (3; 1<super>11ℓ</super>).")
matrix = [
    [2,1,1,1,1,1,1,1,1,0,0],[-1,1,1,0,0,0,0,0,0,1,1],
    [0,-1,0,1,0,0,0,0,0,1,0],[0,0,0,-1,0,1,0,0,0,0,0],
    [0,0,-1,0,1,0,0,0,0,0,1],[0,0,0,0,-1,0,1,0,0,0,0],
]
mt = Table([[str(v) for v in row] for row in matrix], colWidths=[29]*11,
           hAlign="CENTER")
mt.setStyle(TableStyle([("FONTNAME",(0,0),(-1,-1),"Mono"),
                       ("FONTSIZE",(0,0),(-1,-1),9),
                       ("ALIGN",(0,0),(-1,-1),"CENTER"),
                       ("BACKGROUND",(0,0),(-1,-1),PALE),
                       ("TOPPADDING",(0,0),(-1,-1),4),
                       ("BOTTOMPADDING",(0,0),(-1,-1),4)]))
STORY.append(mt)
STORY.append(Spacer(1, 9))
para("<b>Theorem.</b> An integral future-null charge f with b<sub>0</sub>f = 2 and nonnegative gauge levels exists for this embedding if and only if ℓ ≥ 134. For every such ℓ, a primitive witness exists with every gauge level zero. This concerns lattice charges only.")
heading("Projection and integer minimum", 2)
eq(r"A=BB^{\mathsf T},\quad a=A^{-1}B\mathbf{1}=(5/6,3/5,2/5,1/5,2/5,1/5)^{\mathsf T}.", size=11.5)
eq(r"z=\mathbf{1}-B^{\mathsf T}a,\qquad Bz=0,\qquad z^2=1/15.")
para("For one spatial block y put s = Σy and k = −By ≥ 0. Orthogonal projection gives")
eq(r"\|y\|^2=k^{\mathsf T}A^{-1}k+15(s+a^{\mathsf T}k)^2+|r_y\|^2,", size=12)
eq(r"r_y=y+B^{\mathsf T}A^{-1}k-15(s+a^{\mathsf T}k)z.", size=11.8)
para("In the kernel, define")
eq(r"q_2=(-2,-1,-1,-1,-1,-1,-1,5,5,0,0)=30z,", size=11)
eq(r"q_1=(-1,0,-1,0,-1,0,-1,2,3,0,0).", size=11)
para("Both lie in ker B. Their coordinate sums are 2 and 1, and their squared norms are 60 and 17. The real minimizer at sum s is (s/2)q<sub>2</sub>. For odd s it has eight half-integral entries, costing at least 2 in squared distance; mq<sub>2</sub> + εq<sub>1</sub> attains the minimum for s = 2m + ε.")
eq(r"\min_{By=0,\ \sum y=s}\|y\|^2=g(s)=15s^2+2\,\mathbf{1}_{s\ \mathrm{odd}}.", size=12.4)
para("For s ≥ 1 and k ≠ 0, a·k ≥ 1/5 makes the projection bound exceed g(s). Hence every integer block with By ≤ 0 obeys the valid cuts ||y||<super>2</super> ≥ 17s and ||y||<super>2</super> ≥ 43s − 26. For s ≤ 0 their right sides are nonpositive.")

# PAGE 6
newpage()
heading("5. Proof of the sharp threshold")
para("Write f = (t; y<sub>1</sub>, …, y<sub>ℓ</sub>). Future orientation, nullity and b<sub>0</sub>f = 2 imply")
eq(r"t\geq1,\qquad\sum_j s_j=3t-2,\qquad\sum_j\|y_j\|^2=t^2.")
heading("Exclusion for ℓ ≤ 133", 2)
para("Summing the first integer cut gives t<super>2</super> − 51t + 34 ≥ 0. On the integer interval 1 ≤ t ≤ 50, the convex quadratic has value −16 at both endpoints and is negative throughout. Thus t ≥ 51.")
para("Summing z·y<sub>j</sub> = s<sub>j</sub> + a·k<sub>j</sub> and applying Cauchy-Schwarz gives")
eq(r"15(3t-2)^2\leq\ell t^2.")
para("For ℓ ≤ 133 and t ≥ 90 this fails, since 15(3t − 2)<super>2</super> − 133t<super>2</super> = 2t(t − 90) + 60 &gt; 0. Hence 51 ≤ t ≤ 89.")
para("The second integer cut implies t<super>2</super> − 129t + 3544 ≥ 0 for ℓ ≤ 133. The values at 51 and 89 are −434 and −16. Convexity makes the expression negative throughout the remaining interval. This proves nonexistence without a chosen search cutoff.")
heading("A primitive witness at ℓ = 134", 2)
eq(r"r=(0,0,0,0,0,0,0,1,-1,0,0),\quad Br=0,\quad\sum r=0,\quad r^2=2,\quad q_2r=0.", size=10.7)
para("Set t = 90 and start with 134 spatial blocks q<sub>2</sub>. Replace three by q<sub>2</sub> + 5r, q<sub>2</sub> + 2r and q<sub>2</sub> + r. Then")
eq(r"\sum y=134\cdot2=268=3\cdot90-2,")
eq(r"\sum\|y\|^2=134\cdot60+2(5^2+2^2+1^2)=8100=90^2.")
para("All gauge levels vanish and the charge is primitive because its entries include −1. Append zero spatial blocks to obtain witnesses for every ℓ &gt; 134, including ℓ = 273 and T = 3003.")
heading("Additional exact information", 2)
para("At ℓ = 134, the only possible temporal coordinates are t = 89, 90, 91, and all three occur. The checker includes their witnesses and the additional valid integer cuts 77s − 94 and 103s − 172. These cuts, together with the projection bound, exclude every other t.")
para("For any ℓ &lt; 135, the projection supplies the intrinsic upper bound")
eq(r"t\leq\left\lfloor\frac{90+\sqrt{60\ell}}{135-\ell}\right\rfloor.")
para("The theorem explains a limitation of the single-H-charge approach: at the T = 3003 endpoint, all gauge currents can be invisible to that charge. Exclusion then needs additional information about populated strings, LST containment or the full cone.")

# PAGE 7
newpage()
heading("6. Audit of the global-anomaly reduction")
heading("An arithmetic inconsistency in the printed example", 2)
para("In [1, printed eq. (3.22)], the two expressions asserted equal modulo one are")
eq(r"\frac{12k^2+k(p^2-2)(10+2t)}{2p}\quad\mathrm{and}\quad\frac{k(6k-5-t)}{p}.", size=11.8)
para("For integer t, the first actually reduces modulo one to k(6k − 10 − 2t)/p. At t = 0, k = 1, p = 3 the two printed expressions give 2/3 and 1/3, while the following list declares that pair anomaly-free. They cannot all be correct as printed. A typographical or intermediate-computation error remains possible; this alone is not a proof that every conclusion is false.")
heading("Refinement data must belong to the full charge lattice", 2)
para("Consider the elementary finite-group expression")
eq(r"q_{w,p}([x])=\frac{x^2+(p^2-2)w\cdot x}{2p}\pmod{1}.")
para("Replacing x by x + py changes it by")
eq(r"x\cdot y+\frac{p\,y^2+(p^2-2)w\cdot y}{2}.")
para("For odd p and integral w-pairings, descent to the quotient lattice requires w to be characteristic. The componentwise all-ones choice is characteristic in the odd diagonal lattice, but not in every even unimodular lattice.")
para("For the hyperbolic plane U, choose e = (1;1), f = (1/2;−1/2), with e<super>2</super> = f<super>2</super> = 0 and ef = 1. Then b<sub>0</sub> = 2e + 2f = (3;1), but the scalar-component choice s = (1;1) = e satisfies sf = 1 while f<super>2</super> = 0. For odd p,")
eq(r"[pf]=0\ \mathrm{in}\ U/pU,\qquad q_{s,p}(pf)=\frac{p^2-2}{2}=\frac12\pmod{1}.")
para("Thus that naive prescription does not descend on the even lattice. This is a lattice calculation, not a claim that simply replacing s by b<sub>0</sub> supplies the full physical answer. Gravitational shifts, allowed backgrounds, spin structures and defect inflow must be handled together.")
heading("Physical conclusion", 2)
para("Refinement choice is additional global data [5]. The rigorous comparison is the lattice-valued Green-Schwarz construction of Monnier-Moore [6]. Its anomaly-cancellation statement explicitly assumes the needed string defects and cancellation of their worldsheet inflow. A universal coordinate restriction such as b<sub>i</sub><super>0</super> = 0 therefore needs a basis-invariant justification that accounts for those choices.")
para("The exact scripts retain the counterexamples already constructed from the standard F₃ and F₁₂ charge lattices. They should be regression cases for any proposed repaired global-anomaly filter.")

# PAGE 8
newpage()
heading("7. A family separating bulk data from BPS completion")
para("Let U have null basis e,f with ef = 1. In the positive E<sub>8</sub> lattice use")
eq(r"u=(1,1,1,1,0,0,0,0),\qquad v=(2,1,1,1,2,1,0,0),", size=11.6)
eq(r"u^2=4,\qquad v^2=12,\qquad u\cdot v=5.")
para("Their integer coordinate sums are even, so they are E<sub>8</sub> lattice vectors. For k ≥ 1 set")
eq(r"\Gamma_k=U\oplus E_8(-1)^k,\qquad T=8k+1,")
eq(r"b_0=2e+2(k+1)f+2\sum_{i=1}^{k}u_i,\qquad b_i=v_i.")
para("The E<sub>8</sub> summands have negative sign. Direct calculation gives")
eq(r"b_0^2=8-8k=9-T,\quad b_i^2=-12,\quad b_0b_i=-10,\quad b_ib_j=0\ (i\ne j).")
para("The lattice is even unimodular; b<sub>0</sub> is characteristic and b<sub>0</sub>/2 is primitive. The pure E<sub>8</sub><super>k</super> spectrum has H<sub>0</sub> = 244 + 16k. Gauge positivity is witnessed by")
eq(r"J=e+(6k+1)f-\sum_i v_i,\quad J^2=2,\quad Jb_i=12,\quad Jb_0=24k+4.")
para("The charge f also satisfies f<super>2</super> = 0, b<sub>0</sub>f = 2 and fb<sub>i</sub> = 0 for all i. Thus the basic H-charge and current-budget test passes for every k.")
heading("What the family establishes", 2)
para("For simply connected E<sub>8</sub> factors, the standard cohomological bulk quantization conditions can be met with these integral gauge coefficients. The single-factor spin-bordism calculation in [6] extends to a product: cross-factor homology starts in degree eight, while the relevant degree-seven Atiyah-Hirzebruch differential acts factorwise and kills the possible degree-(6,1) terms. This is an analytic argument, not something the arithmetic checker proves.")
para("Under the defect-inflow premise of [6], its anomaly-cancellation conclusion applies. The construction does not supply unitary worldsheet theories for every required charge, gravitational effectivity, or a consistent complete BPS cone. In particular it does not contradict the conditional bounds above or string universality.")
para("Infinite anomaly-level E<sub>8</sub> families were already discussed in the older literature, including [7]. The useful role of this explicit even-lattice realization is as a test case for proposed anomaly-only exclusions and for the distinction between bulk consistency and string-spectrum completion.")
heading("Why this matters for computation", 2)
para("The optimizer should keep separate flags for integral anomaly data, specified global tensor theory, admissible backgrounds and defects, BPS-charge feasibility, and full-cone constraints. A single undifferentiated 'consistent' flag would conflate logically distinct conclusions.")

# PAGE 9
newpage()
heading("8. A concrete computational contribution")
para("The next useful target is <b>certified completion of a prescribed anomaly lattice by the required BPS generators</b>. The current note supplies three building blocks: a linear separating certificate, a full-cone norm inequality, and integer lattice cuts that replace arbitrary search cutoffs.")
table([
    ["Work package", "Concrete output"],
    ["Reproduce the small certificates",
     "Exact constants, a rational vector L and the complete list of generator inequalities that imply L ≥ 0. Use E₈² at T = 26 as the first regression case."],
    ["Build a valid pattern oracle",
     "Catalog allowed E-string and M-string current/intersection patterns, with a source and completeness scope for each row. Add LST completion templates where gauge-only constraints fail."],
    ["Optimize and certify",
     "Use an LP/MILP solver for candidates and bounds. Reconstruct rational certificates and validate them independently with integer/rational arithmetic."],
    ["Resolve the remaining search gaps",
     "For every charge search, derive a finite domain from a theorem or return 'unresolved'. Treat a time limit and an empty bounded scan as incomplete outcomes."],
    ["Compare with constructions",
     "Test known F-theory examples and dual tensor presentations. Seek exclusions of specific unresolved spectra or an exhaustive classification in a stated subclass."],
], [147, 356])
para("Gurobi, CPLEX and COPT can be used as independent LP/MILP engines for the common certificate formulation. MOSEK is useful for convex conic subproblems such as fixed-lattice future-cone feasibility. Their numerical outputs must be accompanied by the exact mathematical model and certificate verification. A solver name, an optimality status or agreement between solvers does not establish the physical completeness of the constraints.")
para("The concave quadratic norm objective is a separate global problem; do not pass it to a convex solver and interpret a local or relaxed answer as a proof. For small certificate polytopes, vertex enumeration is often preferable. Workload size and memory use should be measured on the 5950X before choosing thread counts or promising a runtime.")
heading("Reproducible files", 2)
para("The archive contains the exact lattice audit from the preceding stage, the exceptional-cone certificate generator, the sharp H-charge checker, and the refinement/even-family audit. Each states its logical scope and uses standard-library exact arithmetic. It also includes this note, its ReportLab build script, machine-readable run outputs, and a checksum manifest.")
para("The portable LP file reproduces the T = 26 exclusion. A local HiGHS run returned a₁ = a₂ = 5/6 and optimum −1/3; a separate rational identity verifies that optimum. The optional numerical demonstration requires SciPy; the exact verification does not.", "small")
para("Suggested first commands:", "small")
para("python exceptional_cone_certificates.py --e8 2 --tensors 26", "code")
para("python exceptional_cone_certificates.py --self-check", "code")
para("python sharp_h_string_threshold.py", "code")
para("A passing necessary-condition test is not a UV-completion verdict. A negative certificate is an exclusion only under the physical inputs used to prove that every required generator satisfies its rows.")

# PAGE 10
newpage()
heading("References and verification scope")
references = [
    ("[1] Y. Hamada and G. J. Loges", "A finite 6d supergravity landscape from anomalies", "2507.20949", "The paper motivating this investigation; printed §3.1 and §3.2 are the main audit and optimization targets."),
    ("[2] H.-C. Kim, C. Vafa and K. Xu", "Finite Landscape of 6d N=(1,0) Supergravity", "2411.19155", "BPS-cone framework, black-string inclusion, and the pure E₈², T = 26 question in §4.4."),
    ("[3] Y. Hamada, S. Jeon and H.-C. Kim", "6d Supergravity Blocks", "2607.05496", "§2.1 supplies the generator catalog and the special cases for primitive null generators."),
    ("[4] H.-C. Kim and K. Xu", "Intersection Bounds for BPS Strings in Six-Dimensional Supergravity", "2607.26197", "Existing 2026 lattice Zariski and current-algebra framework; the present certificate method must be situated relative to this work."),
    ("[5] I. Basile and G. Leone", "Anomaly constraints for heterotic strings and supergravity in six dimensions", "2310.20480", "Global anomaly/refinement choices and the treatment of background Bianchi identities."),
    ("[6] S. Monnier and G. W. Moore", "Remarks on the Green-Schwarz terms of six-dimensional supergravity theories", "1808.01334", "Proposition 7.1 and its string-defect proviso; Appendix E for spin bordism. The ordinary differential-cohomology setting is part of the framework."),
    ("[7] V. Kumar, D. R. Morrison and W. Taylor", "Global aspects of the space of 6D N=1 supergravities", "1008.1062", "Prior discussion of infinite anomaly-level families; no novelty claim is made for that general phenomenon."),
]
for authors, title, identifier, annotation in references:
    para(authors, "h2")
    para(f"<i>{title}</i>. <link href='https://arxiv.org/abs/{identifier}' color='#245f85'>arXiv:{identifier}</link>.", "body")
    para(annotation, "small")
heading("Verification limits", 2)
para("All stated algebraic certificates were checked with exact integers or fractions. The infinite H-charge exclusion is proved analytically; the code checks the constants and explicit witnesses. The conditional cone inequalities rest on the stated generator and effectivity/black-string inputs. This note does not claim an exhaustive literature priority check, an unconditional finiteness theorem from anomalies alone, or validation of every ultraviolet completion.")
para("The October 2026 cone-reconstruction preprint arXiv:2610.10711 was identified during the literature search, but its full primary text was not retrievable in this session. Detailed claims from it have not been used. It remains part of the required overlap review before publication.", "small")

doc = SimpleDocTemplate(str(PDF), pagesize=A4, rightMargin=46, leftMargin=46,
                        topMargin=47, bottomMargin=54,
                        title="Exact certificates for six-dimensional supergravity",
                        author="Research working note",
                        subject="Conditional BPS-cone bounds, exact lattice cuts and anomaly audit")
doc.build(STORY, onFirstPage=footer, onLaterPages=footer)
print(PDF)
