"""Class 12 Accountancy (055) — Chapter 3: Reconstitution: Retirement and Death of a Partner (NCERT, CBSE 2026–27 syllabus, Unit 1)."""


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


CHAPTER = {
"slug": "reconstitution-retirement-and-death-of-a-partner",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 3,
"title": "Reconstitution: Retirement and Death of a Partner",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Unit 1: Accounting for Partnership Firms",
"description": "CBSE Class 12 Accountancy Chapter 3 notes: retirement and death of a partner — new and gaining ratio, goodwill, revaluation, reserves, retiring partner's loan account, adjustment of capitals, profit up to the date of death and the executor's account, with formats and solved questions.",
"glance": """
<p>When a partner retires or dies, the old agreement ends but the firm usually continues with the remaining partners. This chapter answers two questions: <b>how much is due</b> to the outgoing partner, and <b>how is it paid</b>? To find the amount due, his capital is adjusted for goodwill, revaluation, reserves and profit up to the date he leaves. It is then settled in cash, through a loan account, or through the executor's account.</p>
<ul>
  <li><b>Gaining ratio</b> = new share − old share.</li>
  <li><b>Goodwill</b>: debit the gaining partners, credit the outgoing partner.</li>
  <li><b>Revaluation Account, capital accounts and the new balance sheet</b> (6 marks).</li>
  <li><b>Share of profit up to the date of death</b>, on the basis of time or sales.</li>
  <li><b>Retiring partner's loan account</b> and <b>executor's account</b> with instalments and interest.</li>
</ul>
""",
"concepts": [
("What happens when a partner leaves", """
<p>Retirement and death are both a <b>reconstitution</b> of the firm: the old agreement ends and the remaining partners carry on under a new one. A partner may retire with the consent of all the partners, under a term of the deed, or, where the partnership is at will, by giving written notice to all the other partners. Retirement is usually planned for the end of an accounting year. Death can happen on any day, so profit for part of a year must also be worked out.</p>
<p>The accounting work is the same in both cases (Fig. 1): find the new and gaining ratios, adjust goodwill, revalue assets and liabilities, distribute accumulated profits and losses, find the amount due, settle it, and adjust the remaining partners' capitals if they so agree.</p>
<p>The amount due to the outgoing partner is found in his capital account:</p>
<table style="margin-bottom:14px"><tr><th>Add (credit)</th><th>Deduct (debit)</th></tr>
<tr><td>Balance of capital (and credit balance of current account)</td><td>Debit balance of current account</td></tr>
<tr><td>Share of goodwill</td><td>Share of existing goodwill written off</td></tr>
<tr><td>Share of reserves and accumulated profits</td><td>Share of accumulated losses</td></tr>
<tr><td>Share of gain on revaluation</td><td>Share of loss on revaluation</td></tr>
<tr><td>Share of profit up to the date of leaving</td><td>Share of loss up to the date of leaving</td></tr>
<tr><td>Interest on capital and salary due, if the deed allows</td><td>Drawings and interest on drawings</td></tr></table>
<p>If capitals are fixed, the adjustments for goodwill, reserves and revaluation are made in the <b>current accounts</b>. The outgoing partner's current account balance is then transferred to his capital account to find the total due.</p>
"""),
("New profit-sharing ratio", """
<p>The outgoing partner's share passes to the continuing partners, so each one's share becomes:</p>
<p class="eq" style="white-space:normal">New share = Old share + Share acquired from the outgoing partner</p>
<ul>
  <li><b>Nothing is said.</b> The continuing partners keep sharing in their old ratio. If A, B and C share 3 : 2 : 1 and B retires, A and C share 3 : 1. Just strike out the retiring partner's share.</li>
  <li><b>The share is taken in a given ratio.</b> If C (1/6) retires and A and B take his share equally, each gets 1/12. A = 3/6 + 1/12 = 7/12 and B = 2/6 + 1/12 = 5/12, so the new ratio is 7 : 5.</li>
  <li><b>One partner takes the whole share.</b> Add it to that partner's share only.</li>
  <li><b>The new ratio is given.</b> Use it, and calculate the gaining ratio from it.</li>
</ul>
"""),
("Gaining ratio", """
<p>The <b>gaining ratio</b> is the ratio in which the continuing partners acquire the outgoing partner's share.</p>
<p class="eq" style="white-space:normal">Gain = New share − Old share</p>
<p>If nothing is said, the gaining ratio is the same as the old ratio of the continuing partners. If the new ratio is given, it must be calculated. The total gain must equal the outgoing partner's share, which is a useful check.</p>
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Sacrificing ratio</th><th>Gaining ratio</th></tr>
<tr><td>Meaning</td><td>Ratio in which old partners give up a share</td><td>Ratio in which continuing partners acquire a share</td></tr>
<tr><td>Formula</td><td>Old share − New share</td><td>New share − Old share</td></tr>
<tr><td>Usual occasion</td><td>Admission of a partner</td><td>Retirement or death</td></tr>
<tr><td>Purpose</td><td>To share the new partner's goodwill</td><td>To share the burden of the outgoing partner's goodwill</td></tr></table>
"""),
("Treatment of goodwill", """
<p>The outgoing partner helped to build the firm's goodwill, but the future profits from it will go to the others. Those who gain his share must therefore compensate him.</p>
<p><b>Step 1: write off goodwill already in the books.</b> Goodwill appearing in the old balance sheet is debited to <b>all</b> partners, including the outgoing one, in the <b>old ratio</b>:</p>
<p class="eq" style="white-space:normal">All Partners' Capital A/cs Dr. (old ratio)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Goodwill A/c</p>
<p><b>Step 2: adjust the outgoing partner's share of the current value.</b> Under AS 26, goodwill is recorded in the books only when money or money's worth has been paid for it. Goodwill valued at retirement is self-generated, so no Goodwill Account is raised; the adjustment is made through the capital accounts:</p>
<p class="eq" style="white-space:normal">Gaining Partners' Capital A/cs Dr. (gaining ratio)<br>&nbsp;&nbsp;&nbsp;&nbsp;To Outgoing Partner's Capital A/c (his share of goodwill)</p>
<p>If the new ratio makes a continuing partner sacrifice as well, he too is <b>credited</b> for his sacrifice, along with the outgoing partner.</p>
<p><b>Hidden goodwill.</b> Sometimes the firm agrees to pay a retiring partner a lump sum that is more than his capital after all other adjustments. The excess is his share of goodwill, even if the word is not used in the question:</p>
<p class="eq" style="white-space:normal">Hidden goodwill share = Amount agreed − Adjusted capital</p>
"""),
("Revaluation of assets and reassessment of liabilities", """
<p>Values in the books may be out of date on the day the partner leaves. Any gain or loss arose while he was a partner, so it belongs to <b>all</b> partners in the <b>old ratio</b>. It is found in the <b>Revaluation Account</b> (Fig. 2):</p>
<table style="margin-bottom:14px"><tr><th>Change</th><th>Journal entry</th></tr>
<tr><td>Increase in an asset, or an unrecorded asset</td><td>Asset A/c Dr.<br>&nbsp;&nbsp;To Revaluation A/c</td></tr>
<tr><td>Decrease in an asset</td><td>Revaluation A/c Dr.<br>&nbsp;&nbsp;To Asset A/c</td></tr>
<tr><td>Increase in a liability, or an unrecorded liability</td><td>Revaluation A/c Dr.<br>&nbsp;&nbsp;To Liability A/c</td></tr>
<tr><td>Decrease in a liability</td><td>Liability A/c Dr.<br>&nbsp;&nbsp;To Revaluation A/c</td></tr>
<tr><td>Gain on revaluation</td><td>Revaluation A/c Dr.<br>&nbsp;&nbsp;To All Partners' Capital A/cs (old ratio)</td></tr>
<tr><td>Loss on revaluation</td><td>All Partners' Capital A/cs Dr. (old ratio)<br>&nbsp;&nbsp;To Revaluation A/c</td></tr></table>
<p>The new balance sheet shows the <b>revised</b> values.</p>
"""),
("Reserves and accumulated profits or losses", """
<p>These were earned or suffered before the partner left, so they are shared by <b>all</b> partners in the <b>old ratio</b>.</p>
<ul>
  <li><b>Credit the partners</b> with General Reserve and the credit balance of the Profit and Loss Account.</li>
  <li><b>Debit the partners</b> with the debit balance of the Profit and Loss Account and deferred revenue expenditure such as Advertisement Suspense.</li>
  <li><b>Workmen Compensation Reserve:</b> keep aside the amount of any claim as a liability and distribute only the surplus. If the claim is more than the reserve, debit the shortfall to the Revaluation Account.</li>
  <li><b>Investment Fluctuation Reserve:</b> first meet any fall in the market value of investments and distribute the rest.</li>
</ul>
<p>Provisions, such as the provision for doubtful debts, and Employees' Provident Fund are not distributed: they are not accumulated profits.</p>
"""),
("Paying the retiring partner", """
<p>The balance of the retiring partner's capital account is settled as the partners agree:</p>
<table style="margin-bottom:14px"><tr><th>Method</th><th>Journal entry</th></tr>
<tr><td>Paid in full</td><td>Retiring Partner's Capital A/c Dr.<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>Whole amount treated as a loan</td><td>Retiring Partner's Capital A/c Dr.<br>&nbsp;&nbsp;To Retiring Partner's Loan A/c</td></tr>
<tr><td>Part paid, rest as a loan</td><td>Retiring Partner's Capital A/c Dr.<br>&nbsp;&nbsp;To Bank A/c<br>&nbsp;&nbsp;To Retiring Partner's Loan A/c</td></tr></table>
<p>The loan is a liability of the firm and is usually repaid in instalments with interest. Each instalment is first used to pay the interest due. The entries every year are:</p>
<p class="eq" style="white-space:normal">Interest A/c Dr. &nbsp;To Retiring Partner's Loan A/c<br>Retiring Partner's Loan A/c Dr. &nbsp;To Bank A/c (instalment + interest)</p>
<p>In a question on "equal instalments plus interest", the principal repaid is the same each time, and interest falls because it is charged only on the <b>unpaid balance</b>.</p>
<p><b>If the deed is silent</b>, Section 37 of the Indian Partnership Act, 1932 applies until the account is settled. The outgoing partner, or his estate, may choose either <b>interest at 6% p.a.</b> on the amount due or the <b>share of profit earned by using his share of the firm's property</b>.</p>
"""),
("Adjustment of the continuing partners' capitals", """
<p>The continuing partners may agree to keep their capitals in the new profit-sharing ratio. First complete all other adjustments to their capital accounts. Then find the new total capital:</p>
<ul>
  <li><b>Total capital of the new firm is given.</b> Divide it in the new ratio.</li>
  <li><b>Total is not given.</b> Add the adjusted capitals of the continuing partners and divide this total in the new ratio.</li>
  <li><b>The retiring partner is paid with cash brought in by the continuing partners.</b> New total capital = adjusted capitals of the continuing partners + shortage of cash, where</li>
</ul>
<p class="eq" style="white-space:normal">Shortage of cash = Amount to be paid + Minimum bank balance required − Bank balance available</p>
<p>Compare each partner's new capital with his adjusted capital. A <b>shortage</b> is brought in (Bank A/c Dr., To Partner's Capital A/c) and a <b>surplus</b> is withdrawn (Partner's Capital A/c Dr., To Bank A/c). If the question says so, use current accounts in place of the Bank Account.</p>
"""),
("Death of a partner: share of profit up to the date of death", """
<p>On death, the amount due is payable to the deceased partner's <b>executors</b> (legal representatives). Goodwill, revaluation and reserves are treated exactly as on retirement. The extra item is his share of profit from the last balance sheet date to the date of death. As the accounts are not closed on that day, the profit is <b>estimated</b>:</p>
<p><b>Time basis</b> (profit assumed to be earned evenly through the year):</p>
<p class="eq" style="white-space:normal">Last year's (or average) profit × Months up to death/12 × His share</p>
<p><b>Sales (turnover) basis</b>:</p>
<p class="eq" style="white-space:normal">Sales up to death × (Last year's profit ÷ Last year's sales) × His share</p>
<p>Because the profit is only an estimate, it is recorded through the <b>Profit and Loss Suspense Account</b>:</p>
<p class="eq" style="white-space:normal">Profit and Loss Suspense A/c Dr.<br>&nbsp;&nbsp;&nbsp;&nbsp;To Deceased Partner's Capital A/c</p>
<p>The entry is reversed for an estimated loss. Use the deceased partner's <b>old</b> share, and count the months carefully: from 1 April to 30 June is 3 months, and to 31 August, 5 months. If the date falls within a month, work in days out of 365.</p>
"""),
("Deceased partner's capital account and executor's account", """
<p>All the items due are entered in the <b>Deceased Partner's Capital Account</b> (Fig. 4). Interest on capital and salary are given only up to the date of death, and drawings are debited. The balance is transferred:</p>
<p class="eq" style="white-space:normal">Deceased Partner's Capital A/c Dr.<br>&nbsp;&nbsp;&nbsp;&nbsp;To Deceased Partner's Executor's A/c</p>
<p>The <b>Executor's Account</b> (Fig. 5) then works like a retiring partner's loan account: payments are debited, interest is credited, and any unpaid balance is shown as a liability in the balance sheet.</p>
<p><b>When the instalment date is not the closing date,</b> interest accrued up to 31 March must still be credited, though it is not yet paid. It is included in the closing balance and paid with the next instalment. Suppose the partner died on 30 September and instalments fall due every 30 September. In each year, interest is then credited in two parts: 1 April to 30 September on the opening principal, and 1 October to 31 March on the principal left after the instalment.</p>
"""),
],
"diagrams": [
("amount-due", "From capital to settlement. Goodwill is borne by the gaining partners only; revaluation and reserves are shared by all partners in the old ratio.", """
<svg viewBox="0 0 540 430" role="img" aria-labelledby="t-fl" xmlns="http://www.w3.org/2000/svg">
<title id="t-fl">Flowchart from the outgoing partner's capital balance to the amount due and its settlement</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="120" y="12" width="300" height="38" rx="8" fill="#eef2f9"/>
<rect x="10" y="88" width="164" height="108" rx="8" fill="#fff6dc"/>
<rect x="188" y="88" width="164" height="108" rx="8" fill="#e9f5f1"/>
<rect x="366" y="88" width="164" height="108" rx="8" fill="#e9f5f1"/>
<rect x="60" y="234" width="420" height="56" rx="8" fill="#eef2f9"/>
<rect x="30" y="334" width="222" height="82" rx="8" fill="#f3f4f6"/>
<rect x="288" y="334" width="222" height="82" rx="8" fill="#f3f4f6"/>
</g>
<g stroke="#1f2937" stroke-width="2" fill="none"><path d="M270 50 V78 M92 69 H448 M92 69 V78 M448 69 V78 M92 196 V215 M448 196 V215 M92 215 H448 M270 196 V224 M270 290 V312 M141 312 H399 M141 312 V324 M399 312 V324"/></g>
<g fill="#1f2937"><polygon points="92,88 86,77 98,77"/><polygon points="270,88 264,77 276,77"/><polygon points="448,88 442,77 454,77"/><polygon points="270,234 264,223 276,223"/><polygon points="141,334 135,323 147,323"/><polygon points="399,334 393,323 405,323"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937" text-anchor="middle">
<text x="270" y="36" font-weight="700" font-size="14">Outgoing partner's capital balance</text>
<text x="92" y="111" font-weight="700" font-size="14">Goodwill</text>
<text x="92" y="134">Dr. gaining partners</text><text x="92" y="152">Cr. outgoing partner</text><text x="92" y="180" font-weight="700" fill="#8a5a00">GAINING RATIO</text>
<text x="270" y="111" font-weight="700" font-size="14">Revaluation</text>
<text x="270" y="134">Gain: Cr. all partners</text><text x="270" y="152">Loss: Dr. all partners</text><text x="270" y="180" font-weight="700" fill="#176152">OLD RATIO</text>
<text x="448" y="111" font-weight="700" font-size="14">Reserves</text>
<text x="448" y="134">Profits: Cr. all partners</text><text x="448" y="152">Losses: Dr. all partners</text><text x="448" y="180" font-weight="700" fill="#176152">OLD RATIO</text>
<text x="270" y="257" font-weight="700" font-size="14">Amount due to the outgoing partner</text>
<text x="270" y="278">after profit up to the date of leaving, interest and drawings</text>
<text x="141" y="357" font-weight="700" font-size="14">Retirement</text><text x="141" y="379">Pay from Bank, or transfer to</text><text x="141" y="398">Retiring Partner's Loan A/c</text>
<text x="399" y="357" font-weight="700" font-size="14">Death</text><text x="399" y="379">Transfer to Deceased</text><text x="399" y="398">Partner's Executor's A/c</text>
</g>
</svg>
"""),
("revaluation", "Format of the Revaluation Account when A, B and C are partners and C retires. The gain (or loss) is shared by all three in the old ratio. If there is a loss, it appears on the credit side.",
 _account("t-rv", "Revaluation Account", ["₹"], [
  ("To Assets (decrease)", ["xxx"], "By Assets (increase)", ["xxx"]),
  ("To Liabilities (increase)", ["xxx"], "By Liabilities (decrease)", ["xxx"]),
  ("To Unrecorded liabilities", ["xxx"], "By Unrecorded assets", ["xxx"]),
  ("To Gain transferred to", [], "", []),
  ("  Capital A/cs (old ratio):", [], "", []),
  ("  A", ["xxx"], "", []),
  ("  B", ["xxx"], "", []),
  ("  C", ["xxx"], "", []),
  ("", ["xxx"], "", ["xxx"])], part=196)),
("capital-accounts", "Partners' Capital Accounts when C retires. A and B gain, so they are debited for C's share of goodwill; C is credited. C's column closes with Bank and his Loan Account, not with a balance c/d.",
 _account("t-cp", "Partners' Capital Accounts", ["A", "B", "C"], [
  ("To Goodwill (written off)", ["xxx", "xxx", "xxx"], "By Balance b/d", ["xxx", "xxx", "xxx"]),
  ("To C's Capital (goodwill)", ["xxx", "xxx", ""], "By General Reserve", ["xxx", "xxx", "xxx"]),
  ("To Bank A/c", ["", "", "xxx"], "By Revaluation (gain)", ["xxx", "xxx", "xxx"]),
  ("To C's Loan A/c", ["", "", "xxx"], "By A's Capital (goodwill)", ["", "", "xxx"]),
  ("To Balance c/d", ["xxx", "xxx", ""], "By B's Capital (goodwill)", ["", "", "xxx"]),
  ("", ["xxx", "xxx", "xxx"], "", ["xxx", "xxx", "xxx"])], w=580, part=170)),
("deceased-capital", "Format of a Deceased Partner's Capital Account (C dies; A and B continue). Every item is C's share only, up to the date of death.",
 _account("t-dc", "C's Capital Account", ["₹"], [
  ("To Drawings A/c", ["xxx"], "By Balance b/d", ["xxx"]),
  ("To Interest on Drawings", ["xxx"], "By General Reserve", ["xxx"]),
  ("To Goodwill (written off)", ["xxx"], "By Revaluation A/c (gain)", ["xxx"]),
  ("To C's Executor's A/c", ["xxx"], "By Interest on Capital", ["xxx"]),
  ("  (balance transferred)", [], "By P&amp;L Suspense A/c", ["xxx"]),
  ("", [], "By A's Capital (goodwill)", ["xxx"]),
  ("", [], "By B's Capital (goodwill)", ["xxx"]),
  ("", ["xxx"], "", ["xxx"])], part=196)),
("executor", "Format of the Executor's Account for the year of death. The balance c/d is a liability and includes interest accrued up to 31 March. A retiring partner's loan account has the same layout.",
 _account("t-ex", "C's Executor's Account", ["₹"], [
  ("To Bank A/c", ["xxx"], "By C's Capital A/c", ["xxx"]),
  ("  (paid at once)", [], "  (amount due)", []),
  ("To Balance c/d", ["xxx"], "By Interest A/c", ["xxx"]),
  ("", ["xxx"], "", ["xxx"])], part=196)),
],
"formulas": [
("New share", "Old share + Share acquired", "3/6 + 1/12 = 7/12"),
("Gaining ratio", "New share − Old share", "3/5 − 5/10 = 1/10"),
("Outgoing partner's goodwill", "Firm's goodwill × His old share", "₹1,80,000 × 2/6 = ₹60,000"),
("Hidden goodwill share", "Amount agreed − Adjusted capital", "₹2,72,000 − ₹2,30,000 = ₹42,000"),
("Profit to date of death (time)", "Annual profit × Months/12 × Share", "₹2,40,000 × 3/12 × 1/5 = ₹12,000"),
("Profit to date of death (sales)", "Sales to date × Profit/Sales × Share", "₹5,00,000 × 15% × 1/5 = ₹15,000"),
("Interest on loan", "Unpaid balance × Rate/100 × Months/12", "₹2,00,000 × 12% × 6/12 = ₹12,000"),
("Cash to be brought in", "Amount payable + Minimum bank − Bank available", "1,60,000 + 10,000 − 30,000 = ₹1,40,000"),
("Rate if the deed is silent", "6% p.a. or share of profit (Section 37)", "₹1,00,000 for 1 year = ₹6,000"),
],
"worked": [
("P, Q and R share profits in the ratio 5 : 3 : 2. Q retires, and P and R decide to share future profits in the ratio 3 : 2. The gaining ratio of P and R is: (A) 5 : 2 (B) 3 : 2 (C) 1 : 2 (D) 2 : 1 (1 mark)", """
<ol>
<li>P's gain = 3/5 − 5/10 = 6/10 − 5/10 = 1/10.</li>
<li>R's gain = 2/5 − 2/10 = 4/10 − 2/10 = 2/10.</li>
<li>Check: 1/10 + 2/10 = 3/10, which is Q's share.</li>
</ol>
<p class="ans"><b>(C) 1 : 2</b></p>
"""),
("X, Y and Z share profits in the ratio 3 : 2 : 1. Y retires on 31 March 2026. Goodwill appears in the books at ₹60,000. It is now valued at 2 years' purchase of the average profit of the last three years, which were ₹70,000, ₹80,000 and ₹1,20,000. X and Z will share future profits 3 : 1. Pass the journal entries for goodwill. (3 marks)", """
<ol>
<li>Average profit = (70,000 + 80,000 + 1,20,000) ÷ 3 = ₹90,000. Goodwill = 90,000 × 2 = ₹1,80,000.</li>
<li>Y's share = 1,80,000 × 2/6 = ₹60,000.</li>
<li>X's gain = 3/4 − 3/6 = 3/12; Z's gain = 1/4 − 1/6 = 1/12. Gaining ratio = 3 : 1.</li>
</ol>
<p class="ans"><b>Entry 1 (existing goodwill, old ratio 3 : 2 : 1):</b><br>X's Capital A/c Dr. 30,000<br>Y's Capital A/c Dr. 20,000<br>Z's Capital A/c Dr. 10,000<br>&nbsp;&nbsp;To Goodwill A/c 60,000<br>(Being existing goodwill written off)</p>
<p class="ans"><b>Entry 2 (Y's share, gaining ratio 3 : 1):</b><br>X's Capital A/c Dr. 45,000<br>Z's Capital A/c Dr. 15,000<br>&nbsp;&nbsp;To Y's Capital A/c 60,000<br>(Being Y's share of goodwill adjusted in the gaining ratio)</p>
"""),
("L, M and N share profits in the ratio 5 : 3 : 2. M retires. After all adjustments for reserves and revaluation, his capital account shows a credit balance of ₹2,30,000. L and N agree to pay him ₹2,72,000 in full settlement. Find M's share of goodwill and the implied goodwill of the firm, and pass the entry. (3 marks)", """
<ol>
<li>M's share of goodwill (hidden) = 2,72,000 − 2,30,000 = ₹42,000.</li>
<li>Goodwill of the firm = 42,000 × 10/3 = ₹1,40,000.</li>
<li>No new ratio is given, so L and N gain in their old ratio, 5 : 2. L = 42,000 × 5/7 = ₹30,000; N = 42,000 × 2/7 = ₹12,000.</li>
</ol>
<p class="ans">L's Capital A/c Dr. 30,000<br>N's Capital A/c Dr. 12,000<br>&nbsp;&nbsp;To M's Capital A/c 42,000<br>(Being M's share of hidden goodwill adjusted in the gaining ratio)</p>
"""),
("P, Q and R share profits in the ratio 5 : 3 : 2. The firm closes its books on 31 March. R died on 30 June 2025. For the year ended 31 March 2025 sales were ₹16,00,000 and profit was ₹2,40,000. Sales from 1 April to 30 June 2025 were ₹5,00,000. Calculate R's share of profit up to the date of death on (i) the time basis and (ii) the sales basis, and pass the entry for (ii). (3 marks)", """
<p><b>(i) Time basis:</b> 1 April to 30 June = 3 months.<br>R's share = 2,40,000 × 3/12 × 2/10 = <b>₹12,000</b>.</p>
<p><b>(ii) Sales basis:</b> Rate of profit = 2,40,000 ÷ 16,00,000 × 100 = 15%.<br>Profit up to death = 5,00,000 × 15% = ₹75,000. R's share = 75,000 × 2/10 = <b>₹15,000</b>.</p>
<p class="ans">Profit and Loss Suspense A/c Dr. 15,000<br>&nbsp;&nbsp;To R's Capital A/c 15,000<br>(Being R's share of estimated profit up to the date of death credited)</p>
"""),
("Gita retired from a firm on 1 April 2023, when ₹1,50,000 was due to her. It was transferred to her loan account, to be paid in three equal yearly instalments with interest at 10% p.a. on the unpaid balance. The first instalment was paid on 31 March 2024. Prepare Gita's Loan Account until it is closed. (4 marks)", """
<p>Principal in each instalment = 1,50,000 ÷ 3 = ₹50,000.</p>
<table style="margin-bottom:14px"><tr><th colspan="6">Gita's Loan Account</th></tr>
<tr><th>Date</th><th>Dr. Particulars</th><th>₹</th><th>Date</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>31 Mar 2024</td><td>To Bank A/c (50,000 + 15,000)</td><td>65,000</td><td>1 Apr 2023</td><td>By Gita's Capital A/c</td><td>1,50,000</td></tr>
<tr><td>31 Mar 2024</td><td>To Balance c/d</td><td>1,00,000</td><td>31 Mar 2024</td><td>By Interest A/c (10% of 1,50,000)</td><td>15,000</td></tr>
<tr><td></td><td></td><td><b>1,65,000</b></td><td></td><td></td><td><b>1,65,000</b></td></tr>
<tr><td>31 Mar 2025</td><td>To Bank A/c (50,000 + 10,000)</td><td>60,000</td><td>1 Apr 2024</td><td>By Balance b/d</td><td>1,00,000</td></tr>
<tr><td>31 Mar 2025</td><td>To Balance c/d</td><td>50,000</td><td>31 Mar 2025</td><td>By Interest A/c (10% of 1,00,000)</td><td>10,000</td></tr>
<tr><td></td><td></td><td><b>1,10,000</b></td><td></td><td></td><td><b>1,10,000</b></td></tr>
<tr><td>31 Mar 2026</td><td>To Bank A/c (50,000 + 5,000)</td><td>55,000</td><td>1 Apr 2025</td><td>By Balance b/d</td><td>50,000</td></tr>
<tr><td></td><td></td><td></td><td>31 Mar 2026</td><td>By Interest A/c (10% of 50,000)</td><td>5,000</td></tr>
<tr><td></td><td></td><td><b>55,000</b></td><td></td><td></td><td><b>55,000</b></td></tr></table>
<p class="ans"><b>Payments: ₹65,000, ₹60,000 and ₹55,000.</b> The total interest is ₹30,000.</p>
"""),
("R, S and T are partners. T retires, and ₹1,60,000 is due to him after all adjustments. The adjusted capitals of R and S are ₹1,90,000 and ₹1,30,000. T is to be paid in full with cash brought in by R and S, so that their capitals are in their new ratio of 3 : 2. The bank balance is ₹30,000, of which ₹10,000 must be kept as a minimum balance. Find the cash each partner must bring in and pass the entries. (4 marks)", """
<ol>
<li>Cash to be brought in = 1,60,000 + 10,000 − 30,000 = ₹1,40,000.</li>
<li>New total capital = 1,90,000 + 1,30,000 + 1,40,000 = ₹4,60,000.</li>
</ol>
<table style="margin-bottom:14px"><tr><th></th><th>R (₹)</th><th>S (₹)</th></tr>
<tr><td>New capital (3 : 2)</td><td>2,76,000</td><td>1,84,000</td></tr>
<tr><td>Less: adjusted capital</td><td>1,90,000</td><td>1,30,000</td></tr>
<tr><td><b>Cash to be brought in</b></td><td><b>86,000</b></td><td><b>54,000</b></td></tr></table>
<p class="ans">Bank A/c Dr. 1,40,000<br>&nbsp;&nbsp;To R's Capital A/c 86,000<br>&nbsp;&nbsp;To S's Capital A/c 54,000<br>(Being cash brought in by R and S)</p>
<p class="ans">T's Capital A/c Dr. 1,60,000<br>&nbsp;&nbsp;To Bank A/c 1,60,000<br>(Being amount due to T paid)<br>Check: bank = 30,000 + 1,40,000 − 1,60,000 = ₹10,000.</p>
"""),
("Dev, Esha and Farah share profits in the ratio 3 : 2 : 1. Their balance sheet on 31 March 2026 showed: Creditors ₹80,000; Workmen Compensation Reserve ₹24,000; General Reserve ₹60,000; Capitals: Dev ₹3,00,000, Esha ₹2,00,000, Farah ₹1,00,000; Bank ₹90,000; Debtors ₹1,00,000 less Provision for Doubtful Debts ₹5,000; Stock ₹1,19,000; Machinery ₹1,60,000; Building ₹3,00,000. Esha retired on that date on these terms: (i) goodwill of the firm is valued at ₹1,20,000; (ii) Building is to be appreciated by 10% and Machinery depreciated by 10%; (iii) the provision for doubtful debts is to be 8% of debtors; (iv) creditors of ₹1,000 will not be claimed; (v) the claim for workmen compensation is ₹12,000; (vi) Esha is paid ₹68,000 at once and the balance is transferred to her loan account. Prepare the Revaluation Account, the Partners' Capital Accounts and the balance sheet of the new firm. (6 marks)", """
<p><b>Working notes</b></p>
<ol>
<li>New ratio and gaining ratio of Dev and Farah = 3 : 1, as no new ratio is given.</li>
<li>Esha's goodwill = 1,20,000 × 2/6 = ₹40,000: Dev 30,000, Farah 10,000.</li>
<li>New provision = 8% of 1,00,000 = ₹8,000, so the increase is ₹3,000.</li>
<li>Surplus Workmen Compensation Reserve = 24,000 − 12,000 = ₹12,000, shared 3 : 2 : 1.</li>
</ol>
<table style="margin-bottom:14px"><tr><th colspan="4">Revaluation Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Machinery A/c</td><td>16,000</td><td>By Building A/c</td><td>30,000</td></tr>
<tr><td>To Provision for Doubtful Debts A/c</td><td>3,000</td><td>By Creditors A/c</td><td>1,000</td></tr>
<tr><td>To Gain transferred to Capital A/cs:<br>Dev 6,000<br>Esha 4,000<br>Farah 2,000</td><td>12,000</td><td></td><td></td></tr>
<tr><td></td><td><b>31,000</b></td><td></td><td><b>31,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="8">Partners' Capital Accounts</th></tr>
<tr><th>Dr. Particulars</th><th>Dev (₹)</th><th>Esha (₹)</th><th>Farah (₹)</th><th>Cr. Particulars</th><th>Dev (₹)</th><th>Esha (₹)</th><th>Farah (₹)</th></tr>
<tr><td>To Esha's Capital A/c (goodwill)</td><td>30,000</td><td></td><td>10,000</td><td>By Balance b/d</td><td>3,00,000</td><td>2,00,000</td><td>1,00,000</td></tr>
<tr><td>To Bank A/c</td><td></td><td>68,000</td><td></td><td>By General Reserve A/c</td><td>30,000</td><td>20,000</td><td>10,000</td></tr>
<tr><td>To Esha's Loan A/c</td><td></td><td>2,00,000</td><td></td><td>By Workmen Compensation Reserve A/c</td><td>6,000</td><td>4,000</td><td>2,000</td></tr>
<tr><td>To Balance c/d</td><td>3,12,000</td><td></td><td>1,04,000</td><td>By Revaluation A/c</td><td>6,000</td><td>4,000</td><td>2,000</td></tr>
<tr><td></td><td></td><td></td><td></td><td>By Dev's Capital A/c (goodwill)</td><td></td><td>30,000</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>By Farah's Capital A/c (goodwill)</td><td></td><td>10,000</td><td></td></tr>
<tr><td></td><td><b>3,42,000</b></td><td><b>2,68,000</b></td><td><b>1,14,000</b></td><td></td><td><b>3,42,000</b></td><td><b>2,68,000</b></td><td><b>1,14,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="4">Balance Sheet of Dev and Farah as at 31 March 2026</th></tr>
<tr><th>Liabilities</th><th>₹</th><th>Assets</th><th>₹</th></tr>
<tr><td>Creditors (80,000 − 1,000)</td><td>79,000</td><td>Bank (90,000 − 68,000)</td><td>22,000</td></tr>
<tr><td>Claim for Workmen Compensation</td><td>12,000</td><td>Debtors 1,00,000<br>Less: Provision 8,000</td><td>92,000</td></tr>
<tr><td>Esha's Loan</td><td>2,00,000</td><td>Stock</td><td>1,19,000</td></tr>
<tr><td>Capitals:<br>Dev 3,12,000<br>Farah 1,04,000</td><td>4,16,000</td><td>Machinery</td><td>1,44,000</td></tr>
<tr><td></td><td></td><td>Building</td><td>3,30,000</td></tr>
<tr><td></td><td><b>7,07,000</b></td><td></td><td><b>7,07,000</b></td></tr></table>
<p class="ans"><b>Gain on revaluation ₹12,000; Esha's loan ₹2,00,000; capitals: Dev ₹3,12,000 and Farah ₹1,04,000; balance sheet total ₹7,07,000.</b></p>
"""),
("A, B and C share profits in the ratio 2 : 2 : 1 and close their books on 31 March. B died on 30 September 2025. On 1 April 2025 his capital was ₹2,00,000 and the General Reserve was ₹50,000. The deed provides that his executors will get: interest on capital at 6% p.a.; a share of goodwill, valued at 2 years' purchase of the average profit of the last three years; and a share of profit up to the date of death, based on the same average. The profits of the last three years were ₹1,00,000, ₹1,20,000 and ₹1,40,000. B had drawn ₹15,000, on which interest is ₹1,000. The executors were paid ₹1,30,000 at once, and the balance is payable in two equal yearly instalments with interest at 12% p.a., the first on 30 September 2026. Prepare B's Capital Account, and his Executor's Account until it is closed. (6 marks)", """
<p><b>Working notes</b></p>
<ol>
<li>Average profit = (1,00,000 + 1,20,000 + 1,40,000) ÷ 3 = ₹1,20,000.</li>
<li>Goodwill = 1,20,000 × 2 = ₹2,40,000; B's share = 2/5 = ₹96,000. A and C gain 2 : 1: A 64,000, C 32,000.</li>
<li>Profit for 6 months: 1,20,000 × 6/12 × 2/5 = ₹24,000.</li>
<li>Interest on capital = 2,00,000 × 6/100 × 6/12 = ₹6,000. Reserve = 50,000 × 2/5 = ₹20,000.</li>
</ol>
<table style="margin-bottom:14px"><tr><th colspan="4">B's Capital Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Drawings A/c</td><td>15,000</td><td>By Balance b/d</td><td>2,00,000</td></tr>
<tr><td>To Interest on Drawings A/c</td><td>1,000</td><td>By General Reserve A/c</td><td>20,000</td></tr>
<tr><td>To B's Executor's A/c</td><td>3,30,000</td><td>By Interest on Capital A/c</td><td>6,000</td></tr>
<tr><td></td><td></td><td>By Profit and Loss Suspense A/c</td><td>24,000</td></tr>
<tr><td></td><td></td><td>By A's Capital A/c (goodwill)</td><td>64,000</td></tr>
<tr><td></td><td></td><td>By C's Capital A/c (goodwill)</td><td>32,000</td></tr>
<tr><td></td><td><b>3,46,000</b></td><td></td><td><b>3,46,000</b></td></tr></table>
<p>Balance after the first payment = 3,30,000 − 1,30,000 = ₹2,00,000, so each instalment has ₹1,00,000 of principal.</p>
<table style="margin-bottom:14px"><tr><th colspan="6">B's Executor's Account</th></tr>
<tr><th>Date</th><th>Dr. Particulars</th><th>₹</th><th>Date</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>30 Sept 2025</td><td>To Bank A/c</td><td>1,30,000</td><td>30 Sept 2025</td><td>By B's Capital A/c</td><td>3,30,000</td></tr>
<tr><td>31 Mar 2026</td><td>To Balance c/d</td><td>2,12,000</td><td>31 Mar 2026</td><td>By Interest A/c (2,00,000 × 12% × 6/12)</td><td>12,000</td></tr>
<tr><td></td><td></td><td><b>3,42,000</b></td><td></td><td></td><td><b>3,42,000</b></td></tr>
<tr><td>30 Sept 2026</td><td>To Bank A/c (1,00,000 + 24,000)</td><td>1,24,000</td><td>1 Apr 2026</td><td>By Balance b/d</td><td>2,12,000</td></tr>
<tr><td>31 Mar 2027</td><td>To Balance c/d</td><td>1,06,000</td><td>30 Sept 2026</td><td>By Interest A/c (2,00,000 × 12% × 6/12)</td><td>12,000</td></tr>
<tr><td></td><td></td><td></td><td>31 Mar 2027</td><td>By Interest A/c (1,00,000 × 12% × 6/12)</td><td>6,000</td></tr>
<tr><td></td><td></td><td><b>2,30,000</b></td><td></td><td></td><td><b>2,30,000</b></td></tr>
<tr><td>30 Sept 2027</td><td>To Bank A/c (1,00,000 + 12,000)</td><td>1,12,000</td><td>1 Apr 2027</td><td>By Balance b/d</td><td>1,06,000</td></tr>
<tr><td></td><td></td><td></td><td>30 Sept 2027</td><td>By Interest A/c (1,00,000 × 12% × 6/12)</td><td>6,000</td></tr>
<tr><td></td><td></td><td><b>1,12,000</b></td><td></td><td></td><td><b>1,12,000</b></td></tr></table>
<p class="ans"><b>Amount due to B's executors: ₹3,30,000. Payments: ₹1,30,000, ₹1,24,000 and ₹1,12,000.</b></p>
"""),
],
"mistakes": [
("Gaining ratio reversed", "Gaining ratio = Old share − New share.", "That is the sacrificing ratio. Gain = New share − Old share. Check that the total gain equals the outgoing partner's share."),
("Goodwill debited in the new ratio", "Debiting the continuing partners for goodwill in their new profit-sharing ratio.", "Calculate the gaining ratio (New share − Old share) and debit them in that ratio."),
("Full goodwill adjusted", "Crediting the outgoing partner with the whole goodwill of the firm.", "Credit only his share: Firm's goodwill × His old share."),
("Continuing partners only for reserves and revaluation", "Sharing the reserve or the revaluation gain between the continuing partners.", "Share it among all partners, including the outgoing one, in the old ratio."),
("Annual profit for a part-year", "Giving the deceased partner a share of the full year's profit.", "Take only the months (or sales) up to the date of death, then his share. Debit Profit and Loss Suspense A/c."),
("Interest on the original loan every year", "Charging 10% on the full loan in all three years.", "Charge interest only on the unpaid balance, so it falls after each instalment."),
("Accrued interest forgotten", "Leaving out interest up to 31 March when instalments fall due on another date.", "Credit the accrued interest on 31 March and carry it down in the balance."),
],
"revision": [
"Retirement or death reconstitutes the firm: the old agreement ends and the business continues.",
"New share = Old share + Share acquired.",
"Gaining ratio = New share − Old share; total gain = outgoing partner's share.",
"Nothing said about the new ratio: continuing partners' new ratio and gaining ratio are both their old ratio.",
"Existing goodwill: written off to all partners in the old ratio.",
"Current goodwill: debit gaining partners in the gaining ratio, credit the outgoing partner with his share.",
"AS 26: self-generated goodwill is not recorded as an asset, so it is adjusted through capital accounts.",
"Hidden goodwill share = Amount agreed − Adjusted capital.",
"Revaluation gain or loss, reserves and accumulated profits or losses: all partners, old ratio.",
"Workmen Compensation Reserve: keep the claim as a liability; distribute only the surplus.",
"Amount not paid at once goes to the Retiring Partner's Loan Account, a liability of the firm.",
"Deed silent on interest: 6% p.a. or a share of profit, at the outgoing partner's choice (Section 37).",
"Instalment paid = equal part of principal + interest on the unpaid balance.",
"Estimated profit up to death: Profit and Loss Suspense A/c Dr., To Deceased Partner's Capital A/c.",
"The balance of the deceased partner's capital account goes to his Executor's Account.",
"Capitals in the new ratio: a shortage is brought in, a surplus is withdrawn.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
