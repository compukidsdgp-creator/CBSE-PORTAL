"""Class 12 Accountancy (055) — Chapter 10: Cash Flow Statement (NCERT Part II, CBSE 2026–27 syllabus, Part B).

Syllabus check (CBSE 2026–27, Accountancy_SecP2_2026-27.pdf): meaning, objectives, benefits, cash and cash equivalents, classification of
activities, preparation as per AS 3 (Revised), INDIRECT METHOD ONLY. Notes: adjustments for depreciation and amortisation, profit or loss on
sale of assets including investments, dividend (final and interim) and tax; bank overdraft and cash credit are short-term borrowings; current
investments are marketable securities unless otherwise specified; previous year's proposed dividend as per AS 4.
Layout and treatment checked with the CBSE marking schemes of 2025–26 and 2026–27. Every total below is computed and reconciled in code.
"""

_F = 'font-family="Inter,Segoe UI,sans-serif" fill="#1f2937"'


def _rs(n):
    """Indian digit grouping; outflows and deductions in brackets."""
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


def _table(head, rows):
    """rows: [label, cells...]; label starting with '#' is a heading, '*' is a total."""
    num = 'style="text-align:right;white-space:nowrap"'
    h = ['<table style="margin-bottom:14px"><tr>' + "".join(
        f'<th style="{"min-width:170px" if i == 0 else "text-align:right"}">{c}</th>' for i, c in enumerate(head)) + "</tr>"]
    for lab, *cells in rows:
        b, e = ("<b>", "</b>") if lab[0] in "#*" else ("", "")
        cells = cells or [None] * (len(head) - 1)
        h.append(f'<tr><td>{b}{lab.lstrip("#*")}{e}</td>' + "".join(
            f'<td {num}>{"" if c is None else b + (_rs(c) if isinstance(c, int) else c) + e}</td>' for c in cells) + "</tr>")
    return "".join(h) + "</table>"


def _net(name, v):
    return f"*Net cash {'used in' if v < 0 else 'from'} {name} activities ({dict(operating='A', investing='B', financing='C')[name]})"


def _operating(npbt, adj, wc, tax):
    op = npbt + sum(v for _, v in adj)
    gen = op + sum(v for _, v in wc)
    net = gen - tax
    sign = lambda items: [(("Add: " if v > 0 else "Less: ") + l, v, None) for l, v in items]
    return [("#A. Cash flows from operating activities",), ("Net profit before tax", None, npbt), ("#Adjustments for non-cash and non-operating items",), *sign(adj),
            ("*Operating profit before working capital changes", None, op), ("#Changes in working capital",), *sign(wc),
            ("*Cash generated from operations", None, gen), ("Less: Income tax paid", None, -tax), (_net("operating", net), None, net)], net


def _section(letter, name, items):
    net = sum(v for _, v in items)
    return [(f"#{letter}. Cash flows from {name} activities",), *[(l, v, None) for l, v in items], (_net(name, net), None, net)], net


_H = ["Particulars", "Details (₹)", "Amount (₹)"]


def _close(nets, opening, closing):
    """Reconciliation part; fails if the statement does not agree with the balance sheet."""
    net = sum(nets)
    assert opening + net == closing, (opening, net, closing)
    return [(f"*Net {'increase' if net > 0 else 'decrease'} in cash and cash equivalents (A + B + C)", None, net),
            ("Add: Cash and cash equivalents at the beginning", None, opening), ("*Cash and cash equivalents at the end", None, closing)]


def _bs(liab, assets):
    """Balance sheet, current year first as in board papers; checks that it balances."""
    t = [tuple(sum(v[i] for _, *v in side) for i in (0, 1)) for side in (liab, assets)]
    assert t[0] == t[1], t
    return _table(["Particulars", "31 March 2026 (₹)", "31 March 2025 (₹)"],
                  [("#I. Equity and Liabilities",), *liab, ("*Total", *t[0]), ("#II. Assets",), *assets, ("*Total", *t[1])])


_PPE = "Property, Plant and Equipment (note 1)"

# ---------- Kaveri Ltd.: the example used through the concepts ----------
_K_BS = _bs([("Share Capital", 670000, 500000), ("Reserves and Surplus (balance in Statement of Profit and Loss)", 180000, 120000),
             ("Long-term Borrowings (10% Debentures)", 150000, 200000), ("Short-term Borrowings (bank overdraft)", 25000, 40000),
             ("Trade Payables", 75000, 60000), ("Short-term Provisions (provision for tax)", 40000, 30000)],
            [(_PPE, 700000, 550000), ("Intangible Assets (goodwill)", 40000, 50000), ("Non-current Investments", 50000, 80000), ("Current Investments", 30000, 20000),
             ("Inventories", 150000, 120000), ("Trade Receivables", 70000, 90000), ("Cash and Cash Equivalents", 100000, 40000)])
_kdep = 180000 + 25000 - 150000
_kbuy = 880000 + 60000 - 700000
_kprov = 40000 + 28000 - 30000
_kint = 200000 * 10 // 100
_knp = (180000 - 120000) + 50000 + 15000 + _kprov
_K_A, _ka = _operating(_knp, [("Depreciation", _kdep), ("Goodwill amortised", 10000), ("Loss on sale of machinery", 60000 - 25000 - 30000),
                              ("Interest on debentures", _kint), ("Gain on sale of investments", -(36000 - 30000))],
                       [("Decrease in trade receivables", 20000), ("Increase in trade payables", 15000), ("Increase in inventories", -30000)], 28000)
_K_B, _kb = _section("B", "investing", [("Purchase of machinery", -_kbuy), ("Sale of machinery", 30000), ("Sale of non-current investments", 36000)])
_K_C, _kc = _section("C", "financing", [("Issue of shares", 170000), ("Redemption of 10% debentures", -50000), ("Decrease in bank overdraft", -15000),
                                        ("Interest paid on debentures", -_kint), ("Final dividend paid", -50000), ("Interim dividend paid", -15000)])
_K_END = _close((_ka, _kb, _kc), 40000 + 20000, 100000 + 30000)
assert (_kdep, _kbuy, _kprov, _kint, _knp, _ka, _kb, _kc) == (55000, 240000, 38000, 20000, 163000, 224000, -174000, 20000)

# ---------- Worked questions ----------
_M, _ma = _operating(420000, [("Depreciation", 45000), ("Goodwill amortised", 12000), ("Loss on sale of furniture", 4000), ("Interest on debentures", 24000),
                              ("Gain on sale of investments", -9000), ("Dividend received", -6000)],
                     [("Decrease in trade receivables", 18000), ("Decrease in prepaid expenses", 3000), ("Increase in outstanding expenses", 7000),
                      ("Increase in inventories", -20000), ("Decrease in trade payables", -6000)], 90000)
assert _ma == 402000
_npq = (195000 - 140000) + (70000 - 50000) + 48000 + 20000 + (45000 + 40000 - 35000)
assert _npq == 193000
_pbuy = 520000 + 60000 + 50000 - 400000
_P, _pn = _section("B", "investing", [("Purchase of machinery", -_pbuy), ("Sale of machinery", 42000)])
assert (_pbuy, _pn) == (230000, -188000)
_fint = 400000 * 10 * 6 // 1200 + 250000 * 10 * 6 // 1200
_R, _rn = _section("C", "financing", [("Issue of equity shares (3,00,000 + premium 30,000)", 330000), ("Redemption of 10% debentures", -150000), ("Increase in bank overdraft", 45000),
                                      ("Interest paid on debentures", -_fint), ("Final dividend paid (proposed for 2024–25)", -100000)])
assert (_fint, _rn) == (32500, 92500)

_T_BS = _bs([("Share Capital", 800000, 600000), ("Reserves and Surplus (note 2)", 300000, 190000), ("Long-term Borrowings (12% Debentures)", 300000, 200000),
             ("Short-term Borrowings (cash credit)", 35000, 50000), ("Trade Payables", 90000, 110000), ("Short-term Provisions (provision for tax)", 60000, 45000)],
            [(_PPE, 830000, 580000), ("Intangible Assets (patents)", 40000, 55000), ("Non-current Investments", 150000, 100000), ("Inventories", 210000, 180000),
             ("Trade Receivables", 160000, 190000), ("Cash and Cash Equivalents", 195000, 90000)])
_tdep, _tbuy = 170000 + 30000 - 120000, 1000000 + 80000 - 700000
_tint = 200000 * 12 // 100 + 100000 * 12 * 6 // 1200
_ttax = 45000 + 65000 - 60000
_tnp = 90000 + 20000 + 60000 + 65000
_T_A, _ta = _operating(_tnp, [("Depreciation", _tdep), ("Patents amortised", 15000), ("Interest on debentures", _tint), ("Gain on sale of plant", -(62000 - 50000)), ("Interest on investments", -10000)],
                       [("Decrease in trade receivables", 30000), ("Increase in inventories", -30000), ("Decrease in trade payables", -20000)], _ttax)
_T_B, _tb = _section("B", "investing", [("Purchase of plant", -_tbuy), ("Sale of plant", 62000), ("Purchase of non-current investments", -50000), ("Interest received on investments", 10000)])
_T_C, _tc = _section("C", "financing", [("Issue of shares", 200000), ("Issue of 12% debentures", 100000), ("Decrease in cash credit", -15000), ("Interest paid on debentures", -_tint), ("Final dividend paid", -60000)])
_T_END = _close((_ta, _tb, _tc), 90000, 195000)
assert (_tdep, _tbuy, _tint, _ttax, _tnp, _ta, _tb, _tc) == (80000, 380000, 30000, 50000, 235000, 268000, -358000, 195000)


# ---------- Diagrams ----------
def _activities():
    d = [("Operating activities", "main revenue-earning work", "#1a3a6b", "#eaf1fb",
          ["Receipts from cash sales", "Collections from customers", "Royalties, fees and commission"], ["Payments to suppliers", "Payments to employees", "Income tax paid"]),
         ("Investing activities", "long-term assets and investments", "#176152", "#e9f5f1",
          ["Sale of fixed assets", "Sale of non-current investments", "Interest and dividend received"], ["Purchase of fixed assets", "Purchase of intangible assets", "Non-current investments bought"]),
         ("Financing activities", "owners' capital and borrowings", "#8a5a00", "#fdf3d9",
          ["Issue of shares and debentures", "Loans raised", "Increase in bank overdraft"], ["Redemption, repayment of loans", "Interest paid", "Dividend paid"])]
    o = ['<svg viewBox="0 0 540 478" role="img" aria-labelledby="t-ac" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-ac">Cash inflows and outflows of operating, investing and financing activities of a non-financial company</title>', f'<g {_F} font-size="13.5">',
         '<text x="136" y="20" text-anchor="middle" font-weight="700" font-size="15">Cash comes in (+)</text><text x="404" y="20" text-anchor="middle" font-weight="700" font-size="15">Cash goes out (−)</text>']
    for i, (t, s, c, f, a, b) in enumerate(d):
        y = 32 + 148 * i
        o.append(f'<rect x="8" y="{y}" width="524" height="34" rx="7" fill="{c}"/><text x="20" y="{y + 22}" font-weight="700" font-size="14.5" fill="#ffffff">{t}</text>'
                 f'<text x="520" y="{y + 22}" text-anchor="end" fill="#ffffff">{s}</text>')
        for x, items in ((8, a), (276, b)):
            o.append(f'<rect x="{x}" y="{y + 42}" width="256" height="92" rx="7" fill="{f}" stroke="{c}" stroke-width="1.4"/>')
            o += [f'<text x="{x + 12}" y="{y + 66 + 25 * k}">{"+" if x == 8 else "−"} {v}</text>' for k, v in enumerate(items)]
    return "\n".join(o + ["</g></svg>"])


def _fmt(tid, title, head, lines):
    """Blank format. '#' heading, '*' total (outer column), '>' outer-column amount; otherwise inner column."""
    st, top = 27, 62
    H = top + 30 + st * len(lines)
    xs = [8, 372, 450, 532]
    o = [f'<svg viewBox="0 0 540 {H + 10}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">', f'<title id="{tid}">{title}</title>',
         f'<rect x="8" y="{top}" width="524" height="30" fill="#e8edf6"/>']
    for k, s in enumerate(lines):
        if s[0] == "*":
            o.append(f'<rect x="8" y="{top + 30 + st * k}" width="524" height="{st}" fill="#fdf3d9"/>')
    ys = [top, top + 30] + [top + 30 + st * (k + 1) for k in range(len(lines))]
    o.append('<path d="' + " ".join(f"M8 {y} H532" for y in ys) + " " + " ".join(f"M{x} {top} V{H}" for x in xs) + '" stroke="#1f2937" stroke-width="1" fill="none"/>')
    o.append(f'<g {_F} font-size="13.5"><text x="270" y="22" text-anchor="middle" font-weight="700" font-size="15">{head[0]}</text><text x="270" y="44" text-anchor="middle">{head[1]}</text>'
             f'<text x="190" y="{top + 20}" text-anchor="middle" font-weight="700">Particulars</text><text x="411" y="{top + 20}" text-anchor="middle" font-weight="700">₹</text><text x="491" y="{top + 20}" text-anchor="middle" font-weight="700">₹</text>')
    for k, s in enumerate(lines):
        y = top + 30 + st * k + 18
        b = ' font-weight="700"' if s[0] in "#*" else ""
        o.append(f'<text x="{16 if s[0] in "#*>" else 28}" y="{y}"{b}>{s.lstrip("#*>")}</text>')
        if s[0] != "#":
            neg = any(w in s for w in ("Less:", "Purchase", "Redemption", "Interest paid", "Dividend paid", "Decrease in bank"))
            o.append(f'<text x="{491 if s[0] in "*>" else 411}" y="{y}" text-anchor="middle"{b}>{"(…)" if neg else "…"}</text>')
    return "\n".join(o + ["</g></svg>"])


_FMT_A = _fmt("t-fa", "Format of cash flows from operating activities by the indirect method",
              ("Cash Flow Statement of … Ltd.", "for the year ended 31 March 2026 (indirect method)"),
              ["#A. Cash flows from operating activities", ">Net profit before tax", "#Adjustments for non-cash and non-operating items", "Add: Depreciation and amortisation", "Add: Loss on sale of fixed assets",
               "Add: Interest on borrowings", "Less: Gain on sale of fixed assets", "Less: Interest and dividend income", "*Operating profit before working capital changes",
               "#Changes in working capital", "Add: Decrease in current assets", "Add: Increase in current liabilities", "Less: Increase in current assets", "Less: Decrease in current liabilities",
               "*Cash generated from operations", ">Less: Income tax paid", "*Net cash from operating activities (A)"])
_FMT_B = _fmt("t-fb", "Format of investing and financing activities and the reconciliation of cash and cash equivalents",
              ("Cash Flow Statement (continued)", "investing, financing and the final reconciliation"),
              ["#B. Cash flows from investing activities", "Purchase of fixed assets and investments", "Sale of fixed assets and investments", "Interest and dividend received", "*Net cash from investing activities (B)",
               "#C. Cash flows from financing activities", "Issue of shares and debentures", "Redemption of debentures", "Increase in bank overdraft or cash credit",
               "Interest paid", "Dividend paid (final and interim)", "*Net cash from financing activities (C)", "*Net change in cash and equivalents (A + B + C)", ">Add: Opening cash and cash equivalents", "*Closing cash and cash equivalents"])


def _taccounts():
    accts = [("Machinery A/c (at cost)", [("To Balance b/d", 700000, 0), ("To Bank A/c (purchase)", _kbuy, 1)],
              [("By Bank A/c (sale)", 30000, 0), ("By Accumulated Dep. A/c", 25000, 0), ("By P & L (loss)", 5000, 0), ("By Balance c/d", 880000, 0)]),
             ("Accumulated Depreciation A/c", [("To Machinery A/c", 25000, 0), ("To Balance c/d", 180000, 0)], [("By Balance b/d", 150000, 0), ("By P & L (depreciation)", _kdep, 1)])]
    o, y = [], 8
    for name, dr, cr in accts:
        n = max(len(dr), len(cr))
        tot = sum(v for _, v, _ in dr)
        assert tot == sum(v for _, v, _ in cr)
        bot = y + 58 + 27 * (n + 1)
        o.append(f'<text x="14" y="{y + 16}" font-weight="700">Dr.</text><text x="270" y="{y + 16}" text-anchor="middle" font-weight="700" font-size="15">{name.replace("&", "&amp;")}</text><text x="526" y="{y + 16}" text-anchor="end" font-weight="700">Cr.</text>'
                 f'<rect x="8" y="{y + 26}" width="524" height="28" fill="#e8edf6"/>')
        for x, side in ((8, dr), (270, cr)):
            o.append(f'<text x="{x + 8}" y="{y + 45}" font-weight="700">Particulars</text><text x="{x + 254}" y="{y + 45}" text-anchor="end" font-weight="700">₹</text>')
            for k, (l, v, miss) in enumerate(side):
                yy = y + 54 + 27 * k
                if miss:
                    o.append(f'<rect x="{x + 2}" y="{yy + 2}" width="258" height="24" rx="4" fill="#fdf3d9" stroke="#8a5a00" stroke-width="1.4"/>')
                w = ' font-weight="700"' if miss else ""
                o.append(f'<text x="{x + 8}" y="{yy + 19}"{w}>{l.replace("&", "&amp;")}</text><text x="{x + 254}" y="{yy + 19}" text-anchor="end"{w}>{_rs(v)}</text>')
            o.append(f'<text x="{x + 254}" y="{bot - 11}" text-anchor="end" font-weight="700">{_rs(tot)}</text>')
        o.append(f'<path d="M8 {y + 26} H532 M8 {y + 54} H532 M270 {y + 26} V{bot} M180 {bot - 30} H270 M442 {bot - 30} H532 M180 {bot - 4} H270 M442 {bot - 4} H532 M180 {bot} H270 M442 {bot} H532" stroke="#1f2937" stroke-width="1.2" fill="none"/>')
        y = bot + 26
    o.append(f'<rect x="14" y="{y - 8}" width="22" height="16" rx="3" fill="#fdf3d9" stroke="#8a5a00" stroke-width="1.4"/><text x="44" y="{y + 5}">= balancing figure (the amount the question hides)</text>')
    return f'<svg viewBox="0 0 540 {y + 20}" role="img" aria-labelledby="t-ta" xmlns="http://www.w3.org/2000/svg"><title id="t-ta">Machinery account and accumulated depreciation account of Kaveri Ltd. used to find purchase and depreciation</title><g {_F} font-size="13.5">' + "\n".join(o) + "</g></svg>"


CHAPTER = {
"slug": "cash-flow-statement",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 10,
"title": "Cash Flow Statement",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part B · Cash Flow Statement",
"description": "CBSE Class 12 Accountancy Chapter 10 notes: Cash Flow Statement as per AS 3 (indirect method) — cash equivalents, operating, investing and financing activities, hidden figures, formats and solved board questions.",
"glance": """
<p>A company can earn a good profit and still run short of cash. The <b>Cash Flow Statement</b> shows where cash came from during the year and where it went, under three heads: <b>operating, investing and financing activities</b>. CBSE asks you to prepare it as per AS 3 (Revised), by the <b>indirect method only</b>. One full example, Kaveri Ltd., runs through these notes so that you can see every figure reach its place.</p>
<ul>
  <li><b>Cash flows from two or all three activities</b>, prepared from balance sheets and notes (6 marks in CBSE's sample papers).</li>
  <li><b>Classifying transactions</b> into the three activities, often as an MCQ.</li>
  <li><b>Cash equivalents</b> and transactions that cause no cash flow.</li>
  <li><b>Net profit before tax</b>, with proposed dividend, interim dividend and provision for tax.</li>
  <li><b>Hidden figures</b>: depreciation, purchase of assets, and gain or loss on sale.</li>
</ul>
""",
"concepts": [
("Meaning and objectives", """
<p>A <b>Cash Flow Statement</b> shows the inflows and outflows of <b>cash and cash equivalents</b> of an enterprise during a period, classified into operating, investing and financing activities. A balance sheet gives the position on one date. The Statement of Profit and Loss records income and expenses when they accrue. Neither of them explains why cash rose or fell.</p>
<p><b>Objectives</b></p>
<ol>
  <li>To give information about the <b>cash inflows and outflows</b> of a period under the three activities.</li>
  <li>To help users judge the enterprise's <b>ability to generate cash</b>, and its need to use that cash.</li>
</ol>
"""),
("Benefits", """
<ul>
  <li>Read with the other statements, it shows changes in net assets and in financial structure, including <b>liquidity and solvency</b>.</li>
  <li>It helps in assessing the ability to generate cash, and in comparing the present value of <b>future cash flows</b> of different enterprises.</li>
  <li>It improves <b>comparison between enterprises</b>, because it removes the effect of different accounting treatments, such as different methods of depreciation.</li>
  <li>It helps in <b>balancing inflows and outflows</b>, in checking past cash forecasts, and in studying the link between <b>profit and net cash flow</b>.</li>
</ul>
"""),
("Cash, cash equivalents and cash flows", """
<ul>
  <li><b>Cash</b> means cash in hand and demand deposits with banks.</li>
  <li><b>Cash equivalents</b> are short-term, highly liquid investments that are readily convertible into known amounts of cash, with an insignificant risk of change in value. The maturity is normally <b>three months or less from the date of acquisition</b>. Shares are normally excluded.</li>
  <li><b>Cash flows</b> are movements of cash and cash equivalents into or out of the enterprise.</li>
</ul>
<p>Two syllabus rules decide many questions:</p>
<ul>
  <li><b>Current investments</b> are taken as marketable securities, and so as cash equivalents, unless the question says otherwise.</li>
  <li><b>Bank overdraft and cash credit</b> are short-term borrowings. They are <b>not</b> part of cash, and their changes are financing activities.</li>
</ul>
<p>A movement <b>within</b> cash and cash equivalents is not a cash flow. Depositing cash in the bank or buying marketable securities for cash only changes the form in which cash is held.</p>
"""),
("The three activities", """
<p>Ask what the cash was <b>for</b>. Fig. 1 gives the standard examples.</p>
<ul>
  <li><b>Operating activities</b> are the main revenue-producing activities of the enterprise, and any others that are not investing or financing. Their cash flow shows whether the business can run, pay dividends and expand from its own earnings.</li>
  <li><b>Investing activities</b> are the acquisition and disposal of long-term assets and of investments that are not cash equivalents.</li>
  <li><b>Financing activities</b> change the size and composition of owners' capital (including preference share capital) and borrowings.</li>
</ul>
<p>The nature of the business matters. Buying shares is an operating activity for a share broker, but an investing activity for a manufacturer.</p>
"""),
("Items that need special care", """
<table style="margin-bottom:14px"><tr><th>Item</th><th>Non-financial company</th><th>Financial company (lends money)</th></tr>
<tr><td>Interest paid</td><td>Financing</td><td>Operating</td></tr>
<tr><td>Interest received</td><td>Investing</td><td>Operating</td></tr>
<tr><td>Dividend received</td><td>Investing</td><td>Operating</td></tr>
<tr><td>Dividend paid</td><td>Financing</td><td>Financing</td></tr></table>
<ul>
  <li><b>Income tax paid</b> is shown separately under operating activities, unless it can be specifically identified with an investing or financing activity.</li>
  <li><b>Non-cash transactions</b> are left out, because no cash moves. Examples are machinery bought by issuing shares, and debentures redeemed by converting them into shares. If only part is paid in cash, show only that part.</li>
  <li>AS 3 also asks for separate disclosure of cash flows from extraordinary items. The CBSE syllabus excludes such items from the Statement of Profit and Loss, so you only need to know the rule.</li>
</ul>
"""),
("The example: Kaveri Ltd.", "<p>We will prepare the Cash Flow Statement of Kaveri Ltd. for the year ended 31 March 2026.</p>" + _K_BS + """
<p><b>Note 1.</b> Machinery at cost: ₹8,80,000 (2025: ₹7,00,000). Accumulated depreciation: ₹1,80,000 (2025: ₹1,50,000).</p>
<p><b>Additional information</b></p>
<ul>
  <li>A machine costing ₹60,000, with accumulated depreciation of ₹25,000, was sold for ₹30,000.</li>
  <li>Non-current investments costing ₹30,000 were sold for ₹36,000.</li>
  <li>Income tax paid was ₹28,000.</li>
  <li>Proposed dividend was ₹50,000 for 2024–25 and ₹65,000 for 2025–26. An interim dividend of ₹15,000 was paid during the year.</li>
  <li>Debentures of ₹50,000 were redeemed at par on 31 March 2026. Interest was paid in full.</li>
</ul>
"""),
("Step 1: Net profit before tax", f"""
<p>The indirect method starts with <b>net profit before tax</b> and removes everything that is not operating cash. The balance in the Statement of Profit and Loss is what remains <b>after</b> tax, dividends and transfers to reserves, so add these back.</p>
<table style="margin-bottom:14px"><tr><th>Kaveri Ltd.</th><th style="text-align:right">₹</th></tr>
<tr><td>Increase in balance (1,80,000 − 1,20,000)</td><td style="text-align:right">60,000</td></tr>
<tr><td>Add: Proposed dividend of the <b>previous</b> year</td><td style="text-align:right">50,000</td></tr>
<tr><td>Add: Interim dividend paid</td><td style="text-align:right">15,000</td></tr>
<tr><td>Add: Provision for tax made during the year</td><td style="text-align:right">{_rs(_kprov)}</td></tr>
<tr><td><b>Net profit before tax</b></td><td style="text-align:right"><b>{_rs(_knp)}</b></td></tr></table>
<p><b>Proposed dividend (AS 4).</b> A dividend proposed for 2024–25 is declared by the shareholders in 2025–26, after the balance sheet date. It is therefore deducted and paid in 2025–26. The dividend proposed for 2025–26 (₹65,000) will be accounted for next year, so <b>ignore it</b> now. It appears only in the notes to accounts.</p>
<p><b>Provision for tax.</b> Closing provision + tax paid − opening provision = 40,000 + 28,000 − 30,000 = ₹{_rs(_kprov)}. Add back this provision here; later deduct the tax actually <b>paid</b>, ₹28,000. If tax paid is not given, the opening provision is taken as paid and the closing provision as the amount made during the year.</p>
<p>A transfer to general reserve is added back too. Textbooks often call the result “net profit before tax and extraordinary items”. With no extraordinary items, it is the same figure.</p>
"""),
("Step 2: Adjust for non-cash and non-operating items", """
<ul>
  <li><b>Add non-cash expenses:</b> depreciation, and goodwill, patents or trademarks amortised. They reduced profit, but no cash went out.</li>
  <li><b>Add non-operating expenses:</b> interest on borrowings and loss on sale of fixed assets or investments. Interest is shown again as an outflow under financing.</li>
  <li><b>Deduct non-operating incomes:</b> interest and dividend received, and gain on sale of fixed assets or investments. Their cash is shown under investing.</li>
</ul>
<p>The result is <b>operating profit before working capital changes</b>.</p>
"""),
("Step 3: Adjust for working capital changes and tax", """
<p>Profit includes credit sales and credit purchases. These adjustments convert it into cash.</p>
<table style="margin-bottom:14px"><tr><th>Change</th><th>Adjustment</th><th>Why</th></tr>
<tr><td>Increase in current assets</td><td><b>Deduct</b></td><td>More cash is tied up in stock or with customers</td></tr>
<tr><td>Decrease in current assets</td><td><b>Add</b></td><td>Cash has been released or collected</td></tr>
<tr><td>Increase in current liabilities</td><td><b>Add</b></td><td>Payment has been postponed</td></tr>
<tr><td>Decrease in current liabilities</td><td><b>Deduct</b></td><td>Earlier dues have been paid</td></tr></table>
<p>Use only operating items: inventories, trade receivables, prepaid expenses, trade payables and outstanding expenses. <b>Leave out</b> cash and cash equivalents, current investments, short-term borrowings, provision for tax, and unpaid interest on borrowings. Finally, deduct income tax paid.</p>
""" + _table(_H, _K_A)),
("Step 4: Investing activities and hidden figures", """
<p>Questions rarely state the purchase price or the depreciation. Open the asset account and the accumulated depreciation account, and find the <b>balancing figure</b> (Fig. 4).</p>
<ul>
  <li><b>Loss on sale:</b> book value 60,000 − 25,000 = ₹35,000; sold for ₹30,000; loss = ₹5,000.</li>
  <li><b>Purchase:</b> 8,80,000 + 60,000 − 7,00,000 = ₹2,40,000.</li>
  <li><b>Depreciation for the year:</b> 1,80,000 + 25,000 − 1,50,000 = ₹55,000.</li>
</ul>
<p class="eq">Purchase = Closing cost + Cost of asset sold − Opening cost</p>
<p class="eq">Depreciation = Closing accumulated + On asset sold − Opening accumulated</p>
<p>If the asset is given at <b>written-down value</b>, use one account: Purchase = Closing + Depreciation + Book value of asset sold − Opening.</p>
<p>Show the <b>full sale price</b> under investing, never only the gain. The gain or loss has already been removed in Step 2.</p>
""" + _table(_H, _K_B)),
("Step 5: Financing activities", """
<p>Compare the opening and closing balances of share capital, securities premium and borrowings. Then add the dividends and interest <b>actually paid</b>.</p>
<ul>
  <li>Calculate interest <b>by date</b>. Kaveri redeemed its debentures on the last day, so interest is 10% of ₹2,00,000 = ₹20,000.</li>
  <li>If part of the interest is unpaid, add back the full expense in Step 2 but show only the amount paid here.</li>
  <li>Shares issued at a premium bring in the face value <b>plus</b> the premium. A bonus issue brings no cash.</li>
</ul>
""" + _table(_H, _K_C)),
("Step 6: Complete and check the statement", f"""
<p>Add the three results and reconcile them with the balance sheets. Current investments are included in cash equivalents: opening 40,000 + 20,000 = ₹60,000; closing 1,00,000 + 30,000 = ₹1,30,000.</p>
""" + _table(["Particulars", "Amount (₹)"], [(_net("operating", _ka), _ka), (_net("investing", _kb), _kb), (_net("financing", _kc), _kc)] + [(l, v) for l, _, v in _K_END]) + """
<p><b>What it tells us.</b> Operations produced ₹2,24,000, more than the profit before tax of ₹1,63,000. This cash paid for all the net investment of ₹1,74,000. If your closing figure does not match the balance sheet, look again for a hidden figure or a wrong sign.</p>
"""),
],
"diagrams": [
("activities", "The three activities of a non-financial company, with the cash inflows and outflows of each.", _activities()),
("format-operating", "Format of operating activities by the indirect method. Figures in brackets are deducted.", _FMT_A),
("format-investing-financing", "Format of investing and financing activities and the final reconciliation. Brackets show outflows.", _FMT_B),
("hidden-figures", "Finding hidden figures of Kaveri Ltd.: the balancing figures are purchase of machinery and depreciation for the year.", _taccounts()),
],
"formulas": [
("Net profit before tax", "Increase in P&L balance + Transfer to reserves + Dividends + Provision for tax made", "60,000 + 0 + 65,000 + 38,000 = ₹1,63,000"),
("Provision for tax made", "Closing provision + Tax paid − Opening provision", "40,000 + 28,000 − 30,000 = ₹38,000"),
("Purchase (asset at cost)", "Closing cost + Cost of asset sold − Opening cost", "8,80,000 + 60,000 − 7,00,000 = ₹2,40,000"),
("Purchase (asset at WDV)", "Closing + Depreciation + Book value sold − Opening", "5,20,000 + 60,000 + 50,000 − 4,00,000 = ₹2,30,000"),
("Depreciation for the year", "Closing accumulated + On asset sold − Opening accumulated", "1,80,000 + 25,000 − 1,50,000 = ₹55,000"),
("Gain or loss on sale", "Sale price − Book value", "30,000 − 35,000 = loss of ₹5,000"),
("Net change in cash", "Operating + Investing + Financing", "2,24,000 − 1,74,000 + 20,000 = ₹70,000"),
("Closing cash and equivalents", "Opening balance + Net change", "60,000 + 70,000 = ₹1,30,000"),
("Cash equivalents", "Highly liquid, maturity normally up to 3 months", "Treasury bills, marketable securities"),
("Non-cash transaction", "Left out of the statement", "Machinery bought by issuing shares"),
],
"worked": [
("Nilgiri Ltd., a manufacturing company, purchased machinery for ₹10,00,000. It paid 40% by issue of equity shares of ₹10 each and the balance by cheque. The effect on its Cash Flow Statement is: (A) cash used in investing activities ₹10,00,000 (B) cash used in investing activities ₹6,00,000 (C) cash from financing activities ₹4,00,000 (D) cash used in investing activities ₹10,00,000 and cash from financing activities ₹4,00,000 (1 mark)", """
<ol><li>40% of ₹10,00,000 = ₹4,00,000 is settled by issuing shares. No cash moves, so it is left out.</li><li>Cash paid = 10,00,000 − 4,00,000 = ₹6,00,000.</li></ol>
<p class="ans"><b>(B) Cash used in investing activities ₹6,00,000.</b></p>
"""),
("Assertion (A): Interest received on loans given by a finance company is a cash flow from operating activities. Reason (R): Lending money is the principal revenue-producing activity of a finance company. Choose: (A) Both A and R are true and R is the correct explanation of A (B) Both are true but R is not the correct explanation of A (C) A is true but R is false (D) A is false but R is true (1 mark)", """
<p class="ans"><b>(A) Both are true and R is the correct explanation of A.</b> For a manufacturing company the same receipt would be an investing activity.</p>
"""),
("Classify the following transactions of a manufacturing company as operating, investing or financing activities: (i) cash received from trade receivables, (ii) interest paid on debentures, (iii) dividend received on shares held as investment, (iv) redemption of preference shares, (v) purchase of patents, (vi) payment of income tax. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Transaction</th><th>Activity</th><th>Reason</th></tr>
<tr><td>(i) Cash from trade receivables</td><td><b>Operating</b></td><td>It arises from the main business of selling goods.</td></tr>
<tr><td>(ii) Interest paid on debentures</td><td><b>Financing</b></td><td>It is the cost of borrowed funds.</td></tr>
<tr><td>(iii) Dividend received</td><td><b>Investing</b></td><td>It is the return on an investment.</td></tr>
<tr><td>(iv) Redemption of preference shares</td><td><b>Financing</b></td><td>It reduces owners' capital.</td></tr>
<tr><td>(v) Purchase of patents</td><td><b>Investing</b></td><td>A long-term intangible asset is acquired.</td></tr>
<tr><td>(vi) Payment of income tax</td><td><b>Operating</b></td><td>It is not identified with investing or financing.</td></tr></table>
<p class="ans">½ mark for each correct activity: (i) and (vi) operating; (iii) and (v) investing; (ii) and (iv) financing.</p>
"""),
("From the following information of Rohini Ltd., calculate net profit before tax for the year ended 31 March 2026. Balance in Statement of Profit and Loss: ₹1,95,000 (2025: ₹1,40,000). General reserve: ₹70,000 (2025: ₹50,000). Provision for tax: ₹45,000 (2025: ₹35,000). Proposed dividend: ₹55,000 for 2025–26 and ₹48,000 for 2024–25. During the year the company paid an interim dividend of ₹20,000 and income tax of ₹40,000. (3 marks)", """
<p><b>Working:</b> Provision for tax made = 45,000 + 40,000 − 35,000 = ₹50,000.</p>
""" + _table(["Particulars", "Amount (₹)"], [("Increase in balance of Statement of Profit and Loss", 55000), ("Add: Transfer to general reserve", 20000), ("Add: Proposed dividend of 2024–25", 48000),
                                         ("Add: Interim dividend paid", 20000), ("Add: Provision for tax made", 50000), ("*Net profit before tax", _npq)]) + """
<p class="ans"><b>Net profit before tax = ₹1,93,000.</b> The dividend proposed for 2025–26 (₹55,000) is not considered. It will be accounted for after the shareholders declare it in 2026–27.</p>
"""),
("The machinery of Pavan Ltd. stood in its books at a written-down value of ₹4,00,000 on 1 April 2025 and ₹5,20,000 on 31 March 2026. Depreciation charged during the year was ₹60,000. A machine with a book value of ₹50,000 was sold for ₹42,000. Calculate the cash flow from investing activities. How will the loss on sale be treated? (3 marks)", """
<p><b>Machinery Account (at written-down value)</b></p>
<table style="margin-bottom:14px"><tr><th>Dr.</th><th style="text-align:right">₹</th><th>Cr.</th><th style="text-align:right">₹</th></tr>
<tr><td>To Balance b/d</td><td style="text-align:right">4,00,000</td><td>By Bank A/c (sale)</td><td style="text-align:right">42,000</td></tr>
<tr><td><b>To Bank A/c (purchase, balancing figure)</b></td><td style="text-align:right"><b>2,30,000</b></td><td>By Statement of Profit and Loss (loss on sale)</td><td style="text-align:right">8,000</td></tr>
<tr><td></td><td></td><td>By Depreciation A/c</td><td style="text-align:right">60,000</td></tr>
<tr><td></td><td></td><td>By Balance c/d</td><td style="text-align:right">5,20,000</td></tr>
<tr><td></td><td style="text-align:right"><b>6,30,000</b></td><td></td><td style="text-align:right"><b>6,30,000</b></td></tr></table>
""" + _table(_H, _P) + """
<p class="ans"><b>Net cash used in investing activities = ₹1,88,000.</b> The loss of ₹8,000 (50,000 − 42,000) is added back to net profit under operating activities.</p>
"""),
("Calculate the cash flow from operating activities of Mahi Ltd. for the year ended 31 March 2026. Net profit before tax was ₹4,20,000 after considering: depreciation ₹45,000; goodwill amortised ₹12,000; loss on sale of furniture ₹4,000; gain on sale of investments ₹9,000; interest on debentures ₹24,000; dividend received ₹6,000. Income tax paid was ₹90,000. Balances (2025; 2026): inventories ₹85,000; ₹1,05,000. Trade receivables ₹1,20,000; ₹1,02,000. Prepaid expenses ₹8,000; ₹5,000. Current investments ₹30,000; ₹50,000. Trade payables ₹70,000; ₹64,000. Outstanding expenses ₹10,000; ₹17,000. (4 marks)", _table(_H, _M) + """
<p class="ans"><b>Net cash from operating activities = ₹4,02,000.</b> The increase in current investments is not a working capital change here, because they are cash equivalents.</p>
"""),
("From the following information of Ravi Textiles Ltd., calculate the cash flow from financing activities for the year ended 31 March 2026. Balances (2025; 2026): equity share capital ₹10,00,000; ₹13,00,000. Securities premium Nil; ₹30,000. 10% debentures ₹4,00,000; ₹2,50,000. Bank overdraft ₹20,000; ₹65,000. Debentures were redeemed at par on 1 October 2025, and interest was paid in full. Proposed dividend was ₹1,00,000 for 2024–25 and ₹1,30,000 for 2025–26. (3 marks)", """
<p><b>Working:</b> interest on debentures</p>
<ul><li>1 April to 30 September: 4,00,000 × 10% × 6/12 = ₹20,000</li><li>1 October to 31 March: 2,50,000 × 10% × 6/12 = ₹12,500</li><li>Total = ₹32,500</li></ul>
""" + _table(_H, _R) + """
<p class="ans"><b>Net cash from financing activities = ₹92,500.</b> Bank overdraft is a short-term borrowing, so its increase is an inflow under this head.</p>
"""),
("From the balance sheets of Tista Ltd. (given first when you open this question) and the information below, prepare a Cash Flow Statement for the year ended 31 March 2026. Note 1: plant at cost ₹10,00,000 (2025: ₹7,00,000); accumulated depreciation ₹1,70,000 (2025: ₹1,20,000). Note 2: general reserve ₹60,000 (2025: ₹40,000); balance in Statement of Profit and Loss ₹2,40,000 (2025: ₹1,50,000). Additional information: (i) plant costing ₹80,000, accumulated depreciation ₹30,000, was sold for ₹62,000. (ii) Debentures were issued on 1 October 2025; interest was paid in full. (iii) Proposed dividend: ₹80,000 for 2025–26 and ₹60,000 for 2024–25. (iv) Provision for tax made during the year was ₹65,000. (v) Interest received on investments was ₹10,000. (6 marks)",
 "<p><b>Balance sheets of Tista Ltd.</b></p>" + _T_BS + """
<p><b>Working notes</b></p>
<ol>
<li>Net profit before tax = 90,000 (increase in balance) + 20,000 (general reserve) + 60,000 (proposed dividend of 2024–25) + 65,000 (provision for tax) = ₹2,35,000.</li>
<li>Gain on sale of plant = 62,000 − (80,000 − 30,000) = ₹12,000.</li>
<li>Purchase of plant = 10,00,000 + 80,000 − 7,00,000 = ₹3,80,000.</li>
<li>Depreciation = 1,70,000 + 30,000 − 1,20,000 = ₹80,000.</li>
<li>Interest on debentures = 2,00,000 × 12% + 1,00,000 × 12% × 6/12 = 24,000 + 6,000 = ₹30,000.</li>
<li>Income tax paid = 45,000 + 65,000 − 60,000 = ₹50,000.</li>
</ol>
<p><b>Cash Flow Statement of Tista Ltd. for the year ended 31 March 2026</b></p>
""" + _table(_H, _T_A + _T_B + _T_C + _T_END) + """
<p class="ans"><b>Check:</b> 2,68,000 − 3,58,000 + 1,95,000 = ₹1,05,000, and 90,000 + 1,05,000 = ₹1,95,000, which agrees with the balance sheet. The proposed dividend of 2025–26 (₹80,000) is ignored.</p>
"""),
],
"mistakes": [
("Current year's proposed dividend used", "Dividend paid in 2025–26 = ₹65,000, proposed for 2025–26.", "Use the dividend proposed for 2024–25, ₹50,000. It is declared and paid in 2025–26."),
("Only the gain shown under investing", "Sale of investments ₹6,000.", "Show the full sale price, ₹36,000, under investing and deduct the gain of ₹6,000 under operating."),
("Bank overdraft treated as working capital", "Increase in bank overdraft added under operating activities.", "It is a short-term borrowing: show the increase as an inflow under financing."),
("Wrong sign for working capital", "Increase in inventories ₹30,000 added.", "Deduct it. More cash is tied up in stock."),
("Non-cash purchase included", "Machinery bought by issue of shares shown as an investing outflow and a financing inflow.", "Leave it out completely. No cash has moved."),
("Provision and payment of tax mixed up", "Provision of ₹38,000 deducted as tax paid.", "Add the provision made (₹38,000) to reach profit before tax. Deduct tax actually paid (₹28,000)."),
("Current investments shown as investing", "Purchase of marketable securities shown as an investing outflow.", "They are cash equivalents. Include them in the opening and closing cash and cash equivalents."),
],
"revision": [
"The Cash Flow Statement is prepared as per AS 3 (Revised). CBSE asks only the indirect method.",
"Cash = cash in hand + demand deposits with banks.",
"Cash equivalents: highly liquid, normally maturing within three months of acquisition.",
"Current investments = marketable securities = cash equivalents, unless stated otherwise.",
"Bank overdraft and cash credit are short-term borrowings: financing activity.",
"Interest and dividend paid: financing. Interest and dividend received: investing (non-financial company).",
"For a financial company, interest paid, interest received and dividend received are operating; dividend paid is still financing.",
"Start with net profit before tax, not profit after tax.",
"Add back the previous year's proposed dividend; ignore the current year's.",
"Add non-cash and non-operating expenses; deduct non-operating incomes.",
"Current asset up: deduct. Current liability up: add.",
"Deduct the tax paid, not the provision made.",
"Find purchase and depreciation as balancing figures in the ledger accounts.",
"Show the full sale price under investing, and only the gain or loss under operating.",
"Calculate debenture interest from the dates of issue and redemption.",
"Opening cash and cash equivalents + net change must equal the closing balance.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
