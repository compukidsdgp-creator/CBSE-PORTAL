"""Class 12 Accountancy (055) — Chapter 8: Analysis of Financial Statements (NCERT, CBSE 2026–27 syllabus, Part B).

Syllabus check (CBSE 2026–27, Accountancy_SecP2_2026-27.pdf): meaning, significance, objectives, importance and limitations;
tools: comparative statements, common size statements, ratio analysis, cash flow analysis. Exceptional items, extraordinary items and
discontinued operations are excluded. Trend analysis is an NCERT tool that the syllabus does not list, so it is only mentioned.
Ratios and the cash flow statement are separate chapters. Every total, change and percentage below is computed in code.
"""

_F = 'font-family="Inter,Segoe UI,sans-serif" fill="#1f2937"'


def _rs(n):
    """Indian digit grouping; decreases and deductions in brackets."""
    if n < 0:
        return f"({_rs(-n)})"
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while head:
        parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(parts + [tail])


def _pc(a, b):
    """a as a percentage of b, two decimals at most, half up, negatives in brackets."""
    from decimal import Decimal, ROUND_HALF_UP
    v = (Decimal(abs(a)) * 100 / Decimal(b)).quantize(Decimal("0.01"), ROUND_HALF_UP)
    t = f"{v:f}".rstrip("0").rstrip(".")
    return f"({t})" if a < 0 and v else t


def _table(head, rows):
    """rows: [label, cells...]; label starting with '#' is a heading, '*' is a total."""
    num = 'style="text-align:right;white-space:nowrap"'
    h = ['<table style="margin-bottom:14px"><tr>' + "".join(
        f'<th style="{"min-width:170px" if i == 0 else "text-align:right"}">{c}</th>' for i, c in enumerate(head)) + "</tr>"]
    for lab, *cells in rows:
        if lab[0] == "#":
            h.append(f'<tr><td><b>{lab[1:]}</b></td>' + "<td></td>" * (len(head) - 1) + "</tr>")
        else:
            b, e = ("<b>", "</b>") if lab[0] == "*" else ("", "")
            h.append(f'<tr><td>{b}{lab.lstrip("*")}{e}</td>' + "".join(f"<td {num}>{b}{c}{e}</td>" for c in cells) + "</tr>")
    return "".join(h).replace("(III − IV)", "(III&nbsp;−&nbsp;IV)").replace("(V − VI)", "(V&nbsp;−&nbsp;VI)").replace(
        "(I − II)", "(I&nbsp;−&nbsp;II)").replace("(I + II)", "(I&nbsp;+&nbsp;II)") + "</table>"


def _comparative(rows, y1="31 March 2025", y2="31 March 2026"):
    out = []
    for lab, *v in rows:
        if not v:
            out.append([lab]); continue
        a, b = v
        d = b - a
        out.append([lab, _rs(a) if a else "–", _rs(b) if b else "–", _rs(d) if d else "–", (_pc(d, a) if d else "–") if a else "–"])
    return _table(["Particulars", f"{y1} (₹)", f"{y2} (₹)", "Absolute change (₹)", "Percentage change (%)"], out)


def _common(rows, base, y1="31 March 2025", y2="31 March 2026", of="revenue from operations"):
    out = [[lab] if not v else [lab, _rs(v[0]), _rs(v[1]), _pc(v[0], base[0]), _pc(v[1], base[1])] for lab, *v in rows]
    return _table(["Particulars", f"{y1} (₹)", f"{y2} (₹)", f"{y1} (% of {of})", f"{y2} (% of {of})"], out)


def _spl(rev, other, exps, rate):
    """Statement of Profit and Loss rows, with all totals calculated."""
    tot = [r + o for r, o in zip(rev, other)] if other else list(rev)
    ex = [sum(e[1][i] for e in exps) for i in (0, 1)]
    pbt = [t - x for t, x in zip(tot, ex)]
    tax = [p * rate // 100 for p in pbt]
    assert all(t * 100 == p * rate for t, p in zip(tax, pbt))
    pat = [p - t for p, t in zip(pbt, tax)]
    if other:
        r = [("I. Revenue from Operations", *rev), ("II. Other Income", *other), ("*III. Total Revenue (I + II)", *tot), ("#IV. Expenses",)]
        n = ("V", "III − IV", "VI", "VII", "V − VI")
    else:
        r = [("I. Revenue from Operations", *rev), ("#II. Expenses",)]
        n = ("III", "I − II", "IV", "V", "III − IV")
    r += [(lab, *v) for lab, v in exps] + [("*Total Expenses", *ex), (f"*{n[0]}. Profit before Tax ({n[1]})", *pbt),
          (f"{n[2]}. Less: Income Tax ({rate}%)", *tax), (f"*{n[3]}. Profit after Tax ({n[4]})", *pat)]
    return r


def _bs(liab, assets):
    """Balance sheet rows; checks that both sides agree."""
    t = []
    for side in (liab, assets):
        t.append(tuple(sum(v[i] for _, *v in side if v) for i in (0, 1)))
    assert t[0] == t[1], t
    return [("#I. Equity and Liabilities",), *liab, ("*Total", *t[0]), ("#II. Assets",), *assets, ("*Total", *t[1])], t[0]


_PPE = "Property, Plant and Equipment and Intangible Assets"

# Asha Ltd. (Statement of Profit and Loss) and Esha Ltd. (balance sheet): each is shown in both kinds of statement.
_ASHA = _spl((1000000, 1250000), (50000, 40000), [("Cost of Materials Consumed", (500000, 650000)),
             ("Employee Benefit Expenses", (150000, 180000)), ("Other Expenses", (100000, 110000))], 30)
_ASHA_BS, _ASHA_T = _bs(
    [("#1. Shareholders' Funds",), ("(a) Share Capital", 1000000, 1000000), ("(b) Reserves and Surplus", 200000, 300000),
     ("#2. Non-Current Liabilities",), ("Long-term Borrowings", 500000, 800000), ("#3. Current Liabilities",), ("Trade Payables", 300000, 400000)],
    [("#1. Non-Current Assets",), (f"(a) {_PPE}", 1200000, 1600000), ("(b) Non-current Investments", 100000, 100000),
     ("#2. Current Assets",), ("(a) Inventories", 400000, 500000), ("(b) Trade Receivables", 200000, 250000), ("(c) Cash and Cash Equivalents", 100000, 50000)])


def _tools():
    rows = [("Comparative statements", "Horizontal analysis", "How much has each item", "changed since last year?", "#eaf1fb", "#1a3a6b"),
            ("Common size statements", "Vertical analysis", "What share of the total", "is each item?", "#fdf3d9", "#8a5a00"),
            ("Ratio analysis", "Chapter 9", "How are two related items", "connected?", "#e9f5f1", "#176152"),
            ("Cash flow analysis", "Chapter 10", "Where did cash come from", "and where did it go?", "#f3edfb", "#54328a")]
    o = ['<svg viewBox="0 0 540 354" role="img" aria-labelledby="t-to" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-to">Chart of the four tools of financial statement analysis and the question each one answers</title>', f'<g {_F} font-size="13" text-anchor="middle">',
         '<rect x="110" y="8" width="320" height="38" rx="8" fill="#1f2937"/><text x="270" y="32" font-weight="700" font-size="14.5" fill="#ffffff">Tools of financial statement analysis</text>',
         '<path d="M110 27 H18 V311" stroke="#1f2937" stroke-width="2" fill="none"/>']
    for i, (t, s, q1, q2, f, c) in enumerate(rows):
        y = 62 + 72 * i
        o.append(f'<path d="M18 {y + 31} H34" stroke="#1f2937" stroke-width="2"/><polygon points="44,{y + 31} 33,{y + 25} 33,{y + 37}" fill="#1f2937"/>'
                 f'<rect x="44" y="{y}" width="218" height="62" rx="8" fill="{c}"/><text x="153" y="{y + 27}" font-weight="700" font-size="14" fill="#ffffff">{t}</text>'
                 f'<text x="153" y="{y + 46}" fill="#ffffff">{s}</text>'
                 f'<path d="M262 {y + 31} H284" stroke="#1f2937" stroke-width="2"/>'
                 f'<rect x="284" y="{y}" width="246" height="62" rx="8" fill="{f}" stroke="{c}" stroke-width="1.5"/>'
                 f'<text x="407" y="{y + 27}">{q1}</text><text x="407" y="{y + 46}">{q2}</text>')
    return "\n".join(o + ["</g></svg>"])


def _hv():
    """Horizontal and vertical reading of the same two figures."""
    r, m = (1000000, 1250000), (500000, 650000)
    o = ['<svg viewBox="0 0 540 420" role="img" aria-labelledby="t-hv" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-hv">Horizontal analysis compares one item across two years; vertical analysis compares each item with the base of the same year</title>']
    for y, fill in ((34, "#eaf1fb"), (244, "#fdf3d9")):
        o.append(f'<rect x="10" y="{y}" width="390" height="32" fill="{fill}"/>'
                 f'<path d="M10 {y} H400 V{y + 128} H10 Z M10 {y + 32} H400 M10 {y + 80} H400 M160 {y} V{y + 128} M280 {y} V{y + 128}" stroke="#1f2937" stroke-width="1.3" fill="none"/>')
    o.append(f'<g {_F} font-size="13">')
    o.append('<text x="10" y="22" font-weight="700" font-size="14" fill="#1a3a6b">Horizontal analysis: read across the years</text>'
             '<text x="10" y="232" font-weight="700" font-size="14" fill="#8a5a00">Vertical analysis: read within one year</text>')
    for y in (34, 244):
        o.append(f'<text x="20" y="{y + 21}" font-weight="700">Particulars</text><text x="220" y="{y + 21}" text-anchor="middle" font-weight="700">2025 (₹)</text><text x="340" y="{y + 21}" text-anchor="middle" font-weight="700">2026 (₹)</text>'
                 f'<text x="20" y="{y + 52}">Revenue from</text><text x="20" y="{y + 69}">Operations</text><text x="20" y="{y + 100}">Cost of Materials</text><text x="20" y="{y + 117}">Consumed</text>')
    for k, v in enumerate((r, m)):
        y = 34 + 48 * k
        o.append(f'<text x="220" y="{y + 53}" text-anchor="middle">{_rs(v[0])}</text><text x="340" y="{y + 53}" text-anchor="middle">{_rs(v[1])}</text>'
                 f'<path d="M190 {y + 66} H362" stroke="#1a3a6b" stroke-width="2.2"/><polygon points="374,{y + 66} 361,{y + 60} 361,{y + 72}" fill="#1a3a6b"/>'
                 f'<text x="412" y="{y + 62}" font-weight="700" fill="#1a3a6b" font-size="14">+{_pc(v[1] - v[0], v[0])}%</text>')
    for x, i in ((220, 0), (340, 1)):
        o.append(f'<text x="{x - 8}" y="297" text-anchor="middle">{_rs(r[i])}</text><text x="{x - 8}" y="345" text-anchor="middle">{_rs(m[i])}</text>'
                 f'<path d="M{x + 47} 286 V350" stroke="#8a5a00" stroke-width="2.2"/><polygon points="{x + 47},362 {x + 41},349 {x + 53},349" fill="#8a5a00"/>')
    o.append('<text x="412" y="297" font-weight="700" fill="#8a5a00" font-size="14">100% (base)</text>'
             f'<text x="412" y="345" font-weight="700" fill="#8a5a00" font-size="14">{_pc(m[0], r[0])}% → {_pc(m[1], r[1])}%</text>')
    o.append('<text x="10" y="186">Base: the same item in the previous year.</text><text x="10" y="396">Base: revenue from operations of the same year.</text></g></svg>')
    return "\n".join(o)


def _grid(xs, ys):
    return ('<path d="' + " ".join(f"M{xs[0]} {y} H{xs[-1]}" for y in ys) + " " + " ".join(f"M{x} {ys[0]} V{ys[-1]}" for x in xs)
            + '" stroke="#1f2937" stroke-width="1.2" fill="none"/>')


def _fmt_comp():
    """Blank format of a comparative Statement of Profit and Loss."""
    xs = [8, 218, 298, 378, 458, 552]
    mid = [(a + b) / 2 for a, b in zip(xs, xs[1:])]
    lines = ["I. Revenue from Operations", "II. Other Income", "*III. Total Revenue (I + II)", "IV. Expenses:", "Cost of Materials Consumed", "Employee Benefit Expenses",
             "Finance Costs", "Other Expenses", "*Total Expenses", "*V. Profit before Tax (III − IV)", "VI. Less: Income Tax", "*VII. Profit after Tax (V − VI)"]
    top, hh, st = 52, 78, 27
    ys = [top, top + hh] + [top + hh + st * (k + 1) for k in range(len(lines))]
    o = [f'<svg viewBox="0 0 560 {ys[-1] + 10}" role="img" aria-labelledby="t-fc" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-fc">Format of a comparative Statement of Profit and Loss with five columns</title>',
         f'<rect x="8" y="{top}" width="544" height="{hh}" fill="#e8edf6"/>', _grid(xs, ys), f'<g {_F} font-size="12.5">',
         '<text x="280" y="20" text-anchor="middle" font-weight="700" font-size="14">Comparative Statement of Profit and Loss</text>',
         '<text x="280" y="40" text-anchor="middle" font-size="13">for the years ended 31 March 2025 and 31 March 2026</text>']
    blue = ' fill="#1a3a6b"'
    heads = (["Particulars"], ["2025", "(₹)", "A"], ["2026", "(₹)", "B"], ["Absolute", "change (₹)", "C = B − A"], ["Percentage", "change (%)", "C ÷ A × 100"])
    for m, t in zip(mid, heads):
        for j, s in enumerate(t):
            o.append(f'<text x="{m}" y="{top + (44 if len(t) == 1 else 24 + 19 * j)}" text-anchor="middle" font-weight="700"{blue if j == 2 else ""}>{s}</text>')
    for k, s in enumerate(lines):
        y = top + hh + st * k + 18
        b = ' font-weight="700"' if s[0] == "*" or s.endswith(":") else ""
        ind = 14 if s[0] in "*IV" else 30
        o.append(f'<text x="{ind}" y="{y}"{b}>{s.lstrip("*")}</text>')
        if not s.endswith(":"):
            o += [f'<text x="{m}" y="{y}" text-anchor="middle">…</text>' for m in mid[1:]]
    return "\n".join(o + ["</g></svg>"])


def _fmt_common():
    """Blank format of a common size balance sheet, with the 100 rows marked."""
    xs = [8, 252, 327, 402, 477, 552]
    mid = [(a + b) / 2 for a, b in zip(xs, xs[1:])]
    lines = ["#I. Equity and Liabilities", "#1. Shareholders' Funds", "(a) Share Capital", "(b) Reserves and Surplus", "#2. Non-Current Liabilities", "Long-term Borrowings", "#3. Current Liabilities",
             "Trade Payables", "*Total", "#II. Assets", "#1. Non-Current Assets", "(a) PPE and Intangible Assets", "(b) Non-current Investments", "#2. Current Assets", "(a) Inventories", "(b) Trade Receivables",
             "(c) Cash and Cash Equivalents", "*Total"]
    top, hh, st = 52, 62, 25
    ys = [top, top + hh] + [top + hh + st * (k + 1) for k in range(len(lines))]
    o = [f'<svg viewBox="0 0 560 {ys[-1] + 10}" role="img" aria-labelledby="t-fs" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-fs">Format of a common size balance sheet in which the total of each side is 100 per cent</title>',
         f'<rect x="8" y="{top}" width="544" height="{hh}" fill="#e8edf6"/>']
    split = top + 31                                  # the two-column headings sit above this line
    for k, s in enumerate(lines):
        if s == "*Total":
            o.append(f'<rect x="8" y="{top + hh + st * k}" width="544" height="{st}" fill="#fdf3d9"/>')
    o += ['<path d="' + " ".join(f"M8 {y} H552" for y in ys) + f" M{xs[1]} {split} H552 "
          + " ".join(f"M{x} {split if i in (2, 4) else top} V{ys[-1]}" for i, x in enumerate(xs)) + '" stroke="#1f2937" stroke-width="1.2" fill="none"/>',
          f'<g {_F} font-size="12.5">',
          '<text x="280" y="20" text-anchor="middle" font-weight="700" font-size="14">Common Size Balance Sheet</text>',
          '<text x="280" y="40" text-anchor="middle" font-size="13">as at 31 March 2025 and 31 March 2026</text>',
          f'<text x="{mid[0]}" y="{top + 36}" text-anchor="middle" font-weight="700">Particulars</text>',
          f'<text x="{xs[2]}" y="{top + 22}" text-anchor="middle" font-weight="700">Amount (₹)</text><text x="{xs[4]}" y="{top + 22}" text-anchor="middle" font-weight="700">% of total</text>']
    o += [f'<text x="{m}" y="{top + 51}" text-anchor="middle" font-weight="700">{t}</text>' for m, t in zip(mid[1:], ("2025", "2026", "2025", "2026"))]
    for k, s in enumerate(lines):
        y = top + hh + st * k + 17
        b = ' font-weight="700"' if s[0] in "#*" else ""
        ind = 14 if s.startswith(("#I", "*")) else 26 if s[0] == "#" else 40
        o.append(f'<text x="{ind}" y="{y}"{b}>{s.lstrip("*#")}</text>')
        if s[0] != "#":
            o += [f'<text x="{m}" y="{y}" text-anchor="middle"{b}>{"100" if s[0] == "*" and j > 1 else "…"}</text>' for j, m in enumerate(mid[1:])]
    return "\n".join(o + ["</g></svg>"])


# Worked-question data
_BH = _spl((1600000, 2000000), None, [("Cost of Materials Consumed", (800000, 1100000)), ("Employee Benefit Expenses", (200000, 200000)), ("Other Expenses", (80000, 110000))], 25)
_DH = _spl((500000, 800000), (25000, 24000), [("Purchases of Stock-in-Trade", (300000, 520000)), ("Change in Inventories of Stock-in-Trade", (20000, -40000)), ("Employee Benefit Expenses", (50000, 96000))], 40)
_CH, _CHT = _bs(
    [("#1. Shareholders' Funds",), ("(a) Share Capital", 800000, 1000000), ("(b) Reserves and Surplus", 200000, 150000), ("#2. Non-Current Liabilities",), ("Long-term Borrowings", 400000, 500000),
     ("#3. Current Liabilities",), ("(a) Short-term Borrowings", 100000, 130000), ("(b) Trade Payables", 100000, 120000)],
    [("#1. Non-Current Assets",), (f"(a) {_PPE}", 1000000, 1250000), ("(b) Non-current Investments", 0, 100000), ("#2. Current Assets",), ("(a) Inventories", 350000, 280000),
     ("(b) Trade Receivables", 150000, 180000), ("(c) Cash and Cash Equivalents", 100000, 90000)])
_PQ, _PQT = _bs(
    [("#1. Shareholders' Funds",), ("(a) Share Capital", 1600000, 500000), ("(b) Reserves and Surplus", 800000, 100000), ("#2. Non-Current Liabilities",), ("Long-term Borrowings", 1200000, 150000),
     ("#3. Current Liabilities",), ("Trade Payables", 400000, 250000)],
    [("#1. Non-Current Assets",), (_PPE, 2600000, 550000), ("#2. Current Assets",), ("(a) Inventories", 600000, 240000), ("(b) Trade Receivables", 500000, 160000), ("(c) Cash and Cash Equivalents", 300000, 50000)])


CHAPTER = {
"slug": "analysis-of-financial-statements",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 8,
"title": "Analysis of Financial Statements",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part B · Financial Statement Analysis",
"description": "CBSE Class 12 Accountancy Chapter 8 notes: meaning, significance, objectives and limitations of financial statement analysis, with comparative and common size statements — formats, solved questions and common mistakes.",
"glance": """
<p>A balance sheet or a Statement of Profit and Loss gives figures, but a single figure says little until it is compared with something. This chapter explains what financial statement analysis means, who uses it and where it can mislead. It then teaches two tools you must be able to prepare: <b>comparative statements</b> and <b>common size statements</b>. Ratio analysis and cash flow analysis, the other two tools in the CBSE 2026–27 syllabus, have their own chapters.</p>
<ul>
  <li><b>Comparative Statement of Profit and Loss</b>, with absolute and percentage change (3 marks in CBSE's 2026–27 sample paper).</li>
  <li><b>Common size Statement of Profit and Loss</b>, given as its internal choice.</li>
  <li><b>Comparative and common size balance sheets</b>.</li>
  <li><b>Horizontal and vertical analysis</b>, and which statement belongs to which.</li>
  <li><b>Objectives, limitations and users</b> of analysis, in short answers.</li>
</ul>
""",
"concepts": [
("Meaning of financial statement analysis", """
<p><b>Financial statement analysis</b> is the critical examination of the information in financial statements, in order to understand a firm's performance and position and to take decisions. It studies how the figures are related to one another and explains what those relationships mean.</p>
<p>The term covers two steps that depend on each other:</p>
<ul>
  <li><b>Analysis</b> simplifies the data by classifying and rearranging it, for example by turning each expense into a percentage of revenue.</li>
  <li><b>Interpretation</b> explains the meaning and significance of the simplified data, for example why a higher percentage has reduced profit.</li>
</ul>
<p>Analysis without interpretation is only arithmetic. Interpretation without analysis has no evidence behind it.</p>
<p>A figure can be compared in two ways:</p>
<ul>
  <li><b>Intra-firm comparison</b> (time series): the same firm over two or more years.</li>
  <li><b>Inter-firm comparison</b> (cross-sectional): the firm with another firm, normally in the same industry.</li>
</ul>
"""),
("Objectives of analysis", """
<ol>
  <li><b>To assess profitability and efficiency.</b> Analysis shows the current earning capacity and operating efficiency of the firm as a whole and of its departments.</li>
  <li><b>To find the relative importance of items.</b> It shows how much each component matters in the total financial position, such as the share of inventories in total assets.</li>
  <li><b>To identify the reasons for change.</b> It points to what caused a rise or fall in profit or a change in financial position.</li>
  <li><b>To judge the ability to repay debt.</b> It helps to assess short-term liquidity and long-term solvency.</li>
</ol>
"""),
("Significance: who uses the analysis and why", """
<p>Each user has a different interest in the firm, so each looks for different information.</p>
<table style="margin-bottom:14px"><tr><th>User</th><th>What the user wants to know</th></tr>
<tr><td><b>Finance manager</b></td><td>Managerial efficiency, strengths and weaknesses, and creditworthiness. Large deviations can be traced and corrected, so analysis is a tool of control.</td></tr>
<tr><td><b>Top management</b></td><td>Whether resources are used efficiently and the financial condition is sound. It also helps in judging individual performance and internal control.</td></tr>
<tr><td><b>Trade payables</b> (suppliers on credit)</td><td>Whether the firm can pay its dues over a short period: <b>liquidity</b>.</td></tr>
<tr><td><b>Lenders</b> (long-term)</td><td>Long-term <b>solvency</b> and survival: profitability over time, cash to pay interest and principal, and the mix of debt and equity.</td></tr>
<tr><td><b>Investors</b></td><td>Present and future <b>profitability</b>, the risk in the capital structure, and the efficiency of management.</td></tr>
<tr><td><b>Labour unions</b></td><td>Whether the firm can afford a wage increase now, or could absorb it through higher productivity or higher prices.</td></tr>
<tr><td><b>Others</b></td><td>Economists and researchers study business conditions. Government agencies use the data for taxation and price regulation.</td></tr></table>
"""),
("Tools of analysis", """
<p>The CBSE syllabus names four tools (Fig. 1). Fig. 2 shows how horizontal and vertical analysis differ.</p>
<ul>
  <li><b>Comparative statements</b> place the figures of two or more periods side by side and show the change in rupees and in percentage. This is <b>horizontal analysis</b>, because each item is read across the years.</li>
  <li><b>Common size statements</b> express every item as a percentage of a common base. This is <b>vertical analysis</b>, because the items of one year are read down the column against the base.</li>
  <li><b>Ratio analysis</b> measures the relationship between items in the Statement of Profit and Loss and the balance sheet. It is used to judge liquidity, solvency, efficiency and profitability.</li>
  <li><b>Cash flow analysis</b> studies the inflows and outflows of cash and cash equivalents through the Cash Flow Statement.</li>
</ul>
<p>NCERT also describes <b>trend analysis</b>, in which each year's figure is shown as a percentage of the same item in a base year, over several years. The 2026–27 syllabus does not list it as a tool, so you only need to recognise the name.</p>
"""),
("Comparative statements: the method", """
<p>A <b>comparative statement</b> shows how each item has changed between two accounting periods. The comparison is fair only if the firm used the <b>same accounting principles</b> in both periods. If it did not, the difference should be stated in a footnote.</p>
<ol>
  <li>Write the rupee figures of the two years in the second and third columns, <b>the earlier year first</b>.</li>
  <li>Subtract the earlier figure from the later figure. Write the answer in the fourth column as the absolute change. Show a decrease in brackets or with a minus sign.</li>
  <li>Divide the absolute change by the <b>earlier year's figure</b> and multiply by 100. Write the answer in the fifth column.</li>
</ol>
<p class="eq">Absolute change = Current year − Previous year</p>
<p class="eq">Percentage change = (Absolute change ÷ Previous year) × 100</p>
<p>If the previous year's figure is <b>nil</b>, a percentage cannot be calculated, because division by zero is not possible. Show the absolute change and put a dash in the percentage column.</p>
<p>Here is the comparative Statement of Profit and Loss of Asha Ltd. Fig. 3 shows the blank format.</p>
""" + _comparative(_ASHA) + """
<p><b>Interpretation.</b> Revenue from operations rose by 25%, but the cost of materials consumed rose faster, by 30%. As a result, profit before tax grew by only 16.67%. The firm should look at its material prices and at wastage.</p>
<p><b>How to check it.</b> The absolute change column adds up like any other column: 2,50,000 − 10,000 = 2,40,000. The percentage column does <b>not</b> add up, because every percentage in it has a different base. Work out each total's percentage separately.</p>
"""),
("Comparative balance sheet", """
<p>The method is the same for assets, equity and liabilities. Arrange the items under the Schedule III major heads and sub-heads. This is the comparative balance sheet of Esha Ltd.</p>
""" + _comparative(_ASHA_BS) + """
<p><b>Interpretation.</b></p>
<ul>
  <li>Property, plant and equipment and intangible assets rose by ₹4,00,000. Long-term borrowings rose by ₹3,00,000. This suggests that the expansion was financed mainly by long-term debt.</li>
  <li>No new shares were issued. Reserves and surplus rose by 50%, which suggests that part of the profit was kept in the business.</li>
  <li>Cash fell by 50% while trade payables rose by 33.33%, so the firm's ability to pay its short-term dues needs attention.</li>
</ul>
<p>Read the two change columns together. A large percentage may come from a very small base, and a small percentage of a large item may be a big amount.</p>
"""),
("Common size statements: the method", """
<p>A <b>common size statement</b>, also called a component percentage statement, shows each item as a percentage of one common base, which is taken as 100.</p>
<table style="margin-bottom:14px"><tr><th>Statement</th><th>Common base = 100</th></tr>
<tr><td>Statement of Profit and Loss</td><td><b>Revenue from operations</b> (not total revenue)</td></tr>
<tr><td>Balance sheet</td><td><b>Total assets</b>, or total of equity and liabilities. The two totals are equal.</td></tr></table>
<ol>
  <li>Write the rupee figures of the two years or the two firms.</li>
  <li>Take the base of <b>each</b> column as 100.</li>
  <li>Express every item in that column as a percentage of its own base.</li>
</ol>
<p class="eq">Common size percentage = (Item ÷ Base of the same year) × 100</p>
<p>This is the same data of Asha Ltd. in common size form.</p>
""" + _common(_ASHA, (1000000, 1250000)) + """
<p><b>Interpretation.</b> Out of every ₹100 of revenue from operations, materials took ₹50 in the first year and ₹52 in the second. Employee benefit expenses and other expenses took a smaller share than before. Other income also fell from 5% to 3.2%. Overall, profit after tax fell from 21% to 19.6% of revenue from operations, although it rose in rupees. A comparative statement alone does not show this directly.</p>
<p><b>How to check it.</b> Unlike the percentage column of a comparative statement, a common size column <b>does</b> add up, apart from small rounding differences: 100 + 3.2 = 103.2, and 103.2 − 75.2 = 28. Total revenue is more than 100 whenever there is other income, and this is correct.</p>
"""),
("Common size balance sheet", "<p>The same balance sheet of Esha Ltd. in common size form is given below. Fig. 4 shows the blank format.</p>" + _common(_ASHA_BS, _ASHA_T, of="total") + """
<p><b>Interpretation.</b> Shareholders' funds fell from 60% to 52% of the total, while long-term borrowings rose from 25% to 32%. The firm now depends more on outside funds, so its financial risk is higher. Cash fell from 5% to 2% of total assets.</p>
<p>Notice share capital. It did not change in rupees, yet its share fell from 50% to 40% because the total grew. A lower common size percentage does <b>not</b> prove that the amount has fallen.</p>
<p>Because size is removed from the figures, common size statements are very useful for <b>comparing firms of different sizes</b>.</p>
"""),
("Comparative and common size statements: the difference", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Comparative statement</th><th>Common size statement</th></tr>
<tr><td>Meaning</td><td>Shows the change in each item between periods</td><td>Shows each item as a percentage of a common base</td></tr>
<tr><td>Analysis</td><td>Horizontal</td><td>Vertical</td></tr>
<tr><td>Base</td><td>The same item in the previous year</td><td>Revenue from operations, or total assets, of the same year</td></tr>
<tr><td>What it shows</td><td>Change in rupees and in percentage</td><td>The share of each item in the whole</td></tr>
<tr><td>Best use</td><td>Studying growth or decline of one firm over time</td><td>Studying structure, and comparing firms of different sizes</td></tr></table>
"""),
("Limitations of analysis", """
<p>Analysis can be only as good as the statements it uses. Its main limitations are:</p>
<ol>
  <li><b>It ignores price level changes.</b> Figures of different years are in rupees of different purchasing power. Sales may rise by 10% only because prices rose by 10%.</li>
  <li><b>It can mislead if accounting methods change.</b> A change in the method of depreciation or inventory valuation alters profit without any change in real performance.</li>
  <li><b>It is only a study of the company's reports.</b> If the statements are window-dressed, the conclusions drawn from them will be wrong.</li>
  <li><b>It considers only monetary information.</b> Skill of the workforce, quality of management and customer loyalty are left out.</li>
  <li><b>It may not reflect the current position.</b> Statements are prepared on accounting concepts and conventions. Under the going concern and cost concepts, for example, an asset may be shown at a value far from its present market value.</li>
</ol>
<p>Personal judgement also affects the figures, for example in estimating the useful life of an asset. So analysis gives signals that need further enquiry, not final answers.</p>
"""),
],
"diagrams": [
("tools", "The four tools of financial statement analysis in the CBSE syllabus, and the question each one answers.", _tools()),
("horizontal-vertical", "Horizontal and vertical analysis of the same figures of Asha Ltd. (years ended 31 March).", _hv()),
("format-comparative", "Format of a comparative Statement of Profit and Loss. The earlier year comes first, and it is the base of the percentage.", _fmt_comp()),
("format-common-size", "Format of a common size balance sheet. Each total is 100. (PPE = Property, Plant and Equipment; write it in full in the examination.)", _fmt_common()),
],
"formulas": [
("Absolute change", "Current year − Previous year", "12,50,000 − 10,00,000 = ₹2,50,000"),
("Percentage change", "(Absolute change ÷ Previous year) × 100", "2,50,000 ÷ 10,00,000 × 100 = 25%"),
("Common size: P&L item", "(Item ÷ Revenue from operations) × 100", "6,50,000 ÷ 12,50,000 × 100 = 52%"),
("Common size: balance sheet item", "(Item ÷ Total assets) × 100", "16,00,000 ÷ 25,00,000 × 100 = 64%"),
("Horizontal analysis", "One item across two or more years", "Comparative statement"),
("Vertical analysis", "Items of one year against a base of 100", "Common size statement"),
("Intra-firm comparison", "Same firm, different years", "Asha Ltd., 2025 and 2026"),
("Inter-firm comparison", "Different firms, normally same industry", "Pine Ltd. and Quill Ltd., 2026"),
("Liquidity", "Ability to pay short-term dues", "Main interest of trade payables"),
("Solvency", "Ability to pay long-term debt", "Main interest of long-term lenders"),
],
"worked": [
("The revenue from operations of a company was ₹8,00,000 in 2024–25 and ₹10,00,000 in 2025–26. In the comparative Statement of Profit and Loss, the percentage change will be: (A) 20% (B) 25% (C) 80% (D) 125% (1 mark)", """
<ol><li>Absolute change = 10,00,000 − 8,00,000 = ₹2,00,000.</li><li>Percentage change = 2,00,000 ÷ 8,00,000 × 100 = 25%.</li></ol>
<p class="ans"><b>(B) 25%.</b> Option (A) wrongly divides by the current year's figure.</p>
"""),
("Assertion (A): Common size statements are useful for comparing two firms of different sizes. Reason (R): In a common size statement every item is expressed as a percentage of a common base. Choose: (A) Both A and R are true and R is the correct explanation of A (B) Both are true but R is not the correct explanation of A (C) A is true but R is false (D) A is false but R is true (1 mark)", """
<p class="ans"><b>(A) Both are true and R is the correct explanation of A.</b> When each firm's base is taken as 100, the difference in rupee size disappears and only the structure is compared.</p>
"""),
("State the interest of the following users in the analysis of financial statements: (i) trade payables, (ii) long-term lenders, (iii) investors. (3 marks)", """
<ol>
<li><b>Trade payables</b> want to know whether the firm can meet their claims over a short period. They look mainly at its <b>liquidity</b>.</li>
<li><b>Long-term lenders</b> want to know whether the firm can pay interest regularly and repay the principal on time. They look at its <b>long-term solvency</b>, its profitability over time and its capital structure.</li>
<li><b>Investors</b> want to know the safety of and return on their investment. They look at <b>present and future profitability</b>, risk and the efficiency of management.</li>
</ol>
<p class="ans">One mark for each user: name the interest and give the reason.</p>
"""),
("From the following information, prepare a comparative Statement of Profit and Loss of Bhanu Ltd. for the years ended 31 March 2025 and 2026. Revenue from operations: 2025–26 ₹20,00,000; 2024–25 ₹16,00,000. Cost of materials consumed: 55% of revenue from operations in 2025–26 and 50% in 2024–25. Employee benefit expenses: ₹2,00,000 in each year. Other expenses: 10% of cost of materials consumed. Income tax rate: 25%. (3 marks)", """
<p><b>Working</b></p>
<ul><li>Cost of materials consumed: 2024–25 = 50% of 16,00,000 = ₹8,00,000; 2025–26 = 55% of 20,00,000 = ₹11,00,000.</li>
<li>Other expenses: 10% of 8,00,000 = ₹80,000; 10% of 11,00,000 = ₹1,10,000.</li></ul>
<p><b>Comparative Statement of Profit and Loss of Bhanu Ltd. for the years ended 31 March 2025 and 2026</b></p>
""" + _comparative(_BH) + """
<p class="ans">The question gives the current year first, but the statement shows the <b>earlier year first</b>. Employee benefit expenses did not change, so both change columns show a dash.</p>
"""),
("From the following information, prepare a common size Statement of Profit and Loss of Dhara Ltd. for the years ended 31 March 2025 and 2026. Figures are for 2024–25 and 2025–26 respectively. Revenue from operations ₹5,00,000 and ₹8,00,000; other income ₹25,000 and ₹24,000; purchases of stock-in-trade ₹3,00,000 and ₹5,20,000; change in inventories of stock-in-trade ₹20,000 and ₹(40,000); employee benefit expenses ₹50,000 and ₹96,000; income tax 40%. (3 marks)", """
<p><b>Common Size Statement of Profit and Loss of Dhara Ltd. for the years ended 31 March 2025 and 2026</b></p>
""" + _common(_DH, (500000, 800000)) + """
<p><b>Working for 2025–26:</b> Total expenses = 5,20,000 − 40,000 + 96,000 = ₹5,76,000. Tax = 40% of 2,48,000 = ₹99,200.</p>
<p class="ans">A change in inventories in brackets means closing inventory is more than opening inventory, so it <b>reduces</b> expenses. Profit after tax is 18.6% of revenue from operations in both years, although it rose from ₹93,000 to ₹1,48,800.</p>
"""),
("Distinguish between comparative statements and common size statements on the basis of (i) type of analysis, (ii) base used and (iii) use. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Comparative statement</th><th>Common size statement</th></tr>
<tr><td>(i) Type of analysis</td><td>Horizontal analysis: each item is compared across years.</td><td>Vertical analysis: each item is compared with the base of the same year.</td></tr>
<tr><td>(ii) Base used</td><td>The figure of the same item in the previous year.</td><td>Revenue from operations for the Statement of Profit and Loss; total assets for the balance sheet.</td></tr>
<tr><td>(iii) Use</td><td>Shows growth or decline in rupees and in percentage.</td><td>Shows the share of each item in the whole, and allows firms of different sizes to be compared.</td></tr></table>
"""),
("Prepare a comparative balance sheet of Chitra Ltd. as at 31 March 2025 and 2026 from these balances (2025; 2026): share capital ₹8,00,000; ₹10,00,000. Trade payables ₹1,00,000; ₹1,20,000. Property, plant and equipment and intangible assets ₹10,00,000; ₹12,50,000. Reserves and surplus ₹2,00,000; ₹1,50,000. Inventories ₹3,50,000; ₹2,80,000. Long-term borrowings ₹4,00,000; ₹5,00,000. Trade receivables ₹1,50,000; ₹1,80,000. Short-term borrowings ₹1,00,000; ₹1,30,000. Cash and cash equivalents ₹1,00,000; ₹90,000. Non-current investments Nil; ₹1,00,000. (4 marks)", """
<p><b>Comparative Balance Sheet of Chitra Ltd. as at 31 March 2025 and 2026</b></p>
""" + _comparative(_CH) + """
<p class="ans"><b>Check:</b> both totals change by ₹3,00,000, which is 18.75% of ₹16,00,000. Non-current investments were nil in 2025, so no percentage can be calculated.</p>
"""),
("The balances of Pine Ltd. and Quill Ltd., two firms in the same industry, as at 31 March 2026 are (Pine; Quill): share capital ₹16,00,000; ₹5,00,000. Reserves and surplus ₹8,00,000; ₹1,00,000. Long-term borrowings ₹12,00,000; ₹1,50,000. Trade payables ₹4,00,000; ₹2,50,000. Property, plant and equipment and intangible assets ₹26,00,000; ₹5,50,000. Inventories ₹6,00,000; ₹2,40,000. Trade receivables ₹5,00,000; ₹1,60,000. Cash and cash equivalents ₹3,00,000; ₹50,000. (a) Prepare a common size balance sheet. (b) Which firm depends more on long-term borrowings? (c) Which firm is better placed to pay its short-term dues? Give reasons. (6 marks)", """
<p><b>(a) Common Size Balance Sheet of Pine Ltd. and Quill Ltd. as at 31 March 2026</b></p>
""" + _common(_PQ, _PQT, "Pine Ltd.", "Quill Ltd.", "total") + """
<p><b>(b)</b> <b>Pine Ltd.</b> depends more on long-term borrowings. They finance 30% of its total assets, against 15% for Quill Ltd.</p>
<p><b>(c)</b> <b>Pine Ltd.</b> is better placed to pay its short-term dues.</p>
<ul><li>Pine Ltd.: current assets = 15 + 12.5 + 7.5 = 35% of the total, against current liabilities of 10%.</li>
<li>Quill Ltd.: current assets = 24 + 16 + 5 = 45% of the total, against current liabilities of 25%.</li></ul>
<p class="ans">Pine has 35 ÷ 10 = <b>3.5 times</b> its current liabilities in current assets, while Quill has 45 ÷ 25 = <b>1.8 times</b>. The percentages allow a fair comparison although Pine's total assets are four times those of Quill.</p>
"""),
],
"mistakes": [
("Dividing by the current year", "Revenue up from ₹8,00,000 to ₹10,00,000: 2,00,000 ÷ 10,00,000 = 20%.", "Divide by the previous year: 2,00,000 ÷ 8,00,000 = 25%."),
("Adding the percentage changes", "Total expenses change = 30% + 20% + 10% = 60%.", "Use the totals: 1,90,000 ÷ 7,50,000 × 100 = 25.33%."),
("Wrong base in a common size P&L", "Taking total revenue ₹10,50,000 as 100.", "Take revenue from operations ₹10,00,000 as 100. Total revenue is then 105%."),
("Decrease shown as an increase", "Cash from ₹1,00,000 to ₹50,000: change 50,000 and 50%.", "Show (50,000) and (50), in brackets or with a minus sign."),
("A percentage on a nil base", "Investments from nil to ₹1,00,000: 100% increase.", "Show the absolute change of ₹1,00,000 and a dash in the percentage column."),
("Horizontal and vertical mixed up", "Common size statements are horizontal analysis.", "Comparative = horizontal (across years). Common size = vertical (within a year)."),
("Share of total read as amount", "Share capital fell because its share went from 50% to 40%.", "The amount stayed at ₹10,00,000. Its share fell because the total rose."),
],
"revision": [
"Analysis simplifies the data; interpretation explains what it means.",
"CBSE tools: comparative statements, common size statements, ratio analysis, cash flow analysis.",
"Comparative statements = horizontal analysis.",
"Common size statements = vertical analysis.",
"Intra-firm: same firm over time. Inter-firm: one firm with another.",
"Percentage change = absolute change ÷ previous year × 100.",
"Write the earlier year first, and show a decrease in brackets.",
"Previous year nil: give the absolute change and no percentage.",
"The percentage change column does not add up; work out each total separately.",
"Common size P&L: revenue from operations = 100.",
"Common size balance sheet: total assets = 100 = total equity and liabilities.",
"With other income, total revenue in a common size P&L is more than 100.",
"Trade payables look at liquidity; long-term lenders look at solvency; investors look at profitability.",
"Limitations: price level changes ignored, changes in accounting methods, only a study of reports, monetary data only, may not show the current position.",
"Write the heading, the years or the date, and (₹) and (%) over the columns.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
