"""Class 12 Accountancy (055) — Chapter 7: Financial Statements of a Company (NCERT, CBSE 2026–27 syllabus, Part B)."""

T = '<table style="margin-bottom:14px">'


def _statement(tid, title, sub, rows, w=560, step=22):
    """A vertical statement (Particulars | Note No. | current | previous year). rows = (indent 0/1/2, text, style)."""
    top, hh = 62, 38
    h = top + hh + step * len(rows) + 14
    c1, c2, c3 = w - 188, w - 138, w - 73
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">',
         f'<title id="{tid}">{title}</title>',
         f'<rect x="8" y="{top}" width="{w - 16}" height="{hh}" fill="#e8edf6"/>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937">',
         f'<text x="{w / 2}" y="22" text-anchor="middle" font-weight="700" font-size="14.5">{title}</text>',
         f'<text x="{w / 2}" y="42" text-anchor="middle">{sub}</text>',
         f'<text x="16" y="{top + 23}" font-weight="700">Particulars</text>']
    for x, a, b in (((c1 + c2) / 2, "Note", "No."), ((c2 + c3) / 2, "Current", "year (₹)"), ((c3 + w - 8) / 2, "Previous", "year (₹)")):
        o.append(f'<text x="{x}" y="{top + 16}" text-anchor="middle" font-weight="700" font-size="11.5">{a}</text>'
                 f'<text x="{x}" y="{top + 31}" text-anchor="middle" font-weight="700" font-size="11.5">{b}</text>')
    lines = []
    for i, (ind, text, st) in enumerate(rows):
        y0 = top + hh + step * i
        if st == "head":
            o.append(f'<rect x="9" y="{y0 + 1}" width="{c1 - 10}" height="{step - 1}" fill="#fbf3d9"/>')
        bold = ' font-weight="700"' if st else ""
        o.append(f'<text x="{16 + 16 * ind}" y="{y0 + 15.5}"{bold}>{text}</text>')
        if st == "total":
            lines.append(f"M{c2} {y0} H{w - 8} M{c2} {y0 + step - 2} H{w - 8} M{c2} {y0 + step + 1} H{w - 8}")
    o.append('</g><g fill="none" stroke="#1f2937">'
             f'<path stroke-width="1.6" d="M8 {top} H{w - 8} V{h - 10} H8 Z M8 {top + hh} H{w - 8}"/>'
             f'<path stroke="#9ca3af" d="M{c1} {top} V{h - 10} M{c2} {top} V{h - 10} M{c3} {top} V{h - 10}"/>'
             f'<path stroke-width="1.2" d="{" ".join(lines)}"/></g></svg>')
    return "\n".join(o)


BALANCE_SHEET = _statement("t-bs", "Balance Sheet", "of ……… Ltd. as at 31 March, ………", [
    (0, "I. EQUITY AND LIABILITIES", "head"),
    (0, "1. Shareholders’ Funds", "b"),
    (1, "(a) Share Capital", ""), (1, "(b) Reserves and Surplus", ""), (1, "(c) Money received against share warrants", ""),
    (0, "2. Share Application Money pending allotment", "b"),
    (0, "3. Non-Current Liabilities", "b"),
    (1, "(a) Long-term Borrowings", ""), (1, "(b) Deferred Tax Liabilities (Net)", ""),
    (1, "(c) Other Long-term Liabilities", ""), (1, "(d) Long-term Provisions", ""),
    (0, "4. Current Liabilities", "b"),
    (1, "(a) Short-term Borrowings", ""), (1, "(b) Trade Payables", ""),
    (1, "(c) Other Current Liabilities", ""), (1, "(d) Short-term Provisions", ""),
    (0, "Total", "total"),
    (0, "II. ASSETS", "head"),
    (0, "1. Non-Current Assets", "b"),
    (1, "(a) Property, Plant and Equipment", ""), (2, "&#160;and Intangible Assets", ""),
    (2, "(i) Property, Plant and Equipment", ""), (2, "(ii) Intangible Assets", ""),
    (2, "(iii) Capital Work-in-Progress", ""), (2, "(iv) Intangible Assets under Development", ""),
    (1, "(b) Non-Current Investments", ""), (1, "(c) Deferred Tax Assets (Net)", ""),
    (1, "(d) Long-term Loans and Advances", ""), (1, "(e) Other Non-Current Assets", ""),
    (0, "2. Current Assets", "b"),
    (1, "(a) Current Investments", ""), (1, "(b) Inventories", ""), (1, "(c) Trade Receivables", ""),
    (1, "(d) Cash and Cash Equivalents", ""), (1, "(e) Short-term Loans and Advances", ""),
    (1, "(f) Other Current Assets", ""),
    (0, "Total", "total"),
])

PROFIT_LOSS = _statement("t-pl", "Statement of Profit and Loss", "of ……… Ltd. for the year ended 31 March, ………", [
    (0, "I. Revenue from Operations", "b"),
    (0, "II. Other Income", "b"),
    (0, "III. Total Income (I + II)", "total"),
    (0, "IV. Expenses", "b"),
    (1, "Cost of Materials Consumed", ""), (1, "Purchases of Stock-in-Trade", ""),
    (1, "Changes in Inventories of Finished Goods,", ""), (2, "Work-in-Progress and Stock-in-Trade", ""),
    (1, "Employee Benefits Expense", ""), (1, "Finance Costs", ""),
    (1, "Depreciation and Amortisation Expense", ""), (1, "Other Expenses", ""),
    (0, "Total Expenses", "total"),
    (0, "V. Profit before Tax (III − IV)", "b"),
    (0, "VI. Less: Tax", ""),
    (0, "VII. Profit after Tax (V − VI)", "total"),
])


def _flow():
    qs = [("1. Will it be realised, used up or settled", "in the normal operating cycle?"),
          ("2. Is it held mainly for trading?", ""),
          ("3. Will it be realised, or is it due,", "within 12 months of the balance sheet date?"),
          ("4. Asset: is it cash or a cash equivalent?*", "Liability: no right to delay payment for 12 months?")]
    o = ['<svg viewBox="0 0 560 448" role="img" aria-labelledby="t-fl" xmlns="http://www.w3.org/2000/svg">',
         '<title id="t-fl">Flowchart: is an item current or non-current?</title>',
         '<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>',
         '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">',
         '<rect x="70" y="12" width="230" height="32" rx="16" fill="#1a3a6b"/><text x="185" y="33" text-anchor="middle" fill="#fff" font-weight="700">Take any asset or liability</text>']
    L = '<line x1="{}" y1="{}" x2="{}" y2="{}" stroke="#374151" stroke-width="1.6" marker-end="url(#fa)"/>'
    o.append(L.format(185, 44, 185, 68))
    for i, (a, b) in enumerate(qs):
        y = 70 + i * 78
        o.append(f'<rect x="12" y="{y}" width="346" height="50" rx="8" fill="#eef3fb" stroke="#1a3a6b" stroke-width="1.6"/>')
        if b:
            o.append(f'<text x="185" y="{y + 21}" text-anchor="middle">{a}</text><text x="185" y="{y + 38}" text-anchor="middle">{b}</text>')
        else:
            o.append(f'<text x="185" y="{y + 30}" text-anchor="middle">{a}</text>')
        o.append(L.format(358, y + 25, 436, y + 25) + f'<text x="396" y="{y + 18}" text-anchor="middle" font-weight="700" fill="#237d69">Yes</text>')
        o.append(L.format(185, y + 50, 185, y + 76) + f'<text x="194" y="{y + 68}" font-weight="700" fill="#b42318">No</text>')
    o.append('<rect x="438" y="70" width="110" height="284" rx="10" fill="#e3f4ee" stroke="#237d69" stroke-width="1.8"/>'
             '<text x="493" y="208" text-anchor="middle" font-weight="700" font-size="15" fill="#176351">CURRENT</text><text x="493" y="228" text-anchor="middle">(one “Yes”</text><text x="493" y="245" text-anchor="middle">is enough)</text>')
    o.append('<rect x="70" y="382" width="230" height="36" rx="10" fill="#fdecea" stroke="#b42318" stroke-width="1.8"/>'
             '<text x="185" y="405" text-anchor="middle" font-weight="700" font-size="15" fill="#8f1d13">NON-CURRENT</text>'
             '<text x="12" y="440" font-size="12">* Unless it is restricted from being used for at least 12 months.</text></g></svg>')
    return "\n".join(o)


def _capital_note():
    rows = [("Authorised Capital", "", "b"), ("…… Equity Shares of ₹… each", "xxx", "sum"),
            ("Issued Capital", "", "b"), ("…… Equity Shares of ₹… each", "xxx", "sum"),
            ("Subscribed Capital", "", "b"),
            ("Subscribed and fully paid", "", "i"), ("…… Equity Shares of ₹… each, fully called-up", "xxx", ""),
            ("Subscribed but not fully paid", "", "i"), ("…… Equity Shares of ₹… each, called-up amount", "xxx", ""),
            ("Less: Calls-in-Arrears", "(xxx)", ""), ("Add: Forfeited Shares A/c", "xxx", ""),
            ("To be shown in the Balance Sheet", "xxx", "tot")]
    w, top, step = 540, 36, 25
    h = top + 28 + step * len(rows) + 12
    o = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="t-sc" xmlns="http://www.w3.org/2000/svg"><title id="t-sc">Notes to Accounts: Share Capital</title>',
         f'<rect x="8" y="{top}" width="{w - 16}" height="28" fill="#e8edf6"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">',
         f'<text x="{w / 2}" y="22" text-anchor="middle" font-weight="700" font-size="14.5">Notes to Accounts (Note 1: Share Capital)</text>',
         f'<text x="16" y="{top + 19}" font-weight="700">Particulars</text><text x="{w - 69}" y="{top + 19}" text-anchor="middle" font-weight="700">₹</text>']
    p = ""
    for i, (t, a, s) in enumerate(rows):
        y = top + 28 + step * i
        f = ' font-weight="700"' if s in ("b", "tot") else ' font-style="italic"' if s == "i" else ""
        x = 16 if s in ("b", "tot") else 32
        o.append(f'<text x="{x}" y="{y + 17}"{f}>{t}</text>' + (f'<text x="{w - 69}" y="{y + 17}" text-anchor="middle"{f if s == "tot" else ""}>{a}</text>' if a else ""))
        if s in ("sum", "tot"):
            p += f"M{w - 130} {y} H{w - 8} M{w - 130} {y + step - 3} H{w - 8} M{w - 130} {y + step} H{w - 8} "
    o.append(f'</g><g fill="none" stroke="#1f2937"><path stroke-width="1.6" d="M8 {top} H{w - 8} V{h - 8} H8 Z M8 {top + 28} H{w - 8} M{w - 130} {top} V{h - 8}"/><path stroke-width="1.1" d="{p}"/></g></svg>')
    return "\n".join(o)


CHAPTER = {
"slug": "financial-statements-of-a-company",
"class": "12", "subject": "Accountancy", "subject_slug": "accountancy", "number": 7,
"title": "Financial Statements of a Company",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part B · Analysis of Financial Statements",
"description": "CBSE Class 12 Accountancy Chapter 7 notes: meaning, nature and uses of financial statements, Balance Sheet and Statement of Profit and Loss as per Schedule III, major heads and sub-heads — with formats, solved questions and common mistakes.",
"glance": """
<p>A company reports its results in a fixed form so that every reader can compare one year, or one company, with another. This chapter explains what financial statements are and why they matter. It then takes you through the two forms given in Schedule III to the Companies Act, 2013: the Balance Sheet and the Statement of Profit and Loss. Most marks come from placing an item under the correct major head and sub-head.</p>
<ul>
  <li><b>Major head and sub-head</b> of given items (3 marks in the 2026–27 sample paper).</li>
  <li><b>Current or non-current</b>, using the operating cycle and the 12-month test.</li>
  <li><b>Share Capital</b> in the Balance Sheet, with Notes to Accounts.</li>
  <li><b>Heads of income and expense</b> in the Statement of Profit and Loss.</li>
  <li><b>Nature, uses and limitations</b> of financial statements.</li>
</ul>
""",
"concepts": [
("Meaning of financial statements", """
<p><b>Financial statements</b> are the formal annual reports through which a company's management communicates financial information to its owners and to outsiders such as lenders, investors, employees and the government. They are the end products of the accounting process.</p>
<p>The two basic statements in this chapter are the <b>Balance Sheet</b>, which shows the financial position <b>on a particular date</b>, and the <b>Statement of Profit and Loss</b>, which shows the result of operations <b>for a period</b>. <b>Notes to Accounts</b> give the details behind each figure and are part of the statements. The Cash Flow Statement is a separate chapter.</p>
"""),
("Nature of financial statements", """
<p>Financial statements combine recorded facts with conventions, postulates and judgement. A board answer should explain each:</p>
<ol>
  <li><b>Recorded facts.</b> They are prepared from amounts already in the books, at original cost. They do not show current market values or replacement cost.</li>
  <li><b>Accounting conventions.</b> Inventory is valued at cost or net realisable value, whichever is lower. Under the convention of materiality, small items such as pens are written off as expenses in the year of purchase.</li>
  <li><b>Postulates (assumptions).</b> The business is assumed to continue (going concern), the value of money is assumed to be stable (money measurement), and revenue is recorded when the sale is made (realisation).</li>
  <li><b>Personal judgements.</b> Depreciation, the provision for doubtful debts and the method of valuing inventory all depend on estimates.</li>
</ol>
"""),
("Objectives of financial statements", """
<p>The main purpose is to help users take decisions. To do this, financial statements:</p>
<ul>
  <li>give information about the <b>economic resources and obligations</b> of the business;</li>
  <li>show its <b>earning capacity</b>;</li>
  <li>help in judging the amount, timing and uncertainty of <b>cash flows</b>;</li>
  <li>help in judging the <b>effectiveness of management</b>;</li>
  <li>report activities of the business that <b>affect society</b>;</li>
  <li>disclose the <b>accounting policies</b> followed and any change in them.</li>
</ul>
"""),
("The Balance Sheet and Schedule III", """
<p>The form of a company's financial statements is laid down in <b>Schedule III to the Companies Act, 2013</b>. It does not apply to banking and insurance companies or to others whose form is prescribed by another Act. Its main features are:</p>
<ul>
  <li><b>Vertical form:</b> Equity and Liabilities come first, then Assets (Fig. 1). The horizontal form is not allowed.</li>
  <li><b>Two years' figures:</b> the current and the previous reporting period appear side by side.</li>
  <li><b>Current and non-current</b> items must be shown separately.</li>
  <li><b>Notes to Accounts:</b> the face of the Balance Sheet carries totals. Details are given in numbered notes.</li>
  <li><b>Accounting Standards prevail</b> if they conflict with Schedule III.</li>
  <li><b>Rounding off:</b> if total income is less than ₹100 crore, figures are rounded off to the nearest hundreds, thousands, lakhs or millions; if it is ₹100 crore or more, to the nearest lakhs, millions or crores. The same unit is used throughout.</li>
</ul>
"""),
("Current and non-current items", """
<p>The <b>operating cycle</b> is the time between acquiring assets for processing and realising them in cash or cash equivalents. If it cannot be identified, it is taken as <b>12 months</b>.</p>
<p>An <b>asset is current</b> if it meets <b>any one</b> of these conditions (Fig. 3): it is expected to be realised, sold or consumed in the normal operating cycle; it is held mainly for trading; it is expected to be realised within 12 months of the balance sheet date; or it is cash or a cash equivalent that is free to be used.</p>
<p>A <b>liability is current</b> if it is expected to be settled in the normal operating cycle; it is held mainly for trading; it is due within 12 months of the balance sheet date; or the company has no unconditional right to delay payment for at least 12 months.</p>
<p>Everything else is <b>non-current</b>. Because one “yes” is enough, trade receivables due in 14 months are still current when the operating cycle is 15 months.</p>
"""),
("Shareholders' Funds", """
<p><b>(a) Share Capital.</b> The note shows authorised, issued and subscribed capital (Fig. 4). Subscribed capital is split into <i>subscribed and fully paid</i> and <i>subscribed but not fully paid</i>. <b>Calls-in-Arrears</b> are deducted from the second, and the balance of the <b>Forfeited Shares Account</b> is added.</p>
<p><b>(b) Reserves and Surplus.</b> This covers Capital Reserve, Capital Redemption Reserve, Securities Premium, Debenture Redemption Reserve, Revaluation Reserve, Share Options Outstanding Account, other reserves such as General Reserve, and <b>Surplus</b>, the balance in the Statement of Profit and Loss. A <b>debit balance</b> (loss) is shown here as a <b>negative figure</b>, never as an asset. The total is shown under this head even if it is negative.</p>
<p><i>Example:</i> General Reserve ₹5,00,000 and a debit balance of Profit and Loss ₹3,00,000 give Reserves and Surplus of ₹2,00,000.</p>
<p><b>(c) Money received against share warrants.</b> A share warrant gives its holder the right to get equity shares later. The amount received is shown as a separate line.</p>
"""),
("Share Application Money pending allotment", """
<p>This is application money on shares that are yet to be allotted. It is neither share capital nor a liability, so it has its own major head between Shareholders' Funds and Non-Current Liabilities. Any part that has to be <b>refunded</b>, such as excess application money, is an <b>Other Current Liability</b>.</p>
"""),
("Non-Current Liabilities", """
<ul>
  <li><b>Long-term Borrowings:</b> debentures, bonds, term loans and public deposits repayable after 12 months or the operating cycle.</li>
  <li><b>Deferred Tax Liabilities (Net):</b> arise from timing differences between accounting income and taxable income.</li>
  <li><b>Other Long-term Liabilities:</b> for example, <b>Premium on Redemption of Debentures</b> that is payable after 12 months, and trade payables that are not current.</li>
  <li><b>Long-term Provisions:</b> provision for employee benefits (gratuity, provident fund) and for warranties, if they are to be settled after 12 months.</li>
</ul>
"""),
("Current Liabilities", """
<ul>
  <li><b>Short-term Borrowings:</b> bank overdraft, cash credit, loans repayable on demand, and <b>current maturities of long-term borrowings</b>, that is, the part of a long-term loan or debenture due within 12 months.</li>
  <li><b>Trade Payables:</b> creditors and bills payable for goods and services bought in the normal course of business. Dues to micro and small enterprises are shown separately from dues to others.</li>
  <li><b>Other Current Liabilities:</b> interest accrued on borrowings (due or not due), income received in advance, unpaid (unclaimed) dividend, calls-in-advance, outstanding expenses, GST payable.</li>
  <li><b>Short-term Provisions:</b> provision for tax and provision for employee benefits to be settled within 12 months.</li>
</ul>
<p><b>A change to note.</b> Schedule III was amended with effect from 1 April 2021. Before that, current maturities of long-term debts were an Other Current Liability, and older books still say so. Use Short-term Borrowings.</p>
"""),
("Non-Current Assets", """
<ul>
  <li><b>Property, Plant and Equipment and Intangible Assets</b> has four parts. <i>Property, Plant and Equipment</i>: land, buildings, machinery, furniture, vehicles. <i>Intangible Assets</i>: goodwill, brands and trademarks, patents, copyrights, computer software, mining rights, licences. <i>Capital Work-in-Progress</i>: a tangible asset still being built. <i>Intangible Assets under Development</i>: for example, software being created.</li>
  <li><b>Non-Current Investments:</b> shares, debentures, government securities and investment property held for more than 12 months.</li>
  <li><b>Deferred Tax Assets (Net).</b></li>
  <li><b>Long-term Loans and Advances:</b> capital advances (advances paid for buying fixed assets) and other long-term loans given.</li>
  <li><b>Other Non-Current Assets:</b> security deposits and long-term trade receivables. Security deposits were shown under Long-term Loans and Advances before the 2021 amendment.</li>
</ul>
"""),
("Current Assets", """
<ul>
  <li><b>Current Investments:</b> investments to be turned into cash within 12 months.</li>
  <li><b>Inventories:</b> raw materials, work-in-progress, finished goods, stock-in-trade, <b>stores and spares</b> and <b>loose tools</b>.</li>
  <li><b>Trade Receivables:</b> debtors (less provision for doubtful debts) and bills receivable.</li>
  <li><b>Cash and Cash Equivalents:</b> cash in hand, balances with banks, cheques and drafts in hand.</li>
  <li><b>Short-term Loans and Advances:</b> loans and advances recoverable within 12 months, such as advances to suppliers.</li>
  <li><b>Other Current Assets:</b> interest accrued on investments, prepaid expenses, accrued income.</li>
</ul>
"""),
("Items shown only in the notes, and items written off", """
<p><b>Contingent liabilities</b> depend on an uncertain future event. Examples are claims against the company not acknowledged as debts and guarantees given. <b>Commitments</b> include uncalled liability on partly paid shares held and capital contracts not yet executed. Both are disclosed in the <b>notes</b> and are not added to the liabilities.</p>
<p><b>Proposed dividend</b> is also disclosed only in the notes (AS 4). It becomes a liability only after the shareholders declare it at the annual general meeting, which is held after the balance sheet date.</p>
<p><b>Preliminary expenses</b> and discount or loss on issue of debentures are written off in the year they arise, first from Securities Premium and then from the Statement of Profit and Loss. They do not appear as assets.</p>
"""),
("The Statement of Profit and Loss", """
<p>This statement is also vertical (Fig. 2). Its heads are:</p>
<ul>
  <li><b>Revenue from Operations:</b> sale of products (net of returns), sale of services and other operating revenues, such as sale of scrap. For a finance company it includes interest and dividend earned.</li>
  <li><b>Other Income:</b> for a non-finance company, interest, dividend, gain on sale of investments or fixed assets, and rent received.</li>
  <li><b>Cost of Materials Consumed:</b> raw materials used by a manufacturer = opening stock + purchases − closing stock.</li>
  <li><b>Purchases of Stock-in-Trade:</b> goods bought for resale, net of returns.</li>
  <li><b>Changes in Inventories:</b> opening stock less closing stock of finished goods, work-in-progress and stock-in-trade. It is <b>negative</b> when closing stock is higher. Raw materials are not included.</li>
  <li><b>Employee Benefits Expense:</b> wages, salaries, bonus, leave encashment, contribution to provident fund, staff welfare.</li>
  <li><b>Finance Costs:</b> interest on loans and debentures, discount or loss on issue of debentures written off. <b>Bank charges</b> are not a borrowing cost; they go to Other Expenses.</li>
  <li><b>Depreciation and Amortisation Expense:</b> depreciation on tangible assets and amortisation of intangible assets.</li>
  <li><b>Other Expenses:</b> whatever is left, for example rent, power, carriage, advertising, audit fees, bad debts and preliminary expenses written off.</li>
</ul>
<p>Total Income less Total Expenses gives <b>Profit before Tax</b>; deducting tax gives <b>Profit after Tax</b>. The line “Total Income” was called “Total Revenue” before the 2021 amendment. Exceptional items, extraordinary items and discontinued operations are <b>excluded</b> from the CBSE syllabus.</p>
"""),
("Uses and importance", """
<ol>
  <li><b>Report on stewardship:</b> shareholders see how the directors have used their money.</li>
  <li><b>Basis for fiscal policies:</b> the government uses them to frame taxation and other policies.</li>
  <li><b>Basis for granting credit:</b> banks and other lenders judge the ability to repay.</li>
  <li><b>Basis for prospective investors:</b> they judge safety, liquidity and profitability.</li>
  <li><b>Guide to existing investors:</b> whether to hold or sell.</li>
  <li><b>Help to trade associations</b> in preparing standard ratios, and to <b>stock exchanges</b> in judging prices and financial soundness.</li>
</ol>
"""),
("Limitations", """
<ul>
  <li>They are based on <b>historical cost</b> and do not reflect the current situation.</li>
  <li>Assets <b>may not realise</b> the values stated, especially in a forced sale.</li>
  <li>They can be affected by <b>bias</b>, because judgement is involved.</li>
  <li>They give <b>aggregate</b>, not detailed, information.</li>
  <li><b>Vital information may be missing</b>, such as the loss of a market.</li>
  <li>They leave out <b>qualitative</b> matters such as labour relations.</li>
  <li>They are <b>interim</b> reports: they cannot show the final result of the business.</li>
</ul>
"""),
],
"diagrams": [
("balance-sheet", "Form of the Balance Sheet: major heads and sub-heads as per Schedule III. Trade Payables are divided further into dues to micro and small enterprises and dues to others.", BALANCE_SHEET),
("profit-and-loss", "Form of the Statement of Profit and Loss, without the items excluded from the CBSE syllabus.", PROFIT_LOSS),
("current-test", "Is an item current or non-current? Ask the four questions in order; one “Yes” makes it current.", _flow()),
("share-capital-note", "Notes to Accounts for Share Capital. Only the last total goes to the face of the Balance Sheet.", _capital_note()),
],
"formulas": [
("Balance Sheet total", "Shareholders' Funds + Share Application Money + NCL + CL", "= Non-Current Assets + Current Assets"),
("Operating cycle", "Acquisition of assets → realisation in cash", "Not identifiable: 12 months"),
("Subscribed capital", "Called-up amount − Calls-in-Arrears + Forfeited Shares", "₹19,92,000 in Question 4"),
("Reserves and Surplus", "Reserves ± Surplus (a loss is negative)", "₹5,00,000 − ₹3,00,000 = ₹2,00,000"),
("Short-term Borrowings", "Overdraft + demand loans + current maturities", "₹60,000 + ₹1,00,000 = ₹1,60,000"),
("Trade Payables", "Creditors + Bills Payable", "₹1,80,000 + ₹70,000 = ₹2,50,000"),
("Trade Receivables", "Debtors − Provision + Bills Receivable", "₹2,30,000 − ₹10,000 + ₹30,000"),
("Total Income", "Revenue from Operations + Other Income", "₹49,40,000 + ₹80,000"),
("Cost of Materials Consumed", "Opening + Purchases − Closing (raw materials)", "₹3 lakh + ₹21 lakh − ₹4 lakh"),
("Changes in Inventories", "Opening − Closing (FG, WIP, stock-in-trade)", "₹3,50,000 − ₹4,00,000 = (₹50,000)"),
("Profit before Tax", "Total Income − Total Expenses", "₹50,20,000 − ₹42,50,000"),
("Contingent liability", "Depends on an uncertain future event", "Claim not acknowledged: notes only"),
],
"worked": [
("Loose tools are shown in a company's Balance Sheet under the sub-head: (A) Property, Plant and Equipment (B) Inventories (C) Other Current Assets (D) Other Non-Current Assets (1 mark)", """
<p class="ans"><b>(B) Inventories</b>, under the major head Current Assets. Stores and spares are also shown under Inventories.</p>
"""),
("“Financial statements are a combination of recorded facts, accounting conventions and personal judgements.” Explain. (3 marks)", """
<ul>
<li><b>Recorded facts:</b> the figures come from the books, where assets are recorded at original cost. Machinery bought for ₹5,00,000 is recorded at that cost, whatever its market price today.</li>
<li><b>Accounting conventions:</b> established practices are followed. Inventory, for example, is valued at cost or net realisable value, whichever is lower.</li>
<li><b>Personal judgements:</b> the accountant estimates the useful life of an asset for depreciation and the percentage of debtors that may prove doubtful.</li>
</ul>
<p class="ans">So the profit and the financial position shown are partly facts and partly estimates based on accepted conventions.</p>
"""),
("Under which major head and sub-head will the following be shown in the Balance Sheet of a company as per Schedule III? (i) Calls-in-Advance (ii) Trademarks (iii) Bank overdraft (iv) Interest accrued on investments (v) Capital Redemption Reserve (vi) Provision for tax (3 marks)", f"""
{T}<tr><th></th><th>Item</th><th>Major head</th><th>Sub-head</th></tr>
<tr><td>(i)</td><td>Calls-in-Advance</td><td>Current Liabilities</td><td>Other Current Liabilities</td></tr>
<tr><td>(ii)</td><td>Trademarks</td><td>Non-Current Assets</td><td>Property, Plant and Equipment and Intangible Assets: Intangible Assets</td></tr>
<tr><td>(iii)</td><td>Bank overdraft</td><td>Current Liabilities</td><td>Short-term Borrowings</td></tr>
<tr><td>(iv)</td><td>Interest accrued on investments</td><td>Current Assets</td><td>Other Current Assets</td></tr>
<tr><td>(v)</td><td>Capital Redemption Reserve</td><td>Shareholders' Funds</td><td>Reserves and Surplus</td></tr>
<tr><td>(vi)</td><td>Provision for tax</td><td>Current Liabilities</td><td>Short-term Provisions</td></tr></table>
<p class="ans">Half a mark for each item. Write <b>both</b> the major head and the sub-head.</p>
"""),
("Surya Ltd. was registered with an authorised capital of ₹50,00,000 divided into equity shares of ₹10 each. It offered 2,00,000 shares to the public at par, and all were subscribed. All money was called and received except the final call of ₹2 per share on 4,000 shares. Of these, 1,500 shares were forfeited and not reissued. Show Share Capital in the Balance Sheet of the company and prepare the Notes to Accounts. Ignore previous year's figures. (4 marks)", f"""
<p><b>Working</b></p>
<ol>
<li>Shares fully paid = 2,00,000 − 4,000 = 1,96,000; amount = ₹19,60,000.</li>
<li>Shares not fully paid, still held = 4,000 − 1,500 = 2,500; called-up ₹25,000; arrears = 2,500 × 2 = ₹5,000.</li>
<li>Forfeited Shares = 1,500 × ₹8 received = ₹12,000.</li>
</ol>
{T}<tr><th colspan="3">Surya Ltd. — Balance Sheet (extract) as at ………</th></tr>
<tr><th>Particulars</th><th>Note No.</th><th>₹</th></tr>
<tr><td><b>I. Equity and Liabilities</b><br>1. Shareholders' Funds<br>&nbsp;&nbsp;(a) Share Capital</td><td><br><br>1</td><td><br><br>19,92,000</td></tr></table>
{T}<tr><th colspan="2">Note 1: Share Capital</th></tr>
<tr><td><b>Authorised Capital</b><br>5,00,000 Equity Shares of ₹10 each</td><td><br>50,00,000</td></tr>
<tr><td><b>Issued Capital</b><br>2,00,000 Equity Shares of ₹10 each</td><td><br>20,00,000</td></tr>
<tr><td><b>Subscribed and fully paid</b><br>1,96,000 Equity Shares of ₹10 each</td><td><br>19,60,000</td></tr>
<tr><td><b>Subscribed but not fully paid</b><br>2,500 Equity Shares of ₹10 each, fully called-up: 25,000<br>Less: Calls-in-Arrears (2,500 × ₹2): (5,000)</td><td><br><br>20,000</td></tr>
<tr><td>Add: Forfeited Shares A/c (1,500 × ₹8)</td><td>12,000</td></tr>
<tr><td><b>Total</b></td><td><b>19,92,000</b></td></tr></table>
<p class="ans"><b>Share Capital = ₹19,92,000.</b> Check: cash received = 2,00,000 × 10 − 4,000 × 2 = ₹19,92,000.</p>
"""),
("The operating cycle of Kaveri Ltd. is 15 months. State, with reason, whether each of these is current or non-current on 31 March 2026: (i) trade receivables to be realised in 14 months; (ii) trade payables to be settled in 17 months; (iii) a bank loan raised for buying a building and repayable in one amount after 3 years. (3 marks)", f"""
{T}<tr><th></th><th>Classification</th><th>Reason</th></tr>
<tr><td>(i)</td><td><b>Current asset</b></td><td>It will be realised in 14 months, which is within the operating cycle of 15 months.</td></tr>
<tr><td>(ii)</td><td><b>Non-current liability</b></td><td>It is due after 12 months and also after the operating cycle. The sub-head is Other Long-term Liabilities.</td></tr>
<tr><td>(iii)</td><td><b>Non-current liability</b></td><td>Nothing is due within 12 months or the operating cycle. The sub-head is Long-term Borrowings.</td></tr></table>
"""),
("On 1 April 2025 Nilgiri Ltd. issued 10,000, 9% Debentures of ₹100 each at par, redeemable at a premium of 5% in five equal annual instalments starting on 31 March 2027. Interest is payable on 30 June and 31 December every year, and was paid up to 31 December 2025. Show how the debentures, the premium on redemption and the interest will appear under Equity and Liabilities in the Balance Sheet as at 31 March 2026. (4 marks)", f"""
<p><b>Working</b></p>
<ol>
<li>Each instalment = 10,00,000 ÷ 5 = ₹2,00,000. The first is due on 31 March 2027, within 12 months, so it is current.</li>
<li>Premium on redemption = 5% of 10,00,000 = ₹50,000, of which ₹10,000 falls due with the first instalment.</li>
<li>Interest accrued for January to March 2026 = 10,00,000 × 9% × 3/12 = ₹22,500.</li>
</ol>
{T}<tr><th>Major head</th><th>Sub-head</th><th>Item</th><th>₹</th></tr>
<tr><td rowspan="2">Non-Current Liabilities</td><td>Long-term Borrowings</td><td>8,000, 9% Debentures of ₹100 each</td><td>8,00,000</td></tr>
<tr><td>Other Long-term Liabilities</td><td>Premium on Redemption of Debentures</td><td>40,000</td></tr>
<tr><td rowspan="3">Current Liabilities</td><td>Short-term Borrowings</td><td>Current maturities: 2,000, 9% Debentures of ₹100 each</td><td>2,00,000</td></tr>
<tr><td rowspan="2">Other Current Liabilities</td><td>Premium on Redemption of Debentures</td><td>10,000</td></tr>
<tr><td>Interest accrued but not due on debentures</td><td>22,500</td></tr></table>
"""),
("From the following balances of Arunodaya Ltd., prepare its Balance Sheet as at 31 March 2026 as per Schedule III: Equity Share Capital (2,00,000 shares of ₹10 each, fully paid) ₹20,00,000; General Reserve ₹3,00,000; Surplus ₹2,40,000; 10% Debentures (redeemable in 2031) ₹8,00,000; Term Loan from bank ₹4,00,000, of which ₹1,00,000 is due by 31 December 2026; Provision for Employee Benefits (long-term) ₹1,40,000; Bank Overdraft ₹60,000; Creditors ₹1,80,000; Bills Payable ₹70,000; Outstanding Salaries ₹20,000; Provision for Tax ₹90,000; Land and Building ₹18,00,000; Plant and Machinery ₹9,00,000; Patents ₹2,50,000; Building under construction ₹1,50,000; Investments (long-term) ₹3,00,000; Current Investments ₹1,00,000; Stock-in-Trade ₹3,60,000; Loose Tools ₹40,000; Debtors ₹2,30,000; Provision for Doubtful Debts ₹10,000; Bills Receivable ₹30,000; Cash at Bank ₹1,20,000; Interest accrued on Investments ₹30,000. (6 marks)", f"""
{T}<tr><th colspan="3">Arunodaya Ltd. — Balance Sheet as at 31 March 2026</th></tr>
<tr><th>Particulars</th><th>Note No.</th><th>₹</th></tr>
<tr><td colspan="3"><b>I. EQUITY AND LIABILITIES</b></td></tr>
<tr><td colspan="3"><b>1. Shareholders' Funds</b></td></tr>
<tr><td>(a) Share Capital (2,00,000 Equity Shares of ₹10 each, fully paid)</td><td></td><td>20,00,000</td></tr>
<tr><td>(b) Reserves and Surplus</td><td>1</td><td>5,40,000</td></tr>
<tr><td colspan="3"><b>2. Non-Current Liabilities</b></td></tr>
<tr><td>(a) Long-term Borrowings</td><td>2</td><td>11,00,000</td></tr>
<tr><td>(b) Long-term Provisions</td><td></td><td>1,40,000</td></tr>
<tr><td colspan="3"><b>3. Current Liabilities</b></td></tr>
<tr><td>(a) Short-term Borrowings</td><td>3</td><td>1,60,000</td></tr>
<tr><td>(b) Trade Payables</td><td>4</td><td>2,50,000</td></tr>
<tr><td>(c) Other Current Liabilities (outstanding salaries)</td><td></td><td>20,000</td></tr>
<tr><td>(d) Short-term Provisions (tax)</td><td></td><td>90,000</td></tr>
<tr><td><b>Total</b></td><td></td><td><b>43,00,000</b></td></tr>
<tr><td colspan="3"><b>II. ASSETS</b></td></tr>
<tr><td colspan="3"><b>1. Non-Current Assets</b></td></tr>
<tr><td>(a) Property, Plant and Equipment and Intangible Assets</td><td>5</td><td>31,00,000</td></tr>
<tr><td>(b) Non-Current Investments</td><td></td><td>3,00,000</td></tr>
<tr><td colspan="3"><b>2. Current Assets</b></td></tr>
<tr><td>(a) Current Investments</td><td></td><td>1,00,000</td></tr>
<tr><td>(b) Inventories</td><td>6</td><td>4,00,000</td></tr>
<tr><td>(c) Trade Receivables</td><td>7</td><td>2,50,000</td></tr>
<tr><td>(d) Cash and Cash Equivalents</td><td></td><td>1,20,000</td></tr>
<tr><td>(e) Other Current Assets (accrued interest)</td><td></td><td>30,000</td></tr>
<tr><td><b>Total</b></td><td></td><td><b>43,00,000</b></td></tr></table>
<p><b>Notes to Accounts</b></p>
<ol>
<li><b>Reserves and Surplus:</b> General Reserve 3,00,000 + Surplus 2,40,000 = ₹5,40,000.</li>
<li><b>Long-term Borrowings:</b> 10% Debentures 8,00,000 + Term Loan (4,00,000 − 1,00,000) 3,00,000 = ₹11,00,000.</li>
<li><b>Short-term Borrowings:</b> Bank Overdraft 60,000 + current maturities of Term Loan 1,00,000 = ₹1,60,000.</li>
<li><b>Trade Payables:</b> Creditors 1,80,000 + Bills Payable 70,000 = ₹2,50,000.</li>
<li><b>Property, Plant and Equipment and Intangible Assets:</b> (i) Property, Plant and Equipment: Land and Building 18,00,000 + Plant and Machinery 9,00,000 = 27,00,000; (ii) Intangible Assets: Patents 2,50,000; (iii) Capital Work-in-Progress 1,50,000. Total = ₹31,00,000.</li>
<li><b>Inventories:</b> Stock-in-Trade 3,60,000 + Loose Tools 40,000 = ₹4,00,000.</li>
<li><b>Trade Receivables:</b> Debtors 2,30,000 − Provision 10,000 + Bills Receivable 30,000 = ₹2,50,000.</li>
</ol>
<p class="ans">Both sides total <b>₹43,00,000</b>. Heads with no balance are left out.</p>
"""),
("Prepare the Statement of Profit and Loss of Himadri Ltd. for the year ended 31 March 2026 as per Schedule III, with working notes: Sales ₹50,00,000; Sales Returns ₹1,00,000; Sale of scrap ₹40,000; Interest on investments ₹60,000; Dividend received ₹20,000; Raw materials: opening stock ₹3,00,000, purchases ₹21,00,000, closing stock ₹4,00,000; Purchases of goods for resale ₹5,00,000; Finished goods: opening ₹2,60,000, closing ₹3,20,000; Work-in-progress: opening ₹90,000, closing ₹80,000; Wages ₹6,00,000; Salaries ₹4,00,000; Staff welfare ₹50,000; Contribution to Provident Fund ₹70,000; Interest on debentures ₹1,20,000; Interest on bank loan ₹30,000; Depreciation ₹2,00,000; Patents amortised ₹40,000; Rent ₹1,00,000; Power ₹1,10,000; Carriage outwards ₹35,000; Audit fees ₹45,000. Tax rate 30%. The company had no opening or closing stock of goods bought for resale. (6 marks)", f"""
{T}<tr><th colspan="3">Himadri Ltd. — Statement of Profit and Loss for the year ended 31 March 2026</th></tr>
<tr><th>Particulars</th><th>Note No.</th><th>₹</th></tr>
<tr><td>I. Revenue from Operations</td><td>1</td><td>49,40,000</td></tr>
<tr><td>II. Other Income</td><td>2</td><td>80,000</td></tr>
<tr><td><b>III. Total Income (I + II)</b></td><td></td><td><b>50,20,000</b></td></tr>
<tr><td colspan="3"><b>IV. Expenses</b></td></tr>
<tr><td>Cost of Materials Consumed</td><td>3</td><td>20,00,000</td></tr>
<tr><td>Purchases of Stock-in-Trade</td><td></td><td>5,00,000</td></tr>
<tr><td>Changes in Inventories of Finished Goods and Work-in-Progress</td><td>4</td><td>(50,000)</td></tr>
<tr><td>Employee Benefits Expense</td><td>5</td><td>11,20,000</td></tr>
<tr><td>Finance Costs</td><td>6</td><td>1,50,000</td></tr>
<tr><td>Depreciation and Amortisation Expense</td><td>7</td><td>2,40,000</td></tr>
<tr><td>Other Expenses</td><td>8</td><td>2,90,000</td></tr>
<tr><td><b>Total Expenses</b></td><td></td><td><b>42,50,000</b></td></tr>
<tr><td><b>V. Profit before Tax (III − IV)</b></td><td></td><td><b>7,70,000</b></td></tr>
<tr><td>VI. Less: Tax at 30%</td><td></td><td>2,31,000</td></tr>
<tr><td><b>VII. Profit after Tax</b></td><td></td><td><b>5,39,000</b></td></tr></table>
<p><b>Notes to Accounts</b></p>
<ol>
<li>Sales 50,00,000 − Returns 1,00,000 + Sale of scrap 40,000 = ₹49,40,000.</li>
<li>Interest 60,000 + Dividend 20,000 = ₹80,000.</li>
<li>3,00,000 + 21,00,000 − 4,00,000 = ₹20,00,000.</li>
<li>Opening (2,60,000 + 90,000) 3,50,000 − Closing (3,20,000 + 80,000) 4,00,000 = (₹50,000).</li>
<li>6,00,000 + 4,00,000 + 50,000 + 70,000 = ₹11,20,000.</li>
<li>1,20,000 + 30,000 = ₹1,50,000.</li>
<li>2,00,000 + 40,000 = ₹2,40,000.</li>
<li>1,00,000 + 1,10,000 + 35,000 + 45,000 = ₹2,90,000.</li>
</ol>
<p class="ans"><b>Profit before Tax ₹7,70,000; Profit after Tax ₹5,39,000.</b></p>
"""),
],
"mistakes": [
("Loss shown as an asset", "Profit and Loss (debit balance) ₹3,00,000 under Assets.", "Show it as a negative figure under Reserves and Surplus."),
("Only the sub-head written", "Bank overdraft: Short-term Borrowings.", "Major head: Current Liabilities; sub-head: Short-term Borrowings."),
("Calls-in-Arrears treated as an asset", "Calls-in-Arrears under Other Current Assets.", "Deduct from “Subscribed but not fully paid” in the Share Capital note."),
("Current maturities misplaced", "Loan instalment due in 6 months under Long-term Borrowings.", "Current Liabilities: Short-term Borrowings, as current maturities of long-term borrowings."),
("Proposed dividend as a provision", "Proposed dividend under Short-term Provisions.", "Disclose it only in the Notes to Accounts."),
("Loose tools as fixed assets", "Loose tools under Property, Plant and Equipment.", "Current Assets: Inventories."),
("Raw materials in Changes in Inventories", "Adding opening and closing raw materials to Changes in Inventories.", "Raw materials go to Cost of Materials Consumed. Changes in Inventories covers finished goods, WIP and stock-in-trade."),
],
"revision": [
"Balance Sheet: position on a date. Statement of Profit and Loss: result for a period.",
"Nature: recorded facts, conventions, postulates and personal judgements.",
"Schedule III, Companies Act, 2013: vertical form, two years' figures, Notes to Accounts.",
"Four heads of Equity and Liabilities: Shareholders' Funds, Share Application Money pending allotment, Non-Current and Current Liabilities.",
"Operating cycle not identifiable: take 12 months.",
"Any one test satisfied makes an item current: operating cycle, trading, 12 months, or cash.",
"Debit balance of Profit and Loss: negative figure under Reserves and Surplus.",
"Calls-in-Arrears: deduct from share capital. Calls-in-Advance: Other Current Liabilities.",
"Current maturities of long-term borrowings, overdraft and cash credit: Short-term Borrowings.",
"Interest accrued on debentures: Other Current Liabilities. Interest accrued on investments: Other Current Assets.",
"Premium on redemption of debentures due after 12 months: Other Long-term Liabilities.",
"Loose tools, stores and spares: Inventories.",
"Goodwill, patents, trademarks, software, mining rights: Intangible Assets.",
"Contingent liabilities and proposed dividend: only in the notes.",
"Changes in Inventories = Opening − Closing; put a negative figure in brackets.",
"Interest on loans: Finance Costs. Bank charges: Other Expenses.",
],
"practice": [
("resources/accountancy-xii.html", "Class 12 Accountancy resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
