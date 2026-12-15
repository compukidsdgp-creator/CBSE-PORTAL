"""Class 12 Accountancy (055) — Chapter 1: Accounting for Partnership: Basic Concepts (NCERT, CBSE 2026–27 syllabus, Unit 1)."""


def _account(tid, title, heads, rows, w=540, part=176, step=24):
    """A ruled ledger account as an SVG. rows = [(left text, [left amounts], right text, [right amounts]), ...]; the last row is the total."""
    half = w / 2
    n = len(heads)
    col = (half - 8 - part) / n
    top, hh = 40, 26
    h = top + hh + step * len(rows) + 14
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{tid}">{title}</title>',
         f'<rect x="8" y="{top}" width="{w - 16}" height="{hh}" fill="#e8edf6"/>',
         '<g stroke="#1f2937" fill="none">',
         f'<path stroke-width="1.8" d="M8 {top} H{w - 8} M8 {top + hh} H{w - 8} M{half} {top} V{h - 10}"/>',
         '<path stroke-width="1" stroke="#9ca3af" d="'
         + " ".join(f"M{x0 + part + i * col:.1f} {top} V{h - 10}" for x0 in (8, half) for i in range(n)) + '"/>']
    yt = top + hh + step * (len(rows) - 1)
    for x0 in (8, half):
        a, b = x0 + part, x0 + part + n * col
        o.append(f'<path stroke-width="1.4" d="M{a:.1f} {yt + 2} H{b:.1f} M{a:.1f} {yt + step - 2} H{b:.1f} M{a:.1f} {yt + step + 1} H{b:.1f}"/>')
    o.append('</g><g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937">')
    o.append(f'<text x="8" y="26" font-weight="700">Dr.</text><text x="{w - 8}" y="26" text-anchor="end" font-weight="700">Cr.</text>')
    o.append(f'<text x="{half}" y="26" text-anchor="middle" font-weight="700" font-size="14">{title}</text>')
    for x0 in (8, half):
        o.append(f'<text x="{x0 + 6}" y="{top + 18}" font-weight="700">Particulars</text>')
        for i, t in enumerate(heads):
            o.append(f'<text x="{x0 + part + (i + .5) * col:.1f}" y="{top + 18}" text-anchor="middle" font-weight="700">{t}</text>')
    for r, (lt, la, rt, ra) in enumerate(rows):
        y = top + hh + step * r + 17
        for x0, t, am in ((8, lt, la), (half, rt, ra)):
            pad = 18 if t.startswith("  ") else 6
            if t:
                o.append(f'<text x="{x0 + pad}" y="{y}">{t.strip()}</text>')
            for i, v in enumerate(am):
                o.append(f'<text x="{x0 + part + (i + 1) * col - 6:.1f}" y="{y}" text-anchor="end">{v}</text>')
    o.append("</g></svg>")
    return "\n".join(o)


def _stairs():
    """Money drawn at the beginning of every month: how long each withdrawal stays outstanding up to 31 March."""
    months = ["April", "May", "June", "July", "Aug", "Sept", "Oct", "Nov", "Dec", "Jan", "Feb", "March"]
    x0, u, y0, st = 70, 27, 56, 19
    xe = x0 + 12 * u
    yb = y0 + 12 * st
    o = ['<svg viewBox="0 0 540 356" role="img" aria-labelledby="t-st" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-st">Months for which each monthly withdrawal is outstanding when drawn at the beginning of the month</title>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937">',
         '<text x="270" y="24" text-anchor="middle" font-size="14" font-weight="700">Equal amount drawn on the 1st of every month</text>',
         f'<text x="{x0 - 8}" y="46" text-anchor="end" font-weight="700">Drawn in</text>',
         f'<text x="{xe + 14}" y="46" font-weight="700">Months outstanding</text>']
    for i, m in enumerate(months):
        y = y0 + i * st
        fill = "#1a3a6b" if i in (0, 11) else "#8fa8cf"
        o.append(f'<text x="{x0 - 8}" y="{y + 12}" text-anchor="end">{m}</text>')
        o.append(f'<rect x="{x0 + i * u}" y="{y + 2}" width="{(12 - i) * u}" height="13" rx="2" fill="{fill}"/>')
        extra = " (first drawing)" if i == 0 else " (last drawing)" if i == 11 else ""
        wt = ' font-weight="700"' if extra else ""
        o.append(f'<text x="{xe + 14}" y="{y + 12}"{wt}>{12 - i}{extra}</text>')
    o.append(f'<path d="M{xe} {y0 - 4} V{yb + 8}" stroke="#b91c1c" stroke-width="2" stroke-dasharray="5 4"/>')
    o.append(f'<text x="{xe}" y="{yb + 24}" text-anchor="middle" fill="#b91c1c" font-weight="700">31 March (year end)</text>')
    o.append('<text x="270" y="342" text-anchor="middle" font-size="14" font-weight="700">Average period = (12 + 1) ÷ 2 = 6½ months</text></g></svg>')
    return "\n".join(o)


CHAPTER = {
"slug": "accounting-for-partnership-basic-concepts",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 1,
"title": "Accounting for Partnership: Basic Concepts",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Unit 1: Accounting for Partnership Firms",
"description": "CBSE Class 12 Accountancy Chapter 1 notes: partnership deed, rules when there is no deed, fixed and fluctuating capital accounts, Profit and Loss Appropriation Account, interest on capital and drawings, guarantee of profit and past adjustments — with formats, solved questions and common mistakes.",
"glance": """
<p>A partnership firm earns profit like any other business. What is new is how that profit is <b>shared</b>. This chapter shows how the partnership deed (or, without one, the Indian Partnership Act, 1932) decides each partner's interest, salary, commission and share of profit, and how these are recorded in the Profit and Loss Appropriation Account and the partners' capital accounts. Every later partnership chapter uses these accounts.</p>
<ul>
  <li>Rules that apply when there is <b>no partnership deed</b>.</li>
  <li><b>Profit and Loss Appropriation Account</b> with partners' capital or current accounts.</li>
  <li><b>Interest on drawings</b> by the average-period and product methods.</li>
  <li><b>Guarantee of profit</b>: who bears the deficiency, and in what ratio.</li>
  <li><b>Past adjustments</b>: the adjustment table and a single journal entry.</li>
</ul>
""",
"concepts": [
("Nature of partnership", """
<p>Section 4 of the Indian Partnership Act, 1932 describes partnership as a <b>relation between persons who have agreed to share the profits of a business carried on by all, or by any of them acting for all</b>. The persons are individually called <b>partners</b> and collectively a <b>firm</b>; the name they trade under is the <b>firm name</b>. Its features are:</p>
<ul>
  <li><b>Two or more persons.</b> The minimum is two. The Companies Act, 2013 (Section 464) lets the government fix a maximum of not more than 100; the number fixed is <b>50</b>.</li>
  <li><b>Agreement.</b> Partnership comes from a contract, oral or written, and not from birth or status.</li>
  <li><b>Business.</b> There must be a lawful business. Merely owning a property jointly is not partnership.</li>
  <li><b>Mutual agency.</b> Each partner is an <b>agent</b> of the firm, who binds the others by his acts, and a <b>principal</b>, who is bound by theirs. This is the real test of partnership.</li>
  <li><b>Sharing of profit.</b> The agreement must be to share profits; sharing losses is implied.</li>
  <li><b>Unlimited liability.</b> Partners are liable jointly and severally (individually) to outsiders, even out of their private property.</li>
</ul>
"""),
("Partnership deed", """
<p>The <b>partnership deed</b> is the written document that contains the terms of the partnership. The law does not insist on one, since the agreement may be oral, but a deed is preferred: it is proof of what was agreed, and it prevents and settles disputes. It usually states:</p>
<ul>
  <li>names and addresses of the firm and the partners, the nature of the business, and the date of commencement;</li>
  <li>capital to be contributed by each partner, and the accounting period;</li>
  <li><b>profit-sharing ratio</b>; interest on capital, drawings and loans; salary and commission;</li>
  <li>rights, duties and liabilities of partners, and operation of the bank account;</li>
  <li>rules for admission, retirement, death, dissolution and the settlement of disputes.</li>
</ul>
"""),
("When there is no deed, or the deed is silent", """
<p>On any matter the partners have not agreed, the Act decides. Learn these five rules thoroughly:</p>
<table style="margin-bottom:14px"><tr><th>Matter</th><th>Rule</th></tr>
<tr><td>Sharing of profits and losses</td><td><b>Equally</b>, whatever the capitals</td></tr>
<tr><td>Interest on capital</td><td><b>Not allowed</b></td></tr>
<tr><td>Interest on drawings</td><td><b>Not charged</b></td></tr>
<tr><td>Salary, commission or other remuneration</td><td><b>Not allowed</b>, however much work a partner does</td></tr>
<tr><td>Interest on a partner's loan to the firm</td><td><b>6% per annum</b></td></tr></table>
<p>Unless agreed otherwise, a partner must also hand over to the firm any profit he makes for himself from the firm's transactions, property, connections or name, or from a competing business.</p>
"""),
("Charge against profit and appropriation of profit", """
<p>This distinction decides where an item is written (Fig. 1).</p>
<ul>
  <li>A <b>charge</b> is an expense that must be met <b>whether or not there is a profit</b>. It is debited to the <b>Profit and Loss Account</b>. Examples: interest on a partner's loan, rent paid to a partner, a manager's salary or commission.</li>
  <li>An <b>appropriation</b> is a distribution <b>out of profit</b>, so it is made only if there is a profit. It is debited to the <b>Profit and Loss Appropriation Account</b>. Examples: interest on capital, partner's salary and commission, transfer to reserve, share of profit.</li>
</ul>
<p>The CBSE syllabus states that <b>interest on a partner's loan is a charge against profits</b>: here the partner is a lender to the firm, so he is paid even in a year of loss. The interest is credited to his <b>loan account</b>, not his capital account.</p>
"""),
("Capital accounts: fixed and fluctuating", """
<p>A separate capital account is kept for each partner, by one of two methods.</p>
<p><b>Fixed capital method</b> (Fig. 3): two accounts for each partner. The <b>Capital Account</b> records only capital introduced and capital permanently withdrawn, so its balance normally stays the same. Everything else (drawings, interest, salary, commission, share of profit) goes to the <b>Current Account</b>.</p>
<p><b>Fluctuating capital method</b> (Fig. 4): only one account, the Capital Account, in which every item is recorded. Use this method when a question does not mention which one to follow.</p>
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Fixed</th><th>Fluctuating</th></tr>
<tr><td>Number of accounts</td><td>Two: capital and current</td><td>One: capital</td></tr>
<tr><td>Interest, salary, drawings, profit</td><td>In the current account</td><td>In the capital account</td></tr>
<tr><td>Change in balance</td><td>Only when capital is introduced or permanently withdrawn</td><td>Changes from year to year</td></tr>
<tr><td>Nature of balance</td><td>Capital: always credit. Current: credit or debit</td><td>Normally credit, but may be debit</td></tr></table>
<p>In the balance sheet, a credit balance of a current account is shown on the liabilities side and a debit balance on the assets side.</p>
"""),
("Profit and Loss Appropriation Account", """
<p>This account is an extension of the Profit and Loss Account. It shows how the net profit is distributed among the partners (Fig. 2). The entries are:</p>
<table style="margin-bottom:14px"><tr><th>Item</th><th>Journal entry</th></tr>
<tr><td>Net profit</td><td>Profit and Loss A/c Dr.<br>&nbsp;&nbsp;To Profit and Loss Appropriation A/c</td></tr>
<tr><td>Interest on capital</td><td>(i) Interest on Capital A/c Dr.<br>&nbsp;&nbsp;To Partners' Capital/Current A/cs<br>(ii) Profit and Loss Appropriation A/c Dr.<br>&nbsp;&nbsp;To Interest on Capital A/c</td></tr>
<tr><td>Salary or commission</td><td>The same two steps, through Partner's Salary (or Commission) A/c</td></tr>
<tr><td>Interest on drawings</td><td>(i) Partners' Capital/Current A/cs Dr.<br>&nbsp;&nbsp;To Interest on Drawings A/c<br>(ii) Interest on Drawings A/c Dr.<br>&nbsp;&nbsp;To Profit and Loss Appropriation A/c</td></tr>
<tr><td>Share of profit</td><td>Profit and Loss Appropriation A/c Dr.<br>&nbsp;&nbsp;To Partners' Capital/Current A/cs</td></tr></table>
<p>Use current accounts when capitals are fixed. A net loss is debited to the Appropriation Account and shared by the partners in the profit-sharing ratio.</p>
<p><b>Commission</b> as a percentage of net profit can be worded in two ways:</p>
<p class="eq" style="white-space:normal">Before charging commission: Profit × Rate ÷ 100</p>
<p class="eq" style="white-space:normal">After charging commission: Profit × Rate ÷ (100 + Rate)</p>
"""),
("Interest on capital", """
<p>Interest on capital rewards a partner who has put in more capital than his share of profit reflects. It is allowed only if the deed provides for it. It is calculated on the <b>opening capital</b> for the full year, on additional capital from the date it was introduced, and on withdrawn capital only up to the date of withdrawal.</p>
<p>If only the closing capital is known, first find the opening capital (fluctuating method):</p>
<p class="eq" style="white-space:normal">Opening capital = Closing capital + Drawings and other debits<br>− Profit and other credits − Additional capital</p>
<p>How much is allowed depends on the profit available:</p>
<table style="margin-bottom:14px"><tr><th>Situation</th><th>Interest on capital allowed</th></tr>
<tr><td>Deed is silent</td><td>Nil</td></tr>
<tr><td>Net loss</td><td>Nil; the loss is shared in the profit-sharing ratio</td></tr>
<tr><td>Profit is enough</td><td>In full</td></tr>
<tr><td>Profit is less than the interest due</td><td>Only up to the profit, divided in the <b>ratio of interest due</b></td></tr>
<tr><td>Deed makes it a <b>charge</b></td><td>In full, even if this creates or increases a loss</td></tr></table>
<p>The same reasoning applies when interest, salary and commission together exceed the profit: the profit is divided in the ratio of each partner's <b>total appropriations due</b>, and nothing is left to share as profit.</p>
"""),
("Interest on drawings", """
<p><b>Drawings</b> are cash or goods taken by a partner for personal use. If the deed provides for it, interest is charged from the date of withdrawal to the end of the year. It is a loss to the partner and a gain to the firm.</p>
<p><b>1. Equal amounts at equal intervals.</b> Find the average period, which is half the sum of the months left after the first and the last drawing (Fig. 5):</p>
<p class="eq" style="white-space:normal">Interest = Total drawings × Rate/100 × Average period/12</p>
<table style="margin-bottom:14px"><tr><th>Drawn in each</th><th>At the beginning</th><th>In the middle</th><th>At the end</th></tr>
<tr><td>Month (12 drawings)</td><td>6½ months</td><td>6 months</td><td>5½ months</td></tr>
<tr><td>Quarter (4 drawings)</td><td>7½ months</td><td>6 months</td><td>4½ months</td></tr>
<tr><td>Half-year (2 drawings)</td><td>9 months</td><td>6 months</td><td>3 months</td></tr></table>
<p>These periods hold only when drawings are made through the full year. For six monthly drawings in the last six months, taken at the beginning of each month, the average is (6 + 1) ÷ 2 = 3½ months.</p>
<p><b>2. Unequal amounts or irregular dates: product method.</b> Multiply each drawing by the months left to the year end, and add the products:</p>
<p class="eq" style="white-space:normal">Interest = Total of products × Rate/100 × 1/12</p>
<p><b>3. Dates not given.</b> Assume that the money was drawn evenly through the year and charge interest for an average of <b>6 months</b>.</p>
"""),
("Guarantee of profit to a partner", """
<p>A partner may be promised a <b>minimum</b> share of profit. He gets his actual share or the guaranteed amount, <b>whichever is higher</b>. If his actual share is lower, the deficiency is made good by the partner or partners who gave the guarantee:</p>
<ol>
  <li>Divide the divisible profit in the profit-sharing ratio.</li>
  <li>Deficiency = Guaranteed amount − Actual share.</li>
  <li>Deduct the deficiency from the guaranteeing partners in the <b>agreed ratio</b>, or, if none is stated, in their own <b>profit-sharing ratio</b>. If only one partner gave the guarantee, he bears all of it.</li>
</ol>
<p>The guarantee can also run the other way: a partner may promise that he will earn a minimum fee or income for the firm. Any shortfall is then debited to him and credited to the Profit and Loss Appropriation Account.</p>
"""),
("Past adjustments", """
<p>Sometimes, after the accounts are closed, the firm finds that interest on capital or drawings or a salary was left out, or that a wrong rate or profit-sharing ratio was used. The closed accounts are not altered. The error is corrected in the next year, either through a <b>Profit and Loss Adjustment Account</b> or, more quickly, by <b>one adjusting entry</b> for the net effect:</p>
<ol>
  <li>Find what each partner <b>should have received</b>: interest, salary and the correct share of the profit that remains.</li>
  <li>Compare it with what he <b>actually received</b>.</li>
  <li>If he received too little (net short), <b>credit</b> him. If he received too much (net excess), <b>debit</b> him.</li>
  <li>The total debits must equal the total credits, because the firm's total profit has not changed.</li>
</ol>
<p class="eq" style="white-space:normal">Excess partner's Capital/Current A/c Dr.<br>&nbsp;&nbsp;&nbsp;&nbsp;To Short partner's Capital/Current A/c</p>
<p>Use current accounts if capitals are fixed. (Goodwill and a change in the profit-sharing ratio, also in Unit 1, are taken up with reconstitution of the firm in the next chapter.)</p>
"""),
],
"diagrams": [
("charge", "Charge or appropriation? Charges are met first, in the Profit and Loss Account; only the profit that remains can be appropriated among partners.", """
<svg viewBox="0 0 540 372" role="img" aria-labelledby="t-ch" xmlns="http://www.w3.org/2000/svg">
<title id="t-ch">Flowchart showing charges against profit followed by appropriations of profit</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="130" y="12" width="280" height="38" rx="8" fill="#eef2f9"/>
<rect x="36" y="80" width="468" height="78" rx="8" fill="#fdecea"/>
<rect x="130" y="188" width="280" height="38" rx="8" fill="#eef2f9"/>
<rect x="36" y="256" width="468" height="104" rx="8" fill="#e9f5f1"/>
</g>
<g stroke="#1f2937" stroke-width="2"><path d="M270 50 V70 M270 158 V178 M270 226 V246"/></g>
<g fill="#1f2937"><polygon points="270,80 264,69 276,69"/><polygon points="270,188 264,177 276,177"/><polygon points="270,256 264,245 276,245"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="270" y="36" font-weight="700" font-size="14">Profit before these items</text>
<text x="270" y="101" font-weight="700" font-size="14" fill="#b42318">CHARGE: debit Profit and Loss A/c</text>
<text x="270" y="123">Interest on partner's loan, rent to a partner, manager's commission</text>
<text x="270" y="145">Must be met even if the firm makes a loss</text>
<text x="270" y="212" font-weight="700" font-size="14">Net profit of the firm</text>
<text x="270" y="277" font-weight="700" font-size="14" fill="#176152">APPROPRIATION: debit P&amp;L Appropriation A/c</text>
<text x="270" y="300">Interest on capital, partner's salary and commission, reserve</text>
<text x="270" y="323">Then: balance shared in the profit-sharing ratio</text>
<text x="270" y="346">Made only if there is a profit</text>
</g>
</svg>
"""),
("pl-appropriation", "Format of the Profit and Loss Appropriation Account (for the year ended 31 March) for partners A and B. Interest on drawings is a gain to the firm, so it is on the credit side.",
 _account("t-pl", "Profit and Loss Appropriation Account", ["₹"], [
  ("To Interest on Capital:", [], "By Profit and Loss A/c", ["xxx"]),
  ("  A", ["xxx"], "  (net profit)", []),
  ("  B", ["xxx"], "By Interest on Drawings:", []),
  ("To Partner's Salary (A)", ["xxx"], "  A", ["xxx"]),
  ("To Partner's Commission (B)", ["xxx"], "  B", ["xxx"]),
  ("To General Reserve", ["xxx"], "", []),
  ("To Profit transferred to", [], "", []),
  ("  Capital/Current A/cs:", [], "", []),
  ("  A", ["xxx"], "", []),
  ("  B", ["xxx"], "", []),
  ("", ["xxx"], "", ["xxx"])], part=196)),
("current-account", "Fixed capital method: Partners' Current Accounts in columnar form. The Capital Accounts, kept separately, record only capital introduced or permanently withdrawn. (* Opening balance: credit for A, debit for B in this example. ** Only one of the two appears: loss on the debit side or profit on the credit side.)",
 _account("t-cu", "Partners' Current Accounts", ["A", "B"], [
  ("To Balance b/d *", ["", "xxx"], "By Balance b/d *", ["xxx", ""]),
  ("To Drawings A/c", ["xxx", "xxx"], "By Interest on Capital", ["xxx", "xxx"]),
  ("To Interest on Drawings", ["xxx", "xxx"], "By Partner's Salary", ["xxx", ""]),
  ("To P&amp;L App. A/c (loss) **", ["xxx", "xxx"], "By Partner's Commission", ["", "xxx"]),
  ("To Balance c/d", ["xxx", "xxx"], "By P&amp;L App. A/c (profit) **", ["xxx", "xxx"]),
  ("", ["xxx", "xxx"], "", ["xxx", "xxx"])])),
("capital-account", "Fluctuating capital method: one Capital Account for each partner records every item. (** Only one of the two appears: loss on the debit side or profit on the credit side.)",
 _account("t-ca", "Partners' Capital Accounts", ["A", "B"], [
  ("To Drawings A/c", ["xxx", "xxx"], "By Balance b/d", ["xxx", "xxx"]),
  ("To Interest on Drawings", ["xxx", "xxx"], "By Bank A/c", ["xxx", ""]),
  ("To P&amp;L App. A/c (loss) **", ["xxx", "xxx"], "  (additional capital)", []),
  ("To Balance c/d", ["xxx", "xxx"], "By Interest on Capital", ["xxx", "xxx"]),
  ("", [], "By Partner's Salary", ["xxx", ""]),
  ("", [], "By Partner's Commission", ["", "xxx"]),
  ("", [], "By P&amp;L App. A/c (profit) **", ["xxx", "xxx"]),
  ("", ["xxx", "xxx"], "", ["xxx", "xxx"])])),
("drawings-period", "Why the average period is 6½ months when money is drawn at the beginning of every month: the first drawing is outstanding for 12 months and the last for 1 month.", _stairs()),
],
"formulas": [
("Interest on capital", "Capital × Rate/100 × Months/12", "₹3,00,000 at 8% for 12 months = ₹24,000"),
("Interest on drawings (average period)", "Total drawings × Rate/100 × Average period/12", "₹60,000 × 6% × 6½/12 = ₹1,950"),
("Average period", "(Months left after first drawing + after last) ÷ 2", "Start of each quarter: (12 + 3) ÷ 2 = 7½"),
("Interest on drawings (product)", "Total of products × Rate/100 × 1/12", "₹3,26,000 × 12% × 1/12 = ₹3,260"),
("Opening capital", "Closing capital + Debits − Credits", "4,00,000 + 40,000 − 60,000 = ₹3,80,000"),
("Commission before charging it", "Profit × Rate/100", "₹2,20,000 × 10/100 = ₹22,000"),
("Commission after charging it", "Profit × Rate/(100 + Rate)", "₹2,20,000 × 10/110 = ₹20,000"),
("Deficiency under guarantee", "Guaranteed amount − Actual share", "₹40,000 − ₹30,000 = ₹10,000"),
("Interest on partner's loan, no deed", "Loan × 6/100 × Months/12", "₹1,00,000 × 6% × 9/12 = ₹4,500"),
("Profit-sharing ratio, no deed", "Equal", "Two partners: 1 : 1"),
],
"worked": [
("Kiran, a partner, withdrew ₹6,000 at the beginning of each quarter during the year ended 31 March 2026. Interest on drawings is charged at 10% p.a. The interest is: (A) ₹900 (B) ₹1,200 (C) ₹1,500 (D) ₹2,400 (1 mark)", """
<ol>
<li>Total drawings = 6,000 × 4 = ₹24,000.</li>
<li>Average period = (12 + 3) ÷ 2 = 7½ months.</li>
<li>Interest = 24,000 × 10/100 × 7.5/12 = ₹1,500.</li>
</ol>
<p class="ans"><b>(C) ₹1,500</b></p>
"""),
("Asha and Bimal are partners with capitals of ₹5,00,000 and ₹3,00,000. They have no partnership deed. Asha lent the firm ₹2,00,000 on 1 October 2025. The profit for the year ended 31 March 2026, before interest on the loan, was ₹90,000. Asha claims interest on capital at 8%, interest on the loan at 12% p.a., and profit in the ratio of capitals. Bimal claims a salary of ₹5,000 per month. Settle the claims and find each partner's share of profit. (3 marks)", """
<p>As there is no deed, the Indian Partnership Act, 1932 applies:</p>
<ul>
<li>Interest on capital: <b>not allowed</b>.</li>
<li>Bimal's salary: <b>not allowed</b>.</li>
<li>Interest on loan: allowed at <b>6% p.a.</b>, not 12%: 2,00,000 × 6/100 × 6/12 = ₹6,000. It is a charge against profit.</li>
<li>Profit: shared <b>equally</b>, not in the capital ratio.</li>
</ul>
<p>Divisible profit = 90,000 − 6,000 = ₹84,000.</p>
<p class="ans">Share of profit: <b>Asha ₹42,000; Bimal ₹42,000</b>. Asha also gets ₹6,000 as interest on her loan.</p>
"""),
("Harish withdrew ₹12,000 on 1 June 2025, ₹18,000 on 31 August 2025, ₹15,000 on 1 December 2025 and ₹10,000 on 31 January 2026. The books close on 31 March each year and interest on drawings is charged at 12% p.a. Calculate the interest by the product method. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Date</th><th>Amount (₹)</th><th>Months to 31 March 2026</th><th>Product (₹)</th></tr>
<tr><td>1 June 2025</td><td>12,000</td><td>10</td><td>1,20,000</td></tr>
<tr><td>31 August 2025</td><td>18,000</td><td>7</td><td>1,26,000</td></tr>
<tr><td>1 December 2025</td><td>15,000</td><td>4</td><td>60,000</td></tr>
<tr><td>31 January 2026</td><td>10,000</td><td>2</td><td>20,000</td></tr>
<tr><td><b>Total</b></td><td><b>55,000</b></td><td></td><td><b>3,26,000</b></td></tr></table>
<p>Interest = 3,26,000 × 12/100 × 1/12</p>
<p class="ans"><b>Interest on drawings = ₹3,260</b></p>
"""),
("X and Y share profits in the ratio 2 : 1. Their capitals are ₹3,00,000 and ₹2,00,000. The deed allows interest on capital at 10% p.a. Show the distribution if the year's result is (i) a profit of ₹80,000, (ii) a profit of ₹35,000, (iii) a loss of ₹15,000, and (iv) a profit of ₹35,000 where interest on capital is a charge. (4 marks)", """
<p>Interest due: X = 3,00,000 × 10% = ₹30,000; Y = 2,00,000 × 10% = ₹20,000; total ₹50,000.</p>
<p><b>(i) Profit ₹80,000:</b> enough, so interest is allowed in full. The remaining ₹30,000 is shared 2 : 1: X ₹20,000, Y ₹10,000.</p>
<p><b>(ii) Profit ₹35,000:</b> less than ₹50,000, so the whole profit is given as interest in the ratio of interest due, 30,000 : 20,000 = 3 : 2. X gets ₹21,000 and Y ₹14,000. No profit is left to share.</p>
<p><b>(iii) Loss ₹15,000:</b> no interest is allowed. The loss is shared 2 : 1: X ₹10,000, Y ₹5,000.</p>
<p><b>(iv) Interest is a charge:</b> it is allowed in full. Loss = 50,000 − 35,000 = ₹15,000, shared 2 : 1: X ₹10,000, Y ₹5,000.</p>
<p class="ans">Net amount received: (i) X ₹50,000, Y ₹30,000; (ii) X ₹21,000, Y ₹14,000; (iii) X bears ₹10,000, Y bears ₹5,000; (iv) X 30,000 − 10,000 = ₹20,000, Y 20,000 − 5,000 = ₹15,000.</p>
"""),
("Meera's capital account (fluctuating) showed a balance of ₹4,00,000 on 31 March 2026, after crediting her share of profit of ₹60,000 and debiting her drawings of ₹40,000 for the year. She had introduced additional capital of ₹50,000 on 1 October 2025. Calculate interest on her capital at 8% p.a. for the year. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Opening capital on 1 April 2025</th><th>₹</th></tr>
<tr><td>Closing capital</td><td>4,00,000</td></tr>
<tr><td>Add: drawings</td><td>40,000</td></tr>
<tr><td>Less: share of profit</td><td>(60,000)</td></tr>
<tr><td>Less: additional capital</td><td>(50,000)</td></tr>
<tr><td><b>Opening capital</b></td><td><b>3,30,000</b></td></tr></table>
<p>On opening capital: 3,30,000 × 8/100 = ₹26,400<br>On additional capital: 50,000 × 8/100 × 6/12 = ₹2,000</p>
<p class="ans"><b>Interest on capital = 26,400 + 2,000 = ₹28,400</b></p>
"""),
("A, B and C share profits in the ratio 3 : 2 : 1. C is guaranteed a minimum profit of ₹40,000 a year. The profit for the year ended 31 March 2026 was ₹1,80,000. Show the distribution of profit if the deficiency is borne (i) by A and B in their profit-sharing ratio, and (ii) by A alone. Pass the entry to distribute the profit in case (i). (4 marks)", """
<p>Shares before guarantee (3 : 2 : 1): A ₹90,000, B ₹60,000, C ₹30,000.<br>Deficiency of C = 40,000 − 30,000 = ₹10,000.</p>
<table style="margin-bottom:14px"><tr><th></th><th>A (₹)</th><th>B (₹)</th><th>C (₹)</th></tr>
<tr><td>Share of profit</td><td>90,000</td><td>60,000</td><td>30,000</td></tr>
<tr><td>(i) Deficiency shared 3 : 2</td><td>(6,000)</td><td>(4,000)</td><td>10,000</td></tr>
<tr><td><b>Final share (i)</b></td><td><b>84,000</b></td><td><b>56,000</b></td><td><b>40,000</b></td></tr>
<tr><td>(ii) Deficiency borne by A</td><td>(10,000)</td><td>0</td><td>10,000</td></tr>
<tr><td><b>Final share (ii)</b></td><td><b>80,000</b></td><td><b>60,000</b></td><td><b>40,000</b></td></tr></table>
<p class="ans"><b>Entry for (i):</b><br>Profit and Loss Appropriation A/c Dr. 1,80,000<br>&nbsp;&nbsp;To A's Capital A/c 84,000<br>&nbsp;&nbsp;To B's Capital A/c 56,000<br>&nbsp;&nbsp;To C's Capital A/c 40,000<br>(Being profit distributed after meeting C's guaranteed share)</p>
"""),
("P, Q and R are partners with fixed capitals of ₹4,00,000, ₹3,00,000 and ₹2,00,000. The profit of ₹1,80,000 for the year ended 31 March 2025 was divided equally. The deed provided for interest on capital at 5% p.a., a salary of ₹15,000 a year to R, and a profit-sharing ratio of 3 : 2 : 1. Pass the adjusting entry on 1 April 2025, showing your working. (4 marks)", """
<p>Interest on capital: P ₹20,000, Q ₹15,000, R ₹10,000 (total ₹45,000).<br>Profit left to share = 1,80,000 − 45,000 − 15,000 = ₹1,20,000, shared 3 : 2 : 1.</p>
<table style="margin-bottom:14px"><tr><th>Adjustment table</th><th>P (₹)</th><th>Q (₹)</th><th>R (₹)</th><th>Total (₹)</th></tr>
<tr><td>Interest on capital</td><td>20,000</td><td>15,000</td><td>10,000</td><td>45,000</td></tr>
<tr><td>Salary</td><td>0</td><td>0</td><td>15,000</td><td>15,000</td></tr>
<tr><td>Share of profit (3 : 2 : 1)</td><td>60,000</td><td>40,000</td><td>20,000</td><td>1,20,000</td></tr>
<tr><td><b>Should have received (Cr.)</b></td><td>80,000</td><td>55,000</td><td>45,000</td><td>1,80,000</td></tr>
<tr><td><b>Already received (Dr.)</b></td><td>60,000</td><td>60,000</td><td>60,000</td><td>1,80,000</td></tr>
<tr><td><b>Net effect</b></td><td>20,000 Cr.</td><td>5,000 Dr.</td><td>15,000 Dr.</td><td>Nil</td></tr></table>
<p class="ans"><b>Adjusting entry (1 April 2025):</b><br>Q's Current A/c Dr. 5,000<br>R's Current A/c Dr. 15,000<br>&nbsp;&nbsp;To P's Current A/c 20,000<br>(Being wrong distribution of last year's profit corrected)<br>Current accounts are used because the capitals are fixed.</p>
"""),
("Anil and Beena share profits 3 : 2. On 1 April 2025 their fixed capitals were ₹6,00,000 and ₹4,00,000, and their current accounts showed Anil ₹10,000 (Cr.) and Beena ₹5,000 (Dr.). The deed provides for interest on capital and on drawings at 6% p.a., a salary of ₹4,000 per month to Beena, and a transfer of ₹20,000 to General Reserve. Anil withdrew ₹5,000 at the beginning of every month; Beena withdrew ₹40,000 during the year. On 1 July 2025 Anil lent the firm ₹1,00,000; the deed is silent on interest on loans. The profit for the year ended 31 March 2026, before interest on the loan, was ₹2,79,350. Prepare the Profit and Loss Appropriation Account and the Partners' Current Accounts. (6 marks)", """
<p><b>Working notes</b></p>
<ol>
<li>Interest on Anil's loan (a charge, 6% p.a.) = 1,00,000 × 6/100 × 9/12 = ₹4,500. Net profit = 2,79,350 − 4,500 = <b>₹2,74,850</b>.</li>
<li>Interest on capital: Anil ₹36,000; Beena ₹24,000. Beena's salary = 4,000 × 12 = ₹48,000.</li>
<li>Interest on drawings: Anil = 60,000 × 6/100 × 6.5/12 = ₹1,950. Beena (dates not given, so 6 months) = 40,000 × 6/100 × 6/12 = ₹1,200.</li>
</ol>
<table style="margin-bottom:14px"><tr><th colspan="4">Profit and Loss Appropriation Account for the year ended 31 March 2026</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Interest on Capital:<br>Anil 36,000<br>Beena 24,000</td><td>60,000</td><td>By Profit and Loss A/c (net profit)</td><td>2,74,850</td></tr>
<tr><td>To Beena's Salary</td><td>48,000</td><td>By Interest on Drawings:<br>Anil 1,950<br>Beena 1,200</td><td>3,150</td></tr>
<tr><td>To General Reserve</td><td>20,000</td><td></td><td></td></tr>
<tr><td>To Profit transferred to Current A/cs:<br>Anil (3/5) 90,000<br>Beena (2/5) 60,000</td><td>1,50,000</td><td></td><td></td></tr>
<tr><td></td><td><b>2,78,000</b></td><td></td><td><b>2,78,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="6">Partners' Current Accounts</th></tr>
<tr><th>Dr. Particulars</th><th>Anil (₹)</th><th>Beena (₹)</th><th>Cr. Particulars</th><th>Anil (₹)</th><th>Beena (₹)</th></tr>
<tr><td>To Balance b/d</td><td></td><td>5,000</td><td>By Balance b/d</td><td>10,000</td><td></td></tr>
<tr><td>To Drawings A/c</td><td>60,000</td><td>40,000</td><td>By Interest on Capital A/c</td><td>36,000</td><td>24,000</td></tr>
<tr><td>To Interest on Drawings A/c</td><td>1,950</td><td>1,200</td><td>By Partner's Salary A/c</td><td></td><td>48,000</td></tr>
<tr><td>To Balance c/d</td><td>74,050</td><td>85,800</td><td>By Profit and Loss Appropriation A/c</td><td>90,000</td><td>60,000</td></tr>
<tr><td></td><td><b>1,36,000</b></td><td><b>1,32,000</b></td><td></td><td><b>1,36,000</b></td><td><b>1,32,000</b></td></tr></table>
<p class="ans"><b>Share of profit: Anil ₹90,000, Beena ₹60,000. Closing current accounts: Anil ₹74,050 (Cr.), Beena ₹85,800 (Cr.).</b> The loan interest of ₹4,500 is credited to Anil's Loan A/c, not to his Current A/c.</p>
"""),
],
"mistakes": [
("Loan interest as an appropriation", "Interest on partner's loan on the debit side of the Profit and Loss Appropriation Account.", "It is a charge: debit the Profit and Loss Account and credit the partner's Loan Account. If the profit given is before this interest, deduct it first."),
("Sharing in the capital ratio when there is no deed", "Capitals are 5 : 3, so profit is divided 5 : 3.", "Without an agreement, profits and losses are shared equally, whatever the capitals."),
("Short profit divided in the wrong ratio", "Dividing insufficient profit in the profit-sharing ratio as interest on capital.", "Divide it in the ratio of interest due to the partners."),
("Interest on closing capital", "Calculating interest on the closing balance of the capital account.", "Work back to the opening capital first; treat additional capital separately, from its date."),
("Wrong average period", "Using 6 months for every drawing pattern.", "Monthly: 6½ (beginning), 6 (middle), 5½ (end). Quarterly: 7½, 6, 4½. Use 6 months when dates are not given."),
("Adjusting entry reversed", "Debiting the partner who had received too little.", "Received too little: credit him. Received too much: debit him. Total debits must equal total credits."),
("Wrong account under fixed capitals", "Posting interest, salary or an adjusting entry to the Capital Accounts.", "When capitals are fixed, these items go to the Current Accounts."),
],
"revision": [
"Partnership is defined in Section 4 of the Indian Partnership Act, 1932; minimum 2 partners, maximum 50.",
"Mutual agency: every partner is both an agent and a principal of the firm.",
"The partnership agreement may be oral or written; a written deed is preferred as proof.",
"No deed: equal sharing, no interest on capital, no interest on drawings, no salary, 6% p.a. on a partner's loan.",
"Interest on a partner's loan is a charge: it is paid even if there is a loss, and goes to the Loan Account.",
"Interest on capital, partner's salary and partner's commission are appropriations: only out of profit.",
"Fixed capital method: Capital Account and Current Account. Fluctuating method: Capital Account only.",
"If the method is not mentioned, use fluctuating capitals.",
"A debit balance in a current account is shown on the assets side of the balance sheet.",
"Interest on drawings is credited to the Profit and Loss Appropriation Account and debited to the partner.",
"Monthly drawings: 6½, 6, 5½ months. Quarterly drawings: 7½, 6, 4½ months (beginning, middle, end).",
"Unequal drawings: product method. Dates not given: 6 months.",
"Profit less than interest on capital: distribute the profit in the ratio of interest due.",
"Commission after charging such commission = Profit × Rate ÷ (100 + Rate).",
"Guarantee: the partner gets his actual share or the minimum, whichever is higher; the guarantors bear the deficiency.",
"Past adjustment: received too much, debit; received too little, credit.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
