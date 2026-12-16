"""Class 12 Accountancy (055) — Chapter 5: Accounting for Share Capital (NCERT, CBSE 2026–27 syllabus, Accounting for Companies).

Syllabus check (CBSE 2026–27, Accountancy_SecP2_2026-27.pdf): features and types of companies; share and share capital, nature and types;
issue and allotment of equity and preference shares; over- and under-subscription; issue at par and at premium; calls in advance and arrears
(EXCLUDING INTEREST); consideration other than cash; concept of private placement, ESOP and sweat equity; forfeiture and reissue; disclosure
in the balance sheet. Buy-back, rights issue and bonus issue are not listed, so they are not taught here.
"""

_F = 'font-family="Inter,Segoe UI,sans-serif" fill="#1f2937"'


def _categories():
    """Horizontal bars in true proportion, from authorised to paid-up capital."""
    rows = [("Authorised", 1000000, "1,00,000 shares × ₹10", "#1a3a6b"), ("Issued", 550000, "55,000 shares × ₹10", "#2f5d9e"),
            ("Subscribed", 500000, "50,000 shares × ₹10", "#237d69"), ("Called-up", 400000, "50,000 shares × ₹8", "#8a5a00"),
            ("Paid-up", 394000, "₹4,00,000 − ₹6,000 unpaid", "#8f2018")]
    o = ['<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-cat" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-cat">Bars showing authorised, issued, subscribed, called-up and paid-up share capital of one company</title>', f'<g {_F} font-size="13">']
    for i, (n, v, d, c) in enumerate(rows):
        y, w = 12 + 62 * i, 440 * v / 1000000
        o.append(f'<text x="100" y="{y + 28}" text-anchor="end" font-weight="700" font-size="14">{n}</text>'
                 f'<rect x="110" y="{y}" width="{w:.1f}" height="44" rx="5" fill="{c}"/>'
                 f'<text x="120" y="{y + 19}" font-weight="700" font-size="14" fill="#ffffff">₹{_rs(v)}</text>')
        o.append(f'<text x="120" y="{y + 36}" font-size="11.5" fill="#ffffff">{d}</text>')
    o.append('<rect x="286" y="198" width="44" height="44" rx="5" fill="#fff" stroke="#8a5a00" stroke-width="1.5" stroke-dasharray="4 3"/>'
             '<text x="340" y="217" font-weight="700">Uncalled capital ₹1,00,000</text><text x="340" y="234" font-size="12">(₹2 per share not yet asked for)</text>'
             '<text x="110" y="322" font-size="12">Bars are drawn to scale.</text></g></svg>')
    return "\n".join(o)


def _stages():
    """Money due and money received entries at each stage."""
    st = [("1. Application", "Bank A/c Dr.", "To Share Application A/c", "Share Application A/c Dr.", "To Share Capital A/c", "received first, then transferred"),
          ("2. Allotment", "Share Allotment A/c Dr.", "To Share Capital A/c", "Bank A/c Dr.", "To Share Allotment A/c", "due first, then received"),
          ("3. First and final call", "Share Call A/c Dr.", "To Share Capital A/c", "Bank A/c Dr.", "To Share Call A/c", "due first, then received")]
    cs = [("#1a3a6b", "#eaf1fb"), ("#176152", "#e9f5f1"), ("#8a5a00", "#fdf3d9")]
    o = ['<svg viewBox="0 0 560 354" role="img" aria-labelledby="t-st" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-st">Flowchart of the two journal entries at application, allotment and call</title>', f'<g {_F} font-size="13">']
    for i, (n, a, b, c, d, note) in enumerate(st):
        y = 8 + 118 * i
        o.append(f'<rect x="8" y="{y}" width="150" height="90" rx="10" fill="{cs[i][0]}"/>')
        words = [n] if len(n) < 18 else ["3. First and", "final call"]
        for k, t in enumerate(words):
            o.append(f'<text x="83" y="{y + (38 if len(words) == 1 else 30) + 18 * k}" text-anchor="middle" font-weight="700" font-size="14.5" fill="#fff">{t}</text>')
        nt = note.split(", ")
        o.append(f'<text x="83" y="{y + 66}" text-anchor="middle" font-size="11.5" fill="#fff">{nt[0]},</text><text x="83" y="{y + 80}" text-anchor="middle" font-size="11.5" fill="#fff">{nt[1]}</text>')
        for x, t1, t2 in ((176, a, b), (372, c, d)):
            o.append(f'<rect x="{x}" y="{y}" width="180" height="90" rx="8" fill="{cs[i][1]}" stroke="{cs[i][0]}" stroke-width="1.5"/>'
                     f'<text x="{x + 8}" y="{y + 40}" font-weight="700" font-size="12.5">{t1}</text><text x="{x + 16}" y="{y + 62}" font-size="12.5">{t2}</text>')
        o.append(f'<path d="M158 {y + 45} H168" stroke="#1f2937" stroke-width="2"/><polygon points="176,{y + 45} 167,{y + 40} 167,{y + 50}" fill="#1f2937"/>'
                 f'<path d="M356 {y + 45} H364" stroke="#1f2937" stroke-width="2"/><polygon points="372,{y + 45} 363,{y + 40} 363,{y + 50}" fill="#1f2937"/>')
        if i < 2:
            o.append(f'<path d="M83 {y + 90} V{y + 109}" stroke="#1f2937" stroke-width="2"/><polygon points="83,{y + 118} 78,{y + 108} 88,{y + 108}" fill="#1f2937"/>')
    o.append('</g></svg>')
    return "\n".join(o)


def _over():
    """Three alternatives for 60,000 applications against 40,000 shares offered."""
    cols = [("1. Reject the excess", ["Full allotment: 40,000", "Rejected: 20,000", "", "Refund the money on", "20,000 applications"], "#eaf1fb", "#1a3a6b"),
            ("2. Pro rata to all", ["60,000 applied for", "40,000 allotted", "Ratio 3 : 2", "Adjust the excess", "towards allotment"], "#e9f5f1", "#176152"),
            ("3. Combination", ["Rejected: 10,000", "50,000 get 40,000", "Ratio 5 : 4", "Refund on 10,000;", "adjust the rest"], "#fdf3d9", "#8a5a00")]
    o = ['<svg viewBox="0 0 560 272" role="img" aria-labelledby="t-ov" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-ov">Three ways to allot 40,000 shares when applications are received for 60,000 shares</title>', f'<g {_F} font-size="13">',
         '<rect x="110" y="8" width="340" height="48" rx="10" fill="#1f2937"/><text x="280" y="28" text-anchor="middle" font-weight="700" font-size="14" fill="#fff">Over-subscription</text>'
         '<text x="280" y="46" text-anchor="middle" fill="#fff">Offered 40,000 shares; applied for 60,000</text>',
         '<path d="M280 56 V74 M95 92 V74 H465 V92 M280 74 V92" fill="none" stroke="#1f2937" stroke-width="1.8"/>']
    for i, (t, ls, f, c) in enumerate(cols):
        x = 8 + 185 * i
        o.append(f'<polygon points="{x + 87},100 {x + 82},90 {x + 92},90" fill="#1f2937"/><rect x="{x}" y="100" width="174" height="162" rx="10" fill="{f}" stroke="{c}" stroke-width="1.6"/>'
                 f'<text x="{x + 87}" y="126" text-anchor="middle" font-weight="700" font-size="14" fill="{c}">{t}</text>')
        for k, l in enumerate(ls):
            if l:
                o.append(f'<text x="{x + 87}" y="{154 + 22 * k}" text-anchor="middle">{l}</text>')
    o.append('</g></svg>')
    return "\n".join(o)


def _forfeit():
    """One ₹10 share: ₹6 received, ₹4 unpaid; reissued at ₹8. Scale 36 px per rupee."""
    u, x0 = 36, 150
    def bar(y, parts):
        s, x = "", x0
        for v, t, c, tc in parts:
            s += f'<rect x="{x}" y="{y}" width="{v * u}" height="46" fill="{c}" stroke="#1f2937" stroke-width="1.5"/><text x="{x + v * u / 2}" y="{y + 28}" text-anchor="middle" font-weight="700" fill="{tc}">{t}</text>'
            x += v * u
        return s
    return (f'<svg viewBox="0 0 560 262" role="img" aria-labelledby="t-ff" xmlns="http://www.w3.org/2000/svg"><title id="t-ff">Forfeiture and reissue of one ₹10 share, shown as bars</title><g {_F} font-size="13">'
            '<text x="8" y="28" font-weight="700" font-size="14">On forfeiture</text><text x="8" y="46">₹10 called up</text>'
            + bar(10, [(6, "₹6 received", "#cfe6df", "#12483e"), (4, "₹4 unpaid", "#f9d7d3", "#8f2018")]) +
            '<text x="258" y="74" text-anchor="middle" font-size="12">To Share Forfeiture A/c</text><text x="438" y="74" text-anchor="middle" font-size="12">To Calls-in-Arrears A/c</text>'
            '<text x="8" y="116" font-weight="700" font-size="14">On reissue</text><text x="8" y="134">at ₹8, fully paid</text>'
            + bar(98, [(8, "₹8 cash received", "#dbe7f8", "#1a3a6b"), (2, "₹2", "#fbe7b0", "#6b4500")]) +
            '<text x="294" y="162" text-anchor="middle" font-size="12">Bank A/c Dr.</text><text x="474" y="162" text-anchor="middle" font-size="12">discount on reissue</text>'
            '<text x="8" y="204" font-weight="700" font-size="14">Use of the</text><text x="8" y="222" font-weight="700" font-size="14">₹6 forfeited</text>'
            + bar(186, [(2, "₹2", "#fbe7b0", "#6b4500"), (4, "₹4 profit", "#cfe6df", "#12483e")]) +
            '<text x="186" y="250" text-anchor="middle" font-size="12">meets discount</text><text x="294" y="250" text-anchor="middle" font-size="12">To Capital Reserve</text></g></svg>')


def _note():
    """Share capital note with every line that can appear."""
    rows = [("Authorised Capital", "", "b"), ("1,00,000 Equity Shares of ₹10 each", "10,00,000", "s"),
            ("Issued Capital", "", "b"), ("55,000 Equity Shares of ₹10 each", "5,50,000", "s"),
            ("Subscribed Capital", "", "b"), ("Subscribed and fully paid", "", "i"), ("47,000 Equity Shares of ₹10 each", "4,70,000", ""),
            ("Subscribed but not fully paid", "", "i"), ("2,000 Equity Shares of ₹10 each, fully called-up  20,000", "", ""),
            ("Less: Calls-in-Arrears (2,000 × ₹2)  (4,000)", "16,000", ""), ("Add: Share Forfeiture A/c (1,000 × ₹8)", "8,000", ""),
            ("Amount shown in the Balance Sheet", "4,94,000", "t")]
    top, step = 34, 25
    h = top + 28 + step * len(rows) + 10
    o = [f'<svg viewBox="0 0 540 {h}" role="img" aria-labelledby="t-nt" xmlns="http://www.w3.org/2000/svg"><title id="t-nt">Format of Note 1, Share Capital, in the Notes to Accounts</title>',
         f'<rect x="8" y="{top}" width="524" height="28" fill="#e8edf6"/><g {_F} font-size="13"><text x="270" y="22" text-anchor="middle" font-weight="700" font-size="14.5">Notes to Accounts</text>',
         f'<text x="16" y="{top + 19}" font-weight="700">1. Share Capital</text><text x="522" y="{top + 19}" text-anchor="end" font-weight="700">₹</text>']
    for i, (t, a, s) in enumerate(rows):
        y = top + 47 + step * i
        f = ' font-weight="700"' if s in "bt" and s else ' font-style="italic"' if s == "i" else ""
        parts = t.split("  ")
        o.append(f'<text x="{16 if s in ("b", "t") else 30}" y="{y}"{f}>{parts[0]}</text>')
        if len(parts) > 1:
            o.append(f'<text x="412" y="{y}" text-anchor="end">{parts[1]}</text>')
        if a:
            o.append(f'<text x="522" y="{y}" text-anchor="end"{f}>{a}</text>')
        if s == "s":
            o.append(f'<path d="M430 {y + 5} H526" stroke="#1f2937"/>')
        if s == "t":
            o.append(f'<path d="M430 {y - 17} H526 M430 {y + 5} H526 M430 {y + 8} H526" stroke="#1f2937"/>')
    o.append(f'</g><path d="M8 {top} H532 V{h - 4} H8 Z M8 {top + 28} H532 M424 {top} V{h - 4}" fill="none" stroke="#1f2937" stroke-width="1.3"/></svg>')
    return "\n".join(o)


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

_T = '<table style="margin-bottom:14px">'
_EQ = '<p class="eq" style="white-space:normal">'

CHAPTER = {
"slug": "accounting-for-share-capital",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 5,
"title": "Accounting for Share Capital",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Accounting for Companies",
"description": "CBSE Class 12 Accountancy Chapter 5 notes: types of companies and shares, issue of shares at par and premium, pro rata allotment, calls in arrears and advance, forfeiture, reissue and balance sheet disclosure — with journal entries and solved questions.",
"glance": """
<p>A company raises its own capital by issuing shares. This chapter explains what a company and a share are, and then follows the money: application, allotment, calls, forfeiture, reissue and the balance sheet. Most marks come from journal entries, so learn the <b>order</b> of the entries and prepare the working notes first. Interest on calls in arrears and in advance is <b>excluded</b> from the CBSE 2026–27 syllabus.</p>
<ul>
  <li><b>Pro rata allotment</b> with forfeiture and reissue (the usual 6-mark question).</li>
  <li><b>Securities Premium</b> on forfeiture: when to debit it and when to leave it alone.</li>
  <li><b>Capital Reserve</b> when only some forfeited shares are reissued.</li>
  <li><b>Shares issued to vendors</b>, with goodwill or capital reserve.</li>
  <li><b>Share Capital note</b> to the balance sheet.</li>
</ul>
""",
"concepts": [
("Company: meaning and features", """
<p>A <b>company</b> is an association of persons formed and registered under the Companies Act. It is an artificial person created by law, and its capital is divided into transferable shares. Its features are:</p>
<ul>
  <li><b>Incorporated body</b>: it exists only after registration under the Act.</li>
  <li><b>Separate legal entity</b>: it can own property, make contracts and borrow in its own name.</li>
  <li><b>Limited liability</b>: in a company limited by shares, a member can lose only the amount unpaid on the shares held.</li>
  <li><b>Perpetual succession</b>: the death, insolvency or exit of members does not end it.</li>
  <li><b>Common seal</b>: its official signature. It is now optional; without one, two directors (or a director and the company secretary) sign.</li>
  <li><b>Transferability of shares</b>: free in a public company, restricted in a private company.</li>
  <li><b>May sue and be sued</b> in its own name.</li>
</ul>
"""),
("Types of companies", """
<ul>
  <li><b>By liability.</b> <b>Limited by shares</b>: liability is limited to the unpaid amount on shares. <b>Limited by guarantee</b>: liability is limited to the sum each member promises to pay on winding up. <b>Unlimited</b>: members' liability has no limit.</li>
  <li><b>By number of members.</b> See the table.</li>
</ul>
""" + _T + """<tr><th>Basis</th><th>Public company</th><th>Private company</th><th>One Person Company</th></tr>
<tr><td>Members</td><td>Minimum 7, no maximum</td><td>Minimum 2, maximum 200 (not counting present and past employee-members)</td><td>Only 1</td></tr>
<tr><td>Transfer of shares</td><td>Free</td><td>Restricted by its articles</td><td>A form of private company</td></tr>
<tr><td>Invitation to the public</td><td>Allowed</td><td>Not allowed</td><td>Not allowed</td></tr></table>
"""),
("Share capital and its categories", """
<p><b>Share capital</b> is the capital a company raises by issuing shares. All shareholders' contributions go into one Share Capital Account, not into separate capital accounts.</p>
<ul>
  <li><b>Authorised (nominal or registered) capital</b>: the maximum the company may issue, stated in its Memorandum of Association.</li>
  <li><b>Issued capital</b>: the part of authorised capital offered for subscription, including shares issued to vendors.</li>
  <li><b>Subscribed capital</b>: the part of issued capital actually taken up.</li>
  <li><b>Called-up capital</b>: the part of the face value of subscribed shares that the company has asked for.</li>
  <li><b>Paid-up capital</b>: called-up capital <b>less calls in arrears</b>.</li>
  <li><b>Uncalled capital</b>: the part of subscribed capital not yet called.</li>
  <li><b>Reserve capital</b>: uncalled capital that the company resolves to call <b>only on winding up</b>. It is not Capital Reserve, which is a capital profit.</li>
</ul>
"""),
("Classes of shares", """
<p>A <b>share</b> is a unit into which the capital of a company is divided. Section 43 of the Companies Act, 2013 allows two kinds.</p>
<p><b>Preference shares</b> carry two preferential rights over equity shares: to a dividend at a fixed rate (or of a fixed amount), and to <b>repayment of capital</b> on winding up. They can be cumulative or non-cumulative (arrears of dividend carried forward or not), participating or non-participating (a share in surplus profit or not), and convertible or non-convertible into equity. A company limited by shares cannot issue irredeemable preference shares.</p>
<p><b>Equity shares</b> are all shares that are not preference shares. Their dividend is not fixed. Equity shareholders bear the main risk and control the company through voting rights.</p>
<p>The entries for both classes are the same. Use the correct name: Equity Share Capital A/c or 9% Preference Share Capital A/c.</p>
"""),
("Procedure of a public issue", """
<ol>
  <li><b>Prospectus</b>: an invitation to the public to apply for shares.</li>
  <li><b>Application</b>: applicants deposit application money with a scheduled bank. Section 39 requires it to be at least 5% of the face value.</li>
  <li><b>Allotment</b>: the company accepts applications. It must first receive the <b>minimum subscription</b>, which SEBI fixes at <b>90%</b> of the issue. Otherwise it must refund the application money.</li>
  <li><b>Calls</b>: later instalments. Under Table F, a call should not exceed 25% of the face value, and calls should be at least one month apart.</li>
</ol>
<p>The last instalment is named, for example, “Second and Final Call”.</p>
"""),
("Issue at par: the entries", """
<p>Application money comes in <b>before</b> allotment, so record the cash first. Allotment and call money becomes <b>due</b> first and is received later (Fig. 2). For example, 10,000 equity shares of ₹10 are issued at par: ₹3 on application, ₹4 on allotment and ₹3 on the first and final call.</p>
""" + _journal([
    ("1", [("Bank A/c", "D", 30000), ("Equity Share Application A/c", "C", 30000)], "Being application money received"),
    ("2", [("Equity Share Application A/c", "D", 30000), ("Equity Share Capital A/c", "C", 30000)], "Being application money transferred on allotment"),
    ("3", [("Equity Share Allotment A/c", "D", 40000), ("Equity Share Capital A/c", "C", 40000)], "Being allotment money due"),
    ("4", [("Bank A/c", "D", 40000), ("Equity Share Allotment A/c", "C", 40000)], "Being allotment money received"),
]) + """
<p>Pass two similar entries for the call. If the whole price is payable in one instalment, one combined Share Application and Allotment Account is used.</p>
"""),
("Calls in arrears and calls in advance", """
<p><b>Calls in arrears</b> is money called up but not paid. You may leave it as a debit balance in the Allotment or Call Account, or transfer it:</p>
""" + _EQ + """Calls-in-Arrears A/c Dr.<br>&nbsp;&nbsp;&nbsp;&nbsp;To Share Allotment / Call A/c</p>
<p>It is <b>deducted from called-up capital</b> in the Notes to Accounts.</p>
<p><b>Calls in advance</b> is money paid before it is called up. On receipt, debit Bank and credit Calls-in-Advance A/c. When the call falls due, debit Calls-in-Advance and credit the Call Account. Until then it is a <b>liability</b>, shown under Other Current Liabilities. It is not part of share capital and earns no dividend.</p>
"""),
("Under-subscription and over-subscription", """
<p><b>Under-subscription</b>: applications are fewer than the shares offered. If the minimum subscription has been received, all applicants get full allotment and entries use the <b>number applied for</b>.</p>
<p><b>Over-subscription</b>: applications are more than the shares offered. The company may reject the excess, allot <b>pro rata</b> (in proportion), or combine the two (Fig. 3). Money on rejected applications is refunded. Excess money on pro rata applications is adjusted towards allotment. Any surplus after that is adjusted towards calls if the terms allow, or else refunded.</p>
""" + _EQ + """Shares applied for = Shares allotted × (Total applied ÷ Total allotted in that group)<br>Excess = (Shares applied − Shares allotted) × Application money per share<br>Unpaid allotment = Allotment due − Excess adjusted</p>
<p>The entry for application money in a combined case is:</p>
""" + _EQ + """Share Application A/c Dr. (total received)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Share Capital A/c (shares allotted)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Share Allotment A/c (excess adjusted)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Bank A/c (refund)</p>
"""),
("Issue at a premium", """
<p>Shares are issued at a <b>premium</b> when the issue price is above the face value. The premium is a capital receipt, not income. It is credited to <b>Securities Premium A/c</b> at the stage the question states, and to Share Capital only the face value. If no stage is stated, take it as due on allotment.</p>
<p>Section 52(2) allows the premium to be used only to:</p>
<ul>
  <li>issue fully paid bonus shares;</li>
  <li>write off preliminary expenses;</li>
  <li>write off expenses, commission or discount on an issue of shares or debentures;</li>
  <li>provide the premium payable on redemption of preference shares or debentures;</li>
  <li>buy back its own shares.</li>
</ul>
<p><b>Discount.</b> Section 53 prohibits issuing shares at a discount; sweat equity shares are the exception you need to know. Reissue of forfeited shares at less than face value is allowed, because it is not a fresh issue.</p>
"""),
("Issue for consideration other than cash", """
<p>When shares are given to a vendor for assets or a business, first record the purchase and then the issue.</p>
""" + _EQ + """Number of shares = Amount payable in shares ÷ Issue price per share</p>
<p>Purchase consideration above net assets is <b>Goodwill</b>; below net assets it is <b>Capital Reserve</b>. The issue entry is Vendor Dr., To Share Capital (face value), To Securities Premium (if any). Shares given to promoters for their services are debited to Incorporation Costs A/c.</p>
"""),
("Private placement, ESOP and sweat equity", """
<ul>
  <li><b>Private placement</b> (Section 42): an offer of securities to a <b>select group of persons</b>, not to the public, through a private placement offer letter. The limit is 200 persons in a financial year, not counting qualified institutional buyers and employees offered shares under ESOP.</li>
  <li><b>Employee Stock Option Plan</b> (ESOP): gives directors, officers or employees of the company, or of its holding or subsidiary company, the <b>right, not the obligation</b>, to buy its shares at a future date at a price fixed in advance. It motivates and retains staff.</li>
  <li><b>Sweat equity shares</b>: equity shares issued to directors or employees at a discount, or for consideration other than cash, for providing know-how, intellectual property rights or other value additions.</li>
</ul>
"""),
("Forfeiture of shares", """
<p><b>Forfeiture</b> means cancelling a defaulter's shares and keeping the money already received. The articles must permit it, and the company must first give notice of at least 14 days.</p>
""" + _EQ + """Share Capital A/c Dr. (amount called up)<br>Securities Premium A/c Dr. (only premium due but not received)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Share Forfeiture A/c (received, excluding premium)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Calls-in-Arrears A/c (amount unpaid)</p>
<ul>
  <li>Debit capital with the <b>called-up</b> value, not always the face value.</li>
  <li>If the premium <b>has been received</b>, do not touch Securities Premium. Section 52 restricts its use.</li>
  <li>Without a Calls-in-Arrears Account, credit Share Allotment and Share Call instead.</li>
</ul>
<p>Until reissue, the forfeited amount is <b>added to subscribed capital</b>. The account is also called Forfeited Shares A/c or Share Forfeited A/c.</p>
"""),
("Reissue of forfeited shares", """
<p>The company may reissue forfeited shares at par, at a premium or at a discount. The discount cannot exceed the amount forfeited on those shares.</p>
""" + _EQ + """Bank A/c Dr. (amount received)<br>Share Forfeiture A/c Dr. (discount on reissue)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Share Capital A/c (amount treated as paid up)</p>
<p>If the price is above the paid-up value, credit the extra to Securities Premium. After reissue, the remaining forfeited amount <b>on the reissued shares</b> is a capital profit. Transfer it to Capital Reserve:</p>
""" + _EQ + """Capital Reserve = Forfeited amount on reissued shares − Discount on reissue</p>
<p>The forfeited amount on shares not yet reissued stays in Share Forfeiture A/c.</p>
"""),
("Disclosure in the balance sheet", """
<p>Under Schedule III, <b>Share Capital</b> appears under Shareholders' Funds as one figure. The note (Fig. 5) shows authorised, issued and subscribed capital. Subscribed capital is split into:</p>
<ul>
  <li><b>Subscribed and fully paid</b>: the full face value has been called and received.</li>
  <li><b>Subscribed but not fully paid</b>: part of the face value is uncalled, or called but unpaid.</li>
</ul>
<p>Securities Premium and Capital Reserve go under <b>Reserves and Surplus</b>, not Share Capital.</p>
"""),
],
"diagrams": [
("categories", "Categories of share capital for one company: 1,00,000 shares of ₹10 authorised, 55,000 issued, 50,000 subscribed, ₹8 called up, and a call of ₹2 unpaid on 3,000 shares.", _categories()),
("stages", "The two journal entries at each stage of an issue at par. The left entry is passed first.", _stages()),
("over-subscription", "Three ways of allotting shares when an issue is over-subscribed.", _over()),
("forfeiture", "One ₹10 share forfeited for non-payment of ₹4 and reissued at ₹8 as fully paid: ₹4 goes to Capital Reserve.", _forfeit()),
("share-capital-note", "Format of the Share Capital note: 50,000 shares fully called up, final call of ₹2 unpaid on 3,000 shares, of which 1,000 were forfeited.", _note()),
],
"formulas": [
("Paid-up capital", "Called-up capital − Calls in arrears", "₹4,00,000 − ₹6,000 = ₹3,94,000"),
("Shares applied (pro rata)", "Allotted × Total applied ÷ Total allotted", "2,000 × 3/2 = 3,000"),
("Excess application money", "(Applied − Allotted) × Application rate", "1,000 × ₹4 = ₹4,000"),
("Unpaid allotment", "Allotment due − Excess adjusted", "₹10,000 − ₹4,000 = ₹6,000"),
("Number of shares to vendor", "Amount payable in shares ÷ Issue price", "₹9,00,000 ÷ ₹12 = 75,000"),
("Goodwill", "Purchase consideration − Net assets", "When consideration is higher"),
("Capital Reserve (purchase)", "Net assets − Purchase consideration", "₹10,00,000 − ₹9,60,000 = ₹40,000"),
("Minimum reissue price", "Paid-up value − Forfeited amount", "₹10 − ₹6 = ₹4 per share"),
("Capital Reserve (reissue)", "Forfeited amount − Reissue discount", "₹7,500 − ₹1,500 = ₹6,000"),
("Reserve capital", "Uncalled capital kept for winding up", "Not shown as a reserve"),
],
"worked": [
("Asha Ltd. offered 40,000 shares of ₹10 each at par, payable ₹3 on application, ₹4 on allotment and the balance on call. It received applications for 70,000 shares, rejected 10,000 and allotted the rest pro rata. How much must Mohan, who was allotted 800 shares, pay on allotment? (A) ₹3,200 (B) ₹2,000 (C) ₹1,200 (D) ₹2,400 (1 mark)", """
<ol><li>Pro rata group: 60,000 applied, 40,000 allotted, ratio 3 : 2. Mohan applied for 800 × 3/2 = 1,200 shares.</li>
<li>Excess application money = (1,200 − 800) × 3 = ₹1,200.</li>
<li>Allotment due = 800 × 4 = ₹3,200. Payable = 3,200 − 1,200 = ₹2,000.</li></ol>
<p class="ans"><b>(B) ₹2,000.</b></p>
"""),
("A company forfeited 600 fully called-up shares of ₹10 each for non-payment of the final call of ₹3 per share. Of these, 400 shares were reissued at ₹8 per share as fully paid. The amount transferred to Capital Reserve is: (A) ₹4,200 (B) ₹3,400 (C) ₹2,000 (D) ₹2,800 (1 mark)", """
<ol><li>Forfeited amount per share = 10 − 3 = ₹7. On 400 shares = ₹2,800.</li>
<li>Discount on reissue = 400 × (10 − 8) = ₹800.</li><li>Capital Reserve = 2,800 − 800 = ₹2,000.</li></ol>
<p class="ans"><b>(C) ₹2,000.</b> The ₹1,400 on the other 200 shares stays in Share Forfeiture A/c.</p>
"""),
("Distinguish between equity shares and preference shares on the basis of (i) rate of dividend, (ii) payment of dividend and (iii) repayment of capital on winding up. (3 marks)", _T + """<tr><th>Basis</th><th>Equity shares</th><th>Preference shares</th></tr>
<tr><td>(i) Rate of dividend</td><td>Not fixed. It can vary from year to year with profit and policy.</td><td>Fixed, for example 9% on 9% Preference Shares.</td></tr>
<tr><td>(ii) Payment of dividend</td><td>Paid only after the preference dividend.</td><td>Paid before any equity dividend.</td></tr>
<tr><td>(iii) Repayment of capital</td><td>Repaid after preference share capital.</td><td>Repaid before equity share capital.</td></tr></table>
"""),
("Dhruv Ltd. took over assets of ₹12,00,000 and liabilities of ₹2,00,000 of Rhea Ltd. for a purchase consideration of ₹9,60,000. It paid ₹60,000 by cheque and the balance by issuing equity shares of ₹10 each at a premium of 20%. Pass the journal entries in the books of Dhruv Ltd. (3 marks)", """
<p><b>Working:</b> Net assets = 12,00,000 − 2,00,000 = ₹10,00,000. Capital Reserve = 10,00,000 − 9,60,000 = ₹40,000. Payable in shares = ₹9,00,000. Issue price = ₹12. Number of shares = 9,00,000 ÷ 12 = <b>75,000</b>.</p>
""" + _journal([
    ("(i)", [("Sundry Assets A/c", "D", 1200000), ("Sundry Liabilities A/c", "C", 200000), ("Rhea Ltd.", "C", 960000), ("Capital Reserve A/c", "C", 40000)], "Being business of Rhea Ltd. purchased"),
    ("(ii)", [("Rhea Ltd.", "D", 960000), ("Bank A/c", "C", 60000), ("Equity Share Capital A/c", "C", 750000), ("Securities Premium A/c", "C", 150000)], "Being consideration paid by cheque and by 75,000 shares of ₹10 at ₹2 premium")])),
("Nova Ltd. issued 20,000 equity shares of ₹10 each at par, payable ₹3 on application, ₹4 on allotment and ₹3 on the first and final call. All shares were subscribed. Anil, holding 500 shares, paid the call money along with allotment. Bina, holding 300 shares, did not pay the call. Pass the journal entries from allotment money due onwards. (4 marks)", """
<p><b>Working:</b> Calls in advance = 500 × 3 = ₹1,500. Calls in arrears = 300 × 3 = ₹900. Cash on call = 60,000 − 1,500 − 900 = ₹57,600.</p>
""" + _journal([
    ("1", [("Equity Share Allotment A/c", "D", 80000), ("Equity Share Capital A/c", "C", 80000)], "Being allotment money due on 20,000 shares"),
    ("2", [("Bank A/c", "D", 81500), ("Equity Share Allotment A/c", "C", 80000), ("Calls-in-Advance A/c", "C", 1500)], "Being allotment money and Anil's call money received"),
    ("3", [("Equity Share First and Final Call A/c", "D", 60000), ("Equity Share Capital A/c", "C", 60000)], "Being call money due on 20,000 shares"),
    ("4", [("Bank A/c", "D", 57600), ("Calls-in-Advance A/c", "D", 1500), ("Calls-in-Arrears A/c", "D", 900), ("Equity Share First and Final Call A/c", "C", 60000)], "Being call money received, advance adjusted and Bina's default recorded")])),
("Kiran Ltd. issued shares of ₹10 each at a premium of ₹2, payable ₹2 on application, ₹5 on allotment (including premium), ₹3 on first call and ₹2 on final call. It forfeited 300 shares of Tarun for non-payment of allotment and first call. The final call had not been made. Later 200 of these shares were reissued at ₹7 per share, ₹8 paid up. Pass the entries for forfeiture and reissue. (4 marks)", """
<p><b>Working:</b> Called-up capital per share = 2 + 3 + 3 = ₹8. Tarun paid only ₹2 per share. Premium of ₹2 per share was due but not received, so it is debited.</p>
""" + _journal([
    ("1", [("Equity Share Capital A/c", "D", 2400), ("Securities Premium A/c", "D", 600), ("Share Forfeiture A/c", "C", 600), ("Equity Share Allotment A/c", "C", 1500), ("Equity Share First Call A/c", "C", 900)], "Being 300 shares forfeited, ₹8 called up"),
    ("2", [("Bank A/c", "D", 1400), ("Share Forfeiture A/c", "D", 200), ("Equity Share Capital A/c", "C", 1600)], "Being 200 shares reissued at ₹7, ₹8 paid up"),
    ("3", [("Share Forfeiture A/c", "D", 200), ("Capital Reserve A/c", "C", 200)], "Being profit on reissue transferred")]) + """
<p class="ans">Capital Reserve = (200 × 2) − (200 × 1) = <b>₹200</b>. Balance in Share Forfeiture A/c = 100 × 2 = ₹200.</p>
"""),
("Vega Ltd. has an authorised capital of ₹50,00,000 in equity shares of ₹10 each. It offered 2,00,000 shares at par and received applications for 1,80,000 shares, which were allotted in full. It called up ₹8 per share. All money was received except the first call of ₹3 per share on 4,000 shares. Of these, 1,000 shares were forfeited and not reissued. Show Share Capital in the balance sheet with the Note to Accounts. (4 marks)", _T + """<tr><th colspan="3">Balance Sheet of Vega Ltd. (extract)</th></tr>
<tr><th>Particulars</th><th>Note No.</th><th>₹</th></tr>
<tr><td><b>I. Equity and Liabilities</b><br>Shareholders' Funds<br>&nbsp;&nbsp;Share Capital</td><td style="vertical-align:bottom">1</td><td style="vertical-align:bottom">14,28,000</td></tr></table>
""" + _T + """<tr><th colspan="3">Notes to Accounts</th></tr>
<tr><td><b>1. Share Capital</b></td><td><b>₹</b></td><td><b>₹</b></td></tr>
<tr><td><b>Authorised Capital</b><br>5,00,000 Equity Shares of ₹10 each</td><td></td><td style="vertical-align:bottom">50,00,000</td></tr>
<tr><td><b>Issued Capital</b><br>2,00,000 Equity Shares of ₹10 each</td><td></td><td style="vertical-align:bottom">20,00,000</td></tr>
<tr><td><b>Subscribed but not fully paid</b><br>1,79,000 Equity Shares of ₹10 each, ₹8 called up</td><td style="vertical-align:bottom">14,32,000</td><td></td></tr>
<tr><td>Less: Calls-in-Arrears (3,000 × ₹3)</td><td>(9,000)</td><td>14,23,000</td></tr>
<tr><td>Add: Share Forfeiture A/c (1,000 × ₹5)</td><td></td><td>5,000</td></tr>
<tr><td></td><td></td><td><b>14,28,000</b></td></tr></table>
<p class="ans">Check with cash received: 1,80,000 × 8 − 4,000 × 3 = 14,40,000 − 12,000 = <b>₹14,28,000</b>.</p>
"""),
("Orion Ltd. invited applications for 1,00,000 equity shares of ₹10 each at a premium of ₹3, payable ₹4 on application (including ₹1 premium), ₹5 on allotment (including ₹2 premium) and ₹4 on first and final call. Applications were received for 1,80,000 shares. Applications for 30,000 shares were rejected and the rest were allotted pro rata, excess money being adjusted towards allotment. Meena, who was allotted 2,000 shares, did not pay allotment and call money. Her shares were forfeited, and 1,500 of them were reissued at ₹9 per share fully paid. Pass the journal entries. (6 marks)", """
<p><b>Working</b></p>
<ol>
<li>Application money = 1,80,000 × 4 = ₹7,20,000: capital 1,00,000 × 3 = ₹3,00,000; premium ₹1,00,000; excess 50,000 × 4 = ₹2,00,000; refund 30,000 × 4 = ₹1,20,000.</li>
<li>Meena applied for 2,000 × 1,50,000/1,00,000 = 3,000 shares. Excess = 1,000 × 4 = ₹4,000.</li>
<li>Her unpaid allotment = 2,000 × 5 − 4,000 = ₹6,000. Her unpaid call = 2,000 × 4 = ₹8,000.</li>
<li>Cash on allotment = 5,00,000 − 2,00,000 − 6,000 = ₹2,94,000. Cash on call = 4,00,000 − 8,000 = ₹3,92,000.</li>
<li>Forfeited amount: she paid 3,000 × 4 = ₹12,000. Less application premium 2,000 × 1 = ₹2,000. Balance = <b>₹10,000</b>.</li>
<li>Capital Reserve = 10,000 × 1,500/2,000 − 1,500 × 1 = 7,500 − 1,500 = <b>₹6,000</b>.</li>
</ol>
""" + _journal([
    ("1", [("Bank A/c", "D", 720000), ("Equity Share Application A/c", "C", 720000)], "Being money received on 1,80,000 applications"),
    ("2", [("Equity Share Application A/c", "D", 720000), ("Equity Share Capital A/c", "C", 300000), ("Securities Premium A/c", "C", 100000), ("Equity Share Allotment A/c", "C", 200000), ("Bank A/c", "C", 120000)], "Being application money transferred, adjusted and refunded"),
    ("3", [("Equity Share Allotment A/c", "D", 500000), ("Equity Share Capital A/c", "C", 300000), ("Securities Premium A/c", "C", 200000)], "Being allotment money due with premium"),
    ("4", [("Bank A/c", "D", 294000), ("Calls-in-Arrears A/c", "D", 6000), ("Equity Share Allotment A/c", "C", 300000)], "Being allotment money received except from Meena"),
    ("5", [("Equity Share First and Final Call A/c", "D", 400000), ("Equity Share Capital A/c", "C", 400000)], "Being call money due"),
    ("6", [("Bank A/c", "D", 392000), ("Calls-in-Arrears A/c", "D", 8000), ("Equity Share First and Final Call A/c", "C", 400000)], "Being call money received except from Meena"),
    ("7", [("Equity Share Capital A/c", "D", 20000), ("Securities Premium A/c", "D", 4000), ("Share Forfeiture A/c", "C", 10000), ("Calls-in-Arrears A/c", "C", 14000)], "Being Meena's 2,000 shares forfeited"),
    ("8", [("Bank A/c", "D", 13500), ("Share Forfeiture A/c", "D", 1500), ("Equity Share Capital A/c", "C", 15000)], "Being 1,500 shares reissued at ₹9 fully paid"),
    ("9", [("Share Forfeiture A/c", "D", 6000), ("Capital Reserve A/c", "C", 6000)], "Being profit on reissue transferred")]) + """
<p class="ans">Her excess of ₹4,000 is treated as paid towards the <b>capital</b> part of allotment first. So the allotment premium of ₹4,000 is wholly unpaid and is debited. The application premium was received, so it is not debited.</p>
"""),
],
"mistakes": [
("Excess money ignored", "Meena's unpaid allotment = 2,000 × ₹5 = ₹10,000.", "Deduct her excess application money: ₹10,000 − ₹4,000 = ₹6,000."),
("Pro rata ratio from total applications", "Using 1,80,000 : 1,00,000 when 30,000 applications were rejected.", "Leave out rejected applications: 1,50,000 : 1,00,000 = 3 : 2."),
("Premium already received is cancelled", "Debiting Securities Premium on forfeiture in every question.", "Debit it only if the premium was due and not received."),
("Face value debited on forfeiture", "Share Capital Dr. 300 × ₹10 when only ₹8 was called up.", "Debit the called-up amount: 300 × ₹8 = ₹2,400."),
("Whole forfeited amount to Capital Reserve", "Transferring the balance on all 2,000 shares when only 1,500 were reissued.", "Take the forfeited amount on the 1,500 reissued shares, less the discount on reissue."),
("Reserve capital mixed up with capital reserve", "Reserve capital is a profit shown under Reserves and Surplus.", "Reserve capital is uncalled capital kept for winding up. Capital Reserve is a capital profit."),
("Calls in advance added to capital", "Adding calls in advance to paid-up share capital.", "Show it as a liability under Other Current Liabilities."),
],
"revision": [
"A company is an artificial person with a separate legal entity and perpetual succession.",
"Members: public company minimum 7; private company 2 to 200; One Person Company 1.",
"Authorised capital is the maximum stated in the Memorandum of Association.",
"Paid-up capital = called-up capital − calls in arrears.",
"Reserve capital: uncalled capital to be called only on winding up.",
"Preference shares: fixed dividend first, and capital repaid before equity on winding up.",
"Minimum subscription is 90% of the issue (SEBI).",
"Application: cash entry first. Allotment and calls: due entry first.",
"Calls in arrears: deduct from called-up capital. Calls in advance: Other Current Liabilities.",
"Interest on calls in arrears and in advance is not in the 2026–27 syllabus.",
"Securities Premium can be used only for the purposes in Section 52(2).",
"Section 53 prohibits issue of shares at a discount; sweat equity is the exception.",
"Vendor's shares = amount payable in shares ÷ issue price, not face value.",
"Forfeiture: debit capital with the called-up amount; debit premium only if unpaid.",
"Reissue discount cannot exceed the amount forfeited on those shares.",
"Transfer to Capital Reserve only the profit on the shares actually reissued.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
