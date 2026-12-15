"""Class 12 Accountancy (055) — Chapter 9: Accounting Ratios (NCERT, CBSE 2026–27 syllabus, Part B).

Syllabus check (CBSE 2026–27, Accountancy_SecP2_2026-27.pdf): meaning, objectives, advantages, classification and computation.
Liquidity: current, quick. Solvency: debt to equity, total assets to debt, proprietary, interest coverage, debt to capital employed.
Activity: inventory, trade receivables, trade payables, fixed assets, net assets, working capital turnover. Profitability: gross profit,
operating, operating profit, net profit (before and after tax), return on investment. NCERT's return on shareholders' funds, EPS, book
value, dividend payout and P/E ratios are not in the syllabus and are left out. Every ratio below is computed in code.
"""
from decimal import Decimal, ROUND_HALF_UP

_F = 'font-family="Inter,Segoe UI,sans-serif" fill="#1f2937"'


def _rs(n):
    """Indian digit grouping."""
    assert n == int(n) and n >= 0, n
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while head:
        parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(parts + [tail])


def _r(a, b, k=1):
    """a ÷ b × k, two decimals at most, half up."""
    v = (Decimal(a) * k / Decimal(b)).quantize(Decimal("0.01"), ROUND_HALF_UP)
    t = f"{v:f}"
    return t.rstrip("0").rstrip(".")


def _table(head, rows, right=()):
    """Plain table; columns listed in `right` are right-aligned; a label starting with '*' makes a bold total row."""
    num = ' style="text-align:right;white-space:nowrap"'
    h = ['<table style="margin-bottom:14px"><tr>' + "".join(f'<th{num if i in right else ""}>{c}</th>' for i, c in enumerate(head)) + "</tr>"]
    for row in rows:
        b, e = ("<b>", "</b>") if row[0].startswith("*") else ("", "")
        h.append("<tr>" + "".join(f'<td{num if i in right else ""}>{b}{c.lstrip("*")}{e}</td>' for i, c in enumerate(row)) + "</tr>")
    return "".join(h) + "</table>"


# Meera Ltd.: one set of figures, used for every ratio in the Concepts section
SC, RS_, DEB, LTP = 1000000, 600000, 750000, 50000
STB, TP, OCL, STP = 100000, 400000, 50000, 50000
NCA, INV, PRE, TR, CINV, CASH = 1800000, 460000, 40000, 500000, 40000, 160000
SHF, DEBT, CL = SC + RS_, DEB + LTP, STB + TP + OCL + STP
QA = TR + CINV + CASH
CA = QA + INV + PRE
TA = NCA + CA
CE, WC = SHF + DEBT, CA - CL
assert TA == SHF + DEBT + CL and CE == TA - CL
REV, CREV, COR, OPEX, OTH = 4800000, 3200000, 3200000, 928000, 48000
INT = DEB * 8 // 100
OINV, OTR, OTP, CPUR = 340000, 300000, 320000, 2160000
AINV, ATR, ATP = (OINV + INV) // 2, (OTR + TR) // 2, (OTP + TP) // 2
GP = REV - COR
OP = GP - OPEX
PBIT = OP + OTH
PBT = PBIT - INT
TAX = PBT * 25 // 100
PAT = PBT - TAX


def _classes():
    rows = [("Liquidity ratios", "Can it pay short-term dues?", ["Current ratio", "Quick ratio"], "#eaf1fb", "#1a3a6b"),
            ("Solvency ratios", "Can it pay long-term debt?", ["Debt to equity ratio", "Debt to capital employed ratio", "Proprietary ratio", "Total assets to debt ratio", "Interest coverage ratio"], "#fdf3d9", "#8a5a00"),
            ("Activity (turnover) ratios", "How well are resources used?", ["Inventory turnover ratio", "Trade receivables turnover ratio", "Trade payables turnover ratio", "Fixed assets turnover ratio", "Net assets turnover ratio", "Working capital turnover ratio"], "#e9f5f1", "#176152"),
            ("Profitability ratios", "How much does it earn?", ["Gross profit ratio", "Operating ratio", "Operating profit ratio", "Net profit ratio", "Return on investment (ROI)"], "#f3edfb", "#54328a")]
    y, o = 62, []
    for t, s, rs, f, c in rows:
        h = 22 + 20 * len(rs)
        m = y + h / 2
        o.append(f'<path d="M18 {m} H34" stroke="#1f2937" stroke-width="2"/><polygon points="44,{m} 33,{m - 6} 33,{m + 6}" fill="#1f2937"/>'
                 f'<rect x="44" y="{y}" width="222" height="{h}" rx="8" fill="{c}"/><text x="155" y="{m - 4}" text-anchor="middle" font-weight="700" font-size="14" fill="#ffffff">{t}</text>'
                 f'<text x="155" y="{m + 16}" text-anchor="middle" fill="#ffffff">{s}</text><path d="M266 {m} H286" stroke="#1f2937" stroke-width="2"/>'
                 f'<rect x="286" y="{y}" width="244" height="{h}" rx="8" fill="{f}" stroke="{c}" stroke-width="1.5"/>')
        o += [f'<text x="302" y="{y + 26 + 20 * i}">{r}</text>' for i, r in enumerate(rs)]
        last, y = m, y + h + 12
    return "\n".join([f'<svg viewBox="0 0 540 {y}" role="img" aria-labelledby="t-cl" xmlns="http://www.w3.org/2000/svg">',
                      '<title id="t-cl">Functional classification of accounting ratios into liquidity, solvency, activity and profitability ratios</title>', f'<g {_F} font-size="13">',
                      '<rect x="90" y="8" width="360" height="38" rx="8" fill="#1f2937"/><text x="270" y="32" text-anchor="middle" font-weight="700" font-size="14.5" fill="#ffffff">Accounting ratios (functional classification)</text>',
                      f'<path d="M90 27 H18 V{last}" stroke="#1f2937" stroke-width="2" fill="none"/>'] + o + ["</g></svg>"])


def _blocks():
    """Balance sheet drawn to scale: 12 px = ₹1 lakh."""
    def k(v):
        return v * 12 / 100000
    t = 44
    o = ['<svg viewBox="0 0 560 446" role="img" aria-labelledby="t-bk" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-bk">Balance sheet of Meera Ltd. as blocks, showing capital employed, working capital, current assets and quick assets</title>', f'<g {_F} font-size="13" text-anchor="middle">',
         '<text x="162" y="18" font-weight="700" font-size="14">Equity and</text><text x="162" y="36" font-weight="700" font-size="14">Liabilities</text><text x="386" y="30" font-weight="700" font-size="14">Assets</text>']

    def box(x, y, v, name, f, c, ls):
        h = k(v)
        o.append(f'<rect x="{x}" y="{y}" width="144" height="{h}" fill="{f}" stroke="{c}" stroke-width="1.6"/>')
        y0 = y + h / 2 - 9 * (len(ls) - 1) + 5
        for i, s in enumerate(ls):
            o.append(f'<text x="{x + 72}" y="{y0 + 18 * i}"{" font-weight=" + chr(34) + "700" + chr(34) if i < len(ls) - 1 else ""}>{s}</text>')
        return y + h
    y = box(90, t, SHF, "", "#eaf1fb", "#1a3a6b", ["Shareholders'", "funds", f"₹{_rs(SHF)}"])
    y1 = box(90, y, DEBT, "", "#fdf3d9", "#8a5a00", ["Long-term debt", f"₹{_rs(DEBT)}"])
    end = box(90, y1, CL, "", "#fdeaea", "#a12a2a", ["Current", "liabilities", f"₹{_rs(CL)}"])
    z = box(314, t, NCA, "", "#f1f3f6", "#4b5563", ["Non-current", "assets", f"₹{_rs(NCA)}"])
    z1 = box(314, z, INV + PRE, "", "#e9f5f1", "#176152", ["Inventories and", "prepaid expenses", f"₹{_rs(INV + PRE)}"])
    assert box(314, z1, QA, "", "#cfeae1", "#176152", ["Quick assets", f"₹{_rs(QA)}"]) == end
    o.append(f'<path d="M84 {t + 2} H74 V{y1 - 2} H84" stroke="#1a3a6b" stroke-width="2" fill="none"/><text x="36" y="{(t + y1) / 2 - 12}" font-weight="700" fill="#1a3a6b">Capital</text>'
             f'<text x="36" y="{(t + y1) / 2 + 5}" font-weight="700" fill="#1a3a6b">employed</text><text x="36" y="{(t + y1) / 2 + 24}" font-size="12">₹{_rs(CE)}</text>')
    o.append(f'<path d="M464 {z + 2} H474 V{end - 2} H464" stroke="#176152" stroke-width="2" fill="none"/><text x="516" y="{(z + end) / 2 - 12}" font-weight="700" fill="#176152">Current</text>'
             f'<text x="516" y="{(z + end) / 2 + 5}" font-weight="700" fill="#176152">assets</text><text x="516" y="{(z + end) / 2 + 24}" font-size="12">₹{_rs(CA)}</text>')
    o.append(f'<path d="M234 {z} H314 M234 {y1} H314" stroke="#54328a" stroke-width="1.5" stroke-dasharray="5 4"/>'
             f'<text x="274" y="{(z + y1) / 2 - 12}" font-weight="700" fill="#54328a">Working</text><text x="274" y="{(z + y1) / 2 + 5}" font-weight="700" fill="#54328a">capital</text><text x="274" y="{(z + y1) / 2 + 24}" font-size="12">₹{_rs(WC)}</text>')
    o.append(f'<text x="162" y="{end + 24}" font-weight="700">Total ₹{_rs(TA)}</text><text x="386" y="{end + 24}" font-weight="700">Total ₹{_rs(TA)}</text></g></svg>')
    return "\n".join(o)


def _split():
    """Revenue from operations split into cost, expenses and profit, to scale: 5.2 px = 1%."""
    W = 520
    a, b = W * COR / REV, W * OPEX / REV
    x1, x2, end = 10 + a, 10 + a + b, 10 + W
    o = ['<svg viewBox="0 0 540 338" role="img" aria-labelledby="t-sp" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-sp">Revenue from operations of 100 per cent split into cost of revenue, operating expenses and operating profit</title>', f'<g {_F} font-size="13" text-anchor="middle">',
         f'<rect x="10" y="10" width="{W}" height="42" fill="#1a3a6b"/><text x="270" y="36" font-weight="700" font-size="14" fill="#ffffff">Revenue from operations = 100%</text>',
         f'<rect x="10" y="78" width="{a}" height="48" fill="#f1f3f6" stroke="#4b5563" stroke-width="1.5"/><text x="{(10 + x1) / 2}" y="98" font-weight="700">Cost of revenue from operations</text><text x="{(10 + x1) / 2}" y="117">{_r(COR, REV, 100)}%</text>',
         f'<rect x="{x1}" y="78" width="{W - a}" height="48" fill="#cfeae1" stroke="#176152" stroke-width="1.5"/><text x="{(x1 + end) / 2}" y="98" font-weight="700" fill="#176152">Gross profit ratio</text><text x="{(x1 + end) / 2}" y="117">{_r(GP, REV, 100)}%</text>',
         f'<path d="M{x1} 126 V166" stroke="#4b5563" stroke-width="1.5" stroke-dasharray="5 4"/>',
         f'<rect x="10" y="166" width="{a}" height="48" fill="#f1f3f6" stroke="#4b5563" stroke-width="1.5"/><text x="{(10 + x1) / 2}" y="186" font-weight="700">Cost of revenue from operations</text><text x="{(10 + x1) / 2}" y="205">{_r(COR, REV, 100)}%</text>',
         f'<rect x="{x1}" y="166" width="{b}" height="48" fill="#fdf3d9" stroke="#8a5a00" stroke-width="1.5"/><text x="{(x1 + x2) / 2}" y="186" font-weight="700" font-size="12">Operating</text><text x="{(x1 + x2) / 2}" y="204" font-size="12">exp. {_r(OPEX, REV, 100)}%</text>',
         f'<rect x="{x2}" y="166" width="{end - x2}" height="48" fill="#e7dcf7" stroke="#54328a" stroke-width="1.5"/><text x="{(x2 + end) / 2}" y="195" font-weight="700">{_r(OP, REV, 100)}%</text>',
         f'<path d="M12 222 V234 H{x2 - 3} V222" stroke="#8a5a00" stroke-width="2" fill="none"/><text x="{(10 + x2) / 2}" y="256" font-weight="700" fill="#8a5a00">Operating ratio</text><text x="{(10 + x2) / 2}" y="275">{_r(COR + OPEX, REV, 100)}%</text>',
         f'<path d="M{x2 + 3} 222 V234 H{end - 2} V222" stroke="#54328a" stroke-width="2" fill="none"/><text x="{(x2 + end) / 2}" y="256" font-weight="700" font-size="12.5" fill="#54328a">Operating</text><text x="{(x2 + end) / 2}" y="273" font-weight="700" font-size="12.5" fill="#54328a">profit ratio</text><text x="{(x2 + end) / 2}" y="291">{_r(OP, REV, 100)}%</text>',
         f'<text x="270" y="324" font-weight="700">Operating ratio + Operating profit ratio = {_r(COR + OPEX, REV, 100)} + {_r(OP, REV, 100)} = 100%</text></g></svg>']
    return "\n".join(o)


def _effect():
    """The same two transactions on a current ratio above 1 and below 1."""
    o = ['<svg viewBox="0 0 540 452" role="img" aria-labelledby="t-ef" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-ef">Effect of paying trade payables and of a credit purchase on a current ratio above one and below one</title>', f'<g {_F} font-size="13" text-anchor="middle">']
    for n, (ca, cl, head, f, c) in enumerate(((200000, 100000, "Current ratio is more than 1", "#eaf1fb", "#1a3a6b"), (100000, 200000, "Current ratio is less than 1", "#fdf3d9", "#8a5a00"))):
        y = 8 + 226 * n
        o.append(f'<text x="10" y="{y + 16}" text-anchor="start" font-weight="700" font-size="14" fill="{c}">{head}</text>'
                 f'<rect x="10" y="{y + 72}" width="132" height="82" rx="8" fill="{c}"/><g fill="#ffffff"><text x="76" y="{y + 94}" font-weight="700">At the start</text>'
                 f'<text x="76" y="{y + 113}" font-size="12">{_rs(ca)} ÷ {_rs(cl)}</text><text x="76" y="{y + 139}" font-weight="700" font-size="16">{_r(ca, cl)} : 1</text></g>')
        for j, (d, l1, l2) in enumerate(((-50000, "Trade payables paid", "₹50,000: both fall"), (50000, "Goods bought on credit", "₹50,000: both rise"))):
            a, b = ca + d, cl + d
            up = a * cl > ca * b
            m = y + 66 + 94 * j
            col = "#176152" if up else "#a12a2a"
            o.append(f'<path d="M142 {y + 113} L160 {y + 113} L160 {m} L352 {m}" stroke="#1f2937" stroke-width="1.8" fill="none"/><polygon points="364,{m} 352,{m - 6} 352,{m + 6}" fill="#1f2937"/>'
                     f'<text x="257" y="{m - 10}" font-weight="700">{l1}</text><text x="257" y="{m + 20}">{l2}</text>'
                     f'<rect x="364" y="{m - 38}" width="166" height="76" rx="8" fill="{f}" stroke="{col}" stroke-width="2"/><text x="447" y="{m - 18}" font-size="12">{_rs(a)} ÷ {_rs(b)}</text>'
                     f'<text x="447" y="{m + 4}" font-weight="700" font-size="16">{_r(a, b)} : 1</text><text x="447" y="{m + 25}" font-weight="700" fill="{col}">Ratio {"rises" if up else "falls"}</text>')
    return "\n".join(o + ["</g></svg>"])


_MEERA_BS = _table(["Balance sheet of Meera Ltd. as at 31 March 2026", "₹"], [
    ["Share capital", _rs(SC)], ["Reserves and surplus", _rs(RS_)], ["Long-term borrowings (8% debentures)", _rs(DEB)], ["Long-term provisions", _rs(LTP)],
    ["Short-term borrowings", _rs(STB)], ["Trade payables", _rs(TP)], ["Other current liabilities", _rs(OCL)], ["Short-term provisions", _rs(STP)], ["*Total", _rs(TA)],
    ["Property, plant and equipment (net)", _rs(NCA)], ["Current investments", _rs(CINV)], ["Inventories", _rs(INV)], ["Trade receivables", _rs(TR)],
    ["Cash and cash equivalents", _rs(CASH)], ["Other current assets (prepaid expenses)", _rs(PRE)], ["*Total", _rs(TA)]], (1,))
_MEERA_PL = _table(["For the year 2025–26", "₹"], [
    [f"Revenue from operations (credit ₹{_rs(CREV)})", _rs(REV)], ["Less: Cost of revenue from operations", _rs(COR)], ["*Gross profit", _rs(GP)],
    ["Less: Operating expenses", _rs(OPEX)], ["*Operating profit", _rs(OP)], ["Add: Other income (non-operating)", _rs(OTH)], ["*Profit before interest and tax", _rs(PBIT)],
    ["Less: Interest on debentures", _rs(INT)], ["*Net profit before tax", _rs(PBT)], ["Less: Tax (25%)", _rs(TAX)], ["*Net profit after tax", _rs(PAT)]], (1,))

# Worked-question data
W2_CL = (180000 + 20000) * 10 // 10            # (2.5 − 1.5) × CL = inventories + prepaid
W2_CA, W2_QA = W2_CL * 25 // 10, W2_CL * 15 // 10
assert W2_CA - W2_QA == 200000
W3_REV = 900000; W3_C = W3_REV * 100 // 125; W3_A = W3_C // 6
assert W3_A * 2 == (W3_A - 10000) + (W3_A + 10000)
W5_REV = 2000000; W5_CR = W5_REV * 100 // 125; W5_A = W5_CR // 8; W5_O = 2 * W5_A // 4
W6 = dict(sc=1200000, rs=400000, ltb=700000, ltp=100000, cl=600000)
W6_E, W6_D = W6["sc"] + W6["rs"], W6["ltb"] + W6["ltp"]
W6_TA = W6_E + W6_D + W6["cl"]
W6_PAT, W6_I = 420000, 70000
W6_PBT = W6_PAT * 100 // 70
W7 = dict(rev=2500000, oi=100000, pur=1400000, cl=100000, dr=200000, emp=250000, oth=150000, deb=1000000, sh=1500000)
W7_C = W7["oi"] + W7["pur"] + W7["dr"] - W7["cl"]
W7_OPEX = W7["emp"] + W7["oth"]
W7_OP = W7["rev"] - W7_C - W7_OPEX
W7_I = W7["deb"] // 10
W7_PBT = W7_OP - W7_I
W7_T = W7_PBT * 30 // 100
W7_PAT = W7_PBT - W7_T
W7_CE = W7["deb"] + W7["sh"]


CHAPTER = {
"slug": "accounting-ratios",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 9,
"title": "Accounting Ratios",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part B · Financial Statement Analysis",
"description": "CBSE Class 12 Accountancy Chapter 9 notes: all 18 accounting ratios in the 2026–27 syllabus — liquidity, solvency, activity and profitability — with formulas, effect of transactions, solved questions and common mistakes.",
"glance": """
<p>An accounting ratio connects two related figures from the financial statements, such as current assets and current liabilities. This chapter covers the meaning, objectives, advantages and limitations of ratios. It then works through the 18 ratios in the CBSE 2026–27 syllabus, in four groups: <b>liquidity, solvency, activity and profitability</b>. For each ratio, learn the formula, what goes into it and what the answer tells you.</p>
<ul>
  <li><b>Effect of transactions</b> on the current, quick or debt to equity ratio, with reasons (4 marks in CBSE's 2026–27 sample paper).</li>
  <li><b>Calculating two or more ratios</b> from given balances (its internal choice).</li>
  <li><b>Working backwards</b> from a ratio to a missing figure, such as opening inventory.</li>
  <li><b>Current ratio and quick ratio</b> compared, in 1-mark questions.</li>
  <li><b>Net profit ratio</b> before and after tax, and <b>return on investment</b>.</li>
</ul>
""",
"concepts": [
("Meaning of accounting ratios", """
<p>A <b>ratio</b> shows the relationship between two numbers. When both numbers are taken from the financial statements, it is an <b>accounting ratio</b>. <b>Ratio analysis</b> means calculating such ratios and interpreting them.</p>
<p>The two figures must be <b>related</b>. Gross profit compared with revenue from operations is useful. Purchases compared with furniture means nothing.</p>
<p>A ratio may be written in different ways:</p>
<ul>
  <li><b>Pure ratio</b>, such as 2 : 1 (current ratio).</li>
  <li><b>Percentage</b>, such as 25% (gross profit ratio).</li>
  <li><b>Number of times</b>, such as 8 times (inventory turnover ratio).</li>
  <li><b>Fraction</b>, such as 0.67, or two-thirds (proprietary ratio).</li>
</ul>
"""),
("Objectives and advantages", """
<p><b>Objectives.</b> Ratio analysis is done:</p>
<ol>
  <li>to find the areas of the business that need attention or can be improved;</li>
  <li>to study profitability, liquidity, solvency and efficiency in more depth;</li>
  <li>to compare the firm with other firms, with industry standards and with its own past;</li>
  <li>to provide information for estimates and plans for the future.</li>
</ol>
<p><b>Advantages</b></p>
<ol>
  <li><b>Judges decisions.</b> Ratios show whether operating, financing and investing decisions have worked well.</li>
  <li><b>Simplifies figures.</b> One ratio can summarise a relationship hidden in many large numbers.</li>
  <li><b>Helps comparison.</b> Ratios of several years placed side by side show the direction of change.</li>
  <li><b>Identifies problem areas.</b> A weak ratio points to where the trouble is.</li>
  <li><b>Helps in SWOT analysis</b>: strengths, weaknesses, opportunities and threats.</li>
  <li><b>Allows various comparisons</b>: intra-firm, inter-firm and against a set standard.</li>
</ol>
"""),
("Limitations", """
<p>Some limitations come from the accounting data, and some from ratios themselves.</p>
<ul>
  <li><b>Accounting data is not exact.</b> It includes estimates and personal judgement, so a precise-looking ratio may mislead.</li>
  <li><b>Price level changes are ignored.</b> Rupees of different years do not have the same purchasing power.</li>
  <li><b>Qualitative aspects are ignored</b>, such as the skill of employees and the quality of management.</li>
  <li><b>Accounting practices differ.</b> Firms using different depreciation or inventory methods cannot be compared directly.</li>
  <li><b>The past is a limited guide to the future.</b> A forecast based only on past ratios may fail.</li>
  <li><b>Ratios are a means, not an end.</b> They point to a problem but do not solve it.</li>
  <li><b>There are no standard definitions or accepted levels.</b> Two analysts may use different formulas, and an “ideal” ratio varies between industries.</li>
</ul>
"""),
("Types of ratios, and the data used in these notes", """
<p>The <b>traditional classification</b> goes by the source of the figures: Statement of Profit and Loss ratios, balance sheet ratios, and composite ratios that take one figure from each. The <b>functional classification</b> goes by purpose. It is the one in common use, and Fig. 1 shows it.</p>
<p>All the ratios below are calculated from the same company, so that you can see how they fit together. Fig. 2 shows its balance sheet as blocks.</p>
""" + _MEERA_BS + _MEERA_PL + f"""
<p><b>Other information:</b> opening inventories ₹{_rs(OINV)}; opening trade receivables ₹{_rs(OTR)}; opening trade payables ₹{_rs(OTP)}; net credit purchases ₹{_rs(CPUR)}.</p>
"""),
("Liquidity ratios: current and quick", f"""
<p><b>Liquidity</b> is the ability to pay short-term dues on time.</p>
<p class="eq" style="white-space:normal">Current ratio = Current Assets ÷ Current Liabilities</p>
<p>Meera Ltd.: {_rs(CA)} ÷ {_rs(CL)} = <b>{_r(CA, CL)} : 1</b>.</p>
<ul>
  <li><b>Current assets</b> are current investments, inventories, trade receivables, cash and cash equivalents, short-term loans and advances, and other current assets.</li>
  <li><b>Current liabilities</b> are short-term borrowings, trade payables, other current liabilities and short-term provisions.</li>
</ul>
<p>About <b>2 : 1</b> is normally considered safe. The extra current assets are a margin of safety in case some of them realise less than expected. A very high ratio is not good either, because funds may be lying idle in inventories or receivables.</p>
<p class="eq" style="white-space:normal">Quick ratio = Quick Assets ÷ Current Liabilities</p>
<p class="eq" style="white-space:normal">Quick assets = Current Assets − Inventories − Prepaid Expenses − Advance Tax</p>
<p>Meera Ltd.: {_rs(CA)} − {_rs(INV)} − {_rs(PRE)} = {_rs(QA)}, and {_rs(QA)} ÷ {_rs(CL)} = <b>{_r(QA, CL)} : 1</b>.</p>
<p>The quick ratio is also called the <b>liquid ratio</b> or <b>acid-test ratio</b>. Inventories are left out because they must first be sold. Prepaid expenses and advance tax will not turn into cash. About <b>1 : 1</b> is considered satisfactory. The quick ratio can equal the current ratio, but can never be more than it.</p>
"""),
("How transactions change a ratio", """
<p>First write which side changes, then decide the result.</p>
<ul>
  <li><b>Only the numerator rises</b> → the ratio rises. <b>Only the denominator rises</b> → the ratio falls.</li>
  <li><b>One current asset replaces another</b> of the same amount (cash received from trade receivables) → no change in the current ratio.</li>
  <li><b>Both sides change by the same amount</b> → the answer depends on whether the ratio is above or below 1 (Fig. 3).</li>
</ul>
<table style="margin-bottom:14px"><tr><th>Ratio before</th><th>Both rise equally</th><th>Both fall equally</th></tr>
<tr><td>More than 1</td><td>Ratio falls</td><td>Ratio rises</td></tr>
<tr><td>Exactly 1</td><td>No change</td><td>No change</td></tr>
<tr><td>Less than 1</td><td>Ratio rises</td><td>Ratio falls</td></tr></table>
<p>The same transaction may affect two ratios differently. Buying goods for cash does not change the current ratio, but it lowers the quick ratio, because cash is a quick asset and inventory is not.</p>
"""),
("Solvency ratios", f"""
<p><b>Solvency</b> is the ability to meet long-term obligations: to pay interest regularly and repay the principal when due.</p>
<ul>
  <li><b>Debt</b> means long-term debt: long-term borrowings, other long-term liabilities and long-term provisions.</li>
  <li><b>Equity</b>, or shareholders' funds, is share capital (equity and preference), reserves and surplus, and money received against share warrants. It also equals non-current assets + working capital − non-current liabilities.</li>
  <li><b>Capital employed</b> = long-term debt + shareholders' funds. It equals <b>net assets</b> = total assets − current liabilities.</li>
</ul>
<p>For Meera Ltd., debt = ₹{_rs(DEBT)}, equity = ₹{_rs(SHF)} and capital employed = ₹{_rs(CE)}.</p>
<p class="eq" style="white-space:normal">Debt to equity ratio = Long-term Debt ÷ Shareholders' Funds</p>
<p>{_rs(DEBT)} ÷ {_rs(SHF)} = <b>{_r(DEBT, SHF)} : 1</b>. Up to <b>2 : 1</b> is generally considered safe, though this varies between industries. A low ratio gives lenders more security. A high ratio is riskier, because interest must be paid whether or not there is a profit.</p>
<p class="eq" style="white-space:normal">Debt to capital employed ratio = Long-term Debt ÷ Capital Employed</p>
<p>{_rs(DEBT)} ÷ {_rs(CE)} = <b>{_r(DEBT, CE)} : 1</b>. One-third of the long-term funds are borrowed.</p>
<p class="eq" style="white-space:normal">Proprietary ratio = Shareholders' Funds ÷ Capital Employed</p>
<p>{_rs(SHF)} ÷ {_rs(CE)} = <b>{_r(SHF, CE)} : 1</b>. On this basis, the proprietary ratio and the debt to capital employed ratio add up to 1. The proprietary ratio may also be calculated on <b>total assets</b>: {_rs(SHF)} ÷ {_rs(TA)} = {_r(SHF, TA)} : 1. Always write the formula you use. A higher ratio is safer for creditors.</p>
<p class="eq" style="white-space:normal">Total assets to debt ratio = Total Assets ÷ Long-term Debt</p>
<p>{_rs(TA)} ÷ {_rs(DEBT)} = <b>{_r(TA, DEBT)} : 1</b>. It shows how far assets cover long-term debt. A higher ratio means more security for lenders.</p>
<p class="eq" style="white-space:normal">Interest coverage ratio = Net Profit before Interest and Tax ÷ Interest on Long-term Debt</p>
<p>{_rs(PBIT)} ÷ {_rs(INT)} = <b>{_r(PBIT, INT)} times</b>. Profit is {_r(PBIT, INT)} times the interest due, so lenders are well protected. Tax and interest are added back because interest is paid out of profit before both.</p>
"""),
("Activity ratios: inventory, receivables and payables", f"""
<p><b>Activity ratios</b>, or turnover ratios, show how quickly resources are used to produce revenue. They are expressed in <b>times</b>.</p>
<p class="eq" style="white-space:normal">Inventory turnover ratio = Cost of Revenue from Operations ÷ Average Inventory</p>
<p>Average inventory = ({_rs(OINV)} + {_rs(INV)}) ÷ 2 = {_rs(AINV)}. Ratio = {_rs(COR)} ÷ {_rs(AINV)} = <b>{_r(COR, AINV)} times</b>.</p>
<p>Cost of revenue from operations can be found in two ways:</p>
<ul>
  <li>Revenue from operations − Gross profit</li>
  <li>Opening inventory + Net purchases + Direct expenses − Closing inventory</li>
</ul>
<p>Cost is used, not selling price, because inventory is valued at cost. A low ratio may mean poor buying or obsolete stock. A very high ratio may come from buying in very small lots or selling at a low margin.</p>
<p class="eq" style="white-space:normal">Trade receivables turnover ratio = Net Credit Revenue from Operations ÷ Average Trade Receivables</p>
<p>{_rs(CREV)} ÷ {_rs(ATR)} = <b>{_r(CREV, ATR)} times</b>. Trade receivables are debtors and bills receivable. Take debtors <b>before</b> deducting the provision for doubtful debts. A higher ratio means faster collection.</p>
<p class="eq" style="white-space:normal">Average collection period = 365 days (or 12 months) ÷ Trade Receivables Turnover Ratio</p>
<p>365 ÷ {_r(CREV, ATR)} = {_r(365 * ATR, CREV)}, or about <b>46 days</b>.</p>
<p class="eq" style="white-space:normal">Trade payables turnover ratio = Net Credit Purchases ÷ Average Trade Payables</p>
<p>{_rs(CPUR)} ÷ {_rs(ATP)} = <b>{_r(CPUR, ATP)} times</b>. Average payment period = 365 ÷ {_r(CPUR, ATP)} = {_r(365 * ATP, CPUR)}, or about <b>61 days</b>. Trade payables are creditors and bills payable. A low ratio may mean that suppliers allow long credit, or that the firm is paying late, which harms its reputation.</p>
<p>If the opening balance is not given, use the closing balance in place of the average. If the credit part is not given, treat all revenue or all purchases as credit. Write this as a note.</p>
"""),
("Activity ratios: fixed assets, net assets and working capital", f"""
<p class="eq" style="white-space:normal">Fixed assets turnover ratio = Revenue from Operations ÷ Net Fixed Assets</p>
<p>{_rs(REV)} ÷ {_rs(NCA)} = <b>{_r(REV, NCA)} times</b>. Net fixed assets means after depreciation.</p>
<p class="eq" style="white-space:normal">Net assets turnover ratio = Revenue from Operations ÷ Capital Employed (Net Assets)</p>
<p>{_rs(REV)} ÷ {_rs(CE)} = <b>{_r(REV, CE)} times</b>.</p>
<p class="eq" style="white-space:normal">Working capital turnover ratio = Revenue from Operations ÷ Working Capital</p>
<p>Working capital = current assets − current liabilities = {_rs(WC)}. {_rs(REV)} ÷ {_rs(WC)} = <b>{_r(REV, WC)} times</b>.</p>
<p>A higher ratio generally shows better use of the resource. If the net assets turnover falls, study the other two to see whether fixed assets or working capital is being used less well.</p>
"""),
("Profitability ratios on revenue", f"""
<p>These four are percentages of <b>revenue from operations</b>, not of total revenue. Fig. 4 shows how the first three fit together.</p>
<p class="eq" style="white-space:normal">Gross profit ratio = (Gross Profit ÷ Revenue from Operations) × 100</p>
<p>{_rs(GP)} ÷ {_rs(REV)} × 100 = <b>{_r(GP, REV, 100)}%</b>. It shows the margin left to cover operating expenses, non-operating expenses and profit. A change may come from selling prices, purchase prices or the mix of goods sold.</p>
<p class="eq" style="white-space:normal">Operating ratio = [(Cost of Revenue from Operations + Operating Expenses) ÷ Revenue from Operations] × 100</p>
<p>({_rs(COR)} + {_rs(OPEX)}) ÷ {_rs(REV)} × 100 = <b>{_r(COR + OPEX, REV, 100)}%</b>. Operating expenses are employee benefit, office, administrative, selling and distribution expenses, and depreciation. Leave out <b>non-operating</b> items: interest paid, interest or dividend received, loss on sale of assets and loss by fire. A <b>lower</b> operating ratio is better.</p>
<p class="eq" style="white-space:normal">Operating profit ratio = (Operating Profit ÷ Revenue from Operations) × 100 = 100 − Operating ratio</p>
<p>{_rs(OP)} ÷ {_rs(REV)} × 100 = <b>{_r(OP, REV, 100)}%</b>, which is 100 − {_r(COR + OPEX, REV, 100)}.</p>
<p class="eq" style="white-space:normal">Net profit ratio = (Net Profit ÷ Revenue from Operations) × 100</p>
<p>CBSE asks for this ratio on <b>both</b> bases:</p>
<ul>
  <li>Before tax: {_rs(PBT)} ÷ {_rs(REV)} × 100 = <b>{_r(PBT, REV, 100)}%</b></li>
  <li>After tax: {_rs(PAT)} ÷ {_rs(REV)} × 100 = <b>{_r(PAT, REV, 100)}%</b></li>
</ul>
<p>The net profit ratio includes non-operating items, so it measures overall profitability.</p>
"""),
("Return on investment (ROI)", f"""
<p class="eq" style="white-space:normal">ROI = (Net Profit before Interest and Tax ÷ Capital Employed) × 100</p>
<p>{_rs(PBIT)} ÷ {_rs(CE)} × 100 = <b>{_r(PBIT, CE, 100)}%</b>.</p>
<p>ROI is also called <b>return on capital employed</b>. It shows how well the whole of the long-term funds has been used. Profit is taken <b>before interest</b> because capital employed includes the debt on which the interest is paid. The two halves of the formula must match.</p>
<p>Compare ROI with the rate of interest on borrowings. Meera Ltd. earns {_r(PBIT, CE, 100)}% on its funds and pays 8% on its debentures, so borrowing benefits its shareholders. If ROI were below 8%, more borrowing would reduce their return.</p>
"""),
],
"diagrams": [
("classification", "The 18 ratios in the CBSE 2026–27 syllabus, grouped by purpose.", _classes()),
("blocks", "Balance sheet of Meera Ltd. drawn to scale. Capital employed, working capital and quick assets can be read from the blocks.", _blocks()),
("effect", "The same transaction moves the current ratio in opposite directions, depending on whether it starts above or below 1.", _effect()),
("revenue-split", "Revenue from operations of Meera Ltd. split into costs and profit, drawn to scale.", _split()),
],
"formulas": [
("Current ratio", "Current Assets ÷ Current Liabilities", f"{_r(CA, CL)} : 1 · safe level about 2 : 1"),
("Quick ratio", "Quick Assets ÷ Current Liabilities", f"{_r(QA, CL)} : 1 · safe level about 1 : 1"),
("Debt to equity", "Long-term Debt ÷ Shareholders' Funds", f"{_r(DEBT, SHF)} : 1 · safe up to about 2 : 1"),
("Debt to capital employed", "Long-term Debt ÷ Capital Employed", f"{_r(DEBT, CE)} : 1"),
("Proprietary ratio", "Shareholders' Funds ÷ Capital Employed (or Total Assets)", f"{_r(SHF, CE)} : 1 (or {_r(SHF, TA)} : 1)"),
("Total assets to debt", "Total Assets ÷ Long-term Debt", f"{_r(TA, DEBT)} : 1"),
("Interest coverage", "Profit before Interest and Tax ÷ Interest", f"{_r(PBIT, INT)} times"),
("Inventory turnover", "Cost of Revenue ÷ Average Inventory", f"{_r(COR, AINV)} times"),
("Trade receivables turnover", "Net Credit Revenue ÷ Average Trade Receivables", f"{_r(CREV, ATR)} times"),
("Trade payables turnover", "Net Credit Purchases ÷ Average Trade Payables", f"{_r(CPUR, ATP)} times"),
("Fixed assets turnover", "Revenue ÷ Net Fixed Assets", f"{_r(REV, NCA)} times"),
("Net assets turnover", "Revenue ÷ Capital Employed", f"{_r(REV, CE)} times"),
("Working capital turnover", "Revenue ÷ Working Capital", f"{_r(REV, WC)} times"),
("Gross profit ratio", "Gross Profit ÷ Revenue × 100", f"{_r(GP, REV, 100)}%"),
("Operating ratio", "(Cost of Revenue + Operating Expenses) ÷ Revenue × 100", f"{_r(COR + OPEX, REV, 100)}%"),
("Operating profit ratio", "Operating Profit ÷ Revenue × 100", f"{_r(OP, REV, 100)}%"),
("Net profit ratio", "Net Profit ÷ Revenue × 100", f"{_r(PBT, REV, 100)}% before tax; {_r(PAT, REV, 100)}% after tax"),
("Return on investment", "Profit before Interest and Tax ÷ Capital Employed × 100", f"{_r(PBIT, CE, 100)}%"),
],
"worked": [
("The current ratio of a company is 0.8 : 1. Which of these transactions will increase it? (A) Payment to trade payables (B) Purchase of goods on credit (C) Cash received from trade receivables (D) Purchase of machinery for cash (1 mark)", """
<p class="ans"><b>(B) Purchase of goods on credit.</b> Current assets and current liabilities rise by the same amount, and the ratio is below 1, so it rises. (A) lowers it, (C) leaves it unchanged, and (D) lowers it because only current assets fall.</p>
"""),
("The current ratio of a company is 2.5 : 1 and its quick ratio is 1.5 : 1. Its inventories are ₹1,80,000 and prepaid expenses are ₹20,000. There is no advance tax. Calculate current liabilities, current assets and quick assets. (3 marks)", f"""
<ol>
<li>Let current liabilities be x. Then current assets = 2.5x and quick assets = 1.5x.</li>
<li>Current assets − Quick assets = Inventories + Prepaid expenses<br>2.5x − 1.5x = 1,80,000 + 20,000, so x = {_rs(W2_CL)}.</li>
<li>Current assets = 2.5 × {_rs(W2_CL)} = {_rs(W2_CA)}. Quick assets = 1.5 × {_rs(W2_CL)} = {_rs(W2_QA)}.</li>
</ol>
<p class="ans"><b>Current liabilities ₹{_rs(W2_CL)}; current assets ₹{_rs(W2_CA)}; quick assets ₹{_rs(W2_QA)}.</b> Check: {_rs(W2_CA)} − {_rs(W2_QA)} = ₹{_rs(W2_CA - W2_QA)}.</p>
"""),
("Revenue from operations is ₹9,00,000, gross profit is 25% on cost and the inventory turnover ratio is 6 times. Closing inventory is ₹20,000 more than opening inventory. Find opening and closing inventory. (3 marks)", f"""
<ol>
<li>Gross profit is 25% <b>on cost</b>. If cost is 100, revenue is 125. Cost of revenue from operations = 9,00,000 × 100 ÷ 125 = ₹{_rs(W3_C)}.</li>
<li>Average inventory = {_rs(W3_C)} ÷ 6 = ₹{_rs(W3_A)}.</li>
<li>Let opening inventory be x. Then (x + x + 20,000) ÷ 2 = {_rs(W3_A)}, so 2x = {_rs(2 * W3_A - 20000)} and x = {_rs(W3_A - 10000)}.</li>
</ol>
<p class="ans"><b>Opening inventory ₹{_rs(W3_A - 10000)}; closing inventory ₹{_rs(W3_A + 10000)}.</b></p>
"""),
("The total revenue from operations of a company is ₹20,00,000. Cash revenue is 25% of credit revenue. The trade receivables turnover ratio is 8 times, and closing trade receivables are three times the opening trade receivables. Calculate opening and closing trade receivables. (3 marks)", f"""
<ol>
<li>Let credit revenue be x. Then x + 0.25x = 20,00,000, so x = ₹{_rs(W5_CR)}.</li>
<li>Average trade receivables = {_rs(W5_CR)} ÷ 8 = ₹{_rs(W5_A)}.</li>
<li>Let opening trade receivables be y. Then (y + 3y) ÷ 2 = {_rs(W5_A)}, so 2y = {_rs(W5_A)} and y = {_rs(W5_O)}.</li>
</ol>
<p class="ans"><b>Opening trade receivables ₹{_rs(W5_O)}; closing trade receivables ₹{_rs(3 * W5_O)}.</b> Cash revenue is 25% of credit revenue, not of total revenue.</p>
"""),
("The quick ratio of a company is 1.5 : 1. State, with reasons, whether it will increase, decrease or not change when: (i) goods costing ₹40,000 are sold on credit for ₹50,000; (ii) a trade payable of ₹30,000 is paid by cheque; (iii) goods of ₹25,000 are bought for cash; (iv) a debtor gives a bills receivable for ₹20,000. (4 marks)", """
<ol type="i">
<li><b>Increase.</b> Trade receivables, a quick asset, rise by ₹50,000. Inventories are not quick assets. Current liabilities do not change.</li>
<li><b>Increase.</b> Quick assets and current liabilities both fall by ₹30,000. The ratio is above 1, so it rises.</li>
<li><b>Decrease.</b> Cash falls by ₹25,000. The inventory bought is not a quick asset. Current liabilities do not change.</li>
<li><b>No change.</b> Debtors fall and bills receivable rise by ₹20,000. Both are trade receivables, so total quick assets stay the same.</li>
</ol>
<p class="ans">For each case: half a mark for the effect and half a mark for the reason. An effect without a reason does not earn full marks.</p>
"""),
("The debt to equity ratio of a company is 1 : 2. State, with reasons, the effect on this ratio of: (i) issue of equity shares for cash ₹2,00,000; (ii) redemption of debentures of ₹1,00,000 at par by cheque; (iii) purchase of goods on credit ₹50,000. (3 marks)", """
<ol>
<li><b>Decrease.</b> Shareholders' funds rise by ₹2,00,000 and long-term debt does not change.</li>
<li><b>Decrease.</b> Long-term debt falls by ₹1,00,000. Redemption at par does not change the total of shareholders' funds.</li>
<li><b>No change.</b> Trade payables are a current liability. Neither long-term debt nor shareholders' funds is affected.</li>
</ol>
<p class="ans">Test every transaction with two questions: does long-term debt change, and do shareholders' funds change?</p>
"""),
("From the following information, calculate (i) debt to equity ratio, (ii) total assets to debt ratio, (iii) proprietary ratio and (iv) interest coverage ratio. Share capital ₹12,00,000; reserves and surplus ₹4,00,000; 10% long-term borrowings ₹7,00,000; long-term provisions ₹1,00,000; current liabilities ₹6,00,000; net profit after tax ₹4,20,000; tax rate 30%. (4 marks)", f"""
<p><b>Working</b></p>
<ul>
<li>Shareholders' funds = 12,00,000 + 4,00,000 = ₹{_rs(W6_E)}.</li>
<li>Long-term debt = 7,00,000 + 1,00,000 = ₹{_rs(W6_D)}.</li>
<li>Total assets = Total of equity and liabilities = {_rs(W6_E)} + {_rs(W6_D)} + 6,00,000 = ₹{_rs(W6_TA)}.</li>
<li>Net profit before tax = 4,20,000 × 100 ÷ 70 = ₹{_rs(W6_PBT)}. Interest = 10% of 7,00,000 = ₹{_rs(W6_I)}. Net profit before interest and tax = ₹{_rs(W6_PBT + W6_I)}.</li>
</ul>
<ol>
<li>Debt to equity ratio = Long-term Debt ÷ Shareholders' Funds = {_rs(W6_D)} ÷ {_rs(W6_E)} = <b>{_r(W6_D, W6_E)} : 1</b></li>
<li>Total assets to debt ratio = Total Assets ÷ Long-term Debt = {_rs(W6_TA)} ÷ {_rs(W6_D)} = <b>{_r(W6_TA, W6_D)} : 1</b></li>
<li>Proprietary ratio = Shareholders' Funds ÷ Capital Employed = {_rs(W6_E)} ÷ {_rs(W6_E + W6_D)} = <b>{_r(W6_E, W6_E + W6_D)} : 1</b></li>
<li>Interest coverage ratio = Net Profit before Interest and Tax ÷ Interest = {_rs(W6_PBT + W6_I)} ÷ {_rs(W6_I)} = <b>{_r(W6_PBT + W6_I, W6_I)} times</b></li>
</ol>
<p class="ans">If you base the proprietary ratio on total assets, it is {_rs(W6_E)} ÷ {_rs(W6_TA)} = {_r(W6_E, W6_TA)} : 1. State the formula you have used.</p>
"""),
("From the following information, calculate (i) gross profit ratio, (ii) operating ratio, (iii) net profit ratio before tax and after tax, (iv) return on investment and (v) inventory turnover ratio. Revenue from operations ₹25,00,000; opening inventory ₹1,00,000; closing inventory ₹1,00,000; purchases ₹14,00,000; direct expenses ₹2,00,000; employee benefit expenses ₹2,50,000; other operating expenses ₹1,50,000; 10% debentures ₹10,00,000; shareholders' funds ₹15,00,000; tax rate 30%. (6 marks)", f"""
<p><b>Working</b></p>
<ul>
<li>Cost of revenue from operations = 1,00,000 + 14,00,000 + 2,00,000 − 1,00,000 = ₹{_rs(W7_C)}.</li>
<li>Gross profit = 25,00,000 − {_rs(W7_C)} = ₹{_rs(W7["rev"] - W7_C)}.</li>
<li>Operating expenses = 2,50,000 + 1,50,000 = ₹{_rs(W7_OPEX)}. Operating profit = ₹{_rs(W7_OP)}. There are no non-operating items except interest, so this is also the net profit before interest and tax.</li>
<li>Interest = 10% of 10,00,000 = ₹{_rs(W7_I)}. Net profit before tax = ₹{_rs(W7_PBT)}. Tax = 30% = ₹{_rs(W7_T)}. Net profit after tax = ₹{_rs(W7_PAT)}.</li>
<li>Capital employed = 15,00,000 + 10,00,000 = ₹{_rs(W7_CE)}.</li>
</ul>
<ol>
<li>Gross profit ratio = {_rs(W7["rev"] - W7_C)} ÷ 25,00,000 × 100 = <b>{_r(W7["rev"] - W7_C, W7["rev"], 100)}%</b></li>
<li>Operating ratio = ({_rs(W7_C)} + {_rs(W7_OPEX)}) ÷ 25,00,000 × 100 = <b>{_r(W7_C + W7_OPEX, W7["rev"], 100)}%</b></li>
<li>Net profit ratio before tax = {_rs(W7_PBT)} ÷ 25,00,000 × 100 = <b>{_r(W7_PBT, W7["rev"], 100)}%</b>; after tax = {_rs(W7_PAT)} ÷ 25,00,000 × 100 = <b>{_r(W7_PAT, W7["rev"], 100)}%</b></li>
<li>Return on investment = {_rs(W7_OP)} ÷ {_rs(W7_CE)} × 100 = <b>{_r(W7_OP, W7_CE, 100)}%</b></li>
<li>Average inventory = (1,00,000 + 1,00,000) ÷ 2 = ₹1,00,000. Inventory turnover ratio = {_rs(W7_C)} ÷ 1,00,000 = <b>{_r(W7_C, 100000)} times</b></li>
</ol>
<p class="ans"><b>Interpretation:</b> the company earns {_r(W7_OP, W7_CE, 100)}% on its capital employed and pays 10% on its debentures, so borrowing is adding to the shareholders' return.</p>
"""),
],
"mistakes": [
("Only inventories removed from quick assets", f"Quick assets of Meera Ltd. = {_rs(CA)} − {_rs(INV)} = {_rs(CA - INV)}.", f"Remove prepaid expenses and advance tax also: {_rs(CA)} − {_rs(INV)} − {_rs(PRE)} = {_rs(QA)}."),
("“Both sides fall, so no change”", "Trade payables paid when the current ratio is 2 : 1: no change.", "The ratio rises, because it is above 1. Test with figures: 2,00,000 ÷ 1,00,000 becomes 1,50,000 ÷ 50,000 = 3 : 1."),
("Profit on cost taken as profit on revenue", "25% on cost, revenue ₹9,00,000: gross profit = ₹2,25,000.", "Revenue is 125 when cost is 100: gross profit = 9,00,000 × 25 ÷ 125 = ₹1,80,000."),
("Revenue used for inventory turnover", f"{_rs(REV)} ÷ {_rs(AINV)} = {_r(REV, AINV)} times.", f"Use cost of revenue from operations: {_rs(COR)} ÷ {_rs(AINV)} = {_r(COR, AINV)} times."),
("Profit after tax used for ROI or interest coverage", f"Interest coverage = {_rs(PAT)} ÷ {_rs(INT)} = {_r(PAT, INT)} times.", f"Add back tax and interest first: {_rs(PBIT)} ÷ {_rs(INT)} = {_r(PBIT, INT)} times."),
("Interest counted as an operating expense", "Adding finance costs while working out the operating ratio.", "Leave out interest and other non-operating items."),
("No formula or unit in the answer", "Inventory turnover = 8.", "Write the formula, the working and the unit: 8 times, 2 : 1, or 25%."),
],
"revision": [
"Current ratio = current assets ÷ current liabilities; about 2 : 1 is safe.",
"Quick assets leave out inventories, prepaid expenses and advance tax; about 1 : 1 is safe.",
"Equal rise on both sides: a ratio above 1 falls, and a ratio below 1 rises.",
"Equal fall on both sides: a ratio above 1 rises, and a ratio below 1 falls.",
"Debt = long-term borrowings + other long-term liabilities + long-term provisions.",
"Capital employed = shareholders' funds + long-term debt = total assets − current liabilities.",
"Debt to equity up to about 2 : 1 is considered safe.",
"Proprietary ratio + debt to capital employed ratio = 1, when both use capital employed.",
"Interest coverage = net profit before interest and tax ÷ interest, in times.",
"Inventory turnover uses cost of revenue; fixed assets, net assets and working capital turnover use revenue from operations.",
"Receivables turnover uses credit revenue; payables turnover uses credit purchases.",
"Average collection period = 365 days ÷ trade receivables turnover ratio.",
"Operating ratio + operating profit ratio = 100%.",
"Interest, dividend received, loss on sale of assets and loss by fire are non-operating items.",
"Net profit ratio: calculate it before tax and after tax.",
"ROI = net profit before interest and tax ÷ capital employed × 100.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
