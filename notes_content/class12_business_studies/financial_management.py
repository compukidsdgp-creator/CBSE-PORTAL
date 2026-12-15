"""Class 12 Business Studies (054) — Chapter 9: Financial Management (NCERT, CBSE 2026–27 syllabus, Part B)."""

B = 'font-weight="700"'
BLUE, GREEN, GOLD, RED = ("#dbeafe", "#1d4ed8"), ("#dcfce7", "#15803d"), ("#fef9c3", "#a16207"), ("#fee2e2", "#b42318")


def _svg(tid, title, h, body):
    return (f'<svg viewBox="0 0 480 {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{tid}">{title}</title><defs><marker id="{tid}-a" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>'
            f'<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">{body}</g></svg>')


def _text(x, y, s, extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="middle" {extra}>{s}</text>'


def _box(x, y, w, h, col, lines, fill=None):
    """Rounded box with centred lines; the first line is bold."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill or col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
    top = y + h / 2 - (len(lines) - 1) * 9.5 + 5
    for i, s in enumerate(lines):
        out += _text(x + w / 2, top + i * 19, s, B if i == 0 else "")
    return out


def _line(d, tid=None):
    end = f' marker-end="url(#{tid}-a)"' if tid else ""
    return f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.7"{end}/>'


def _decisions():
    out = _line("M240 46 V62 M81 78 V62 H399 V78 M240 62 V78") + _box(130, 8, 220, 38, GOLD, ["Financial decisions"])
    cols = [(BLUE, ["Investment", "Where to invest", "the funds?"], ["Long term:", "capital budgeting"], ["Short term:", "working capital"]),
            (GREEN, ["Financing", "From which sources", "to raise funds?"], ["Owners' funds:", "shares, retained", "earnings"], ["Borrowed funds:", "loans, debentures,", "public deposits"]),
            (RED, ["Dividend", "How much profit", "to distribute?"], ["Distributed:", "dividend to", "shareholders"], ["Retained:", "kept for use", "in the business"])]
    for i, (c, head, a, b) in enumerate(cols):
        x = 6 + 159 * i
        out += _box(x, 78, 150, 72, c, head) + _line(f"M{x + 75} 150 V166") + _box(x, 166, 150, 68, c, a, "#fff") + _box(x, 244, 150, 68, c, b, "#fff")
    return _svg("fm-dec", "The three financial decisions and what each one settles", 320, out)


def _structure():
    out = _line("M240 46 V62 M118 78 V62 H362 V78") + _box(90, 8, 300, 38, GOLD, ["Capital structure (long-term funds)"])
    for x, c, head, leaves, foot in (
            (8, GREEN, ["Owners' funds", "(equity)"], ["Equity share capital", "Preference share capital", "Retained earnings"], ["Costlier, safer for the firm", "No compulsory payment"]),
            (252, BLUE, ["Borrowed funds", "(debt)"], ["Loans", "Debentures", "Public deposits"], ["Cheaper, riskier for the firm", "Interest must be paid"])):
        out += _line(f"M{x + 12} 130 V{251} " + " ".join(f"M{x + 12} {167 + 42 * i} H{x + 28}" for i in range(3)))
        out += _box(x, 78, 220, 52, c, head)
        for i, s in enumerate(leaves):
            out += (f'<rect x="{x + 28}" y="{150 + 42 * i}" width="192" height="34" rx="8" fill="#fff" stroke="{c[1]}" stroke-width="1.6"/>'
                    + _text(x + 124, 172 + 42 * i, s))
        out += _box(x, 282, 220, 50, c, foot)
    out += _text(240, 360, "Financial leverage = Debt ÷ Equity, or Debt ÷ (Debt + Equity)", B)
    return _svg("fm-cs", "Capital structure: the mix of owners' funds and borrowed funds", 372, out)


def _eps():
    base, k = 250, 130
    out = _text(250, 18, "EPS (₹) as debt rises, total funds ₹30 lakh", B + ' font-size="15"')
    for v in (0, 0.4, 0.8, 1.2, 1.6):
        y = base - v * k
        out += f'<line x1="56" y1="{y}" x2="466" y2="{y}" stroke="#e5e7eb"/><text x="48" y="{y + 5}" text-anchor="end" fill="#4b5563">{v:.1f}</text>'
    for i, (d, x, yv) in enumerate((("No debt", .93, .47), ("₹10 lakh debt", 1.05, .35), ("₹20 lakh debt", 1.40, 0))):
        cx = 125 + 136 * i
        for dx, v, c in ((-46, x, "#1d4ed8"), (2, yv, "#b45309")):
            if v:
                out += f'<rect x="{cx + dx}" y="{base - v * k:.1f}" width="44" height="{v * k:.1f}" fill="{c}"/>'
            out += _text(cx + dx + 22, round(base - v * k - 6, 1), f"{v:.2f}" if v else "Nil", B)
        out += _text(cx, 270, d)
    out += f'<line x1="56" y1="{base}" x2="466" y2="{base}" stroke="#374151" stroke-width="1.7"/><line x1="56" y1="34" x2="56" y2="{base}" stroke="#374151" stroke-width="1.7"/>'
    out += '<rect x="30" y="290" width="14" height="14" fill="#1d4ed8"/><text x="52" y="302">Company X: ROI 13.33%, above the 10% interest rate</text>'
    out += '<rect x="30" y="314" width="14" height="14" fill="#b45309"/><text x="52" y="326">Company Y: ROI 6.67%, below the 10% interest rate</text>'
    return _svg("fm-eps", "Bar chart of EPS at three debt levels for Company X and Company Y", 338, out)


def _cycle():
    t = "fm-cyc"
    out = (_line("M308 34 Q396 34 396 92", t) + _line("M396 144 L372 232", t) + _line("M292 260 H188", t)
           + _line("M108 232 L84 144", t) + _line("M84 94 Q84 34 170 34", t))
    out += _box(172, 10, 134, 48, GREEN, ["Cash"]) + _box(328, 94, 136, 48, BLUE, ["Raw materials"]) + _box(294, 234, 140, 48, BLUE, ["Work in progress"])
    out += _box(46, 234, 140, 48, BLUE, ["Finished goods"]) + _box(16, 94, 136, 48, GOLD, ["Debtors"])
    out += _text(424, 50, "purchase") + _text(430, 194, "production") + _text(240, 304, "completion") + _text(50, 194, "credit sale") + _text(50, 50, "collection")
    out += _text(240, 142, "The longer this cycle,", B) + _text(240, 162, "the more working") + _text(240, 182, "capital is blocked")
    return _svg(t, "Movement of funds from cash through stock and debtors back to cash", 314, out)


CHAPTER = {
"slug": "financial-management",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 9,
"title": "Financial Management",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part B · Unit 9 · Business Finance and Marketing (Units 9–10 together: 15 marks)",
"description": "CBSE Class 12 Business Studies Chapter 9 notes: role and objectives of financial management, investment, financing and dividend decisions, financial planning, capital structure, trading on equity, fixed and working capital, with EPS numericals and case answers.",
"glance": """
<p>Every business needs money, and money has a cost. <b>Financial management</b> is about raising funds at the right cost and risk, and using them well. This chapter covers its role and objective, the three financial decisions, financial planning, capital structure, and fixed and working capital. Most board questions give a short case and ask for the <b>factor</b> at work, so learn the direction of each one: does it raise or lower the need?</p>
<ul>
  <li>Objective: wealth maximisation.</li>
  <li>Factors affecting the investment, financing and dividend decisions.</li>
  <li>Financial planning: twin objectives and importance.</li>
  <li>Capital structure factors and trading on equity, with EPS calculations.</li>
  <li>Factors affecting fixed and working capital.</li>
</ul>
""",
"concepts": [
("Business finance and financial management", """
<p><b>Business finance</b> is the money required for carrying out business activities. It is needed to set up a business, run it, modernise it, expand it or diversify it.</p>
<p><b>Financial management</b> is concerned with the optimal procurement and usage of finance. Optimal procurement means comparing the available sources by cost and risk. Optimal usage means investing so that returns exceed the cost of the funds. It aims to reduce the cost of funds, keep risk under control and deploy funds effectively. It also ensures that enough funds are available when needed, without idle finance.</p>
"""),
("Role of financial management", """
<p>Financial decisions shape the financial statements of a business. They affect:</p>
<ul>
  <li><b>Size and composition of fixed assets:</b> investing ₹100 crore in machinery raises the block of fixed assets by that amount.</li>
  <li><b>Quantum and break-up of current assets:</b> credit and inventory policies decide the size of debtors and stock.</li>
  <li><b>Long-term and short-term financing:</b> a firm that wants more liquidity raises relatively more long-term funds.</li>
  <li><b>Break-up of long-term finance into debt and equity.</b></li>
  <li><b>Items in the profit and loss account:</b> more debt means more interest; more fixed assets mean more depreciation.</li>
</ul>
"""),
("Objective: wealth maximisation", """
<p>The primary objective is to <b>maximise shareholders' wealth</b>. For a company, this means maximising the <b>current market price of its equity shares</b>. The price rises when a decision adds value, that is, when its benefits exceed its cost.</p>
<p>Wealth maximisation is the overall goal. Other aims support it: funds must be available in time, obtained at reasonable cost, used effectively and kept safe.</p>
"""),
("Investment decision", """
<p>Resources are scarce, so a firm must choose where to invest. The <b>investment decision</b> relates to how the firm's funds are invested in different assets.</p>
<ul>
  <li><b>Long-term investment decision (capital budgeting):</b> committing funds for a long period, such as buying a new machine or opening a new branch. It affects long-term growth, involves large sums, changes the risk of the business, and is difficult to reverse without heavy loss.</li>
  <li><b>Short-term investment decision (working capital decision):</b> decisions about the levels of cash, inventory and debtors. It affects day-to-day working, liquidity and profitability.</li>
</ul>
<p><b>Factors affecting capital budgeting decisions</b></p>
<ul>
  <li><b>Cash flows of the project:</b> the expected receipts and payments over its life must be studied carefully.</li>
  <li><b>Rate of return:</b> the most important criterion. Of two projects with equal risk, the one with the higher return is chosen.</li>
  <li><b>Investment criteria involved:</b> the investment, interest rate, cash flows and return are compared using capital budgeting techniques.</li>
</ul>
"""),
("Financing decision", """
<p>The <b>financing decision</b> is about how much finance to raise from each long-term source. The main sources are <b>shareholders' funds</b> (equity capital, preference capital and retained earnings) and <b>borrowed funds</b> (loans, debentures and public deposits).</p>
<p>Interest on borrowed funds must be paid, and the principal repaid, whether or not the firm earns a profit. The chance that a firm will fail to meet its payment obligations is <b>financial risk</b>. Shareholders' funds carry no such commitment. Debt is cheaper, and equity is safer for the firm. A judicious mix is needed.</p>
<p><b>Factors affecting the financing decision</b></p>
<ul>
  <li><b>Cost:</b> a prudent manager prefers the cheapest source, other things being equal.</li>
  <li><b>Risk:</b> different sources carry different financial risk; debt carries more.</li>
  <li><b>Floatation costs:</b> the higher the cost of raising funds, such as underwriting and brokerage, the less attractive the source.</li>
  <li><b>Cash flow position:</b> a strong cash flow makes debt more viable.</li>
  <li><b>Fixed operating costs:</b> if rent, salaries and insurance are already high, less debt should be used.</li>
  <li><b>Control considerations:</b> issuing equity may dilute management's control. Firms that fear a takeover prefer debt.</li>
  <li><b>State of capital market:</b> equity is easier to issue when the market is rising. In a depressed market, it is difficult.</li>
</ul>
"""),
("Dividend decision", """
<p><b>Dividend</b> is the part of profit distributed to shareholders. The <b>dividend decision</b> is about how much profit (after tax) to distribute and how much to retain in the business, keeping shareholders' wealth in view.</p>
<ul>
  <li><b>Amount of earnings:</b> dividend is paid out of current and past earnings, so higher earnings allow more.</li>
  <li><b>Stability of earnings:</b> a company with stable earnings can declare higher dividends.</li>
  <li><b>Stability of dividends:</b> companies avoid changing dividend per share for small or temporary changes in earnings.</li>
  <li><b>Growth opportunities:</b> growth companies retain more, so they pay less.</li>
  <li><b>Cash flow position:</b> a company may have profit but little cash; dividend needs cash.</li>
  <li><b>Shareholders' preference:</b> some shareholders depend on a regular income from dividend.</li>
  <li><b>Taxation policy:</b> if tax on dividend is high, companies tend to pay less; if it is low, they may pay more.</li>
  <li><b>Stock market reaction:</b> an increase in dividend is usually seen as good news and may raise the share price.</li>
  <li><b>Access to capital market:</b> large, reputed companies can raise funds easily, so they can pay more.</li>
  <li><b>Legal constraints:</b> provisions of the Companies Act on payouts must be followed while declaring a dividend.</li>
  <li><b>Contractual constraints:</b> a lender may restrict future dividends in the loan agreement.</li>
</ul>
"""),
("Financial planning", """
<p><b>Financial planning</b> is the preparation of a financial blueprint of an organisation's future operations. It estimates how much money will be needed and when, and where it will come from.</p>
<p><b>Twin objectives</b></p>
<ol>
  <li><b>To ensure availability of funds whenever required:</b> estimate the amount, the timing and the possible sources.</li>
  <li><b>To see that the firm does not raise resources unnecessarily:</b> excess funding is almost as bad as inadequate funding, because idle funds add to cost and may be spent wastefully.</li>
</ol>
<p>It is not the same as financial management. Financial management chooses the best investment and financing alternatives by comparing costs and benefits. Financial planning aims at smooth operations by matching fund requirements with their availability. A long-term plan usually covers three to five years. Plans for a year or less are called <b>budgets</b>.</p>
<p><b>Importance</b></p>
<ul>
  <li>Forecasts what may happen under different situations and prepares the firm to face them.</li>
  <li>Helps to avoid business shocks and surprises.</li>
  <li>Coordinates functions such as sales and production through clear policies and procedures.</li>
  <li>Reduces waste, duplication of effort and gaps in planning.</li>
  <li>Links the present with the future.</li>
  <li>Links investment and financing decisions on a continuous basis.</li>
  <li>Sets detailed objectives for business segments, which makes performance evaluation easier.</li>
</ul>
"""),
("Capital structure and financial leverage", """
<p><b>Capital structure</b> is the mix between owners' funds and borrowed funds, that is, between equity and debt.</p>
<p class="eq">Financial leverage = Debt ÷ Equity, or Debt ÷ (Debt + Equity)</p>
<p>Debt is cheaper than equity for two reasons. Lenders take less risk, so they accept a lower return. Interest is also deducted before tax is calculated. But debt increases financial risk. A capital structure is <b>optimal</b> when the proportion of debt and equity increases the value of the equity share.</p>
"""),
("Trading on equity: EBIT–EPS analysis", """
<p><b>Trading on equity</b> is the increase in profit earned by equity shareholders due to the presence of fixed financial charges like interest. It works only when the <b>return on investment (ROI) is higher than the rate of interest</b>.</p>
<p class="eq">ROI = EBIT ÷ Total investment × 100 &nbsp;&nbsp; EPS = EAT ÷ Number of equity shares</p>
<p>In NCERT's example, two companies each need ₹30 lakh. Shares are of ₹10, interest is 10% and the tax rate is 30%. Company X has an EBIT of ₹4 lakh and Company Y has ₹2 lakh. (EBIT: earnings before interest and tax. EAT: earnings after tax.)</p>
<table>
<tr><th>Company X (₹)</th><th>No debt</th><th>Debt ₹10 lakh</th><th>Debt ₹20 lakh</th></tr>
<tr><td>EBIT</td><td>4,00,000</td><td>4,00,000</td><td>4,00,000</td></tr>
<tr><td>Less: interest</td><td>Nil</td><td>1,00,000</td><td>2,00,000</td></tr>
<tr><td>Earnings before tax</td><td>4,00,000</td><td>3,00,000</td><td>2,00,000</td></tr>
<tr><td>Less: tax at 30%</td><td>1,20,000</td><td>90,000</td><td>60,000</td></tr>
<tr><td>EAT</td><td>2,80,000</td><td>2,10,000</td><td>1,40,000</td></tr>
<tr><td>Number of shares</td><td>3,00,000</td><td>2,00,000</td><td>1,00,000</td></tr>
<tr><td><b>EPS</b></td><td><b>0.93</b></td><td><b>1.05</b></td><td><b>1.40</b></td></tr>
</table>
<ul>
  <li><b>Company X:</b> ROI is 13.33%, above 10%. EPS rises with debt. This is <b>favourable</b> financial leverage.</li>
  <li><b>Company Y:</b> ROI is 6.67%, below 10%. EPS falls from 0.47 to 0.35 to nil. This is <b>unfavourable</b> financial leverage.</li>
</ul>
"""),
("Factors affecting the choice of capital structure", """
<ul>
  <li><b>Cash flow position:</b> borrow only if projected cash flows can cover fixed payments with a buffer.</li>
  <li><b>Interest coverage ratio (ICR):</b> EBIT ÷ Interest. It shows how many times earnings cover interest. The higher it is, the lower the risk of default.</li>
  <li><b>Debt service coverage ratio (DSCR):</b> ICR ignores the repayment of principal. DSCR compares the cash profits generated with the total cash needed for interest, preference dividend and repayment. A higher DSCR allows more debt.</li>
  <li><b>Return on investment:</b> a higher ROI increases the ability to use debt.</li>
  <li><b>Cost of debt:</b> borrowing at a lower rate allows more debt.</li>
  <li><b>Tax rate:</b> a higher tax rate makes debt relatively cheaper, as interest is deductible.</li>
  <li><b>Cost of equity:</b> debt beyond a point raises shareholders' risk. They expect a higher return, and the share price may fall.</li>
  <li><b>Floatation costs:</b> a public issue may cost more to arrange than a loan.</li>
  <li><b>Risk consideration:</b> total risk depends on business risk and financial risk. If business risk is low, the firm can use more debt.</li>
  <li><b>Flexibility:</b> a firm that borrows to its limit cannot borrow more in need, so it should keep some borrowing power.</li>
  <li><b>Control:</b> debt does not normally dilute control, while a public issue of equity may.</li>
  <li><b>Regulatory framework:</b> the norms and formalities for each source affect the choice.</li>
  <li><b>Stock market conditions:</b> in a bullish market, equity is easily sold, even at a higher price. In a bearish market, debt may be easier.</li>
  <li><b>Capital structure of other companies:</b> industry norms are a useful guide but must not be followed blindly.</li>
</ul>
"""),
("Fixed capital: meaning and factors", """
<p><b>Fixed capital</b> is the investment in long-term assets, such as plant, machinery, land and buildings, which stay in the business for more than one year. It must be financed through <b>long-term sources</b>.</p>
<ul>
  <li><b>Nature of business:</b> a trading concern needs less than a manufacturer.</li>
  <li><b>Scale of operations:</b> a larger scale needs bigger plant and more space.</li>
  <li><b>Choice of technique:</b> a capital-intensive firm needs more than a labour-intensive one.</li>
  <li><b>Technology upgradation:</b> assets that become obsolete quickly, such as computers, need frequent replacement and more capital.</li>
  <li><b>Growth prospects:</b> higher expected growth needs more capacity.</li>
  <li><b>Diversification:</b> entering a new line, such as a textile firm starting a cement plant, increases the need.</li>
  <li><b>Financing alternatives:</b> taking assets on lease reduces the need.</li>
  <li><b>Level of collaboration:</b> sharing facilities, as when banks share ATMs, reduces the need.</li>
</ul>
"""),
("Working capital: meaning and factors", """
<p><b>Working capital</b> is needed for day-to-day operations. It is invested in <b>current assets</b>, which are normally converted into cash within one year: cash, marketable securities, bills receivable, debtors, finished goods, work in progress, raw materials and prepaid expenses. <b>Current liabilities</b>, such as creditors, bills payable and outstanding expenses, are due within one year.</p>
<p class="eq">Net working capital = Current assets − Current liabilities</p>
<p>Current assets provide liquidity but usually earn little. Too little working capital makes payments difficult; too much lowers profitability. A balance is needed.</p>
<ul>
  <li><b>Nature of business:</b> trading and service firms usually need less than manufacturers, who hold raw materials and work in progress.</li>
  <li><b>Scale of operations:</b> a larger scale needs more stock and debtors.</li>
  <li><b>Business cycle:</b> a boom increases the need; a depression lowers it.</li>
  <li><b>Seasonal factors:</b> the peak season needs more than the lean season.</li>
  <li><b>Production cycle:</b> the time between receiving raw materials and turning them into finished goods. A longer cycle needs more.</li>
  <li><b>Credit allowed:</b> liberal credit to customers increases debtors and the need.</li>
  <li><b>Credit availed:</b> credit from suppliers reduces the need.</li>
  <li><b>Operating efficiency:</b> faster turnover of stock and debtors reduces the need.</li>
  <li><b>Availability of raw material:</b> if supply is uncertain or lead time is long, more stock is held.</li>
  <li><b>Growth prospects:</b> higher expected sales need more.</li>
  <li><b>Level of competition:</b> greater competition may force larger stocks and liberal credit.</li>
  <li><b>Inflation:</b> rising prices need more money for the same volume.</li>
</ul>
"""),
],
"diagrams": [
("decisions", "The three financial decisions, the question each one answers and its main components.", _decisions()),
("capital-structure", "Capital structure is the mix of owners' funds and borrowed funds; the two differ in cost and risk.", _structure()),
("eps", "Trading on equity: more debt raises EPS when ROI is above the interest rate, and lowers it when ROI is below.", _eps()),
("cycle", "How working capital moves in a manufacturing firm that sells on credit: from cash to stock to debtors and back to cash.", _cycle()),
],
"formulas": [
("Financial management", "Optimal procurement and usage of finance", "Comparing a loan with a share issue"),
("Wealth maximisation", "Maximising the market price of equity shares", "Choosing a project that adds value"),
("Capital budgeting", "Long-term investment decision", "Opening a new branch"),
("Financial risk", "Chance of failing to meet payment obligations", "Unable to pay debenture interest"),
("Financial planning", "Financial blueprint of future operations", "Five-year estimate of fund needs"),
("Financial leverage", "Debt ÷ Equity, or Debt ÷ (Debt + Equity)", "₹20 lakh ÷ ₹10 lakh = 2"),
("Return on investment", "EBIT ÷ Total investment × 100", "4 lakh ÷ 30 lakh × 100 = 13.33%"),
("Earnings per share", "EAT ÷ Number of equity shares", "₹2,10,000 ÷ 2,00,000 = ₹1.05"),
("Interest coverage ratio", "EBIT ÷ Interest", "6,00,000 ÷ 1,50,000 = 4 times"),
("DSCR: numerator", "PAT + Depreciation + Interest + Non-cash expenses", "Cash profit available"),
("DSCR: denominator", "Pref. dividend + Interest + Repayment obligation", "Payments to be met"),
("Net working capital", "Current assets − Current liabilities", "₹9 lakh − ₹5 lakh = ₹4 lakh"),
("Floatation cost", "Cost of raising funds", "Underwriting commission, brokerage"),
],
"worked": [
("A bakery buys flour on two months' credit and sells its bread for cash. Will its working capital requirement be high or low? Give a reason. (1 mark)", """
<p class="ans"><b>Low.</b> Credit availed from suppliers finances the stock, and cash sales mean that no money is blocked in debtors.</p>
"""),
("Explain how (a) floatation costs, (b) fixed operating costs and (c) control considerations affect the financing decision. (3 marks)", """
<ol>
<li><b>Floatation costs.</b> These are the costs of raising funds, such as brokerage and underwriting commission. The higher they are, the less attractive the source.</li>
<li><b>Fixed operating costs.</b> A business with high rent, salaries and insurance already has large fixed payments. It should use less debt, because interest would add to them.</li>
<li><b>Control considerations.</b> Issuing more equity may dilute management's control over the business. A company that fears a takeover would prefer debt.</li>
</ol>
"""),
("Ridhi Textiles plans to start a cement plant. It will take the trucks on lease instead of buying them, and will share a warehouse with another company. Identify three factors affecting its fixed capital requirement and state the effect of each. (3 marks)", """
<ol>
<li><b>Diversification:</b> “start a cement plant”. A new line of business needs new plant and machinery, so the requirement <b>increases</b>.</li>
<li><b>Financing alternatives:</b> “trucks on lease”. The firm pays lease rent and avoids the large cost of purchase, so the requirement <b>decreases</b>.</li>
<li><b>Level of collaboration:</b> “share a warehouse”. Each firm needs less investment of its own, so the requirement <b>decreases</b>.</li>
</ol>
"""),
("Nivaan Ltd. has a total investment of ₹50,00,000 and an EBIT of ₹4,00,000. Of the investment, ₹30,00,000 is in 11% debentures. (a) Calculate the return on investment. (b) Calculate the interest coverage ratio. (c) Is the use of debentures justified? (3 marks)", """
<ol>
<li>(a) ROI = 4,00,000 ÷ 50,00,000 × 100 = <b>8%</b>.</li>
<li>(b) Interest = 11% of 30,00,000 = ₹3,30,000. ICR = 4,00,000 ÷ 3,30,000 = <b>1.21 times</b> (approx.).</li>
<li>(c) <b>No.</b> The cost of debt (11%) is higher than the ROI (8%). Debt therefore reduces the earnings per share: the leverage is unfavourable. The low ICR also shows a high risk of failing to pay interest.</li>
</ol>
"""),
("The finance manager of Orbit Ltd. estimates the funds needed for the next five years, with their timing and sources. He wants money to be ready on time but does not want idle funds. (a) Identify the concept. (b) State its two objectives as seen in the case. (c) Give any one point of its importance. (4 marks)", """
<ol>
<li>(a) <b>Financial planning:</b> the preparation of a financial blueprint of an organisation's future operations.</li>
<li>(b) <b>To ensure availability of funds whenever required:</b> “money to be ready on time”.</li>
<li><b>To see that the firm does not raise resources unnecessarily:</b> “does not want idle funds”. Idle funds add to cost.</li>
<li>(c) It helps to avoid business shocks and surprises, because the firm prepares for different situations in advance.</li>
</ol>
<p class="ans">Suggested split: 1 mark for the concept, 2 marks for the objectives and 1 mark for the importance.</p>
"""),
("Kiara Ltd. makes ships, and each takes many months to build. New rivals have entered the market, so it now gives buyers a longer credit period. Its steel supply is irregular, so it keeps a large stock. Identify and explain four factors affecting its working capital requirement. (4 marks)", """
<ol>
<li><b>Production cycle:</b> “each takes many months to build”. Funds stay blocked in work in progress for longer, so more working capital is needed.</li>
<li><b>Level of competition:</b> “new rivals have entered”. The firm has to offer better terms to keep its buyers, so the need increases.</li>
<li><b>Credit allowed:</b> “a longer credit period”. Debtors rise, so the need increases.</li>
<li><b>Availability of raw material:</b> “steel supply is irregular”. Larger stocks must be held, so the need increases.</li>
</ol>
"""),
("Explain any five factors affecting the dividend decision of a company. (5 marks)", """
<ol>
<li><b>Amount of earnings.</b> Dividend is paid out of current and past earnings. Higher earnings make a higher dividend possible.</li>
<li><b>Stability of earnings.</b> A company with steady earnings is in a better position to declare higher dividends than one with uncertain earnings.</li>
<li><b>Growth opportunities.</b> A company with good projects retains more profit to finance them, so its dividend is smaller.</li>
<li><b>Cash flow position.</b> Payment of dividend involves an outflow of cash. A profitable company that is short of cash may be unable to pay much.</li>
<li><b>Access to capital market.</b> A large, reputed company can easily raise funds from the market. It depends less on retained earnings and can pay a higher dividend.</li>
</ol>
"""),
("Aarohi Ltd. needs ₹40,00,000. Plan A: issue equity shares of ₹10 each for the whole amount. Plan B: issue equity shares of ₹10 each for ₹20,00,000 and 10% debentures for ₹20,00,000. The tax rate is 30%. (a) Find the EPS under both plans if EBIT is ₹8,00,000. (b) Find the EPS under both plans if EBIT is ₹3,00,000. (c) Explain the results. (6 marks)", """
<p><b>(a) EBIT ₹8,00,000</b></p>
<table>
<tr><th>Particulars (₹)</th><th>Plan A</th><th>Plan B</th></tr>
<tr><td>EBIT</td><td>8,00,000</td><td>8,00,000</td></tr>
<tr><td>Less: interest</td><td>Nil</td><td>2,00,000</td></tr>
<tr><td>Earnings before tax</td><td>8,00,000</td><td>6,00,000</td></tr>
<tr><td>Less: tax at 30%</td><td>2,40,000</td><td>1,80,000</td></tr>
<tr><td>EAT</td><td>5,60,000</td><td>4,20,000</td></tr>
<tr><td>Number of shares</td><td>4,00,000</td><td>2,00,000</td></tr>
<tr><td><b>EPS</b></td><td><b>₹1.40</b></td><td><b>₹2.10</b></td></tr>
</table>
<p><b>(b) EBIT ₹3,00,000</b></p>
<table>
<tr><th>Particulars (₹)</th><th>Plan A</th><th>Plan B</th></tr>
<tr><td>EBIT</td><td>3,00,000</td><td>3,00,000</td></tr>
<tr><td>Less: interest</td><td>Nil</td><td>2,00,000</td></tr>
<tr><td>Earnings before tax</td><td>3,00,000</td><td>1,00,000</td></tr>
<tr><td>Less: tax at 30%</td><td>90,000</td><td>30,000</td></tr>
<tr><td>EAT</td><td>2,10,000</td><td>70,000</td></tr>
<tr><td>Number of shares</td><td>4,00,000</td><td>2,00,000</td></tr>
<tr><td><b>EPS</b></td><td><b>₹0.525</b></td><td><b>₹0.35</b></td></tr>
</table>
<p><b>(c) Explanation</b></p>
<ol>
<li>In (a), ROI = 8,00,000 ÷ 40,00,000 × 100 = <b>20%</b>, above the 10% interest rate. Debt raises the EPS. This is trading on equity, with favourable leverage.</li>
<li>In (b), ROI = 3,00,000 ÷ 40,00,000 × 100 = <b>7.5%</b>, below 10%. Debt lowers the EPS. The leverage is unfavourable.</li>
</ol>
<p class="ans">Suggested split: 2 marks for each part. Use debt to raise EPS only when ROI is higher than the rate of interest.</p>
"""),
],
"mistakes": [
("Profit written as the main objective", "“The objective of financial management is to maximise profit.”", "The primary objective is to maximise shareholders' wealth, that is, the market price of equity shares."),
("Debt always raises EPS", "“More debt always benefits equity shareholders.”", "Debt raises EPS only when ROI is higher than the rate of interest. Otherwise EPS falls."),
("Interest taken after tax", "Calculating tax on EBIT and then deducting interest.", "Deduct interest from EBIT first. Calculate tax on the balance (EBT)."),
("Full share count used in every plan", "Dividing EAT by the same number of shares when part of the money is debt.", "Count only the shares issued: equity amount ÷ face value."),
("Credit allowed and credit availed mixed up", "“Credit availed from suppliers increases working capital needs.”", "Credit availed reduces the need. Credit allowed to customers increases it."),
("Financial planning confused with financial management", "“Financial planning means procuring and using funds.”", "Financial planning is the blueprint of future fund needs. Procurement and usage describe financial management."),
("Factor named without its effect", "“The factor is choice of technique.”", "Name the factor, quote the case line and state the direction: a capital-intensive technique increases fixed capital needs."),
],
"revision": [
"Financial management: optimal procurement and usage of finance.",
"Primary objective: wealth maximisation, i.e. a higher market price of equity shares.",
"Three decisions: investment, financing, dividend.",
"Capital budgeting: long-term, large sums, affects risk, hard to reverse. Factors: cash flows, rate of return, investment criteria.",
"Financing factors (7): cost, risk, floatation costs, cash flow, fixed operating costs, control, state of capital market.",
"Dividend: growth companies pay less; stable earnings, strong cash flow and easy access to the capital market allow more.",
"Financial planning: a financial blueprint. Twin objectives: funds when needed, no unnecessary funds.",
"Capital structure: the mix of owners' funds and borrowed funds. Leverage = Debt ÷ Equity.",
"Debt is cheaper but riskier; equity is costlier but safer for the firm.",
"Trading on equity works only if ROI is above the rate of interest.",
"EPS steps: EBIT − interest = EBT; EBT − tax = EAT; EAT ÷ number of equity shares.",
"ICR = EBIT ÷ Interest. A higher ICR or DSCR means a firm can carry more debt.",
"Rising market: equity is easier. Depressed market: debt may be easier.",
"Fixed capital rises with scale, capital-intensive technique, growth and diversification; it falls with leasing and collaboration.",
"Net working capital = current assets − current liabilities.",
"Working capital rises with credit allowed, long production cycle, competition and inflation; it falls with credit availed and efficiency.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
