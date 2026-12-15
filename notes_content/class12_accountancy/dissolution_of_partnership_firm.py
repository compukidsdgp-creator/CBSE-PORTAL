"""Class 12 Accountancy (055) — Chapter 4: Dissolution of Partnership Firm (NCERT, CBSE 2026–27 syllabus, Unit 1)."""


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


def _modes():
    """The five ways in which a firm is dissolved, with sections of the Act."""
    rows = [("By agreement (Section 40)", "all partners consent, or a contract provides for it", "#eaf1fb", "#1a3a6b"),
            ("Compulsory (Section 41)", "business becomes unlawful; all, or all but one, insolvent", "#fdf3d9", "#8a5a00"),
            ("On certain contingencies (Section 42)", "term expires; venture ends; death; insolvency", "#e9f5f1", "#176152"),
            ("By notice (Section 43)", "partnership at will: one partner gives written notice", "#f3edfb", "#54328a"),
            ("By court (Section 44)", "insanity, incapacity, misconduct, breach, losses …", "#fdeceb", "#8f2018")]
    o = ['<svg viewBox="0 0 540 376" role="img" aria-labelledby="t-md" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-md">Chart of the five modes of dissolution of a partnership firm</title>',
         '<rect x="12" y="156" width="104" height="64" rx="8" fill="#1a3a6b"/>',
         '<g stroke="#1f2937" stroke-width="2" fill="none"><path d="M116 188 H138 M138 42 V334"/></g>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">',
         '<text x="64" y="184" text-anchor="middle" fill="#ffffff" font-weight="700" font-size="14">Dissolution</text>',
         '<text x="64" y="204" text-anchor="middle" fill="#ffffff" font-weight="700" font-size="14">of a firm</text>']
    for i, (a, b, fill, c) in enumerate(rows):
        y = 12 + 73 * i
        o.append(f'<path d="M138 {y + 30} H151" stroke="#1f2937" stroke-width="2"/><polygon points="160,{y + 30} 150,{y + 24} 150,{y + 36}" fill="#1f2937"/>')
        o.append(f'<rect x="160" y="{y}" width="368" height="60" rx="8" fill="{fill}" stroke="#1f2937" stroke-width="1.6"/>')
        o.append(f'<text x="172" y="{y + 25}" font-weight="700" font-size="14" fill="{c}">{a}</text><text x="172" y="{y + 46}" font-size="12.5">{b}</text>')
    o.append('</g></svg>')
    return "\n".join(o)


def _sorting():
    """Where each balance sheet item is transferred on dissolution."""
    rows = [(["Assets, incl. goodwill and prepaid", "expenses (not cash, bank, fictitious)"], ["Realisation A/c", "DEBIT side"], "#eaf1fb", "#1a3a6b"),
            (["Outside liabilities; provisions", "against assets; partner's wife's loan"], ["Realisation A/c", "CREDIT side"], "#e9f5f1", "#176152"),
            (["Partner's loan to the firm"], ["Its own account;", "paid from the bank"], "#f3edfb", "#54328a"),
            (["Reserves, accumulated profits,", "credit balances of current accounts"], ["Partners' Capital A/cs", "CREDIT side"], "#fdf3d9", "#8a5a00"),
            (["Accumulated losses, fictitious assets,", "debit balances of current accounts"], ["Partners' Capital A/cs", "DEBIT side"], "#fdeceb", "#8f2018"),
            (["Cash and bank balances"], ["Opening balance of", "the Bank A/c"], "#eef2f4", "#1f2937")]
    o = ['<svg viewBox="0 0 540 424" role="img" aria-labelledby="t-so" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-so">Chart showing the account to which each balance sheet item is transferred on dissolution</title>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">',
         '<text x="146" y="22" text-anchor="middle" font-weight="700" font-size="14">Item in the balance sheet</text>',
         '<text x="434" y="22" text-anchor="middle" font-weight="700" font-size="14">Goes to</text>']
    for i, (a, b, fill, c) in enumerate(rows):
        y = 34 + 65 * i
        o.append(f'<rect x="10" y="{y}" width="272" height="54" rx="8" fill="#ffffff" stroke="#1f2937" stroke-width="1.6"/>')
        o.append(f'<rect x="338" y="{y}" width="192" height="54" rx="8" fill="{fill}" stroke="#1f2937" stroke-width="1.6"/>')
        o.append(f'<path d="M282 {y + 27} H328" stroke="#1f2937" stroke-width="2"/><polygon points="338,{y + 27} 327,{y + 21} 327,{y + 33}" fill="#1f2937"/>')
        for x, ts, extra in ((146, a, ''), (434, b, f' font-weight="700" fill="{c}"')):
            y0 = y + (31 if len(ts) == 1 else 23)
            for j, t in enumerate(ts):
                o.append(f'<text x="{x}" y="{y0 + 18 * j}" text-anchor="middle"{extra}>{t}</text>')
    o.append('</g></svg>')
    return "\n".join(o)


CHAPTER = {
"slug": "dissolution-of-partnership-firm",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 4,
"title": "Dissolution of Partnership Firm",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Part A · Unit 1: Accounting for Partnership Firms",
"description": "CBSE Class 12 Accountancy Chapter 4 notes: dissolution of partnership and of firm, modes of dissolution, settlement of accounts, Realisation Account, journal entries, capital and bank accounts — with formats, solved questions and common mistakes.",
"glance": """
<p>When a firm is dissolved, its business stops for good. The assets are sold, the liabilities are paid, and whatever is left goes to the partners. This chapter explains when a firm is dissolved and the legal order of payment. It then shows how to close the books through the Realisation Account, the Partners' Capital Accounts and the Bank Account. The last account must close with no balance, which is a ready check on your answer.</p>
<ul>
  <li><b>Dissolution of partnership</b> compared with <b>dissolution of firm</b>.</li>
  <li><b>What is, and is not, transferred</b> to the Realisation Account (1 mark).</li>
  <li><b>Journal entries</b> for settling creditors, unrecorded items and partners' loans.</li>
  <li><b>Realisation expenses</b>: who bears them and who pays them.</li>
  <li><b>Realisation, Capital and Bank Accounts</b> (6 marks).</li>
</ul>
""",
"concepts": [
("Dissolution of partnership and dissolution of firm", """
<p><b>Dissolution of partnership</b> means that the existing agreement between the partners ends, but the <b>business may continue</b> under a new agreement. It happens on a change in the profit-sharing ratio, admission, retirement, death or insolvency of a partner, completion of the venture, or expiry of the agreed term, if the remaining partners carry on.</p>
<p><b>Dissolution of firm</b> means that the partnership between <b>all</b> the partners comes to an end (Section 39, Indian Partnership Act, 1932). The business is closed, the assets are disposed of and the liabilities are paid. So dissolution of a firm always dissolves the partnership, but dissolution of a partnership need not dissolve the firm.</p>
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Dissolution of partnership</th><th>Dissolution of firm</th></tr>
<tr><td>Business</td><td>Continues</td><td>Is closed</td></tr>
<tr><td>Assets and liabilities</td><td>Revalued; a new balance sheet is drawn</td><td>Assets are sold and liabilities are paid</td></tr>
<tr><td>Court's intervention</td><td>No; it is by mutual agreement</td><td>A court can order it</td></tr>
<tr><td>Economic relationship</td><td>Continues in a changed form</td><td>Comes to an end</td></tr>
<tr><td>Closure of books</td><td>Not required</td><td>All books are closed</td></tr></table>
"""),
("How a firm is dissolved", """
<p>The Act gives five modes of dissolution (Fig. 1):</p>
<ol>
  <li><b>By agreement:</b> all partners consent, or a contract between them provides for it.</li>
  <li><b>Compulsory dissolution:</b> all partners, or all except one, become insolvent; or the business becomes unlawful, for example when a partner becomes an alien enemy after war is declared.</li>
  <li><b>On certain contingencies</b> (unless the partners have agreed otherwise): the fixed term expires, the venture is completed, a partner dies, or a partner is adjudged insolvent.</li>
  <li><b>By notice:</b> in a <b>partnership at will</b>, any partner can dissolve the firm by giving <b>written</b> notice to all the others.</li>
  <li><b>By court:</b> a partner may file a suit on the ground of a partner's insanity, permanent incapacity, misconduct harmful to the business, persistent breach of the agreement, or transfer of his whole interest to a third party. The court may also act if the business can be carried on only at a loss, or on any other just and equitable ground.</li>
</ol>
"""),
("Settlement of accounts: Section 48", """
<p>Unless the partners have agreed otherwise, accounts are settled by these rules.</p>
<p><b>Losses</b>, including deficiencies of capital, are paid first out of <b>profits</b>, next out of <b>capital</b>, and lastly, if necessary, by the partners <b>individually in their profit-sharing ratio</b>.</p>
<p><b>Assets</b>, including any amounts partners bring in to make good a deficiency, are applied in this order:</p>
<ol>
  <li>debts of the firm to <b>third parties</b>, with secured loans paid ahead of unsecured creditors;</li>
  <li><b>partners' loans and advances</b> to the firm, rateably (proportionately) if the money is not enough;</li>
  <li><b>partners' capitals</b>, rateably;</li>
  <li>any <b>surplus</b>, to the partners in the profit-sharing ratio.</li>
</ol>
<p>A partner's loan is therefore paid <b>after</b> outsiders but <b>before</b> any partner's capital.</p>
"""),
("Firm's debts and private debts: Section 49", """
<p>When a partner has private debts as well, two rules apply:</p>
<ul>
  <li><b>Firm's property</b> is used first to pay the <b>firm's debts</b>. Only a partner's share of the surplus can be used for his private debts.</li>
  <li>A partner's <b>private property</b> is used first to pay his <b>private debts</b>. Only the surplus can be used for the firm's debts, if the firm's own assets fall short.</li>
</ul>
<p>The private property of a partner does not include the personal property of his wife and children.</p>
"""),
("The Realisation Account", """
<p>The <b>Realisation Account</b> is a nominal account prepared to find the <b>profit or loss on realisation of assets and payment of liabilities</b>. The assets and outside liabilities are transferred to it at <b>book value</b>, then what they actually fetch or cost is recorded, so the balance is the profit or loss (Fig. 3).</p>
<p>Before writing any entry, sort the balance sheet items (Fig. 2). The items that are <b>not</b> transferred to the Realisation Account are the ones most often tested:</p>
<ul>
  <li><b>Cash and bank balances:</b> they are already money, so there is nothing to realise.</li>
  <li><b>Fictitious assets</b>, such as Advertisement Suspense or a debit balance of Profit and Loss: they cannot be sold, so partners bear them.</li>
  <li><b>Reserves, accumulated profits and partners' capitals:</b> these belong to the partners.</li>
  <li><b>Partners' loans:</b> these have a separate place in the order of payment.</li>
</ul>
<p>Employees' Provident Fund <b>is</b> transferred, because it is an outside liability. A loan from a <b>partner's wife</b> or other relative is also an outside liability.</p>
"""),
("Opening entries: transferring assets and liabilities", """
<table style="margin-bottom:14px"><tr><th>Transaction</th><th>Journal entry</th></tr>
<tr><td>Transfer of assets at book value</td><td>Realisation A/c Dr.<br>&nbsp;&nbsp;To Assets A/cs (each by name)</td></tr>
<tr><td>Transfer of outside liabilities and provisions</td><td>Liabilities A/cs Dr. (each by name)<br>Provision for Doubtful Debts A/c Dr.<br>&nbsp;&nbsp;To Realisation A/c</td></tr></table>
<p>Debtors are transferred at the <b>gross</b> figure on the debit side, and the provision for doubtful debts goes to the credit side. The two accounts are separate in the ledger, so each must be closed. Provision for depreciation and Investment Fluctuation Reserve, which are also held against particular assets, are credited to the Realisation Account in the same way. If a <b>Workmen Compensation Reserve</b> has a claim against it, transfer the amount of the claim to the Realisation Account as a liability and the rest to the partners' capitals.</p>
"""),
("Assets realised and liabilities settled", """
<table style="margin-bottom:14px"><tr><th>Transaction</th><th>Journal entry</th></tr>
<tr><td>Asset sold, recorded or unrecorded</td><td>Bank A/c Dr.<br>&nbsp;&nbsp;To Realisation A/c</td></tr>
<tr><td>Asset taken over by a partner, recorded or unrecorded</td><td>Partner's Capital A/c Dr. (agreed value)<br>&nbsp;&nbsp;To Realisation A/c</td></tr>
<tr><td>Liability paid, recorded or unrecorded</td><td>Realisation A/c Dr. (amount paid)<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>Liability taken over by a partner</td><td>Realisation A/c Dr. (agreed amount)<br>&nbsp;&nbsp;To Partner's Capital A/c</td></tr></table>
<p>An <b>unrecorded</b> asset or liability is never transferred to the Realisation Account, because it has no ledger account to close. Only the amount realised or paid is recorded.</p>
<p><b>When the question is silent.</b> The CBSE syllabus lays down two rules: if the realised value of a <b>tangible</b> asset is not given, take it as realised at <b>book value</b>; if that of an <b>intangible</b> asset, such as goodwill, is not given, take it as <b>nil</b>. Liabilities with no other instruction are paid in full.</p>
"""),
("When a creditor accepts an asset", """
<p>The creditor and the asset are both already in the Realisation Account, one on each side, so the exchange itself needs no entry. Record only the cash that moves:</p>
<ul>
  <li><b>Full settlement:</b> <b>no entry</b>, whatever the book value of the asset.</li>
  <li><b>Part payment:</b> for the balance paid, Realisation A/c Dr., To Bank A/c. A creditor for ₹10,000 who accepts furniture at ₹8,000 is paid ₹2,000.</li>
  <li><b>Asset worth more than the debt:</b> the creditor pays the difference, so Bank A/c Dr., To Realisation A/c.</li>
</ul>
<p>Deduct such an asset before working out how much of that asset is left to sell, and deduct the creditor before applying any discount to the rest.</p>
"""),
("Realisation expenses and remuneration", """
<p>Ask two questions: <b>who bears</b> the expenses, and <b>who pays</b> them? The bearer is debited and the payer is credited. If the firm bears them, the debit is to the Realisation Account; if the firm pays them, the credit is to the Bank Account.</p>
<table style="margin-bottom:14px"><tr><th>Borne by</th><th>Paid by</th><th>Journal entry</th></tr>
<tr><td>Firm</td><td>Firm</td><td>Realisation A/c Dr.<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>Firm</td><td>Partner</td><td>Realisation A/c Dr.<br>&nbsp;&nbsp;To Partner's Capital A/c</td></tr>
<tr><td>Partner</td><td>Firm</td><td>Partner's Capital A/c Dr.<br>&nbsp;&nbsp;To Bank A/c</td></tr>
<tr><td>Partner</td><td>The same partner</td><td>No entry: it is his private payment</td></tr>
<tr><td>Partner X</td><td>Partner Y</td><td>X's Capital A/c Dr.<br>&nbsp;&nbsp;To Y's Capital A/c</td></tr></table>
<p>A partner may be given a <b>remuneration</b> (or commission) for carrying out the dissolution. It is an expense of the firm: Realisation A/c Dr., To Partner's Capital A/c. If he is to bear the expenses out of this amount, the actual expenses follow the table above. No entry is needed when he pays them himself. If a question says only that a partner is to bear the expenses, and not who paid them, assume that he paid them himself.</p>
"""),
("Partners' loans", """
<p>Keep three kinds of loan apart:</p>
<ul>
  <li><b>Loan from a partner to the firm</b> (liabilities side): not transferred to the Realisation Account. Partner's Loan A/c Dr., To Bank A/c.</li>
  <li><b>Loan from a partner's wife or relative:</b> an outside liability, transferred to the Realisation Account. If the partner agrees to pay it, his capital account is credited.</li>
  <li><b>Loan from the firm to a partner</b> (assets side): also kept out of the Realisation Account. When he repays it, Bank A/c Dr., To Loan to Partner A/c.</li>
</ul>
"""),
("Closing the books", """
<p><b>1. Transfer the realisation profit or loss</b> to the partners' capital accounts in the profit-sharing ratio. For a profit, Realisation A/c Dr., To Partners' Capital A/cs. Reverse the entry for a loss.</p>
<p><b>2. Transfer reserves and accumulated balances</b> in the profit-sharing ratio. General Reserve and undistributed profits are credited to the capital accounts; accumulated losses and fictitious assets are debited. If capitals are fixed, transfer each partner's current account balance to his capital account.</p>
<p><b>3. Settle the capital accounts</b> (Fig. 4). A partner whose account shows a debit balance brings in cash: Bank A/c Dr., To Partner's Capital A/c. A partner with a credit balance is paid: Partner's Capital A/c Dr., To Bank A/c.</p>
<p><b>4. Check the Bank Account</b> (Fig. 5). The payments to the partners must use up the whole balance. If the two sides do not agree, an entry has been missed or put on the wrong side. Final payments are made from each partner's own balance, <b>not</b> in the profit-sharing ratio.</p>
<p>If the total of sundry assets is missing from the question, find it as the balancing figure of the balance sheet on the date of dissolution (a memorandum balance sheet). Piecemeal distribution, sale to a company and insolvency of a partner are <b>not</b> in the CBSE syllabus.</p>
"""),
("Realisation Account and Revaluation Account", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Revaluation Account</th><th>Realisation Account</th></tr>
<tr><td>When prepared</td><td>Admission, retirement, death, change in ratio</td><td>Dissolution of the firm</td></tr>
<tr><td>Purpose</td><td>To find the profit or loss on changes in the values of assets and liabilities</td><td>To find the profit or loss on sale of assets and payment of liabilities</td></tr>
<tr><td>Amounts entered</td><td>Only the increase or decrease</td><td>Full book values, then the amounts realised and paid</td></tr>
<tr><td>Effect on the ledger</td><td>Asset and liability accounts continue</td><td>Asset and liability accounts are closed</td></tr>
<tr><td>How often</td><td>Each time the firm is reconstituted</td><td>Once in the life of the firm</td></tr></table>
"""),
],
"diagrams": [
("modes", "Modes of dissolution of a firm under the Indian Partnership Act, 1932. The contingencies in Section 42 apply unless the partners have agreed otherwise.", _modes()),
("sorting", "Sort the balance sheet before you start: where each item goes on dissolution. Unrecorded assets and liabilities are not transferred at all.", _sorting()),
("realisation-account", "Format of the Realisation Account, with partners A and B. Only one balancing item appears: profit on the debit side or loss on the credit side.",
 _account("t-ra", "Realisation Account", ["₹"], [
  ("To Sundry Assets A/cs", ["xxx"], "By Provision for", ["xxx"]),
  ("  (each, at book value)", [], "  Doubtful Debts A/c", []),
  ("To Bank A/c", ["xxx"], "By Sundry Liabilities A/cs", ["xxx"]),
  ("  (liabilities paid)", [], "  (each, at book value)", []),
  ("To Bank A/c (expenses)", ["xxx"], "By Bank A/c", ["xxx"]),
  ("To Partner's Capital A/c", ["xxx"], "  (assets sold)", []),
  ("  (liability taken over,", [], "By Partner's Capital A/c", ["xxx"]),
  ("  expenses, remuneration)", [], "  (asset taken over)", []),
  ("To Profit transferred to", [], "By Loss transferred to", []),
  ("  Capital A/cs:  A", ["xxx"], "  Capital A/cs:  A", ["xxx"]),
  ("  Capital A/cs:  B", ["xxx"], "  Capital A/cs:  B", ["xxx"]),
  ("", ["xxx"], "", ["xxx"])], part=200)),
("capital-accounts", "Partners' Capital Accounts on dissolution. (** Only one of the two appears: realisation loss on the debit side or profit on the credit side.) Here A is paid the final balance and B brings in a deficiency.",
 _account("t-ca", "Partners' Capital Accounts", ["A", "B"], [
  ("To P&amp;L A/c (Dr. balance)", ["xxx", "xxx"], "By Balance b/d", ["xxx", "xxx"]),
  ("To Realisation A/c", ["xxx", ""], "By General Reserve A/c", ["xxx", "xxx"]),
  ("  (asset taken over)", [], "By Realisation A/c", ["xxx", ""]),
  ("To Realisation A/c", ["xxx", "xxx"], "  (liability taken over)", []),
  ("  (loss) **", [], "By Realisation A/c", ["xxx", "xxx"]),
  ("To Bank A/c", ["xxx", ""], "  (profit) **", []),
  ("  (final payment)", [], "By Bank A/c", ["", "xxx"]),
  ("", [], "  (deficiency brought in)", []),
  ("", ["xxx", "xxx"], "", ["xxx", "xxx"])], w=560, part=168)),
("bank-account", "Format of the Bank Account. The payments follow the order in Section 48, and both sides must agree without any closing balance.",
 _account("t-ba", "Bank Account", ["₹"], [
  ("To Balance b/d", ["xxx"], "By Realisation A/c", ["xxx"]),
  ("To Realisation A/c", ["xxx"], "  (liabilities, expenses)", []),
  ("  (assets sold)", [], "By Partner's Loan A/c", ["xxx"]),
  ("To Partner's Capital A/c", ["xxx"], "By Partners' Capital A/cs", []),
  ("  (deficiency brought in)", [], "  (final payment):  A", ["xxx"]),
  ("", [], "  (final payment):  B", ["xxx"]),
  ("", ["xxx"], "", ["xxx"])], part=200)),
],
"formulas": [
("Realisation Account", "Finds profit or loss on realisation", "Prepared once, on dissolution"),
("Profit on realisation", "Cr. total − Dr. total, if positive", "₹5,00,000 − ₹4,80,000 = ₹20,000"),
("Loss on realisation", "Dr. total − Cr. total, if positive", "₹6,44,000 − ₹5,84,000 = ₹60,000"),
("Order of payment", "Outsiders → partners' loans → capitals → surplus", "Section 48"),
("Asset sold", "Bank Dr., To Realisation", "Computer sold for ₹8,000"),
("Asset taken over", "Partner's Capital Dr., To Realisation", "Car taken over at ₹50,000"),
("Liability paid", "Realisation Dr., To Bank", "₹60,000 less 5% = ₹57,000"),
("Liability taken over", "Realisation Dr., To Partner's Capital", "Wife's loan of ₹15,000"),
("Partner's loan", "Partner's Loan Dr., To Bank", "Not through Realisation"),
("Value not given", "Tangible: book value; intangible: nil", "Furniture ₹50,000; goodwill nil"),
("Missing sundry assets", "Capitals + Liabilities − Other assets", "₹2,00,000 − ₹20,000 = ₹1,80,000"),
("Partnership at will", "No fixed term; ends by written notice", "Section 43"),
],
"worked": [
("Which of the following is transferred to the Realisation Account on dissolution of a firm? (A) General Reserve (B) Bank balance (C) Employees' Provident Fund (D) Loan from a partner (1 mark)", """
<p class="ans"><b>(C) Employees' Provident Fund.</b> It is an outside liability. General Reserve goes to the partners' capital accounts, the bank balance opens the Bank Account, and a partner's loan is paid directly from the bank.</p>
"""),
("A firm's debtors are ₹60,000 and its provision for doubtful debts is ₹3,000. On dissolution, ₹10,000 of the debtors proved bad and the rest realised 90%. The amount debited to the Bank Account is: (A) ₹54,000 (B) ₹51,300 (C) ₹45,000 (D) ₹42,300 (1 mark)", """
<ol>
<li>Good debtors = 60,000 − 10,000 = ₹50,000.</li>
<li>Amount realised = 50,000 × 90/100 = ₹45,000.</li>
</ol>
<p class="ans"><b>(C) ₹45,000.</b> The provision is only a book figure. It has already been transferred to the credit side of the Realisation Account and does not change the cash received.</p>
"""),
("Distinguish between dissolution of partnership and dissolution of partnership firm on the basis of (i) continuation of business, (ii) settlement of assets and liabilities, and (iii) closure of books. (3 marks)", """
<table style="margin-bottom:14px"><tr><th>Basis</th><th>Dissolution of partnership</th><th>Dissolution of firm</th></tr>
<tr><td>(i) Continuation of business</td><td>The business continues under a new agreement.</td><td>The business is closed.</td></tr>
<tr><td>(ii) Assets and liabilities</td><td>They are revalued and a new balance sheet is prepared.</td><td>Assets are sold and liabilities are paid off.</td></tr>
<tr><td>(iii) Closure of books</td><td>Not required, as the business goes on.</td><td>All books of account are closed.</td></tr></table>
"""),
("A, B and C are dissolving their firm. Pass the journal entry or entries for realisation expenses of ₹6,000 in each separate case: (i) the expenses are borne by the firm and paid by A; (ii) A is allowed a remuneration of ₹10,000 and has to bear the expenses, which he pays himself; (iii) A is allowed a remuneration of ₹10,000 and has to bear the expenses, which the firm pays; (iv) the expenses are to be borne by B but are paid by C. (4 marks)", """
<table style="margin-bottom:14px"><tr><th>Case</th><th>Particulars</th><th>Dr. (₹)</th><th>Cr. (₹)</th></tr>
<tr><td>(i)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To A's Capital A/c<br><i>(Being expenses paid by A for the firm)</i></td><td>6,000</td><td><br>6,000</td></tr>
<tr><td>(ii)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To A's Capital A/c<br><i>(Being remuneration allowed to A)</i></td><td>10,000</td><td><br>10,000</td></tr>
<tr><td>(iii)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To A's Capital A/c<br><i>(Being remuneration allowed to A)</i></td><td>10,000</td><td><br>10,000</td></tr>
<tr><td></td><td style="white-space:nowrap">A's Capital A/c Dr.<br>&nbsp;&nbsp;To Bank A/c<br><i>(Being A's expenses paid by the firm)</i></td><td>6,000</td><td><br>6,000</td></tr>
<tr><td>(iv)</td><td style="white-space:nowrap">B's Capital A/c Dr.<br>&nbsp;&nbsp;To C's Capital A/c<br><i>(Being B's expenses paid by C)</i></td><td>6,000</td><td><br>6,000</td></tr></table>
<p class="ans">In case (ii) no entry is passed for the ₹6,000, because A pays his own expense from his private funds.</p>
"""),
("A and B are partners. On dissolution of their firm, the assets (other than cash and bank) and outside liabilities have been transferred to the Realisation Account. Pass journal entries for the following: (i) Of the creditors of ₹50,000, one creditor for ₹26,000 accepted machinery at ₹20,000 and the balance in cash; the remaining creditors were paid at a discount of 5%. (ii) A creditor for an unrecorded liability of ₹4,000 was paid in full. (iii) A agreed to pay his wife's loan of ₹15,000. (iv) B's loan to the firm of ₹25,000 was repaid. (v) An unrecorded computer was sold for ₹8,000. (4 marks)", """
<p><b>Working for (i):</b> paid to the first creditor = 26,000 − 20,000 = ₹6,000. Remaining creditors = 50,000 − 26,000 = ₹24,000, paid at 95% = ₹22,800. Total = ₹28,800.</p>
<table style="margin-bottom:14px"><tr><th></th><th>Particulars</th><th>Dr. (₹)</th><th>Cr. (₹)</th></tr>
<tr><td>(i)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To Bank A/c<br><i>(Being creditors settled)</i></td><td>28,800</td><td><br>28,800</td></tr>
<tr><td>(ii)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To Bank A/c<br><i>(Being unrecorded liability paid)</i></td><td>4,000</td><td><br>4,000</td></tr>
<tr><td>(iii)</td><td style="white-space:nowrap">Realisation A/c Dr.<br>&nbsp;&nbsp;To A's Capital A/c<br><i>(Being wife's loan taken over by A)</i></td><td>15,000</td><td><br>15,000</td></tr>
<tr><td>(iv)</td><td style="white-space:nowrap">B's Loan A/c Dr.<br>&nbsp;&nbsp;To Bank A/c<br><i>(Being B's loan repaid)</i></td><td>25,000</td><td><br>25,000</td></tr>
<tr><td>(v)</td><td style="white-space:nowrap">Bank A/c Dr.<br>&nbsp;&nbsp;To Realisation A/c<br><i>(Being unrecorded computer sold)</i></td><td>8,000</td><td><br>8,000</td></tr></table>
<p class="ans">No entry is passed for the machinery given to the creditor. Only the cash paid is recorded.</p>
"""),
("A and B, equal partners with capitals of ₹60,000 each, dissolve their firm. The firm owes ₹1,80,000 to creditors and ₹50,000 to A for a loan. The assets, including cash, realise ₹3,00,000. B wants his capital to be paid before A's loan. A's private creditors want to be paid directly out of the firm's property. Are they right? How will the ₹3,00,000 be applied? (3 marks)", """
<p>Neither claim is right.</p>
<ul>
<li><b>B's claim:</b> under Section 48, a partner's loan is paid after outside debts but <b>before</b> any partner's capital.</li>
<li><b>A's private creditors:</b> under Section 49, the firm's property is used first for the <b>firm's debts</b>. They can look only to what A receives.</li>
</ul>
<p>Loss = (60,000 + 60,000 + 1,80,000 + 50,000) − 3,00,000 = ₹50,000, or ₹25,000 each. Each partner's final capital = 60,000 − 25,000 = ₹35,000.</p>
<p class="ans"><b>Order of payment:</b> creditors ₹1,80,000; A's loan ₹50,000; capitals A ₹35,000 and B ₹35,000. Total = <b>₹3,00,000</b>.</p>
"""),
("P and Q share profits in the ratio 3 : 2. On 31 March 2026, the date of dissolution, their capitals were P ₹1,20,000 and Q ₹20,000, creditors were ₹60,000, the Profit and Loss Account had a debit balance of ₹16,000 and cash was ₹4,000. The sundry assets realised ₹1,10,000. Creditors were paid ₹57,000 in full settlement and realisation expenses were ₹3,000. Prepare the Realisation Account, Partners' Capital Accounts and Cash Account. (6 marks)", """
<p><b>Working: sundry assets (balancing figure).</b> Capitals 1,40,000 + Creditors 60,000 = ₹2,00,000. Sundry assets = 2,00,000 − 16,000 − 4,000 = <b>₹1,80,000</b>.</p>
<table style="margin-bottom:14px"><tr><th colspan="4">Realisation Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Sundry Assets A/c</td><td>1,80,000</td><td>By Creditors A/c</td><td>60,000</td></tr>
<tr><td>To Cash A/c (creditors)</td><td>57,000</td><td>By Cash A/c (assets realised)</td><td>1,10,000</td></tr>
<tr><td>To Cash A/c (expenses)</td><td>3,000</td><td>By Loss transferred to Capital A/cs:<br>P (3/5) 42,000<br>Q (2/5) 28,000</td><td>70,000</td></tr>
<tr><td></td><td><b>2,40,000</b></td><td></td><td><b>2,40,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="6">Partners' Capital Accounts (₹)</th></tr>
<tr><th>Dr.</th><th>P</th><th>Q</th><th>Cr.</th><th>P</th><th>Q</th></tr>
<tr><td>To Profit and Loss A/c</td><td>9,600</td><td>6,400</td><td>By Balance b/d</td><td>1,20,000</td><td>20,000</td></tr>
<tr><td>To Realisation A/c (loss)</td><td>42,000</td><td>28,000</td><td>By Cash A/c (deficiency)</td><td></td><td>14,400</td></tr>
<tr><td>To Cash A/c (final payment)</td><td>68,400</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td><b>1,20,000</b></td><td><b>34,400</b></td><td></td><td><b>1,20,000</b></td><td><b>34,400</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="4">Cash Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Balance b/d</td><td>4,000</td><td>By Realisation A/c (creditors)</td><td>57,000</td></tr>
<tr><td>To Realisation A/c (assets)</td><td>1,10,000</td><td>By Realisation A/c (expenses)</td><td>3,000</td></tr>
<tr><td>To Q's Capital A/c</td><td>14,400</td><td>By P's Capital A/c</td><td>68,400</td></tr>
<tr><td></td><td><b>1,28,400</b></td><td></td><td><b>1,28,400</b></td></tr></table>
<p class="ans"><b>Loss on realisation ₹70,000; Q brings in ₹14,400; P is paid ₹68,400.</b></p>
"""),
("X and Y share profits in the ratio 3 : 2. Their balance sheet on 31 March 2026, the date of dissolution, showed: Creditors ₹80,000; Bills Payable ₹20,000; Mrs X's Loan ₹30,000; Y's Loan ₹40,000; General Reserve ₹50,000; Investment Fluctuation Reserve ₹10,000; Capitals: X ₹2,00,000, Y ₹1,50,000; Bank ₹35,000; Debtors ₹90,000 less Provision for Doubtful Debts ₹5,000; Stock ₹1,20,000; Investments ₹60,000; Furniture ₹50,000; Machinery ₹1,80,000; Goodwill ₹30,000; Advertisement Suspense ₹20,000. Terms: (a) X took over half the investments at 10% less than book value and the rest were sold for ₹32,000; (b) debtors realised ₹84,000 and machinery ₹1,50,000; (c) a creditor for ₹20,000 accepted stock of book value ₹24,000 in full settlement and the remaining stock was sold for ₹90,000; (d) the other creditors allowed a 5% discount and bills payable were paid in full; (e) X agreed to pay Mrs X's loan; (f) Y took over an unrecorded computer at ₹6,000, and an unrecorded repair bill of ₹4,000 was paid; (g) realisation expenses of ₹3,000, to be borne by the firm, were paid by Y. No information is given about the realisation of furniture and goodwill. Prepare the Realisation Account, Partners' Capital Accounts and Bank Account. (6 marks)", """
<p><b>Working notes</b></p>
<ol>
<li>Investments taken over by X = 60,000 × 1/2 × 90% = ₹27,000.</li>
<li>Other creditors = (80,000 − 20,000) × 95% = ₹57,000. There is no entry for the creditor who accepted stock.</li>
<li>Furniture is tangible, so it is taken as realised at book value, ₹50,000. Goodwill is intangible, so it is taken as nil.</li>
</ol>
<table style="margin-bottom:14px"><tr><th colspan="4">Realisation Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Debtors A/c</td><td>90,000</td><td>By Provision for Doubtful Debts A/c</td><td>5,000</td></tr>
<tr><td>To Stock A/c</td><td>1,20,000</td><td>By Creditors A/c</td><td>80,000</td></tr>
<tr><td>To Investments A/c</td><td>60,000</td><td>By Bills Payable A/c</td><td>20,000</td></tr>
<tr><td>To Furniture A/c</td><td>50,000</td><td>By Mrs X's Loan A/c</td><td>30,000</td></tr>
<tr><td>To Machinery A/c</td><td>1,80,000</td><td>By Investment Fluctuation Reserve A/c</td><td>10,000</td></tr>
<tr><td>To Goodwill A/c</td><td>30,000</td><td>By Bank A/c:<br>Investments 32,000<br>Debtors 84,000<br>Stock 90,000<br>Machinery 1,50,000<br>Furniture 50,000</td><td>4,06,000</td></tr>
<tr><td>To X's Capital A/c (Mrs X's loan)</td><td>30,000</td><td>By X's Capital A/c (investments)</td><td>27,000</td></tr>
<tr><td>To Bank A/c:<br>Creditors 57,000<br>Bills payable 20,000<br>Repair bill 4,000</td><td>81,000</td><td>By Y's Capital A/c (computer)</td><td>6,000</td></tr>
<tr><td>To Y's Capital A/c (expenses)</td><td>3,000</td><td>By Loss transferred to Capital A/cs:<br>X (3/5) 36,000<br>Y (2/5) 24,000</td><td>60,000</td></tr>
<tr><td></td><td><b>6,44,000</b></td><td></td><td><b>6,44,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="6">Partners' Capital Accounts (₹)</th></tr>
<tr><th>Dr.</th><th>X</th><th>Y</th><th>Cr.</th><th>X</th><th>Y</th></tr>
<tr><td>To Advertisement Suspense A/c</td><td>12,000</td><td>8,000</td><td>By Balance b/d</td><td>2,00,000</td><td>1,50,000</td></tr>
<tr><td>To Realisation A/c (assets taken over)</td><td>27,000</td><td>6,000</td><td>By General Reserve A/c</td><td>30,000</td><td>20,000</td></tr>
<tr><td>To Realisation A/c (loss)</td><td>36,000</td><td>24,000</td><td>By Realisation A/c (Mrs X's loan)</td><td>30,000</td><td></td></tr>
<tr><td>To Bank A/c (final payment)</td><td>1,85,000</td><td>1,35,000</td><td>By Realisation A/c (expenses)</td><td></td><td>3,000</td></tr>
<tr><td></td><td><b>2,60,000</b></td><td><b>1,73,000</b></td><td></td><td><b>2,60,000</b></td><td><b>1,73,000</b></td></tr></table>
<table style="margin-bottom:14px"><tr><th colspan="4">Bank Account</th></tr>
<tr><th>Dr. Particulars</th><th>₹</th><th>Cr. Particulars</th><th>₹</th></tr>
<tr><td>To Balance b/d</td><td>35,000</td><td>By Realisation A/c (liabilities paid)</td><td>81,000</td></tr>
<tr><td>To Realisation A/c (assets sold)</td><td>4,06,000</td><td>By Y's Loan A/c</td><td>40,000</td></tr>
<tr><td></td><td></td><td>By X's Capital A/c</td><td>1,85,000</td></tr>
<tr><td></td><td></td><td>By Y's Capital A/c</td><td>1,35,000</td></tr>
<tr><td></td><td><b>4,41,000</b></td><td></td><td><b>4,41,000</b></td></tr></table>
<p class="ans"><b>Loss on realisation ₹60,000; final payments X ₹1,85,000 and Y ₹1,35,000; Bank Account total ₹4,41,000.</b></p>
"""),
],
"mistakes": [
("Net debtors transferred", "To Debtors A/c ₹85,000 (90,000 − 5,000).", "Debit gross debtors ₹90,000 and credit the provision ₹5,000. Each account must be closed."),
("Partner's loan put in Realisation", "By Y's Loan A/c in the Realisation Account.", "Y's Loan A/c Dr., To Bank A/c. Only a loan from a partner's wife or relative goes to Realisation."),
("Entry passed for an asset given to a creditor", "Creditors A/c Dr., To Stock A/c when stock is accepted in full settlement.", "No entry. Both are already in the Realisation Account."),
("Unrecorded asset debited first", "To Computer A/c (unrecorded) on the debit side of Realisation.", "Record only the sale or takeover, on the credit side."),
("Reserve credited to Realisation", "By General Reserve A/c ₹50,000 in the Realisation Account.", "Credit General Reserve to the partners' capital accounts in the profit-sharing ratio."),
("Partner's private expenses recorded", "Realisation A/c Dr., To A's Capital A/c for expenses A had agreed to bear and paid himself.", "No entry for these expenses. Record only the remuneration allowed to A, if any."),
("Final cash shared in the profit-sharing ratio", "Dividing the closing bank balance 3 : 2 between the partners.", "Pay each partner the balance of his own capital account."),
],
"revision": [
"Dissolution of a firm ends the business; dissolution of a partnership ends only the old agreement.",
"Dissolution of a firm always dissolves the partnership, but not the other way round.",
"Five modes: agreement, compulsory, contingencies, notice (partnership at will), court.",
"Section 48, losses: first profits, then capital, then partners individually in the profit-sharing ratio.",
"Section 48, assets: outsiders, partners' loans, partners' capitals, then surplus.",
"Section 49: firm's property first for the firm's debts; private property first for private debts.",
"Realisation Account: assets on the debit, liabilities and provisions on the credit, both at book value.",
"Not transferred: cash, bank, fictitious assets, reserves, capitals and partners' loans.",
"Loan from a partner's wife is an outside liability: transfer it to the Realisation Account.",
"Creditor accepts an asset in full settlement: no entry.",
"Unrecorded items: record only the amount realised or paid.",
"Expenses: debit whoever bears them, credit whoever pays them.",
"Partner bears and pays the expenses himself: no entry.",
"Value not given: tangible asset at book value, intangible asset at nil.",
"Realisation profit or loss goes to the capital accounts in the profit-sharing ratio.",
"The Bank Account must close with no balance.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
