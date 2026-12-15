"""Class 12 Accountancy (055) — Chapter 6: Issue and Redemption of Debentures (NCERT, CBSE 2026–27 syllabus, Accounting for Companies).

Syllabus check (CBSE 2026–27): meaning and types; issue at par, premium, discount; consideration other than cash; terms of redemption;
collateral security; interest (TDS excluded); writing off discount/loss. Redemption: meaning only, so no methods, DRR or investment rules here.
"""

_F = 'font-family="Inter,Segoe UI,sans-serif" fill="#1f2937"'


def _types():
    """Five bases of classification, two types on each."""
    rows = [("Security", "Secured", "charge on the assets", "Unsecured", "no specific charge", "#eaf1fb", "#1a3a6b"),
            ("Tenure", "Redeemable", "repaid after a fixed period", "Irredeemable", "no promised repayment date", "#fdf3d9", "#8a5a00"),
            ("Convertibility", "Convertible", "can become shares", "Non-convertible", "cannot become shares", "#e9f5f1", "#176152"),
            ("Coupon rate", "Specific coupon rate", "stated rate of interest", "Zero coupon rate", "no stated rate of interest", "#f3edfb", "#54328a"),
            ("Registration", "Registered", "name in company's register", "Bearer", "transferred by delivery", "#fdeceb", "#8f2018")]
    o = ['<svg viewBox="0 0 560 366" role="img" aria-labelledby="t-ty" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-ty">Chart of the types of debentures on five bases of classification</title>',
         f'<g {_F} font-size="12.5">',
         '<text x="66" y="22" text-anchor="middle" font-weight="700" font-size="14">Basis</text>',
         '<text x="353" y="22" text-anchor="middle" font-weight="700" font-size="14">Types of debentures</text>']
    for i, (b, t1, d1, t2, d2, fill, c) in enumerate(rows):
        y = 34 + 66 * i
        o.append(f'<rect x="8" y="{y}" width="116" height="56" rx="8" fill="{c}"/>'
                 f'<text x="66" y="{y + 33}" text-anchor="middle" font-weight="700" font-size="13.5" fill="#ffffff">{b}</text>'
                 f'<path d="M124 {y + 28} H145" stroke="#1f2937" stroke-width="2"/><polygon points="154,{y + 28} 144,{y + 22} 144,{y + 34}" fill="#1f2937"/>')
        for x, t, d in ((154, t1, d1), (357, t2, d2)):
            o.append(f'<rect x="{x}" y="{y}" width="195" height="56" rx="8" fill="{fill}" stroke="#1f2937" stroke-width="1.5"/>'
                     f'<text x="{x + 97.5}" y="{y + 24}" text-anchor="middle" font-weight="700" font-size="13.5" fill="{c}">{t}</text>'
                     f'<text x="{x + 97.5}" y="{y + 43}" text-anchor="middle">{d}</text>')
    o.append("</g></svg>")
    return "\n".join(o)


def _cases():
    """Amounts recorded per ₹100 debenture in the six cases (10% on issue, 5% on redemption)."""
    cases = [("1", "Par", "Par", 0, 0), ("2", "Discount", "Par", -10, 0), ("3", "Premium", "Par", 10, 0),
             ("4", "Par", "Premium", 0, 5), ("5", "Discount", "Premium", -10, 5), ("6", "Premium", "Premium", 10, 5)]
    xs = [8, 36, 106, 182, 246, 322, 402, 476, 552]
    top, hh, st = 34, 60, 30
    bot = top + hh + st * 6
    o = [f'<svg viewBox="0 0 560 {bot + 10}" role="img" aria-labelledby="t-ca" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-ca">Table of the amounts debited and credited per ₹100 debenture in the six cases of issue and redemption</title>',
         f'<rect x="{xs[3]}" y="8" width="{xs[5] - xs[3]}" height="26" fill="#fdf3d9"/><rect x="{xs[5]}" y="8" width="{xs[8] - xs[5]}" height="26" fill="#e9f5f1"/>',
         f'<rect x="8" y="{top}" width="544" height="{hh}" fill="#e8edf6"/>',
         '<g stroke="#1f2937" fill="none" stroke-width="1.2"><path d="'
         + f'M{xs[3]} 8 H552 ' + " ".join(f"M8 {y} H552" for y in [top, top + hh] + [top + hh + st * k for k in range(1, 7)])
         + " " + " ".join(f"M{x} {8 if x in (xs[3], xs[5], xs[8]) else top} V{bot}" for x in xs) + '"/></g>',
         f'<g {_F} font-size="12.5" text-anchor="middle">',
         f'<text x="{(xs[3] + xs[5]) / 2}" y="26" font-weight="700">DEBIT (₹)</text><text x="{(xs[5] + xs[8]) / 2}" y="26" font-weight="700">CREDIT (₹)</text>']
    mid = [(a + b) / 2 for a, b in zip(xs, xs[1:])]
    for m, t in zip(mid, (["#"], ["Issued", "at"], ["Redeem-", "able at"], ["Bank *"], ["Discount", "or loss", "on issue"],
                          ["Deben-", "tures"], ["Securities", "premium"], ["Premium on", "redemption"])):
        fs = ' font-size="11.5"' if t[0] == "Premium on" else ""
        y0 = top + 35 - 8 * (len(t) - 1)
        for j, s in enumerate(t):
            o.append(f'<text x="{m}" y="{y0 + 16 * j}" font-weight="700"{fs}>{s}</text>')
    for k, (n, a, b, i, r) in enumerate(cases):
        bank, loss, sp = 100 + i, max(-i, 0) + r, max(i, 0)
        assert bank + loss == 100 + sp + r
        y = top + hh + st * k + 20
        for m, v in zip(mid, (n, a, b, bank, loss or "–", 100, sp or "–", r or "–")):
            o.append(f'<text x="{m}" y="{y}" font-size="13">{v}</text>')
    o.append("</g></svg>")
    return "\n".join(o)


def _collateral():
    """Primary and collateral security for one loan."""
    return f"""
<svg viewBox="0 0 540 262" role="img" aria-labelledby="t-co" xmlns="http://www.w3.org/2000/svg">
<title id="t-co">Diagram showing a company giving a lender primary security and debentures as collateral security for a loan</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="10" y="30" width="126" height="200" rx="10" fill="#eaf1fb"/><rect x="404" y="30" width="126" height="200" rx="10" fill="#e9f5f1"/></g>
<g stroke="#1f2937" stroke-width="2" fill="none"><path d="M404 66 H148"/><path d="M136 132 H392"/><path d="M136 198 H392" stroke-dasharray="7 5"/></g>
<g fill="#1f2937"><polygon points="136,66 149,60 149,72"/><polygon points="404,132 391,126 391,138"/><polygon points="404,198 391,192 391,204"/></g>
<g {_F} font-size="13" text-anchor="middle">
<text x="73" y="124" font-weight="700" font-size="15" fill="#1a3a6b">Company</text><text x="73" y="144">(borrower)</text>
<text x="467" y="124" font-weight="700" font-size="15" fill="#176152">Bank</text><text x="467" y="144">(lender)</text>
<text x="270" y="56" font-weight="700">Loan money</text>
<text x="270" y="106" font-weight="700">1. Primary security</text><text x="270" y="123">e.g. land and building</text>
<text x="270" y="172" font-weight="700">2. Collateral security</text><text x="270" y="189">debentures: no cash, no interest</text>
<text x="270" y="220">used only if the primary security</text><text x="270" y="237">does not cover the unpaid loan</text>
</g></svg>"""


def _extract():
    """Balance sheet extract and Note for debentures issued as collateral security."""
    return f"""
<svg viewBox="0 0 540 372" role="img" aria-labelledby="t-bs" xmlns="http://www.w3.org/2000/svg">
<title id="t-bs">Format of the balance sheet extract and note to accounts for debentures issued as collateral security</title>
<rect x="10" y="34" width="520" height="40" fill="#e8edf6"/><rect x="10" y="208" width="520" height="28" fill="#e8edf6"/>
<g stroke="#1f2937" stroke-width="1.3" fill="none">
<path d="M10 34 H530 V154 H10 Z M10 74 H530 M340 34 V154 M410 34 V154"/>
<path d="M10 208 H530 V362 H10 Z M10 236 H530 M410 208 V362"/>
<path d="M312 292 H398"/><path d="M420 337 H522 M420 354 H522 M420 357 H522"/></g>
<g {_F} font-size="13">
<text x="270" y="22" text-anchor="middle" font-weight="700" font-size="14">Balance Sheet (extract) as at …</text>
<text x="18" y="59" font-weight="700">Particulars</text><text x="375" y="59" text-anchor="middle" font-weight="700">Note No.</text><text x="522" y="59" text-anchor="end" font-weight="700">Amount (₹)</text>
<text x="18" y="94" font-weight="700">I. Equity and Liabilities</text><text x="30" y="116">Non-Current Liabilities</text><text x="44" y="140">Long-term Borrowings</text>
<text x="375" y="140" text-anchor="middle">1</text><text x="522" y="140" text-anchor="end">4,00,000</text>
<text x="270" y="194" text-anchor="middle" font-weight="700" font-size="14">Notes to Accounts</text>
<text x="18" y="227" font-weight="700">1. Long-term Borrowings</text><text x="522" y="227" text-anchor="end" font-weight="700">Amount (₹)</text>
<text x="30" y="260">9% Debentures</text><text x="396" y="260" text-anchor="end">5,00,000</text>
<text x="30" y="284">Less: Debenture Suspense A/c</text><text x="396" y="284" text-anchor="end">(5,00,000)</text><text x="522" y="284" text-anchor="end">Nil</text>
<text x="30" y="310">Bank Loan (secured by the issue of</text><text x="30" y="327">9% Debentures as collateral security)</text><text x="522" y="327" text-anchor="end">4,00,000</text>
<text x="522" y="350" text-anchor="end" font-weight="700">4,00,000</text><text x="30" y="350" font-weight="700">Total</text>
</g></svg>"""


def _writeoff():
    """Order in which discount or loss on issue is written off."""
    return f"""
<svg viewBox="0 0 540 330" role="img" aria-labelledby="t-wo" xmlns="http://www.w3.org/2000/svg">
<title id="t-wo">Flowchart for writing off discount or loss on issue of debentures</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="100" y="10" width="340" height="58" rx="8" fill="#fdeceb"/>
<polygon points="270,94 432,146 270,198 108,146" fill="#fdf3d9"/>
<rect x="10" y="238" width="250" height="82" rx="8" fill="#e9f5f1"/><rect x="280" y="238" width="250" height="82" rx="8" fill="#eaf1fb"/></g>
<g stroke="#1f2937" stroke-width="2" fill="none"><path d="M270 68 V84 M108 146 H60 V228 M432 146 H480 V228 M260 279 H270"/></g>
<g fill="#1f2937"><polygon points="270,94 264,83 276,83"/><polygon points="60,238 54,227 66,227"/><polygon points="480,238 474,227 486,227"/><polygon points="280,279 269,273 269,285"/></g>
<g {_F} font-size="13" text-anchor="middle">
<text x="270" y="35" font-weight="700">Discount / Loss on Issue of Debentures</text><text x="270" y="54">write off in the year of allotment</text>
<text x="270" y="142" font-weight="700">Is there a balance in</text><text x="270" y="160" font-weight="700">Securities Premium?</text>
<text x="84" y="136" font-weight="700">Yes</text><text x="456" y="136" font-weight="700">No</text>
<text x="135" y="262" font-weight="700" fill="#176152">1. Debit Securities Premium</text><text x="135" y="283">up to the balance available;</text><text x="135" y="301">any loss left goes to step 2</text>
<text x="405" y="262" font-weight="700" fill="#1a3a6b">2. Debit Statement of P&amp;L</text><text x="405" y="283">the rest, as Finance Costs</text>
</g></svg>"""


def _journal(entries, first=""):
    """Journal table. entries = [(label, [(account, 'D'|'C', amount), ...], narration), ...]; checks that each entry balances."""
    h = [f'<table style="margin-bottom:14px"><tr><th>{first}</th><th>Particulars</th><th>Dr. (₹)</th><th>Cr. (₹)</th></tr>']
    for lab, lines, nar in entries:
        assert sum(a for _, s, a in lines if s == "D") == sum(a for _, s, a in lines if s == "C"), (lab, lines)
        rows = [(f"{n} Dr." if s == "D" else f"To {n}", s, _rs(a)) for n, s, a in lines] + [(f"<i>({nar})</i>", "N", "")]
        side = f'<td rowspan="{len(rows)}" style="background:none;white-space:nowrap">{lab}</td>'
        for k, (txt, s, amt) in enumerate(rows):            # one row per account, so amounts stay level when names wrap on a phone
            edge = ("" if k == 0 else "border-top:0;padding-top:1px;") + ("" if k == len(rows) - 1 else "border-bottom:0;padding-bottom:1px;")
            pad = f'style="background:none;{edge}min-width:190px{";padding-left:26px" if s == "C" else ""}"'
            num = f'style="background:none;{edge}white-space:nowrap;text-align:right"'
            h.append(f'<tr>{side if k == 0 else ""}<td {pad}>{txt}</td><td {num}>{amt if s == "D" else ""}</td>'
                     f'<td {num}>{amt if s == "C" else ""}</td></tr>')
    h.append("</table>")
    return "".join(h)


def _rs(n):
    """Indian digit grouping."""
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while head:
        parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(parts + [tail])


_APP = "Debenture Application and Allotment A/c"
_LOSS = "Loss on Issue of Debentures A/c"
_DISC = "Discount on Issue of Debentures A/c"
_POR = "Premium on Redemption of Debentures A/c"

CHAPTER = {
"slug": "issue-and-redemption-of-debentures",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 6,
"title": "Issue and Redemption of Debentures",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Accounting for Companies",
"description": "CBSE Class 12 Accountancy Chapter 6 notes: meaning and types of debentures, issue at par, premium and discount, terms of redemption, collateral security, interest and writing off loss on issue — with journal entries, formats and solved questions.",
"glance": """
<p>A company that needs long-term money without adding new owners can borrow from the public by issuing debentures. This chapter covers how debentures are issued for cash, for assets and as collateral security, how the terms of redemption change the issue entry, and how interest and the loss on issue are recorded. In the CBSE 2026–27 syllabus you need only the <b>meaning</b> of redemption. The methods of redemption and TDS on interest are not included.</p>
<ul>
  <li><b>Journal entries for the six cases</b> of issue and redemption terms (up to 6 marks).</li>
  <li><b>Number of debentures</b> issued to a vendor, with goodwill or capital reserve.</li>
  <li><b>Collateral security</b>: the entry and the balance sheet extract.</li>
  <li><b>Interest on debentures</b>, always on face value.</li>
  <li><b>Writing off</b> discount or loss on issue in the year of allotment.</li>
</ul>
""",
"concepts": [
("Meaning of debentures", """
<p>A <b>debenture</b> is a written instrument, issued by a company (under its common seal, if it has one), that <b>acknowledges a debt</b>. It states the terms on which the company will repay the principal and pay interest at a fixed rate. Section 2(30) of the Companies Act, 2013 says the term includes debenture stock, bonds and any other instrument of a company evidencing a debt, whether or not it creates a charge on the company's assets.</p>
<p>A <b>bond</b> is also an acknowledgement of debt. Bonds were traditionally issued by the government, but companies and other bodies now issue them too, and the two words are used interchangeably.</p>
<p>The money raised is <b>borrowed capital</b>. A debentureholder is therefore a <b>creditor</b> of the company, not an owner. Debentures normally appear under <b>Non-Current Liabilities</b> as <b>Long-term Borrowings</b>.</p>
"""),
("Shares and debentures compared", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Shares</th><th>Debentures</th></tr>
<tr><td>Ownership</td><td>Part of owned capital; the holder is a member (owner)</td><td>Part of borrowed capital; the holder is a creditor</td></tr>
<tr><td>Return</td><td>Dividend: rate generally varies with profit; an <b>appropriation of profit</b></td><td>Interest at a fixed rate; a <b>charge against profit</b>, payable even in a loss</td></tr>
<tr><td>Repayment</td><td>Normally not repaid during the life of the company</td><td>Normally repaid after a specified period</td></tr>
<tr><td>Voting rights</td><td>Shareholders have them</td><td>Debentureholders normally do not</td></tr>
<tr><td>Security</td><td>No charge on assets</td><td>Usually secured by a fixed or floating charge</td></tr>
<tr><td>Convertibility</td><td>Cannot be converted into debentures</td><td>Can be converted into shares if the terms allow it</td></tr></table>
"""),
("Types of debentures", """
<p>Debentures are classified on five bases (Fig. 1).</p>
<ul>
  <li><b>Security.</b> <b>Secured</b> (mortgage) debentures carry a charge on the company's assets. A <b>fixed charge</b> is on a specific asset; a <b>floating charge</b> is on the general assets. <b>Unsecured</b> debentures carry no specific charge.</li>
  <li><b>Tenure.</b> <b>Redeemable</b> debentures are repaid after a specified period, in a lump sum or in instalments, at par or at a premium. <b>Irredeemable</b> (perpetual) debentures carry no undertaking to repay by a fixed date; they are repayable on winding up or after a very long period.</li>
  <li><b>Convertibility.</b> <b>Convertible</b> debentures can be changed into equity shares or other securities. They may be fully or partly convertible. <b>Non-convertible</b> debentures cannot be changed.</li>
  <li><b>Coupon rate.</b> <b>Specific coupon rate</b> debentures carry a stated rate of interest, fixed or floating. <b>Zero coupon rate</b> debentures carry no stated rate. They are issued at a substantial discount, and that discount is the investor's return.</li>
  <li><b>Registration.</b> For <b>registered</b> debentures, the company records each holder's details in a register, and transfer needs a transfer deed. <b>Bearer</b> debentures are transferred by simple delivery, and interest is paid to whoever produces the coupon attached to them.</li>
</ul>
<p>A name such as “9% Debentures” tells you the annual rate of interest on the face value.</p>
"""),
("Issue of debentures for cash", """
<p>The procedure is like that for shares: the company issues a prospectus, receives applications and makes allotment. The price may be equal to, above or below the face value. Unlike ordinary shares, debentures <b>can be issued at a discount</b>.</p>
<p>When the whole amount is received in one instalment, pass two entries. Suppose 1,000, 9% Debentures of ₹100 each are issued, with a 10% premium or discount where stated.</p>
""" + _journal([
    ("Par", [("Bank A/c", "D", 100000), (_APP, "C", 100000)], "Being application money received"),
    ("", [(_APP, "D", 100000), ("9% Debentures A/c", "C", 100000)], "Being debentures allotted at par"),
    ("Premium", [("Bank A/c", "D", 110000), (_APP, "C", 110000)], "Being application money received"),
    ("", [(_APP, "D", 110000), ("9% Debentures A/c", "C", 100000), ("Securities Premium A/c", "C", 10000)], "Being debentures allotted at 10% premium"),
    ("Discount", [("Bank A/c", "D", 90000), (_APP, "C", 90000)], "Being application money received"),
    ("", [(_APP, "D", 90000), (_DISC, "D", 10000), ("9% Debentures A/c", "C", 100000)], "Being debentures allotted at 10% discount"),
], "Issued at") + """
<p>In every case the <b>Debentures Account is credited with the face value</b>, because interest and repayment are based on it. Securities Premium is a capital receipt shown under Reserves and Surplus. NCERT also calls this account Securities Premium Reserve.</p>
<p><b>Issue in instalments.</b> Use separate accounts: Debenture Application A/c, Debenture Allotment A/c, and Debenture First (and Final) Call A/c. Pass one entry for the money due and one for the money received at each stage. The premium or discount is normally recorded with the <b>allotment</b> entry, unless the question says otherwise.</p>
"""),
("Over-subscription", """
<p>When applications exceed the debentures offered, the issue is <b>over-subscribed</b>. The company cannot allot more than it offered. It may reject some applications and refund the money in full. It may also make pro rata allotment, keep the excess application money and adjust it towards allotment and calls.</p>
<p class="eq">Cash due on allotment = Allotment money due − Excess application money adjusted</p>
"""),
("Issue for consideration other than cash", """
<p>A company may buy an asset or a whole business and pay the seller (the vendor) in debentures. First record the purchase, then the issue to the vendor.</p>
<p class="eq">Number of debentures = Purchase consideration ÷ Issue price of one debenture</p>
<p>Use the <b>issue price</b>, not the face value: ₹90 for a ₹100 debenture at 10% discount, ₹110 at 10% premium.</p>
<p>Net assets = Assets taken over − Liabilities taken over. If the purchase consideration is <b>more</b> than net assets, debit the difference to <b>Goodwill</b>. If it is <b>less</b>, credit the difference to <b>Capital Reserve</b>. If the consideration is not given, it is equal to the net assets.</p>
<table style="margin-bottom:14px"><tr><th>Transaction</th><th>Journal entry</th></tr>
<tr><td>Asset bought</td><td style="white-space:nowrap">Asset A/c Dr.<br>&nbsp;&nbsp;To Vendor's A/c</td></tr>
<tr><td>Business bought</td><td style="white-space:nowrap">Sundry Assets A/c Dr.<br>Goodwill A/c Dr. (if balancing debit)<br>&nbsp;&nbsp;To Sundry Liabilities A/c<br>&nbsp;&nbsp;To Vendor's A/c (purchase consideration)<br>&nbsp;&nbsp;To Capital Reserve A/c (if balancing credit)</td></tr>
<tr><td>Debentures issued to the vendor</td><td style="white-space:nowrap">Vendor's A/c Dr.<br>Discount on Issue of Debentures A/c Dr. (if at a discount)<br>&nbsp;&nbsp;To Debentures A/c (face value)<br>&nbsp;&nbsp;To Securities Premium A/c (if at a premium)</td></tr></table>
"""),
("Debentures as collateral security", """
<p><b>Collateral security</b> is an additional or secondary security given besides the primary security for a loan (Fig. 3). If the borrower defaults, the lender first uses the <b>primary security</b>. It turns to the collateral security only if the primary security does not cover the amount due. When the loan is repaid, the lender returns the debentures.</p>
<p>The company receives no separate money for these debentures. It also pays <b>no interest</b> on them while they are held only as security; interest is paid on the loan.</p>
<p>There are two ways to treat the issue:</p>
<ol>
  <li><b>No journal entry</b> for the debentures. A note below the loan says that it is secured by the issue of debentures as collateral security.</li>
  <li><b>Pass an entry</b> through the Debenture Suspense Account:
  <p class="eq">Debenture Suspense A/c Dr. &nbsp; To 9% Debentures A/c</p>
  In the Notes to Accounts, Debenture Suspense is <b>deducted</b> from the debentures, so the net figure is nil (Fig. 4). The entry is reversed when the loan is repaid.</li>
</ol>
<p>In both methods, Long-term Borrowings increase only by the amount of the <b>loan</b>.</p>
"""),
("Terms of redemption: the six cases", """
<p>The terms of redemption are fixed at the time of issue. If the company promises to repay <b>more than the face value</b>, it knows of this extra cost from the first day. By prudence, the loss is recorded <b>at the time of issue</b>: debit <b>Loss on Issue of Debentures A/c</b> and credit <b>Premium on Redemption of Debentures A/c</b>.</p>
<p>The bank entry is the same as before, for the issue price. The allotment entry in each case is:</p>
<table style="margin-bottom:14px"><tr><th>Issued / redeemable</th><th>Accounts debited</th><th>Accounts credited</th></tr>
<tr><td>1. Par / par</td><td>Debenture Application and Allotment</td><td>Debentures</td></tr>
<tr><td>2. Discount / par</td><td>Debenture Application and Allotment; Discount on Issue</td><td>Debentures</td></tr>
<tr><td>3. Premium / par</td><td>Debenture Application and Allotment</td><td>Debentures; Securities Premium</td></tr>
<tr><td>4. Par / premium</td><td>Debenture Application and Allotment; Loss on Issue</td><td>Debentures; Premium on Redemption</td></tr>
<tr><td>5. Discount / premium</td><td>Debenture Application and Allotment; Loss on Issue (discount + redemption premium)</td><td>Debentures; Premium on Redemption</td></tr>
<tr><td>6. Premium / premium</td><td>Debenture Application and Allotment; Loss on Issue (redemption premium only)</td><td>Debentures; Securities Premium; Premium on Redemption</td></tr></table>
<p>In case 5, NCERT debits one figure to Loss on Issue. The marking scheme of CBSE's 2026–27 sample paper debits the discount to Discount on Issue and the redemption premium to Loss on Issue. The total debit is the same.</p>
<p><b>Do not mix up the two premiums.</b> Securities Premium is money <b>received</b> on issue and is part of Reserves and Surplus. Premium on Redemption is money <b>payable</b> in future. NCERT shows it under Long-term Borrowings until the debentures are redeemed.</p>
"""),
("Interest on debentures", """
<p>Interest is calculated on the <b>face value</b>, whatever the issue price, and only for the period the debentures have been outstanding. It is usually paid half-yearly.</p>
<p class="eq">Interest = Face value × Rate/100 × Months/12</p>
<p>Interest is a <b>charge against profit</b>, so it must be provided even when the company makes a loss. It is shown under <b>Finance Costs</b> in the Statement of Profit and Loss. Ignoring TDS, which is outside the syllabus, the entries are:</p>
<table style="margin-bottom:14px"><tr><th>When</th><th>Journal entry</th></tr>
<tr><td>Interest becomes due</td><td style="white-space:nowrap">Debenture Interest A/c Dr.<br>&nbsp;&nbsp;To Debentureholders' A/c</td></tr>
<tr><td>Interest is paid</td><td style="white-space:nowrap">Debentureholders' A/c Dr.<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>End of the year</td><td style="white-space:nowrap">Statement of Profit and Loss Dr.<br>&nbsp;&nbsp;To Debenture Interest A/c</td></tr></table>
<p>Debentures of ₹5,00,000 at 10%, issued on 1 October, carry interest of 5,00,000 × 10/100 × 6/12 = <b>₹25,000</b> up to 31 March.</p>
"""),
("Writing off discount or loss on issue", """
<p>Discount or loss on issue is a <b>capital loss</b>. The CBSE syllabus states that it is written off <b>in the year in which the debentures are allotted</b>, in this order (Fig. 5):</p>
<ol>
  <li>from <b>Securities Premium</b>, if a balance exists, as Section 52(2) of the Companies Act, 2013 allows;</li>
  <li>then from the <b>Statement of Profit and Loss</b>, as a <b>finance cost</b> (AS 16).</li>
</ol>
<p>For example, a company has a discount of ₹1,20,000 to write off and ₹80,000 in Securities Premium.</p>
""" + _journal([("", [("Securities Premium A/c", "D", 80000), ("Statement of Profit and Loss", "D", 40000), (_DISC, "C", 120000)], "Being discount on issue written off")]) + """
<p>Do not spread the write-off over the life of the debentures. Older books do this, but it is not the treatment in the present syllabus.</p>
"""),
("Meaning of redemption", """
<p><b>Redemption of debentures</b> means discharging the company's liability on the debentures by repaying the debentureholders according to the terms of issue. Redemption may be at <b>par</b> (face value) or at a <b>premium</b> (face value plus the agreed extra amount). Once it is complete, the holders are no longer creditors for that debt.</p>
<p>The 2026–27 syllabus asks you to <b>state this meaning</b> and to record issue entries that depend on the terms of redemption. It does not list the methods or journal entries of redemption.</p>
"""),
],
"diagrams": [
("types", "Types of debentures on the five bases of classification. One debenture can belong to several types, such as secured, redeemable and non-convertible.", _types()),
("six-cases", "The six cases for one ₹100 debenture, with a 10% premium or discount on issue and a 5% premium on redemption. (* Received first through Debenture Application and Allotment A/c.) In each row, total debits equal total credits.", _cases()),
("collateral", "Primary and collateral security for the same loan. The dashed arrow shows the secondary security.", _collateral()),
("balance-sheet-extract", "Balance sheet extract when a bank loan of ₹4,00,000 is secured by 9% Debentures of ₹5,00,000 as collateral security and an entry is passed for the debentures.", _extract()),
("write-off", "Order of writing off discount or loss on issue of debentures, completed in the year of allotment.", _writeoff()),
],
"formulas": [
("Issue price", "Face value + Premium, or − Discount", "₹100 − 10% = ₹90"),
("Number of debentures", "Purchase consideration ÷ Issue price", "₹6,30,000 ÷ ₹90 = 7,000"),
("Net assets", "Assets − Liabilities taken over", "₹9,00,000 − ₹1,20,000 = ₹7,80,000"),
("Goodwill", "Purchase consideration − Net assets", "₹8,40,000 − ₹7,80,000 = ₹60,000"),
("Capital Reserve", "Net assets − Purchase consideration", "₹5,00,000 − ₹4,50,000 = ₹50,000"),
("Loss on issue", "Discount + Premium on redemption", "₹10 + ₹5 = ₹15 per debenture"),
("Interest", "Face value × Rate/100 × Months/12", "₹5,00,000 at 10%, 6 months = ₹25,000"),
("Collateral security", "Debenture Suspense Dr., To Debentures", "Net effect on liabilities: nil"),
("Write-off", "Securities Premium first, then P&L", "₹80,000 + ₹40,000 = ₹1,20,000"),
("Redemption", "Discharge of the debenture liability", "At par or at a premium"),
],
"worked": [
("A company purchased machinery for ₹5,40,000 and paid the vendor by issuing 9% Debentures of ₹100 each at a discount of 10%. The number of debentures issued is: (A) 5,400 (B) 6,000 (C) 4,909 (D) 5,940 (1 mark)", """
<ol><li>Issue price = 100 − 10 = ₹90.</li><li>Number = 5,40,000 ÷ 90 = 6,000.</li></ol>
<p class="ans"><b>(B) 6,000.</b> Check: 6,000 × ₹100 = ₹6,00,000, less discount ₹60,000 = ₹5,40,000.</p>
"""),
("On 1 July 2025 a company issued 6,000, 10% Debentures of ₹100 each at a discount of 5%. Interest on debentures for the year ended 31 March 2026 is: (A) ₹60,000 (B) ₹57,000 (C) ₹45,000 (D) ₹42,750 (1 mark)", """
<ol><li>Face value = 6,000 × 100 = ₹6,00,000.</li><li>Period = 1 July to 31 March = 9 months.</li><li>Interest = 6,00,000 × 10/100 × 9/12 = ₹45,000.</li></ol>
<p class="ans"><b>(C) ₹45,000.</b> The discount is ignored, because interest is calculated on face value.</p>
"""),
("Distinguish between a share and a debenture on the basis of (i) ownership, (ii) return and (iii) voting rights. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Share</th><th>Debenture</th></tr>
<tr><td>(i) Ownership</td><td>It is a part of owned capital. A shareholder is an owner of the company.</td><td>It is a part of borrowed capital. A debentureholder is a creditor of the company.</td></tr>
<tr><td>(ii) Return</td><td>The holder gets a dividend, which is an appropriation of profit.</td><td>The holder gets interest at a fixed rate, which is a charge against profit.</td></tr>
<tr><td>(iii) Voting rights</td><td>Shareholders have voting rights.</td><td>Debentureholders normally have no voting rights.</td></tr></table>
"""),
("Surya Ltd. took over the assets of ₹9,00,000 and liabilities of ₹1,20,000 of Tara Ltd. for a purchase consideration of ₹8,40,000. The consideration was paid by issuing 10% Debentures of ₹100 each at a premium of 5%. Calculate the number of debentures issued and pass the necessary journal entries in the books of Surya Ltd. (3 marks)", """
<p><b>Working:</b> Number of debentures = 8,40,000 ÷ 105 = <b>8,000</b>. Net assets = 9,00,000 − 1,20,000 = ₹7,80,000, so goodwill = 8,40,000 − 7,80,000 = ₹60,000.</p>
""" + _journal([
    ("(i)", [("Sundry Assets A/c", "D", 900000), ("Goodwill A/c", "D", 60000), ("Sundry Liabilities A/c", "C", 120000), ("Tara Ltd.", "C", 840000)], "Being business of Tara Ltd. purchased"),
    ("(ii)", [("Tara Ltd.", "D", 840000), ("10% Debentures A/c", "C", 800000), ("Securities Premium A/c", "C", 40000)], "Being 8,000 debentures issued at 5% premium")])),
("Nila Ltd. took a loan of ₹6,00,000 from a bank and issued 7,000, 10% Debentures of ₹100 each as collateral security. The company passes an entry for these debentures. Pass the journal entries and show how the items will appear in the balance sheet. (4 marks)", _journal([
    ("(i)", [("Bank A/c", "D", 600000), ("Bank Loan A/c", "C", 600000)], "Being loan taken from the bank"),
    ("(ii)", [("Debenture Suspense A/c", "D", 700000), ("10% Debentures A/c", "C", 700000)], "Being debentures issued as collateral security")]) + """
<table style="margin-bottom:14px"><tr><th colspan="3">Balance Sheet of Nila Ltd. (extract)</th></tr>
<tr><th>Particulars</th><th>Note No.</th><th>₹</th></tr>
<tr><td><b>I. Equity and Liabilities</b><br>Non-Current Liabilities<br>&nbsp;&nbsp;Long-term Borrowings</td><td style="vertical-align:bottom">1</td><td style="vertical-align:bottom">6,00,000</td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="3">Notes to Accounts</th></tr>
<tr><td><b>1. Long-term Borrowings</b></td><td></td><td><b>₹</b></td></tr>
<tr><td>10% Debentures</td><td>7,00,000</td><td></td></tr>
<tr><td>Less: Debenture Suspense A/c</td><td>(7,00,000)</td><td>Nil</td></tr>
<tr><td>Bank Loan (secured by the issue of 7,000, 10% Debentures of ₹100 each as collateral security)</td><td></td><td>6,00,000</td></tr>
<tr><td></td><td></td><td><b>6,00,000</b></td></tr></table>
"""),
("Pass journal entries for the issue of debentures in each case: (a) 2,000, 9% Debentures of ₹100 each issued at a discount of 6%, redeemable at a premium of 5%; (b) 5,000, 8% Debentures of ₹100 each issued at a premium of 10%, redeemable at a premium of 8%. (4 marks)", """
<p><b>Working:</b> (a) Cash = 2,000 × 94 = ₹1,88,000. Loss = discount 12,000 + premium on redemption 10,000 = ₹22,000. (b) Cash = 5,000 × 110 = ₹5,50,000. Loss = premium on redemption = 5,000 × 8 = ₹40,000.</p>
""" + _journal([
    ("(a)", [("Bank A/c", "D", 188000), (_APP, "C", 188000)], "Being application money received"),
    ("", [(_APP, "D", 188000), (_LOSS, "D", 22000), ("9% Debentures A/c", "C", 200000), (_POR, "C", 10000)], "Being debentures allotted at 6% discount, redeemable at 5% premium"),
    ("(b)", [("Bank A/c", "D", 550000), (_APP, "C", 550000)], "Being application money received"),
    ("", [(_APP, "D", 550000), (_LOSS, "D", 40000), ("8% Debentures A/c", "C", 500000), ("Securities Premium A/c", "C", 50000), (_POR, "C", 40000)], "Being debentures allotted at 10% premium, redeemable at 8% premium"),
]) + """
<p class="ans">In (a) you may instead debit Discount on Issue ₹12,000 and Loss on Issue ₹10,000. In (b), do not set the premium of ₹50,000 against the loss of ₹40,000 in this entry.</p>
"""),
("Mira Ltd. offered 5,000, 10% Debentures of ₹100 each at a discount of 10%, payable ₹30 on application and ₹60 on allotment. Applications were received for 8,000 debentures. Applications for 2,000 debentures were rejected and the money refunded; the remaining applicants were allotted 5,000 debentures pro rata, and their excess money was adjusted towards allotment. All allotment money was received. Pass the journal entries. (4 marks)", """
<p><b>Working</b></p>
<ol>
<li>Application money = 8,000 × 30 = ₹2,40,000: for debentures allotted 5,000 × 30 = ₹1,50,000; refund 2,000 × 30 = ₹60,000; excess adjusted 1,000 × 30 = ₹30,000.</li>
<li>Allotment due = 5,000 × 60 = ₹3,00,000. Discount = 5,000 × 10 = ₹50,000.</li>
<li>Cash on allotment = 3,00,000 − 30,000 = ₹2,70,000.</li>
</ol>
""" + _journal([
    ("1", [("Bank A/c", "D", 240000), ("Debenture Application A/c", "C", 240000)], "Being money received on 8,000 applications"),
    ("2", [("Debenture Application A/c", "D", 240000), ("10% Debentures A/c", "C", 150000), ("Debenture Allotment A/c", "C", 30000), ("Bank A/c", "C", 60000)], "Being application money transferred, adjusted and refunded"),
    ("3", [("Debenture Allotment A/c", "D", 300000), (_DISC, "D", 50000), ("10% Debentures A/c", "C", 350000)], "Being allotment money due"),
    ("4", [("Bank A/c", "D", 270000), ("Debenture Allotment A/c", "C", 270000)], "Being allotment money received")]) + """
<p class="ans">Check: 10% Debentures A/c = 1,50,000 + 3,50,000 = <b>₹5,00,000</b>, the face value of 5,000 debentures. Net cash received = 2,40,000 − 60,000 + 2,70,000 = ₹4,50,000 = 5,000 × ₹90.</p>
"""),
("On 1 April 2025 Kaveri Ltd. issued 10,000, 9% Debentures of ₹100 each at a discount of 5%, redeemable after five years at a premium of 10%. The whole amount was received with applications. Interest is payable half-yearly on 30 September and 31 March. Securities Premium had a balance of ₹90,000. Ignoring TDS, pass journal entries for the issue, for interest, and for writing off the loss on issue for the year ended 31 March 2026. Also prepare Loss on Issue of Debentures Account. (6 marks)", """
<p><b>Working:</b> Cash = 10,000 × 95 = ₹9,50,000. Loss = 50,000 + 1,00,000 = ₹1,50,000. Half-yearly interest = 10,00,000 × 9/100 × 6/12 = ₹45,000.</p>
""" + _journal([
    ("2025<br>1 Apr", [("Bank A/c", "D", 950000), (_APP, "C", 950000)], "Being application money received"),
    ("1 Apr", [(_APP, "D", 950000), (_LOSS, "D", 150000), ("9% Debentures A/c", "C", 1000000), (_POR, "C", 100000)], "Being debentures allotted at 5% discount, redeemable at 10% premium"),
    ("30 Sept", [("Debenture Interest A/c", "D", 45000), ("Debentureholders' A/c", "C", 45000)], "Being half-yearly interest due"),
    ("30 Sept", [("Debentureholders' A/c", "D", 45000), ("Bank A/c", "C", 45000)], "Being interest paid"),
    ("2026<br>31 Mar", [("Debenture Interest A/c", "D", 45000), ("Debentureholders' A/c", "C", 45000)], "Being half-yearly interest due"),
    ("31 Mar", [("Debentureholders' A/c", "D", 45000), ("Bank A/c", "C", 45000)], "Being interest paid"),
    ("31 Mar", [("Statement of Profit and Loss", "D", 90000), ("Debenture Interest A/c", "C", 90000)], "Being interest for the year transferred"),
    ("31 Mar", [("Securities Premium A/c", "D", 90000), ("Statement of Profit and Loss", "D", 60000), (_LOSS, "C", 150000)], "Being loss on issue written off"),
], "Date") + """
<table style="margin-bottom:14px"><tr><th colspan="4">Loss on Issue of Debentures Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>2025, 1 Apr: To 9% Debentures A/c</td><td>50,000</td><td>2026, 31 Mar: By Securities Premium A/c</td><td>90,000</td></tr>
<tr><td>1 Apr: To Premium on Redemption of Debentures A/c</td><td>1,00,000</td><td>31 Mar: By Statement of Profit and Loss</td><td>60,000</td></tr>
<tr><td></td><td><b>1,50,000</b></td><td></td><td><b>1,50,000</b></td></tr></table>
<p class="ans"><b>Finance costs for the year</b> from this issue = 90,000 + 60,000 = <b>₹1,50,000</b>.</p>
"""),
],
"mistakes": [
("Dividing by face value", "Number of debentures = ₹5,40,000 ÷ ₹100 = 5,400, when they are issued at 10% discount.", "Divide by the issue price: ₹5,40,000 ÷ ₹90 = 6,000."),
("Debentures credited at issue price", "To 9% Debentures A/c ₹90,000 for 1,000 debentures of ₹100 at 10% discount.", "Credit face value ₹1,00,000 and debit Discount on Issue ₹10,000."),
("Redemption premium left out", "Passing only a discount entry when debentures are redeemable at a premium.", "Debit Loss on Issue and credit Premium on Redemption at the time of issue."),
("Two premiums mixed up", "Crediting premium payable on redemption to Securities Premium A/c.", "Securities Premium: received on issue. Premium on Redemption: a liability payable later."),
("Interest on issue price", "10% of ₹5,70,000 on debentures of ₹6,00,000 issued at 5% discount.", "10% of the face value, ₹6,00,000, for the months outstanding."),
("Collateral debentures added to borrowings", "Long-term Borrowings = loan ₹6,00,000 + debentures ₹7,00,000.", "Deduct Debenture Suspense from the debentures. Only the loan of ₹6,00,000 is shown in total."),
("Write-off spread over the years", "Writing off one-fifth of the discount each year for five-year debentures.", "Write off the whole amount in the year of allotment: Securities Premium first, then Statement of Profit and Loss."),
],
"revision": [
"A debenture is a written acknowledgement of debt; its holder is a creditor.",
"Section 2(30), Companies Act, 2013: debentures include debenture stock and bonds.",
"Dividend is an appropriation of profit; debenture interest is a charge against profit.",
"Five bases of types: security, tenure, convertibility, coupon rate, registration.",
"Fixed charge: a specific asset. Floating charge: the general assets.",
"Debentures Account is always credited with face value.",
"Debentures can be issued at par, at a premium or at a discount.",
"Number of debentures = purchase consideration ÷ issue price.",
"Consideration above net assets: goodwill. Below net assets: capital reserve.",
"Collateral security: Debenture Suspense Dr., To Debentures; no interest on these debentures.",
"Redeemable at a premium: debit Loss on Issue, credit Premium on Redemption, at the time of issue.",
"Discount on issue and premium on redemption together: loss on issue is their total.",
"Interest = face value × rate × time; show it under Finance Costs.",
"Write off discount or loss in the year of allotment: Securities Premium first, then Statement of Profit and Loss.",
"Premium on Redemption is a liability; NCERT shows it under Long-term Borrowings.",
"Redemption means discharging the debenture liability, at par or at a premium.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
