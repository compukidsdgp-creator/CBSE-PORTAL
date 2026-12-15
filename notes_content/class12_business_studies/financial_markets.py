"""Class 12 Business Studies (054) — Chapter 10: Financial Markets (NCERT, CBSE 2026–27 syllabus, Part B)."""

B = 'font-weight="700"'
BLUE, GREEN, GOLD, RED = ("#dbeafe", "#1d4ed8"), ("#dcfce7", "#15803d"), ("#fef9c3", "#a16207"), ("#fee2e2", "#b42318")


def _svg(tid, title, h, body):
    return (f'<svg viewBox="0 0 480 {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{tid}">{title}</title><defs><marker id="{tid}-a" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>'
            f'<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">{body}</g></svg>')


def _box(x, y, w, h, col, lines):
    """Rounded box with centred lines; the first line is bold."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
    top = y + h / 2 - (len(lines) - 1) * 9 + 5
    for i, s in enumerate(lines):
        out += f'<text x="{x + w / 2}" y="{top + i * 18}" text-anchor="middle" {B if i == 0 else ""}>{s}</text>'
    return out


def _arr(tid, d, dash=""):
    return f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.8" {dash} marker-end="url(#{tid}-a)"/>'


def _txt(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>'


def _alloc():
    t = "t-al"
    out = (_box(10, 108, 124, 72, GREEN, ["Households", "surplus funds", "(savers)"])
           + _box(174, 24, 132, 62, BLUE, ["Banks", "take deposits,", "give loans"])
           + _box(166, 202, 148, 62, GOLD, ["Financial markets", "shares, debentures", "and bonds"])
           + _box(346, 108, 124, 72, RED, ["Business firms", "need funds", "(investors)"])
           + _arr(t, "M72 108 V55 H171") + _arr(t, "M306 55 H408 V105")
           + _arr(t, "M72 180 V233 H163") + _arr(t, "M314 233 H408 V183")
           + _txt(240, 139, "Funds move from", extra=B) + _txt(240, 158, "savers to firms", extra=B)
           + _txt(86, 44, "deposits") + _txt(400, 44, "loans")
           + _txt(82, 254, "buy securities") + _txt(400, 254, "capital raised"))
    return _svg(t, "Funds flow from households to business firms through banks or through financial markets", 274, out)


def _classify():
    t = "t-cl"
    out = (_box(140, 8, 200, 40, GOLD, ["Financial market"])
           + '<path d="M240 48 V72 M110 72 H350" fill="none" stroke="#374151" stroke-width="1.8"/>'
           + _arr(t, "M110 72 V95") + _arr(t, "M350 72 V95")
           + _box(16, 98, 188, 62, GREEN, ["Money market", "short-term funds", "(up to one year)"])
           + _box(236, 98, 228, 62, BLUE, ["Capital market", "medium- and long-term funds", "(more than one year)"])
           + '<path d="M350 160 V184 M126 184 H366" fill="none" stroke="#374151" stroke-width="1.8"/>'
           + _arr(t, "M126 184 V207") + _arr(t, "M366 184 V207")
           + _box(16, 210, 220, 62, BLUE, ["Primary market", "new issue market:", "securities issued first time"])
           + _box(252, 210, 220, 62, BLUE, ["Secondary market", "stock exchange: existing", "securities bought and sold"]))
    return _svg(t, "Classification of financial markets into money market and capital market, and capital market into primary and secondary", 282, out)


STEPS = [("Choose a SEBI-registered broker", "sign the agreement and client form"),
         ("Open demat and bank accounts", "demat account with a DP"),
         ("Place the order", "number of shares and price"),
         ("Broker matches the order", "goes online to the exchange: best price"),
         ("Order is executed", "trade confirmation slip issued"),
         ("Contract note", "issued within 24 hours of the trade"),
         ("Pay-in day", "seller gives shares, buyer pays"),
         ("Settlement", "T+2 in NCERT, on a rolling basis"),
         ("Pay-out day", "exchange gives shares or money"),
         ("Shares credited", "directly to the buyer's demat account")]


def _trade():
    t, out, y = "t-tr", "", 8
    for i, (head, sub) in enumerate(STEPS):
        col = GREEN if i < 2 else BLUE if i < 6 else GOLD
        out += (f'<rect x="12" y="{y}" width="336" height="46" rx="8" fill="{col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
                f'<circle cx="38" cy="{y + 23}" r="14" fill="#1e3a8a"/>' + _txt(38, y + 28, i + 1, extra=f'{B} fill="#fff"')
                + _txt(62, y + 19, head, "start", f'{B} font-size="15"') + _txt(62, y + 37, sub, "start"))
        if i < 9:
            out += _arr(t, f"M180 {y + 46} V{y + 63}")
        y += 64
    for a, b, l1, l2, c in ((0, 1, "Get", "ready", GREEN), (2, 5, "Trade", "(day T)", BLUE), (6, 9, "Settle", "the deal", GOLD)):
        y1, y2 = 8 + 64 * a, 8 + 64 * b + 46
        out += (f'<path d="M358 {y1} H368 V{y2} H358" fill="none" stroke="{c[1]}" stroke-width="2"/>'
                + _txt(380, (y1 + y2) / 2 - 3, l1, "start", f'{B} font-size="15"') + _txt(380, (y1 + y2) / 2 + 16, l2, "start"))
    return _svg(t, "Flowchart of the ten steps of the screen-based trading and settlement procedure", y - 10, out)


def _demat():
    t = "t-dm"
    out = (_box(120, 8, 240, 60, BLUE, ["Depository", "NSDL or CDSL", "holds securities electronically"])
           + _box(120, 116, 240, 60, GOLD, ["Depository participant (DP)", "bank, broker or other", "authorised institution"])
           + _box(120, 224, 240, 60, GREEN, ["Investor", "beneficial owner (BO)", "with a demat account"])
           + "".join(f'<path d="M240 {a} V{b}" fill="none" stroke="#374151" stroke-width="1.8" marker-start="url(#{t}-a)" marker-end="url(#{t}-a)"/>'
                     for a, b in ((71, 113), (179, 221)))
           + _txt(254, 97, "electronic link", "start") + _txt(254, 205, "instructions, statements", "start"))
    s = _svg(t, "An investor deals with the depository through a depository participant", 292, out)
    return s.replace('orient="auto"', 'orient="auto-start-reverse"')


def _sebi():
    t = "t-sb"
    out = _box(120, 8, 240, 40, GOLD, ["Functions of SEBI"])
    rows = [("Regulatory", GREEN, ["Register brokers, sub-brokers, mutual funds", "Regulate intermediaries and takeover bids", "Inspections, enquiries, audits; levy fees"]),
            ("Development", BLUE, ["Train intermediaries", "Research and publish useful information", "Develop the capital markets"]),
            ("Protective", RED, ["Prohibit fraudulent and unfair practices", "Control insider trading", "Protect investors; promote fair practices"])]
    y = 70
    out += '<path d="M120 28 H14 V295" fill="none" stroke="#374151" stroke-width="1.8"/>'
    for name, c, pts in rows:
        out += _arr(t, f"M14 {y + 37} H29") + _box(32, y, 118, 74, c, [name])
        out += f'<rect x="150" y="{y}" width="322" height="74" rx="8" fill="#fff" stroke="{c[1]}" stroke-width="1.6"/>'
        for i, p in enumerate(pts):
            out += _txt(160, y + 23 + 20 * i, "• " + p, "start")
        y += 94
    return _svg(t, "Chart of the regulatory, development and protective functions of SEBI", y - 12, out)


CHAPTER = {
"slug": "financial-markets",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 10,
"title": "Financial Markets",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part B · Unit 10 · Business Finance and Marketing (Units 9–10 together: 15 marks)",
"description": "CBSE Class 12 Business Studies Chapter 10 notes: financial market, money market, capital market, primary and secondary markets, stock exchange, trading procedure, demat account and SEBI, with charts and model answers.",
"glance": """
<p>A business needs funds, and households have savings. A <b>financial market</b> brings the two together. This chapter explains the money market and the capital market, the two parts of the capital market (primary and secondary), how a stock exchange works, how shares are bought and sold on screen, and how <b>SEBI</b> protects investors. Most questions are cases: read the clue, name the market or function, then explain it.</p>
<ul>
  <li>Functions of a financial market, identified from a case.</li>
  <li>Differences: capital and money market; primary and secondary market.</li>
  <li>Six functions of a stock exchange.</li>
  <li>Steps in the trading procedure, with demat account and contract note.</li>
  <li>SEBI: objectives and its regulatory, development and protective functions.</li>
</ul>
""",
"concepts": [
("Concept of a financial market", """
<p><b>Households</b> save funds, and <b>business firms</b> invest them in production. A <b>financial market is a market for the creation and exchange of financial assets</b>, such as shares, debentures and bonds.</p>
<ul>
  <li><b>Creation</b> means the first issue of a security, for example new shares offered by a company.</li>
  <li><b>Exchange</b> means the purchase and sale of securities that already exist.</li>
</ul>
<p>Directing savings to their most productive use is called the <b>allocative function</b>. When it is done well, households earn a higher rate of return, and scarce resources go to the most productive firms.</p>
<p>Funds can be allocated through two alternative mechanisms: <b>banks</b> and <b>financial markets</b>. Households may deposit savings in a bank, which lends them to firms. Or they may buy shares and debentures offered by firms. Banks and markets compete with each other. This process of allocating funds is called <b>financial intermediation</b>.</p>
"""),
("Functions of a financial market", """
<ol>
  <li><b>Mobilisation of savings and channelling them into the most productive uses.</b> It transfers savings from savers to investors. Savers get a choice of investments.</li>
  <li><b>Facilitating price discovery.</b> Households supply funds and firms demand them. The interaction of <b>demand and supply</b> fixes the price of the financial asset being traded.</li>
  <li><b>Providing liquidity to financial assets.</b> Assets can be bought and sold easily, so holders can <b>convert them into cash</b> whenever they need to.</li>
  <li><b>Reducing the cost of transactions.</b> The market gives valuable information about securities. Buyers and sellers save the time, effort and money they would otherwise spend finding each other.</li>
</ol>
<p><b>Clues in a case:</b> “could sell the shares at once when she needed money” is liquidity. “The price was settled by the number of buyers and sellers” is price discovery. “Did not have to search for a buyer” is lower transaction cost.</p>
"""),
("Money market", """
<p>Financial markets are classified by the <b>maturity</b> of the instruments traded. The <b>money market is a market for short-term funds, dealing in monetary assets whose period of maturity is up to one year</b>. These assets are <b>close substitutes for money</b>.</p>
<p>Its features are:</p>
<ul>
  <li>It deals in <b>low-risk, unsecured, short-term</b> debt instruments that are <b>highly liquid</b> and traded every day.</li>
  <li>It has <b>no physical location</b>. Dealings take place over the telephone and the internet.</li>
  <li>It is used to raise short-term funds to meet <b>temporary shortages of cash</b>, and to earn returns on <b>temporary surpluses</b>.</li>
  <li><b>Participants</b> include the Reserve Bank of India (RBI), commercial banks, non-banking finance companies, state governments, large corporate houses and mutual funds.</li>
</ul>
<p><b>Examples:</b> treasury bills, commercial paper, certificates of deposit.</p>
"""),
("Capital market", """
<p>The <b>capital market</b> refers to the facilities and institutional arrangements through which <b>long-term funds, both debt and equity, are raised and invested</b>. It consists of development banks, commercial banks and stock exchanges.</p>
<p>In an <b>ideal capital market</b>:</p>
<ul>
  <li>finance is available at a <b>reasonable cost</b>;</li>
  <li>financial institutions are sufficiently developed, and market operations are <b>free, fair, competitive and transparent</b>;</li>
  <li>information flows efficiently, transaction costs are low and capital is allocated <b>most productively</b>.</li>
</ul>
<p>Its two parts are the <b>primary market</b> and the <b>secondary market</b>.</p>
"""),
("Capital market and money market: the differences", """
<table>
<tr><th>Basis</th><th>Capital market</th><th>Money market</th></tr>
<tr><td><b>Participants</b></td><td>Financial institutions, banks, companies, foreign investors and ordinary retail investors</td><td>Mostly institutions: RBI, banks, financial institutions, finance companies. Individuals may take part but normally do not</td></tr>
<tr><td><b>Instruments</b></td><td>Equity shares, preference shares, debentures, bonds</td><td>Treasury bills, trade bills, commercial paper, certificates of deposit</td></tr>
<tr><td><b>Investment outlay</b></td><td>A huge sum is not necessary, as the value of each unit is low</td><td>Huge sums are needed, as the instruments are expensive</td></tr>
<tr><td><b>Duration</b></td><td>Medium and long term</td><td>Short term: a maximum of one year, and even a single day</td></tr>
<tr><td><b>Liquidity</b></td><td>Liquid, as securities can be sold on a stock exchange, but some shares may not be actively traded</td><td>Higher liquidity. The Discount and Finance House of India (DFHI) was set up to provide a ready market</td></tr>
<tr><td><b>Safety</b></td><td>Riskier, in both return and repayment of the principal</td><td>Generally much safer: short period and financially sound issuers</td></tr>
<tr><td><b>Expected return</b></td><td>Generally higher: possible capital gains, and a share in profits through dividends</td><td>Generally lower</td></tr>
</table>
"""),
("Primary market (new issue market)", """
<p>The <b>primary market deals with new securities issued for the first time</b>. It is also called the <b>new issues market</b>. Its essential function is to transfer investible funds from savers to entrepreneurs who want to <b>set up a new enterprise or expand an existing one</b>.</p>
<ul>
  <li><b>Investors:</b> banks, financial institutions, insurance companies, mutual funds and individuals.</li>
  <li><b>What a company may raise:</b> capital in the form of equity shares, preference shares, debentures, loans and deposits.</li>
  <li><b>Why it raises funds:</b> new projects, expansion, diversification, modernisation, mergers and takeovers.</li>
</ul>
<p>Existing companies also use this market when they make a <b>further issue</b>.</p>
"""),
("Secondary market, and how it differs from the primary market", """
<p>The <b>secondary market</b>, also called the <b>stock market or stock exchange</b>, is a market for the <b>purchase and sale of existing securities</b>. It lets investors <b>disinvest</b> and provides liquidity and marketability to existing securities.</p>
<table>
<tr><th>Basis</th><th>Primary market</th><th>Secondary market</th></tr>
<tr><td><b>Securities</b></td><td>New securities are sold, by new companies or as further issues by existing companies</td><td>Only existing securities are traded</td></tr>
<tr><td><b>Parties</b></td><td>The company sells to the investor, directly or through an intermediary</td><td>Ownership passes between investors. The company is not involved</td></tr>
<tr><td><b>Capital formation</b></td><td>Funds flow from savers to the company, so it is promoted <b>directly</b></td><td>Shares become easier to sell, so it is promoted <b>indirectly</b></td></tr>
<tr><td><b>Buying and selling</b></td><td>Investors can only buy securities; they cannot sell them here</td><td>Investors can both buy and sell</td></tr>
<tr><td><b>Price</b></td><td>Decided by the management of the company</td><td>Decided by demand and supply</td></tr>
<tr><td><b>Location</b></td><td>No fixed geographical location</td><td>Located at specified places</td></tr>
</table>
"""),
("Stock exchange: meaning and functions", """
<p>A <b>stock exchange</b> is an institution that provides a <b>platform for buying and selling existing securities</b>. The Securities Contracts (Regulation) Act, 1956 describes it as a body of individuals, whether incorporated or not, constituted to assist, regulate or control the business of buying, selling or dealing in securities.</p>
<ol>
  <li><b>Providing liquidity and marketability to existing securities.</b> It creates a <b>continuous market</b>.</li>
  <li><b>Pricing of securities.</b> Prices are determined by <b>demand and supply</b>. This gives instant information to buyers and sellers.</li>
  <li><b>Safety of transactions.</b> Membership is <b>well regulated</b>, and dealings follow the existing legal framework. Investors get a safe and fair deal.</li>
  <li><b>Contributing to economic growth.</b> Repeated disinvestment and reinvestment channels savings into the most productive avenues, leading to <b>capital formation</b>.</li>
  <li><b>Spreading of equity cult.</b> It encourages wider share ownership by regulating new issues, improving trading practices and <b>educating the public</b> about investment.</li>
  <li><b>Providing scope for speculation.</b> Speculation is allowed in a <b>restricted and controlled</b> manner within the law. A certain degree of healthy speculation is needed for liquidity and price continuity.</li>
</ol>
<p><b>Example of an index:</b> the SENSEX is the benchmark index of BSE (formerly the Bombay Stock Exchange). It is based on <b>30</b> actively traded shares, and its movement shows the mood of the market.</p>
"""),
("Screen-based trading", """
<p>Shares are now bought and sold through <b>online, screen-based trading</b>. Brokers enter orders on a computer terminal, and nobody has to meet on a trading floor.</p>
<p><b>Advantages of the electronic trading system</b></p>
<ul>
  <li><b>Transparency:</b> participants can see the prices of all securities while business is going on.</li>
  <li><b>Efficient information flow:</b> it helps in fixing prices correctly.</li>
  <li><b>Efficient operations:</b> time, cost and the risk of error are reduced.</li>
  <li><b>Wide participation:</b> people across the country, and even abroad, can trade without knowing one another. This improves liquidity.</li>
  <li><b>Single trading platform:</b> all trading centres across the country are linked.</li>
</ul>
"""),
("Trading and settlement procedure", """
<ol>
  <li><b>Choose a broker.</b> The investor approaches a <b>registered broker or sub-broker</b>, signs a <b>broker–client agreement</b> and fills in the <b>client registration form</b>. Details asked for include PAN (compulsory), date of birth, address, occupation, residential status (Indian or NRI), and bank and depository accounts. The broker opens a trading account.</li>
  <li><b>Open a demat account</b> (also called a beneficial owner or BO account) with a depository participant, and a <b>bank account</b> for cash transactions.</li>
  <li><b>Place the order.</b> The investor tells the broker the number of shares and the price. The broker issues an <b>order confirmation slip</b>.</li>
  <li><b>Matching.</b> The broker goes online, connects to the stock exchange and matches the order with the <b>best price available</b>.</li>
  <li><b>Execution.</b> The order is executed electronically at the price mentioned. The broker issues a <b>trade confirmation slip</b>.</li>
  <li><b>Contract note.</b> The broker issues it <b>within 24 hours</b> of the trade. It shows the number of shares, price, date and time of the deal, and brokerage. It is <b>legally enforceable</b> and helps to settle disputes between investor and broker. A <b>Unique Order Code</b> given by the exchange is printed on it.</li>
  <li><b>Pay-in day.</b> The seller delivers the shares and the buyer pays cash for them, <b>before the settlement day</b>.</li>
  <li><b>Settlement.</b> NCERT gives a <b>T+2</b> rolling settlement: cash is paid or securities are delivered on the second working day after the trade date (T).</li>
  <li><b>Pay-out day.</b> The exchange delivers the shares or makes payment to the other broker. That broker pays the investor <b>within 24 hours</b>.</li>
  <li><b>Delivery in demat form.</b> The broker can deliver the shares <b>directly to the investor's demat account</b>. The investor instructs the depository participant to accept delivery.</li>
</ol>
<p><b>T+2 or T+1?</b> NCERT describes the T+2 cycle, in force from 1 April 2003. The market moved to a faster <b>T+1</b> cycle in January 2023. In an answer, write “T+2 as given in NCERT (now T+1 in practice)”.</p>
"""),
("Dematerialisation, depository and demat account", """
<p><b>Dematerialisation</b> is the process by which physical securities are <b>cancelled</b> and the investor gets an <b>electronic entry</b> for them in a demat account. The reverse process is called <b>rematerialisation</b>.</p>
<p><b>Benefits:</b> there is no risk of theft, loss or forgery. Transfer is quick and needs little paperwork. All holdings are in one account, and can be pledged for a loan.</p>
<p><b>Depository.</b> As a bank keeps money, a depository keeps <b>securities in electronic form</b> on behalf of the investor. India has two: <b>NSDL</b> (National Securities Depository Limited), which was the first, and <b>CDSL</b> (Central Depository Services Limited).</p>
<p><b>Depository participant (DP).</b> An investor cannot deal with a depository directly. The DP is the <b>intermediary between the investor and the depository</b> and maintains the demat accounts. Banks, financial institutions, stock brokers, clearing corporations and non-banking finance companies can become DPs.</p>
<p><b>Working of the demat system</b></p>
<ol>
  <li>Identify a DP, and submit the account opening form with documents such as PAN details and a photograph.</li>
  <li>Give the physical certificates to the DP with a <b>dematerialisation request form</b>. Shares allotted in a public offer are credited to the demat account automatically.</li>
  <li>To sell shares through a broker, instruct the DP to <b>debit the account</b> with that number of shares.</li>
  <li>The broker has the shares delivered to the stock exchange, receives payment and pays the seller.</li>
</ol>
"""),
("SEBI: why it was set up, and its objectives", """
<p>The <b>Securities and Exchange Board of India (SEBI)</b> was set up by the Government of India on <b>12 April 1988</b> as an interim administrative body. It was given <b>statutory status on 30 January 1992</b> through an ordinance, which was later replaced by the <b>SEBI Act, 1992</b>.</p>
<p><b>Reasons.</b> The capital market grew rapidly in the 1980s, and so did malpractices: self-styled merchant bankers, unofficial private placements, <b>rigging of prices</b>, unofficial premium on new issues, violation of company law and listing rules, and delay in delivery of shares. There were no adequate penal provisions to deal with them.</p>
<p><b>Purpose and role.</b> SEBI serves three groups:</p>
<ul>
  <li><b>Issuers</b> get a market in which they can raise finance easily, fairly and efficiently.</li>
  <li><b>Investors</b> get protection of their rights through adequate, accurate and regular information.</li>
  <li><b>Intermediaries</b> get a competitive, professional and expanding market with good infrastructure.</li>
</ul>
<p><b>Objectives of SEBI</b></p>
<ol>
  <li>To <b>regulate stock exchanges and the securities industry</b> and promote their orderly functioning.</li>
  <li>To <b>protect the rights and interests of investors</b>, particularly individual investors, and to guide and educate them.</li>
  <li>To <b>prevent trading malpractices</b>, and to balance self-regulation by the industry with its statutory regulation.</li>
  <li>To <b>regulate and develop a code of conduct and fair practices</b> for intermediaries such as brokers and merchant bankers, so as to make them competitive and professional.</li>
</ol>
"""),
("Functions of SEBI", """
<p><b>1. Regulatory functions</b></p>
<ul>
  <li>Registration of brokers, sub-brokers and other players in the market.</li>
  <li>Registration of collective investment schemes and mutual funds.</li>
  <li>Regulation of stock brokers, underwriters, merchant bankers and the business in stock exchanges.</li>
  <li>Regulation of <b>takeover bids</b> by companies.</li>
  <li>Conducting inspections, enquiries and audits of stock exchanges and intermediaries.</li>
  <li>Levying fees or other charges for carrying out the purposes of the Act.</li>
  <li>Using powers delegated under the Securities Contracts (Regulation) Act, 1956.</li>
</ul>
<p><b>2. Development functions</b></p>
<ul>
  <li><b>Training</b> of intermediaries of the securities market.</li>
  <li>Conducting <b>research</b> and publishing information useful to all market participants.</li>
  <li>Developing the capital markets by adopting a <b>flexible approach</b>.</li>
</ul>
<p><b>3. Protective functions</b></p>
<ul>
  <li>Prohibition of <b>fraudulent and unfair trade practices</b>, such as misleading statements, manipulation and price rigging.</li>
  <li>Controlling <b>insider trading</b> and imposing penalties for it.</li>
  <li>Undertaking steps for <b>investor protection</b>.</li>
  <li>Promoting <b>fair practices and a code of conduct</b> in the securities market.</li>
</ul>
<p><b>Two terms to know.</b> <i>Insider trading</i> is dealing in a company's securities by a person who has important information about it that the public does not yet have. <i>Price rigging</i> is artificially raising or lowering the price of a security to mislead investors.</p>
<p><b>Syllabus note.</b> Detailed study of each money market instrument, methods of floatation, and the history of NSE and OTCEI appear in older books. The 2026–27 syllabus does not list them, so they are not covered here.</p>
"""),
],
"diagrams": [
("allocation-of-funds", "Two ways for savings to reach business firms: through banks, or through financial markets.", _alloc()),
("classification", "Classification of financial markets. Maturity separates the money market from the capital market.", _classify()),
("trading-procedure", "Screen-based trading and settlement in ten steps. The market itself has used T+1 settlement since January 2023.", _trade()),
("demat-system", "The investor deals with the depository only through a depository participant.", _demat()),
("sebi-functions", "Functions of SEBI under three heads.", _sebi()),
],
"formulas": [
("Financial market", "market for creation and exchange of financial assets", "shares, debentures, bonds"),
("Financial intermediation", "process of allocating funds from savers to firms", "by banks or financial markets"),
("Money market", "short-term funds, maturity up to one year", "treasury bills"),
("Capital market", "medium- and long-term funds, debt and equity", "equity shares, debentures"),
("Primary market", "new securities issued for the first time", "a company's first public issue"),
("Secondary market", "existing securities bought and sold", "shares traded on NSE or BSE"),
("Contract note", "legally enforceable record of the trade", "issued within 24 hours"),
("Settlement cycle", "working days after trade date T", "T+2 in NCERT; now T+1"),
("Dematerialisation", "physical securities → electronic entry", "demat (BO) account"),
("Depository", "holds securities in electronic form", "NSDL, CDSL"),
("Depository participant", "link between investor and depository", "a bank or stock broker"),
("SEBI", "regulator of the securities market", "set up 1988, statutory 1992"),
],
"worked": [
("Meera says her broker charged a higher price than the one at which her order was executed. Name the document she can use to settle the dispute. Within what time must it be issued, and what does it show? (2 marks)", """
<p class="ans">The document is the <b>contract note</b>. It is <b>legally enforceable</b>. The broker must issue it <b>within 24 hours</b> of the trade. It shows the number of shares, the price, the date and time of the deal, and the brokerage.</p>
"""),
("“The money market is essentially a market for short-term funds.” Explain. (3 marks)", """
<ol>
<li><b>Period:</b> it deals in monetary assets whose maturity is up to one year. Some are issued even for a single day.</li>
<li><b>Nature:</b> the instruments are low-risk, unsecured and highly liquid, so they are close substitutes for money.</li>
<li><b>Use:</b> it helps to meet temporary shortages of cash and to earn returns on temporary surpluses. Participants include the RBI, commercial banks and large corporate houses.</li>
</ol>
"""),
("Asha needed money for her daughter's fees and sold her shares online the same day. She did not have to look for a buyer herself. The price depended on how many people wanted to buy and sell that share. Identify and explain the three functions of a financial market shown here. (3 marks)", """
<ol>
<li><b>Providing liquidity to financial assets</b> (“sold her shares online the same day”): assets can be bought and sold easily, so holders can convert them into cash when required.</li>
<li><b>Reducing the cost of transactions</b> (“did not have to look for a buyer herself”): the market provides information and saves the time, effort and money needed to find the other party.</li>
<li><b>Facilitating price discovery</b> (“the price depended on how many people wanted to buy and sell”): the interaction of demand and supply decides the price of the asset.</li>
</ol>
"""),
("Distinguish between capital market and money market on the basis of (a) instruments, (b) duration, (c) safety and (d) expected return. (4 marks)", """
<table>
<tr><th>Basis</th><th>Capital market</th><th>Money market</th></tr>
<tr><td><b>Instruments</b></td><td>Equity shares, preference shares, debentures, bonds</td><td>Treasury bills, commercial paper, certificates of deposit</td></tr>
<tr><td><b>Duration</b></td><td>Medium- and long-term securities</td><td>Maximum period of one year; may be issued even for a single day</td></tr>
<tr><td><b>Safety</b></td><td>Riskier in both returns and repayment of principal</td><td>Much safer, as the period is short and issuers are financially sound</td></tr>
<tr><td><b>Expected return</b></td><td>Generally higher, with possible capital gains and dividends</td><td>Generally lower</td></tr>
</table>
"""),
("Green Wheels Ltd. issued 10,00,000 new equity shares to the public at ₹120 each to build a new plant. Six months later Rohan, who had been allotted 100 of these shares, sold them to Sara at ₹150 each. (a) Name the market used in each case. (b) How much did the company receive in each case? (c) Calculate Rohan's gain, ignoring brokerage and taxes. (d) Who decided the price in each case? (4 marks)", """
<ol>
<li>(a) The issue by the company took place in the <b>primary market</b>. The sale by Rohan to Sara took place in the <b>secondary market</b>.</li>
<li>(b) From the issue: 10,00,000 × 120 = <b>₹12,00,00,000 (₹12 crore)</b>. From Rohan's sale the company received <b>nothing</b>, as ownership only passed from one investor to another.</li>
<li>(c) Gain = (150 − 120) × 100 = <b>₹3,000</b>.</li>
<li>(d) The <b>management of the company</b> decided the issue price of ₹120. <b>Demand and supply</b> on the stock exchange decided the price of ₹150.</li>
</ol>
"""),
("Name the institution that gives investors a platform to buy and sell existing securities. Explain any five of its functions. (6 marks)", """
<p>The institution is the <b>stock exchange</b>. It helps investors to convert securities into money and money into securities.</p>
<ol>
<li><b>Liquidity and marketability:</b> it gives a continuous market in which investors can sell existing securities and reinvest.</li>
<li><b>Pricing of securities:</b> the forces of demand and supply determine prices. Constant valuation gives instant information to buyers and sellers.</li>
<li><b>Safety of transactions:</b> membership is well regulated and dealings follow the legal framework, so the public gets a safe and fair deal.</li>
<li><b>Contribution to economic growth:</b> disinvestment and reinvestment direct savings to productive uses, which leads to capital formation.</li>
<li><b>Spreading of equity cult:</b> it regulates new issues, improves trading practices and educates the public, which leads to wider share ownership.</li>
</ol>
<p class="ans">Providing scope for <b>healthy, controlled speculation</b> is the sixth function. It may replace any one of these.</p>
"""),
("Farhan wants to buy 200 shares of a listed company for the first time. He has no broker, demat account or bank account. (a) Explain the steps he must follow till the shares are credited to him. (b) If his order is executed on a Thursday, on which day will it be settled under T+2 and under T+1? Saturday and Sunday are not working days, and there is no other holiday. (6 marks)", """
<p><b>(a) Steps</b></p>
<ol>
<li><b>Broker:</b> approach a registered broker, sign the broker–client agreement and fill in the client registration form with PAN, address, bank and other details.</li>
<li><b>Accounts:</b> open a demat account with a depository participant, and a bank account for cash transactions.</li>
<li><b>Order:</b> tell the broker to buy 200 shares and state the price. The broker issues an order confirmation slip.</li>
<li><b>Matching and execution:</b> the broker connects to the exchange and matches the order with the best price available. After execution he issues a trade confirmation slip.</li>
<li><b>Contract note and pay-in:</b> the broker issues the contract note within 24 hours. Farhan pays for the shares before the settlement day.</li>
<li><b>Settlement and delivery:</b> on pay-out day the exchange delivers the shares to the broker, and they are credited directly to Farhan's demat account.</li>
</ol>
<p><b>(b)</b> T is Thursday. The first working day after it is Friday and the second is Monday.</p>
<p class="ans"><b>T+2: Monday. T+1: Friday.</b> NCERT describes T+2. The market now follows T+1.</p>
"""),
("SEBI did the following: (i) conducted training for brokers; (ii) penalised a director who traded in his company's shares using unpublished information; (iii) laid down rules for a company making a takeover bid; (iv) published research useful to investors; (v) acted against a group that rigged the price of a share; (vi) ordered an audit of a stock exchange. Classify each under the proper head of SEBI's functions and state the function. (6 marks)", """
<table>
<tr><th>Action</th><th>Head</th><th>Function</th></tr>
<tr><td>(i)</td><td><b>Development</b></td><td>Training of intermediaries of the securities market</td></tr>
<tr><td>(ii)</td><td><b>Protective</b></td><td>Controlling insider trading and imposing penalties</td></tr>
<tr><td>(iii)</td><td><b>Regulatory</b></td><td>Regulation of takeover bids by companies</td></tr>
<tr><td>(iv)</td><td><b>Development</b></td><td>Conducting research and publishing useful information</td></tr>
<tr><td>(v)</td><td><b>Protective</b></td><td>Prohibiting fraudulent and unfair trade practices such as price rigging</td></tr>
<tr><td>(vi)</td><td><b>Regulatory</b></td><td>Conducting inspections, enquiries and audits of stock exchanges</td></tr>
</table>
"""),
],
"mistakes": [
("Company's role in the secondary market", "The company gets money each time its shares are sold on the exchange.", "It gets money only when it issues securities in the primary market. Later sales pass funds between investors."),
("Primary market is only for new companies", "Only a new company can use the primary market.", "Existing companies also use it when they make further issues. The security must be new, not the company."),
("Putting insider trading under the wrong head", "Controlling insider trading is a regulatory function.", "It is a protective function. Registration, takeover bids, audits and fees are regulatory."),
("Mixing up objectives and functions of SEBI", "Listing “registration of brokers” as an objective.", "Objectives are aims, such as protecting investors. Registration of brokers is a regulatory function."),
("Confusing depository with DP", "Investors open a demat account directly with NSDL.", "NSDL and CDSL are depositories. The account is opened through a depository participant, such as a bank or broker."),
("Contract note and confirmation slip", "The broker gives the contract note when the order is placed.", "Order confirmation slip: on placing the order. Contract note: within 24 hours after the trade is executed."),
("Confusing liquidity with safety", "The capital market is safer as shares can be sold at any time.", "Easy sale is liquidity. On safety, money market instruments score higher: short period and sound issuers."),
],
"revision": [
"Financial market = market for the creation and exchange of financial assets.",
"Funds reach firms through banks or financial markets: financial intermediation.",
"Four functions: mobilise savings, price discovery, liquidity, lower transaction cost.",
"Money market: up to one year, low risk, highly liquid, no physical location.",
"Capital market: medium- and long-term funds, both debt and equity.",
"Primary market: new securities; company gets the funds; management decides the price.",
"Secondary market: existing securities; company not involved; demand and supply decide the price.",
"Capital formation: primary market directly, secondary market indirectly.",
"Stock exchange functions: liquidity, pricing, safety, economic growth, equity cult, scope for speculation.",
"Trading: broker → demat and bank accounts → order → match → execute → contract note → pay-in → settlement → pay-out → demat credit.",
"Contract note: within 24 hours, legally enforceable, carries the Unique Order Code.",
"Settlement: T+2 in NCERT; the market moved to T+1 in January 2023.",
"Dematerialisation: physical securities are cancelled and become an electronic entry.",
"Depositories: NSDL and CDSL. A DP links the investor to the depository.",
"SEBI: set up on 12 April 1988; statutory status on 30 January 1992.",
"SEBI functions: regulatory (register, audit), development (train, research), protective (insider trading, unfair practices).",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
