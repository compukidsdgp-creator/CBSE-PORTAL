"""Class 12 Accountancy (055) — Chapter 2: Reconstitution: Admission of a Partner (NCERT, CBSE 2026–27 syllabus, Unit 1)."""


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


def _shares():
    """Old and new shares as bars of 40 equal parts: where the new partner's share comes from."""
    x0, u = 20, 12.5
    def bar(y, parts):
        o, x = [], x0
        for n, fill, tcol, label in parts:
            o.append(f'<rect x="{x}" y="{y}" width="{n * u}" height="46" fill="{fill}" stroke="#ffffff" stroke-width="2"/>')
            o.append(f'<text x="{x + n * u / 2}" y="{y + 29}" text-anchor="middle" font-weight="700" fill="{tcol}">{label}</text>')
            x += n * u
        return o
    o = ['<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-sh" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-sh">Bars showing how a new partner C gets one fourth share, half from A and half from B</title>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">',
         '<text x="20" y="28" font-size="14" font-weight="700">Old shares: A 3/5 = 24/40, B 2/5 = 16/40</text>']
    o += bar(40, [(24, "#1a3a6b", "#ffffff", "A  24/40"), (16, "#237d69", "#ffffff", "B  16/40")])
    xa, xm, xb = x0 + 19 * u, x0 + 24 * u, x0 + 29 * u
    o.append(f'<path d="M{xa} 92 V144 M{xb} 92 V144 M{xm} 92 V144" stroke="#b45309" stroke-width="1.6" stroke-dasharray="4 4"/>')
    o.append(f'<text x="{xa - 8}" y="112" text-anchor="end" fill="#92400e" font-weight="700">A sacrifices 5/40</text>')
    o.append(f'<text x="{xb + 8}" y="112" fill="#92400e" font-weight="700">B sacrifices 5/40</text>')
    o += bar(148, [(19, "#1a3a6b", "#ffffff", "A  19/40"), (10, "#f0c869", "#3b2a00", "C  10/40"), (11, "#237d69", "#ffffff", "B  11/40")])
    o.append(f'<path d="M{xm} 148 V156 M{xm} 186 V194" stroke="#92400e" stroke-width="1.6"/>')
    o.append('<text x="20" y="220" font-size="14" font-weight="700">New shares: C gets 1/4 = 10/40, half from A and half from B</text>')
    o.append('<text x="20" y="250">New ratio A : B : C = 19 : 11 : 10</text>')
    o.append('<text x="20" y="276">Sacrificing ratio A : B = 5 : 5 = 1 : 1 (not the old ratio 3 : 2)</text></g></svg>')
    return "\n".join(o)


CHAPTER = {
"slug": "reconstitution-admission-of-a-partner",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 2,
"title": "Reconstitution: Admission of a Partner",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Unit 1: Accounting for Partnership Firms",
"description": "CBSE Class 12 Accountancy Chapter 2 notes: new and sacrificing ratio, valuation and treatment of goodwill, reserves, Revaluation Account, adjustment of capitals and change in profit-sharing ratio — with formats, solved questions and common mistakes.",
"glance": """
<p>When a new partner joins, the old agreement ends and a new one begins, although the business carries on. The old partners give up part of their future profit, so they must be paid for it. Gains, losses and reserves that arose before the admission belong to them alone. This chapter works out the new ratio, values goodwill, revalues the assets and liabilities, and prepares the capital accounts and the new balance sheet. It also covers a change in the profit-sharing ratio among existing partners.</p>
<ul>
  <li><b>New ratio and sacrificing ratio</b> in different cases.</li>
  <li><b>Valuation of goodwill</b>: average profit, super profit and capitalisation.</li>
  <li><b>Journal entries for goodwill</b> brought in fully, partly or not at all.</li>
  <li><b>Revaluation Account, Partners' Capital Accounts and Balance Sheet</b> (6 marks).</li>
  <li><b>Reserves</b>, and the single adjusting entry when the ratio changes.</li>
</ul>
""",
"concepts": [
("What reconstitution means", """
<p>Any change in the partnership agreement is a <b>reconstitution</b> of the firm. The old agreement ends and a new one takes its place, but the <b>firm continues</b>. It happens in four ways: <b>admission</b> of a partner, a <b>change in the profit-sharing ratio</b> of existing partners, <b>retirement</b> of a partner, and <b>death</b> of a partner.</p>
<p>A firm admits a partner when it needs more capital, managerial skill or goodwill. Unless the partners have agreed otherwise, a person can be admitted only with the <b>consent of all</b> existing partners (Section 31, Indian Partnership Act, 1932). He gets two rights: a share in the <b>assets</b> of the firm, for which he brings capital, and a share in its <b>future profits</b>, for which he brings a premium for goodwill.</p>
<p>Six matters need attention: the new profit-sharing ratio, the sacrificing ratio, goodwill, revaluation of assets and liabilities, accumulated profits and losses, and adjustment of capitals. Fig. 1 shows which ratio each one uses.</p>
"""),
("New profit-sharing ratio", """
<p>The <b>new profit-sharing ratio</b> is the ratio in which all partners, including the new one, share future profits. It depends on how the new partner gets his share. In the examples below, A and B share 3 : 2.</p>
<table style="margin-bottom:14px"><tr><th>What the question says</th><th>Method</th><th>Example</th></tr>
<tr><td>Only the new partner's share is given</td><td>Divide the remaining share in the old ratio</td><td>C gets 1/5. Remaining 4/5: A 12/25, B 8/25. New ratio 12 : 8 : 5</td></tr>
<tr><td>Share taken from old partners equally or in a stated ratio</td><td>New share = old share − part given up</td><td>C gets 1/4 equally: A 3/5 − 1/8, B 2/5 − 1/8. New ratio 19 : 11 : 10</td></tr>
<tr><td>Old partners surrender a <b>fraction of their shares</b></td><td>Part given up = old share × fraction; add the parts for the new partner</td><td>A gives 1/3 of 3/5 = 1/5; B gives 1/4 of 2/5 = 1/10. New ratio 4 : 3 : 3</td></tr>
<tr><td>Share taken wholly from one partner</td><td>Deduct it from that partner only</td><td>C gets 1/5 from A: new ratio 2 : 2 : 1</td></tr></table>
<p>The new shares must always add up to 1.</p>
"""),
("Sacrificing ratio and gaining ratio", """
<p>The <b>sacrificing ratio</b> is the ratio in which old partners give up their share of profit in favour of the new partner.</p>
<p class="eq" style="white-space:normal">Sacrifice = Old share − New share</p>
<p>If only the new partner's share is given, the sacrificing ratio is the <b>same as the old ratio</b>. In every other case, calculate it (Fig. 2). It is needed because the premium for goodwill is compensation, so it goes to the partners who actually sacrificed, in the ratio of their sacrifice.</p>
<p>A negative answer means that the partner has <b>gained</b>. The <b>gaining ratio</b> is the ratio in which partners acquire an additional share: Gain = New share − Old share.</p>
"""),
("Goodwill: meaning, factors and need for valuation", """
<p><b>Goodwill</b> is the value of a firm's reputation, which lets it earn <b>more than the normal profit</b> of similar firms. A firm that earns only normal profit, or makes a loss, has no goodwill. It is an <b>intangible</b> asset but not a fictitious one, since it has a real value. It cannot be separated from the business.</p>
<p>Goodwill may be <b>purchased</b> (paid for when a business is bought) or <b>self-generated</b> (built up over the years). <b>Factors affecting it:</b></p>
<ul>
  <li><b>Nature of business</b>: high value-added products or stable demand.</li>
  <li><b>Location</b>: a central place with many customers.</li>
  <li><b>Efficiency of management</b>: higher productivity and lower cost.</li>
  <li><b>Market situation</b>: a monopoly or limited competition.</li>
  <li><b>Special advantages</b>: import licences, long-term supply contracts, patents, trademarks.</li>
</ul>
<p>Valuation is needed on admission, retirement or death of a partner, on a change in the profit-sharing ratio, on sale of the firm as a going concern, and on amalgamation of firms.</p>
"""),
("Valuation of goodwill", """
<p>The partners agree on the method, as each may give a different value (Fig. 3). The <b>number of years' purchase</b> is the number of years for which the firm is expected to keep earning the same profit.</p>
<p><b>1. Average profit method.</b> Goodwill = average profit × number of years' purchase. First correct each year's profit to its normal level:</p>
<ul>
  <li><b>Add back</b> abnormal losses (fire, theft) and capital expenditure wrongly treated as revenue, less depreciation on it.</li>
  <li><b>Deduct</b> abnormal gains, income from investments outside the business, and expenses left out, such as a partner's fair remuneration.</li>
  <li><b>Stock errors:</b> overvalued closing stock overstates this year's profit and understates the next year's.</li>
</ul>
<p>If profits show a steady trend, or weights are given, use the <b>weighted average</b>: total of (profit × weight) ÷ total of weights. The latest year gets the highest weight.</p>
<p><b>2. Super profit method.</b> Super profit is the excess of average profit over normal profit.</p>
<p class="eq" style="white-space:normal">Normal profit = Capital employed × Normal rate of return/100<br>Goodwill = Super profit × Number of years' purchase</p>
<p>Capital employed = total assets (excluding goodwill and fictitious assets) − outside liabilities.</p>
<p><b>3. Capitalisation method.</b> This can be done in two ways, and both give the same answer:</p>
<p class="eq" style="white-space:normal">Goodwill = (Average profit × 100/Normal rate) − Capital employed<br>Goodwill = Super profit × 100/Normal rate</p>
"""),
("Treatment of goodwill on admission", """
<p>Under <b>AS 26 (Intangible Assets)</b>, goodwill is recorded in the books only when <b>money or money's worth has been paid</b> for it. Self-generated goodwill is therefore not raised as an asset; the new partner's share is adjusted through the capital or current accounts. Goodwill already in the old balance sheet is <b>written off first</b>, among old partners in the <b>old ratio</b>.</p>
<p class="eq" style="white-space:normal">New partner's share of goodwill = Firm's goodwill × New partner's share of profit</p>
<table style="margin-bottom:14px"><tr><th>Case</th><th>Journal entry</th></tr>
<tr><td>Goodwill already in the books</td><td>Old Partners' Capital A/cs Dr. (old ratio)<br>&nbsp;&nbsp;To Goodwill A/c</td></tr>
<tr><td>Premium brought in cash</td><td>(i) Bank A/c Dr.<br>&nbsp;&nbsp;To New Partner's Capital A/c<br>&nbsp;&nbsp;To Premium for Goodwill A/c<br>(ii) Premium for Goodwill A/c Dr.<br>&nbsp;&nbsp;To Sacrificing Partners' Capital A/cs (sacrificing ratio)</td></tr>
<tr><td>Premium withdrawn, fully or partly</td><td>Sacrificing Partners' Capital A/cs Dr.<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>Premium paid privately</td><td>No entry in the firm's books</td></tr>
<tr><td>Premium not brought</td><td>New Partner's Current A/c Dr.<br>&nbsp;&nbsp;To Sacrificing Partners' Capital A/cs</td></tr>
<tr><td>Only a part brought</td><td>Premium for Goodwill A/c Dr. (part brought)<br>New Partner's Current A/c Dr. (balance)<br>&nbsp;&nbsp;To Sacrificing Partners' Capital A/cs (full share)</td></tr>
<tr><td>Premium brought in kind</td><td>Assets A/cs Dr.<br>&nbsp;&nbsp;To Premium for Goodwill A/c, then entry (ii)</td></tr></table>
<p>The <b>current account</b> is debited for an unpaid premium so that the new partner's capital stays at the agreed figure. If an old partner also <b>gains</b> on the admission, his capital account is debited with his share of goodwill gained.</p>
"""),
("Hidden goodwill", """
<p>Sometimes the value of goodwill is not given and must be inferred from the new partner's capital. It is then called <b>hidden</b> or inferred goodwill.</p>
<ol>
  <li>Capital of the whole firm = new partner's capital × reciprocal of his share.</li>
  <li>Net worth = old partners' capitals after adjusting reserves, losses, old goodwill and revaluation + new partner's capital.</li>
  <li>Hidden goodwill = (1) − (2).</li>
</ol>
<p>The new partner's share of this goodwill is then adjusted through his current account, as above.</p>
"""),
("Reserves and accumulated profits and losses", """
<p>These were earned or suffered <b>before</b> the admission, so they belong to the <b>old partners in the old ratio</b>. The new partner gets nothing from them.</p>
<table style="margin-bottom:14px"><tr><th>Item</th><th>Treatment</th></tr>
<tr><td>General Reserve; Profit and Loss (credit balance)</td><td>Reserve/Profit and Loss A/c Dr.<br>&nbsp;&nbsp;To Old Partners' Capital A/cs</td></tr>
<tr><td>Profit and Loss (debit balance); Advertisement Suspense</td><td>Old Partners' Capital A/cs Dr.<br>&nbsp;&nbsp;To Profit and Loss A/c or Advertisement Suspense A/c</td></tr>
<tr><td>Workmen Compensation Reserve (WCR)</td><td>Keep aside the amount of the <b>claim</b> as a liability; distribute the rest. If the claim is larger than the reserve, debit the shortfall to Revaluation A/c</td></tr>
<tr><td>Investment Fluctuation Reserve (IFR)</td><td>First cover any <b>fall</b> in the value of investments; distribute the rest. Debit a fall beyond the reserve to Revaluation A/c</td></tr></table>
<p>If there is no claim, or no fall in value, distribute the whole reserve. Employees' Provident Fund is a liability and is never distributed.</p>
"""),
("Revaluation of assets and reassessment of liabilities", """
<p>Assets and liabilities are restated at their present values, so that the new partner neither gains nor loses from past changes. The differences go to the <b>Revaluation Account</b>, a nominal account also called the Profit and Loss Adjustment Account (Fig. 4).</p>
<ul>
  <li><b>Debit (loss):</b> fall in an asset, rise in a liability, unrecorded liability.</li>
  <li><b>Credit (gain):</b> rise in an asset, fall in a liability, unrecorded asset.</li>
</ul>
<p>The balance, profit or loss, is transferred to the <b>old partners' capital accounts in the old ratio</b>. The new balance sheet shows the revised values.</p>
<p><b>Read the wording carefully.</b> “Increased <b>by</b> 10%” and “increased <b>to</b> ₹1,10,000” are different instructions. If a machine shown at ₹80,000 is <b>undervalued by 20%</b>, the book figure is 80% of the true value, so true value = 80,000 × 100/80 = ₹1,00,000. If stock shown at ₹60,000 is <b>overvalued by 20%</b>, true value = 60,000 × 100/120 = ₹50,000.</p>
<p>If a partner takes over an asset, debit his capital account with the agreed value; the difference from book value goes to the Revaluation Account.</p>
"""),
("Adjustment of capitals", """
<p>The partners may agree to keep their capitals in the new profit-sharing ratio. First complete the old partners' capital accounts with goodwill, reserves and revaluation (Fig. 5). Then:</p>
<ul>
  <li><b>New partner's capital is the base:</b> total capital = new partner's capital × reciprocal of his share. Divide it in the new ratio to find each old partner's required capital.</li>
  <li><b>Old partners' capitals are the base:</b> the new partner must bring capital in proportion to his share.</li>
</ul>
<p class="eq" style="white-space:normal">New partner's capital = Old partners' combined adjusted capital × New partner's share ÷ Old partners' combined new share</p>
<p>A partner with a surplus withdraws it, and one with a shortage brings in cash. If the adjustment is through <b>current accounts</b>, no cash moves: a surplus is credited to his current account (a liability) and a shortage is debited to it (an asset).</p>
"""),
("Change in profit-sharing ratio among existing partners", """
<p>Here nobody joins or leaves, but some partners gain a share that others sacrifice. Reserves and revaluation gains or losses are shared in the <b>old ratio</b>, as before. For goodwill, the gaining partner compensates the sacrificing partner:</p>
<p class="eq" style="white-space:normal">Gaining Partner's Capital A/c Dr.<br>&nbsp;&nbsp;&nbsp;&nbsp;To Sacrificing Partner's Capital A/c<br>(Firm's goodwill × share gained or sacrificed)</p>
<p>The partners may decide to leave the reserves and the book values of assets and liabilities <b>unchanged</b>. Then pass <b>one adjusting entry</b> of the same form for the net amount:</p>
<p class="eq" style="white-space:normal">Net amount = Goodwill + Reserves and profits − Accumulated losses + Revaluation profit (or − Revaluation loss)</p>
<p>Multiply it by each partner's gain or sacrifice. If the net amount is negative, the entry is reversed.</p>
"""),
],
"diagrams": [
("ratio-map", "Which ratio to use at each step of an admission. Everything from the past uses the old ratio; only the premium for goodwill uses the sacrificing ratio.", """
<svg viewBox="0 0 540 372" role="img" aria-labelledby="t-rm" xmlns="http://www.w3.org/2000/svg">
<title id="t-rm">Flowchart of the steps on admission of a partner and the ratio used at each step</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="110" y="10" width="320" height="36" rx="8" fill="#eef2f9"/>
<rect x="30" y="74" width="480" height="104" rx="8" fill="#eaf1fb"/>
<rect x="30" y="206" width="480" height="62" rx="8" fill="#fdf3d9"/>
<rect x="30" y="296" width="480" height="66" rx="8" fill="#e9f5f1"/>
</g>
<g stroke="#1f2937" stroke-width="2"><path d="M270 46 V64 M270 178 V196 M270 268 V286"/></g>
<g fill="#1f2937"><polygon points="270,74 264,63 276,63"/><polygon points="270,206 264,195 276,195"/><polygon points="270,296 264,285 276,285"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="270" y="33" font-weight="700" font-size="14">Find the new ratio and the sacrificing ratio</text>
<text x="270" y="96" font-weight="700" font-size="14" fill="#1a3a6b">OLD RATIO: old partners only</text>
<text x="270" y="118">Goodwill already in the books: write off</text>
<text x="270" y="141">Reserves, accumulated profits and losses: distribute</text>
<text x="270" y="164">Profit or loss on revaluation: transfer</text>
<text x="270" y="229" font-weight="700" font-size="14" fill="#8a5a00">SACRIFICING RATIO: sacrificing partners only</text>
<text x="270" y="253">New partner's premium for goodwill: credit</text>
<text x="270" y="319" font-weight="700" font-size="14" fill="#176152">NEW RATIO: all partners</text>
<text x="270" y="344">Adjustment of capitals (if agreed) and all future profits</text>
</g>
</svg>
"""),
("shares", "Where the new partner's share comes from: A and B share 3 : 2 and admit C for 1/4, which he takes equally from both.", _shares()),
("goodwill-methods", "Methods of valuing goodwill in the CBSE syllabus. The two capitalisation formulas always give the same value.", """
<svg viewBox="0 0 540 372" role="img" aria-labelledby="t-gm" xmlns="http://www.w3.org/2000/svg">
<title id="t-gm">Chart of the three methods of valuing goodwill with their formulas</title>
<g stroke="#1f2937" stroke-width="1.8">
<rect x="14" y="145" width="112" height="60" rx="8" fill="#1a3a6b"/>
<rect x="172" y="14" width="354" height="84" rx="8" fill="#eaf1fb"/>
<rect x="172" y="122" width="354" height="106" rx="8" fill="#fdf3d9"/>
<rect x="172" y="252" width="354" height="106" rx="8" fill="#e9f5f1"/>
</g>
<path d="M126 175 H149 M149 56 V305 M149 56 H162 M149 175 H162 M149 305 H162" fill="none" stroke="#1f2937" stroke-width="2"/>
<g fill="#1f2937"><polygon points="172,56 161,50 161,62"/><polygon points="172,175 161,169 161,181"/><polygon points="172,305 161,299 161,311"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="70" y="171" text-anchor="middle" fill="#ffffff" font-weight="700" font-size="14">Valuation</text><text x="70" y="191" text-anchor="middle" fill="#ffffff" font-weight="700" font-size="14">of goodwill</text>
<text x="186" y="38" font-weight="700" font-size="14" fill="#1a3a6b">1. Average profit (simple or weighted)</text>
<text x="186" y="62">Goodwill = Average profit</text><text x="186" y="82">× Number of years' purchase</text>
<text x="186" y="146" font-weight="700" font-size="14" fill="#8a5a00">2. Super profit</text>
<text x="186" y="170">Super profit = Average profit − Normal profit</text>
<text x="186" y="194">Goodwill = Super profit</text><text x="186" y="214">× Number of years' purchase</text>
<text x="186" y="276" font-weight="700" font-size="14" fill="#176152">3. Capitalisation</text>
<text x="186" y="300">(a) (Average profit × 100/Normal rate)</text><text x="208" y="320">− Capital employed</text>
<text x="186" y="344">(b) Super profit × 100/Normal rate</text>
</g>
</svg>
"""),
("revaluation-account", "Format of the Revaluation Account, with old partners A and B. Only one balancing item appears: profit on the debit side or loss on the credit side.",
 _account("t-rv", "Revaluation Account", ["₹"], [
  ("To Assets A/cs", ["xxx"], "By Assets A/cs", ["xxx"]),
  ("  (decrease in value)", [], "  (increase in value)", []),
  ("To Liabilities A/cs", ["xxx"], "By Liabilities A/cs", ["xxx"]),
  ("  (increase in amount)", [], "  (decrease in amount)", []),
  ("To Unrecorded liabilities", ["xxx"], "By Unrecorded assets", ["xxx"]),
  ("To Profit transferred to", [], "By Loss transferred to", []),
  ("  Capital A/cs (old ratio):", [], "  Capital A/cs (old ratio):", []),
  ("  A", ["xxx"], "  A", ["xxx"]),
  ("  B", ["xxx"], "  B", ["xxx"]),
  ("", ["xxx"], "", ["xxx"])], part=196)),
("capital-accounts", "Partners' Capital Accounts on the admission of C. C has no entry for reserves, old goodwill or revaluation. (** Only one of the two appears: revaluation loss on the debit side or profit on the credit side.)",
 _account("t-cp", "Partners' Capital Accounts", ["A", "B", "C"], [
  ("To Goodwill A/c", ["xxx", "xxx", ""], "By Balance b/d", ["xxx", "xxx", ""]),
  ("  (old, written off)", [], "By General Reserve", ["xxx", "xxx", ""]),
  ("To P&amp;L A/c (Dr. bal.)", ["xxx", "xxx", ""], "By Revaluation **", ["xxx", "xxx", ""]),
  ("To Revaluation **", ["xxx", "xxx", ""], "By Premium for", ["xxx", "xxx", ""]),
  ("To Bank (surplus", ["xxx", "", ""], "  Goodwill A/c", []),
  ("  withdrawn)", [], "By Bank A/c", ["", "", "xxx"]),
  ("To Balance c/d", ["xxx", "xxx", "xxx"], "By Bank (shortage)", ["", "xxx", ""]),
  ("", ["xxx", "xxx", "xxx"], "", ["xxx", "xxx", "xxx"])], w=560, part=146)),
],
"formulas": [
("New share (old partner)", "Old share − Share sacrificed", "3/5 − 1/8 = 19/40"),
("Sacrificing share", "Old share − New share", "3/5 − 12/25 = 3/25"),
("Gaining share", "New share − Old share", "1/3 − 1/5 = 2/15"),
("Goodwill (average profit)", "Average profit × Years' purchase", "₹1,00,000 × 3 = ₹3,00,000"),
("Weighted average profit", "Total of (Profit × Weight) ÷ Total of weights", "(40,000 × 1 + 50,000 × 2 + 60,000 × 3) ÷ 6 ≈ ₹53,333"),
("Normal profit", "Capital employed × Normal rate/100", "₹6,00,000 × 10% = ₹60,000"),
("Super profit", "Average profit − Normal profit", "₹90,000 − ₹60,000 = ₹30,000"),
("Goodwill (super profit)", "Super profit × Years' purchase", "₹30,000 × 3 = ₹90,000"),
("Goodwill (capitalisation)", "Super profit × 100/Normal rate", "₹30,000 × 100/10 = ₹3,00,000"),
("New partner's share of goodwill", "Firm's goodwill × New partner's share", "₹1,20,000 × 1/4 = ₹30,000"),
("Hidden goodwill", "New partner's capital × 1/Share − Net worth", "₹6,00,000 − ₹5,70,000 = ₹30,000"),
("True value if undervalued by r%", "Book value × 100/(100 − r)", "₹80,000 × 100/80 = ₹1,00,000"),
("True value if overvalued by r%", "Book value × 100/(100 + r)", "₹60,000 × 100/120 = ₹50,000"),
],
"worked": [
("A and B share profits in the ratio 3 : 2 and admit C. Their balance sheet shows Investments ₹2,00,000 and Investment Fluctuation Reserve ₹30,000. The market value of the investments is ₹1,80,000. The amount credited to A's Capital Account from the reserve is: (A) ₹18,000 (B) ₹12,000 (C) ₹6,000 (D) ₹4,000 (1 mark)", """
<ol>
<li>Fall in value = 2,00,000 − 1,80,000 = ₹20,000, met from the reserve.</li>
<li>Reserve left = 30,000 − 20,000 = ₹10,000, shared in the old ratio 3 : 2.</li>
<li>A's share = 10,000 × 3/5 = ₹6,000 (B gets ₹4,000).</li>
</ol>
<p class="ans"><b>(C) ₹6,000</b></p>
"""),
("A and B share profits in the ratio 3 : 2. Find the new profit-sharing ratio and the sacrificing ratio if C is admitted (i) for a 1/5 share, (ii) for a 1/4 share, which he acquires equally from A and B, (iii) when A surrenders 1/3 of his share and B surrenders 1/4 of his share in favour of C. (3 marks)", """
<p><b>(i)</b> Remaining share = 1 − 1/5 = 4/5. A = 3/5 × 4/5 = 12/25; B = 2/5 × 4/5 = 8/25; C = 1/5 = 5/25.<br>New ratio = <b>12 : 8 : 5</b>. Sacrifice: A = 15/25 − 12/25 = 3/25; B = 10/25 − 8/25 = 2/25, so <b>3 : 2</b>, the old ratio.</p>
<p><b>(ii)</b> Each gives 1/4 × 1/2 = 1/8. A = 3/5 − 1/8 = 19/40; B = 2/5 − 1/8 = 11/40; C = 10/40.<br>New ratio = <b>19 : 11 : 10</b>. Sacrificing ratio = 1/8 : 1/8 = <b>1 : 1</b>.</p>
<p><b>(iii)</b> A gives 3/5 × 1/3 = 1/5; B gives 2/5 × 1/4 = 1/10. A = 3/5 − 1/5 = 4/10; B = 2/5 − 1/10 = 3/10; C = 1/5 + 1/10 = 3/10.<br>New ratio = <b>4 : 3 : 3</b>. Sacrificing ratio = 1/5 : 1/10 = <b>2 : 1</b>.</p>
"""),
("Goodwill is to be valued at three years' purchase of the average profit of the last four years. Profits for the years ended 31 March were: 2023 ₹80,000 (including an abnormal gain of ₹10,000); 2024 ₹90,000 (after an abnormal loss of ₹20,000); 2025 ₹1,00,000; 2026 ₹1,20,000. The closing stock on 31 March 2025 was overvalued by ₹10,000. Calculate goodwill. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Year ended 31 March</th><th>Profit (₹)</th><th>Adjustment (₹)</th><th>Normal profit for the year (₹)</th></tr>
<tr><td>2023</td><td>80,000</td><td>− 10,000 (abnormal gain)</td><td>70,000</td></tr>
<tr><td>2024</td><td>90,000</td><td>+ 20,000 (abnormal loss)</td><td>1,10,000</td></tr>
<tr><td>2025</td><td>1,00,000</td><td>− 10,000 (closing stock overvalued)</td><td>90,000</td></tr>
<tr><td>2026</td><td>1,20,000</td><td>+ 10,000 (opening stock overvalued)</td><td>1,30,000</td></tr>
<tr><td><b>Total</b></td><td></td><td></td><td><b>4,00,000</b></td></tr></table>
<p>Average profit = 4,00,000 ÷ 4 = ₹1,00,000.</p>
<p class="ans"><b>Goodwill = 1,00,000 × 3 = ₹3,00,000</b></p>
"""),
("A firm's total assets are ₹8,00,000 (there is no goodwill or fictitious asset) and its outside liabilities are ₹2,00,000. Its average profit is ₹90,000 and the normal rate of return is 10%. Calculate goodwill by (i) three years' purchase of super profit, (ii) capitalisation of super profit, and (iii) capitalisation of average profit. (4 marks)", """
<p>Capital employed = 8,00,000 − 2,00,000 = ₹6,00,000.<br>Normal profit = 6,00,000 × 10/100 = ₹60,000.<br>Super profit = 90,000 − 60,000 = ₹30,000.</p>
<p>
(i) Goodwill = 30,000 × 3 = <b>₹90,000</b>.<br>
(ii) Goodwill = 30,000 × 100/10 = <b>₹3,00,000</b>.<br>
(iii) Capitalised value = 90,000 × 100/10 = ₹9,00,000. Goodwill = 9,00,000 − 6,00,000 = <b>₹3,00,000</b>.</p>
<p class="ans">Methods (ii) and (iii) agree, which is a useful check.</p>
"""),
("A and B share profits 3 : 2. On 1 April 2026 they admit C for a 1/4 share; the new ratio is 2 : 1 : 1. C brings ₹1,00,000 as capital but only ₹18,000 of his share of goodwill in cash. The firm's goodwill is valued at ₹1,20,000. Goodwill already appears in the books at ₹20,000. Pass the journal entries. (4 marks)", """
<p><b>Working:</b> C's share of goodwill = 1,20,000 × 1/4 = ₹30,000; not brought = 30,000 − 18,000 = ₹12,000.<br>Sacrifice: A = 3/5 − 2/4 = 1/10; B = 2/5 − 1/4 = 3/20. Sacrificing ratio = 2 : 3.</p>
<table style="margin-bottom:14px"><tr><th>Date</th><th>Particulars</th><th>Dr. (₹)</th><th>Cr. (₹)</th></tr>
<tr><td>2026 Apr 1</td><td style="white-space:nowrap">A's Capital A/c Dr.</td><td>12,000</td><td></td></tr>
<tr><td></td><td style="white-space:nowrap">B's Capital A/c Dr.</td><td>8,000</td><td></td></tr>
<tr><td></td><td style="white-space:nowrap">&nbsp;&nbsp;To Goodwill A/c</td><td></td><td>20,000</td></tr>
<tr><td></td><td><i>(Being old goodwill written off in the old ratio 3 : 2)</i></td><td></td><td></td></tr>
<tr><td>Apr 1</td><td style="white-space:nowrap">Bank A/c Dr.</td><td>1,18,000</td><td></td></tr>
<tr><td></td><td style="white-space:nowrap">&nbsp;&nbsp;To C's Capital A/c</td><td></td><td>1,00,000</td></tr>
<tr><td></td><td style="white-space:nowrap">&nbsp;&nbsp;To Premium for Goodwill A/c</td><td></td><td>18,000</td></tr>
<tr><td></td><td><i>(Being capital and part of the premium brought in)</i></td><td></td><td></td></tr>
<tr><td>Apr 1</td><td style="white-space:nowrap">Premium for Goodwill A/c Dr.</td><td>18,000</td><td></td></tr>
<tr><td></td><td style="white-space:nowrap">C's Current A/c Dr.</td><td>12,000</td><td></td></tr>
<tr><td></td><td style="white-space:nowrap">&nbsp;&nbsp;To A's Capital A/c</td><td></td><td>12,000</td></tr>
<tr><td></td><td style="white-space:nowrap">&nbsp;&nbsp;To B's Capital A/c</td><td></td><td>18,000</td></tr>
<tr><td></td><td><i>(Being C's share of goodwill credited in the sacrificing ratio 2 : 3)</i></td><td></td><td></td></tr></table>
<p class="ans">Two different ratios are used: <b>old ratio</b> to write off the old goodwill, <b>sacrificing ratio</b> to credit the premium.</p>
"""),
("A and B share profits 3 : 2 with capitals of ₹2,50,000 and ₹1,50,000. Their General Reserve is ₹20,000. C is admitted for a 1/4 share and brings ₹1,50,000 as capital, but no premium for goodwill. Calculate the hidden goodwill and pass the entry for C's share of it. (3 marks)", """
<ol>
<li>Total capital of the firm based on C's capital = 1,50,000 × 4 = ₹6,00,000.</li>
<li>Net worth = 2,50,000 + 1,50,000 + 20,000 (reserve) + 1,50,000 = ₹5,70,000.</li>
<li>Hidden goodwill = 6,00,000 − 5,70,000 = <b>₹30,000</b>.</li>
<li>C's share = 30,000 × 1/4 = ₹7,500. The sacrificing ratio is the old ratio, 3 : 2.</li>
</ol>
<p class="ans"><b>Entry:</b><br>C's Current A/c Dr. 7,500<br>&nbsp;&nbsp;To A's Capital A/c 4,500<br>&nbsp;&nbsp;To B's Capital A/c 3,000<br>(Being C's share of hidden goodwill credited to the sacrificing partners)</p>
"""),
("A, B and C share profits in the ratio 5 : 3 : 2. From 1 April 2026 they decide to share equally. On that date the firm's goodwill is valued at ₹90,000, the General Reserve is ₹60,000, and revaluation of assets and liabilities shows a loss of ₹30,000. The partners do not want to change the book figures of the reserve, assets and liabilities. Pass a single adjusting entry. (3 marks)", """
<p>Net amount = 90,000 + 60,000 − 30,000 = ₹1,20,000.</p>
<table style="margin-bottom:14px"><tr><th></th><th>A</th><th>B</th><th>C</th></tr>
<tr><td>Old share</td><td>5/10 = 15/30</td><td>3/10 = 9/30</td><td>2/10 = 6/30</td></tr>
<tr><td>New share</td><td>1/3 = 10/30</td><td>1/3 = 10/30</td><td>1/3 = 10/30</td></tr>
<tr><td>Difference</td><td>5/30 sacrifice</td><td>1/30 gain</td><td>4/30 gain</td></tr>
<tr><td>Amount on ₹1,20,000</td><td>₹20,000 Cr.</td><td>₹4,000 Dr.</td><td>₹16,000 Dr.</td></tr></table>
<p class="ans"><b>Adjusting entry:</b><br>B's Capital A/c Dr. 4,000<br>C's Capital A/c Dr. 16,000<br>&nbsp;&nbsp;To A's Capital A/c 20,000<br>(Being goodwill, reserve and revaluation loss adjusted on change in the profit-sharing ratio)</p>
"""),
("A and B share profits 3 : 2. Their balance sheet on 31 March 2026 showed: Creditors ₹60,000; Workmen Compensation Reserve ₹20,000; General Reserve ₹30,000; Capitals: A ₹2,00,000, B ₹1,40,000; Bank ₹40,000; Debtors ₹80,000 less Provision for Doubtful Debts ₹4,000; Stock ₹64,000; Machinery ₹1,20,000; Building ₹1,50,000. On 1 April 2026 C was admitted for a 1/5 share on these terms: (a) goodwill of the firm is valued at ₹1,50,000 and C brings his share in cash; (b) building is increased by 20% and machinery reduced by 10%; (c) stock is valued at ₹60,000 and the provision is raised to 10% of debtors; (d) outstanding expenses of ₹2,000 are to be recorded; (e) the workmen's compensation claim is ₹8,000; (f) C brings capital in proportion to his share, based on the combined adjusted capital of A and B, and the capitals of A and B are then adjusted to the new ratio in cash. Prepare the Revaluation Account, Partners' Capital Accounts and the Balance Sheet of the new firm. (6 marks)", """
<p><b>Working notes</b></p>
<ol>
<li>New ratio: A = 3/5 × 4/5 = 12/25, B = 8/25, C = 5/25, i.e. <b>12 : 8 : 5</b>. Sacrificing ratio = 3 : 2.</li>
<li>C's premium = 1,50,000 × 1/5 = ₹30,000: A ₹18,000, B ₹12,000.</li>
<li>Workmen Compensation Reserve (WCR) left = 20,000 − 8,000 = ₹12,000: A ₹7,200, B ₹4,800.</li>
</ol>
<table style="margin-bottom:14px"><tr><th colspan="4">Revaluation Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Machinery A/c</td><td>12,000</td><td>By Building A/c</td><td>30,000</td></tr>
<tr><td>To Stock A/c</td><td>4,000</td><td></td><td></td></tr>
<tr><td>To Provision for Doubtful Debts A/c</td><td>4,000</td><td></td><td></td></tr>
<tr><td>To Outstanding Expenses A/c</td><td>2,000</td><td></td><td></td></tr>
<tr><td>To Profit transferred to Capital A/cs:<br>A (3/5) 4,800<br>B (2/5) 3,200</td><td>8,000</td><td></td><td></td></tr>
<tr><td></td><td><b>30,000</b></td><td></td><td><b>30,000</b></td></tr></table>
<table style="margin-bottom:14px;font-size:.78rem"><tr><th colspan="8">Partners' Capital Accounts (₹)</th></tr>
<tr><th>Dr.</th><th>A</th><th>B</th><th>C</th><th>Cr.</th><th>A</th><th>B</th><th>C</th></tr>
<tr><td>To Bank A/c (surplus)</td><td></td><td>4,000</td><td></td><td>By Balance b/d</td><td>2,00,000</td><td>1,40,000</td><td></td></tr>
<tr><td>To Balance c/d</td><td>2,52,000</td><td>1,68,000</td><td>1,05,000</td><td>By General Reserve A/c</td><td>18,000</td><td>12,000</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>By WCR A/c</td><td>7,200</td><td>4,800</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>By Revaluation A/c</td><td>4,800</td><td>3,200</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>By Premium for Goodwill A/c</td><td>18,000</td><td>12,000</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>By Bank A/c</td><td>4,000</td><td></td><td>1,05,000</td></tr>
<tr><td></td><td><b>2,52,000</b></td><td><b>1,72,000</b></td><td><b>1,05,000</b></td><td></td><td><b>2,52,000</b></td><td><b>1,72,000</b></td><td><b>1,05,000</b></td></tr></table>
<p><b>Capital adjustment.</b> Before the cash adjustment A = ₹2,48,000 and B = ₹1,72,000, together ₹4,20,000 for a 4/5 share. C's 1/5 share is one-fourth of that 4/5, so C's capital = 4,20,000 × 1/4 = <b>₹1,05,000</b>. Total = ₹5,25,000. Required: A = 5,25,000 × 12/25 = ₹2,52,000 (brings ₹4,000); B = 5,25,000 × 8/25 = ₹1,68,000 (withdraws ₹4,000).</p>
<p><b>Bank</b> = 40,000 + 30,000 + 1,05,000 + 4,000 − 4,000 = ₹1,75,000.</p>
<table style="margin-bottom:14px"><tr><th colspan="4">Balance Sheet of the new firm as at 1 April 2026</th></tr>
<tr><th>Liabilities</th><th>₹</th><th>Assets</th><th>₹</th></tr>
<tr><td>Creditors</td><td>60,000</td><td>Bank</td><td>1,75,000</td></tr>
<tr><td>Outstanding Expenses</td><td>2,000</td><td>Debtors 80,000<br>Less: Provision 8,000</td><td>72,000</td></tr>
<tr><td>Workmen Compensation Claim</td><td>8,000</td><td>Stock</td><td>60,000</td></tr>
<tr><td>Capitals:<br>A 2,52,000<br>B 1,68,000<br>C 1,05,000</td><td>5,25,000</td><td>Machinery</td><td>1,08,000</td></tr>
<tr><td></td><td></td><td>Building</td><td>1,80,000</td></tr>
<tr><td></td><td><b>5,95,000</b></td><td></td><td><b>5,95,000</b></td></tr></table>
<p class="ans"><b>Revaluation profit ₹8,000; capitals A ₹2,52,000, B ₹1,68,000, C ₹1,05,000 (12 : 8 : 5); Balance Sheet total ₹5,95,000.</b></p>
"""),
],
"mistakes": [
("Premium shared in the old ratio", "Crediting the premium for goodwill 3 : 2 because that is the old ratio.", "Use the sacrificing ratio. It equals the old ratio only when the new partner's share alone is given."),
("New partner given old profits", "Dividing General Reserve or revaluation profit among A, B and C in the new ratio.", "These belong to the old partners only, in the old ratio."),
("Fraction of share misread", "“A surrenders 1/3 of his share”: sacrifice = 1/3.", "Sacrifice = 1/3 × A's old share. With 3/5, it is 1/5."),
("Goodwill raised in the books", "Goodwill A/c Dr., To Old Partners' Capital A/cs when the new partner brings no premium.", "AS 26 allows only purchased goodwill. Debit the new partner's Current A/c and credit the sacrificing partners."),
("Whole WCR distributed", "Sharing ₹20,000 of reserve although there is a claim of ₹8,000.", "Keep the claim of ₹8,000 as a liability and distribute only ₹12,000."),
("“By” and “to” confused", "Provision raised to 10% of debtors: debiting Revaluation with the full ₹8,000.", "Debit only the increase over the existing provision: 8,000 − 4,000 = ₹4,000."),
("Overvalued by 20% worked on book value", "Stock ₹60,000 overvalued by 20%: new value = 60,000 − 12,000 = ₹48,000.", "Book value is 120% of true value: 60,000 × 100/120 = ₹50,000."),
],
"revision": [
"Reconstitution changes the agreement, not the firm: admission, change in ratio, retirement, death.",
"A new partner gets a share in assets (he brings capital) and in future profits (he brings a premium for goodwill).",
"Sacrifice = old share − new share; gain = new share − old share.",
"Only the new partner's share given: the sacrificing ratio is the old ratio.",
"Goodwill exists only if the firm earns more than normal profit; it is intangible, not fictitious.",
"Average profit method: add back abnormal losses, deduct abnormal gains.",
"Super profit = average profit − normal profit; normal profit = capital employed × normal rate/100.",
"Capitalisation: super profit × 100 ÷ normal rate of return.",
"AS 26: record goodwill only when money or money's worth is paid for it.",
"Old goodwill in the books: write off to the old partners in the old ratio.",
"Premium for goodwill: credit the sacrificing partners in the sacrificing ratio. Paid privately: no entry.",
"Premium not brought: debit the new partner's Current Account.",
"Reserves, accumulated profits and losses, and revaluation profit or loss: old partners, old ratio.",
"Revaluation Account: debit losses, credit gains.",
"WCR: keep the claim aside. IFR: cover the fall in investments first.",
"Change in ratio, books unchanged: one entry, gaining partner Dr., sacrificing partner Cr.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
