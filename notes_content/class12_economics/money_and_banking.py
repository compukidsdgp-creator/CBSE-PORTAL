"""Class 12 Economics — Macro Chapter 2: Money and Banking (NCERT, CBSE 2026–27 syllabus, Part A Unit 2)."""

CHAPTER = {
"slug": "money-and-banking",
"class": "12", "subject": "Economics", "subject_slug": "economics", "number": 2,
"title": "Money and Banking",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Part A · Unit 2 · Introductory Macroeconomics (6 marks)",
"description": "CBSE Class 12 Economics notes on Money and Banking: barter and the functions of money, money supply (M1), credit creation and the money multiplier, functions of the Reserve Bank of India, and credit control through bank rate, CRR, SLR, repo, reverse repo, open market operations and margin requirement.",
"glance": """
<p>This unit carries <b>6 of the 80 theory marks</b>. It starts with a simple question — why do we accept a piece of paper in exchange for real goods? — and then shows that most money today is not paper at all, but bank deposits that banks create by lending. The last part explains how the Reserve Bank of India (RBI) issues currency, serves the government and the banks, and speeds up or slows down lending to keep prices steady.</p>
<ul>
  <li>Functions of money and the barter problem that each one removes.</li>
  <li>Money supply: M₁ = currency held by the public + net demand deposits of commercial banks.</li>
  <li>Money (credit) creation by banks with a numerical table, and the money multiplier.</li>
  <li>Functions of the central bank: bank of issue, government's bank, bankers' bank.</li>
  <li>How a change in repo rate, CRR, open market operations or margin requirement controls credit in inflation or deflation.</li>
</ul>
""",
"concepts": [
("Barter and the need for money", """
<p><b>Barter</b> is the direct exchange of goods for goods, without money. It works only when there is a <b>double coincidence of wants</b>: each person must have what the other wants, and want what the other has, at the same time. A weaver who wants rice must find a farmer who has spare rice <i>and</i> wants cloth (Fig. 1). In an economy with many people and goods, such a search wastes a great deal of time.</p>
<p>Barter has three more drawbacks. There is <b>no common unit</b> in which to express values, so every good needs a separate rate against every other good. Wealth is <b>hard to store</b>, because goods such as grain spoil and take up space. And it is difficult to agree on <b>future payments</b>, because the quality of the goods to be returned may be disputed.</p>
"""),
("Meaning and functions of money", """
<p><b>Money</b> is anything that is commonly accepted as a medium of exchange. Each of its functions answers one drawback of barter.</p>
<ul>
  <li><b>Medium of exchange</b> (the main function). Goods are sold for money, and money buys other goods. Sale and purchase become two separate acts, so a double coincidence of wants is no longer needed.</li>
  <li><b>Measure of value or unit of account.</b> All values are expressed in one unit. If a pen costs ₹20 and a notebook ₹60, one notebook is worth 60 ÷ 20 = 3 pens. Accounts and comparisons become easy. When the general price level rises, each rupee buys less: the <b>purchasing power of money</b> falls.</li>
  <li><b>Store of value.</b> Money is not perishable, costs little to store and is accepted by everyone at any time, so purchasing power can be carried into the future. Land, gold and bonds also store value, but they may not be easy to convert into other goods. Money stores value well only if its own value is stable: high inflation weakens this function.</li>
  <li><b>Standard of deferred payments.</b> Loans, interest, rent and salaries to be paid later can be fixed in money, because money is generally acceptable and its value is more stable than that of most goods. This makes borrowing and lending possible.</li>
</ul>
"""),
("Fiat money and legal tender", """
<p>A ₹500 note is worth very little as paper. It is accepted because the issuing authority guarantees its value: every currency note except the one-rupee note carries the RBI Governor's promise to pay the bearer. Money that has no intrinsic value of its own, unlike a gold or silver coin, is called <b>fiat money</b>.</p>
<p>Notes and coins are also <b>legal tender</b>: by law, no citizen of the country can refuse them in settlement of a transaction. A cheque drawn on a savings or current account <i>can</i> be refused. Demand deposits are therefore money, but they are not legal tender.</p>
"""),
("Supply of money", """
<p><b>Money supply</b> is the total stock of money in circulation among the public <b>at a particular point of time</b>. It is a <b>stock</b>, not a flow. The syllabus measure is:</p>
<p class="eq">M₁ = CU + DD</p>
<ul>
  <li><b>CU – currency held by the public:</b> notes and coins with households and firms. Cash lying in bank vaults is not included.</li>
  <li><b>DD – net demand deposits of commercial banks:</b> deposits that can be withdrawn on demand, such as current and savings accounts, against which cheques can be drawn.</li>
</ul>
<p><b>Why “net”?</b> Only the public's deposits are counted. <b>Inter-bank deposits</b>, which one bank holds with another, are left out because they are not held by the public. “Public” means everyone except the institutions that create money: the government, the central bank and the commercial banks.</p>
<p>For reading the NCERT text, the RBI's four traditional measures are:</p>
<table><tr><th>Measure</th><th>What it contains</th><th>Type</th></tr>
<tr><td>M₁</td><td>CU + DD</td><td rowspan="2">Narrow money</td></tr>
<tr><td>M₂</td><td>M₁ + savings deposits with Post Office savings banks</td></tr>
<tr><td>M₃</td><td>M₁ + net time deposits of commercial banks</td><td rowspan="2">Broad money</td></tr>
<tr><td>M₄</td><td>M₃ + total deposits with Post Office savings organisations (excluding National Savings Certificates)</td></tr></table>
<p>They are in decreasing order of <b>liquidity</b>: M₁ is the easiest to use for transactions, M₄ the least. M₃, also called <b>aggregate monetary resources</b>, is the most commonly used.</p>
"""),
("Commercial banks and their balance sheet", """
<p>A <b>commercial bank</b> accepts deposits from the public and lends out part of these funds to earn a profit. It charges borrowers a higher rate of interest than it pays depositors; the difference is the <b>spread</b>.</p>
<p>A bank's balance sheet has two sides. Deposits are its <b>liabilities</b>, because depositors can ask for them back. Its <b>assets</b> are its <b>reserves</b> (cash it holds and its deposits with the RBI) and the <b>loans</b> it has given, which borrowers must repay.</p>
<p>Banks need not keep every rupee as reserves, because all depositors do not withdraw their money on the same day. NCERT explains this with a goldsmith who keeps people's gold and gives paper receipts for it. The receipts begin to circulate as money. Noticing that the gold is never all claimed at once, he issues extra receipts as loans. He has created money, and modern banks do the same.</p>
"""),
("Money creation by the commercial banking system", """
<p>Banks must keep a fixed fraction of their deposits as reserves. This is the <b>legal reserve ratio (LRR)</b>, also called the required reserve ratio. Board questions usually take CRR and SLR together as the LRR; the NCERT example uses CRR alone. Three assumptions keep the example simple: the whole banking system is treated as one unit, all payments are made through banks so that every loan comes back as a deposit, and banks lend all they are allowed to lend.</p>
<p><b>Example.</b> The public deposits ₹1,000 in cash and LRR = 20% (Fig. 2).</p>
<ol>
  <li>The bank keeps 20% of ₹1,000 = ₹200 and lends ₹800.</li>
  <li>The borrower spends the ₹800. Those who receive it deposit it in their banks. Deposits rise by ₹800; banks keep ₹160 and lend ₹640.</li>
  <li>The ₹640 also returns as a deposit; ₹128 is kept and ₹512 is lent.</li>
  <li>Each round is 80% of the one before, so the additions become smaller and finally stop when required reserves equal the original cash of ₹1,000.</li>
</ol>
<table><tr><th>Round</th><th>Deposit (₹)</th><th>Reserve at 20% (₹)</th><th>Loan (₹)</th></tr>
<tr><td>1</td><td>1,000</td><td>200</td><td>800</td></tr>
<tr><td>2</td><td>800</td><td>160</td><td>640</td></tr>
<tr><td>3</td><td>640</td><td>128</td><td>512</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td><b>Total</b></td><td><b>5,000</b></td><td><b>1,000</b></td><td><b>4,000</b></td></tr></table>
<p>At first the public held ₹1,000 as deposits. At the end it holds deposits of ₹5,000, although there is no more cash than before (Fig. 3). The extra ₹4,000 is money <b>created by lending</b>. That is why a commercial bank is called a <b>creator of money</b>.</p>
"""),
("Money multiplier and the limit to credit creation", """
<p>The <b>money multiplier</b> (deposit or credit multiplier) tells us how many times the initial deposit the total deposits become.</p>
<p class="eq">Money multiplier = 1 ÷ LRR</p>
<p class="eq">Total deposits<br>= Initial deposit × (1 ÷ LRR)</p>
<p>With LRR = 20%, the multiplier is 1 ÷ 0.20 = 5, so ₹1,000 supports deposits of ₹5,000. If LRR rises to 25%, the multiplier falls to 4 and the same reserves support only ₹4,000. Loans can be at most ₹3,000 instead of ₹4,000, so banks have to call back loans and money supply falls. <b>The higher the LRR, the smaller the money multiplier.</b></p>
<p>Banks therefore cannot create money without limit. The central bank fixes a reserve ratio that binds every bank, and this stops over-lending. In practice credit creation is smaller still if the public keeps part of the money as cash, if banks hold extra reserves, or if few people want to borrow.</p>
"""),
("The central bank and its functions: the RBI", """
<p>The <b>central bank</b> is the apex institution of a country's monetary system. India's central bank, the <b>Reserve Bank of India</b>, was set up in <b>1935</b>. Unlike a commercial bank, it does not take deposits from or lend to the general public, and profit is not its aim. Its functions (Fig. 4) are:</p>
<ul>
  <li><b>Bank of issue.</b> The RBI has the sole right to issue currency notes. (One-rupee notes and coins are issued by the Government of India and put into circulation through the RBI.) A single issuer brings <b>uniformity</b> in the currency, builds <b>public confidence</b> in it, and gives the RBI <b>control over money supply</b>.</li>
  <li><b>Government's bank.</b> It is the banker, agent and adviser to the government. As banker it keeps the government's accounts, receives and makes payments on its behalf, and gives it short-term credit. As agent it manages the <b>public debt</b>. As adviser it guides the government on monetary and financial matters.</li>
  <li><b>Bankers' bank and supervisor.</b> It holds part of the cash reserves of commercial banks, settles claims between banks through these accounts (<b>clearing house</b>), and regulates and supervises banks. It also lends to them when they cannot get funds from anywhere else: it is the <b>lender of last resort</b>. This protects depositors and prevents one bank's shortage of cash from becoming a panic.</li>
  <li><b>Controller of credit.</b> It regulates the volume and direction of credit through the instruments explained below.</li>
</ul>
<p>NCERT adds that it is the custodian of the country's <b>foreign exchange reserves</b>. It also uses the term <b>high-powered money</b> (reserve money or monetary base) for the currency issued by the central bank, held by the public or by banks: it is the base on which banks create deposits.</p>
"""),
("Quantitative instruments: bank rate, CRR, SLR, repo and reverse repo", """
<p>Quantitative instruments change the <b>total volume</b> of credit in the economy. Learn each one with its chain of effects.</p>
<ul>
  <li><b>Bank rate:</b> the rate of interest at which the RBI lends to commercial banks, usually explained as lending for <b>long-term</b> needs, with no agreement to buy back securities. A rise makes funds costlier for banks, so they raise their own lending rates; people borrow less and credit falls.</li>
  <li><b>Cash reserve ratio (CRR):</b> the percentage of its deposits that a bank must keep as <b>cash with the RBI</b>. A rise leaves banks with less to lend and lowers the money multiplier.</li>
  <li><b>Statutory liquidity ratio (SLR):</b> the percentage of its deposits that a bank must keep <b>with itself</b> in liquid assets such as cash, gold and approved government securities. A rise also reduces the funds available for lending.</li>
  <li><b>Repo rate:</b> the rate at which the RBI lends to banks for <b>short-term</b> needs against government securities, under an agreement that the securities will be bought back on a fixed date at a fixed price. A rise makes credit dearer, as with bank rate (Fig. 5).</li>
  <li><b>Reverse repo rate:</b> the rate at which the RBI <b>borrows</b> from banks, again against securities. When it rises, banks earn more by parking funds safely with the RBI, so they lend less to the public.</li>
</ul>
"""),
("Open market operations", """
<p><b>Open market operations (OMO)</b> are the purchase and sale of government securities (bonds) by the central bank in the open market.</p>
<ul>
  <li><b>RBI sells securities:</b> buyers pay by cheque, money moves from banks to the RBI, bank reserves fall, and banks can lend less. Money supply <b>contracts</b>.</li>
  <li><b>RBI buys securities:</b> the RBI pays the sellers, reserves of banks rise, and lending increases. Money supply <b>expands</b>.</li>
</ul>
<p>NCERT distinguishes two types. An <b>outright</b> operation is permanent: the RBI makes no promise to reverse it. A <b>repo</b> or <b>reverse repo</b> operation is temporary, because the date and price of the opposite transaction are fixed in advance.</p>
"""),
("Qualitative instruments: margin requirement", """
<p>Qualitative (selective) instruments change the <b>direction</b> of credit: they encourage or discourage loans for particular purposes. The one in the syllabus is the <b>margin requirement</b>, the difference between the value of the security offered for a loan and the amount of the loan given.</p>
<p class="eq">Loan = Value of security − Margin</p>
<p>If the margin is 30%, a security worth ₹10 lakh can fetch a loan of only ₹7 lakh. Raising it to 40% cuts the loan to ₹6 lakh, so borrowing is discouraged. The RBI can set a higher margin where it fears speculation and a lower one where it wants credit to grow.</p>
<p>NCERT also names <b>moral suasion</b>: the RBI persuades or advises banks to follow its policy, without using legal force.</p>
"""),
("Using the instruments: inflation and deflation", """
<p>When <b>aggregate demand is excessive</b> (inflation), the RBI makes credit <b>scarce and costly</b>. When demand is <b>deficient</b> (deflation), it makes credit <b>easily available and cheap</b>.</p>
<table><tr><th>Instrument</th><th>Inflation: reduce credit</th><th>Deflation: increase credit</th></tr>
<tr><td>Bank rate, repo rate</td><td>Raise</td><td>Lower</td></tr>
<tr><td>Reverse repo rate</td><td>Raise</td><td>Lower</td></tr>
<tr><td>CRR, SLR</td><td>Raise</td><td>Lower</td></tr>
<tr><td>Open market operations</td><td>Sell securities</td><td>Buy securities</td></tr>
<tr><td>Margin requirement</td><td>Raise</td><td>Lower</td></tr></table>
<p>Every rate, ratio and margin moves in the <b>same</b> direction; only the OMO entry needs thought. These tools affect demand by changing bank lending, so they work slowly if people do not want to borrow or banks do not want to lend.</p>
"""),
("Demonetisation and the move to digital payments", """
<p>On <b>8 November 2016</b> the government announced that the existing ₹500 and ₹1,000 notes would no longer be legal tender. The aim was to tackle corruption, black money, terrorism and fake currency. New ₹500 and ₹2,000 notes were introduced. There were long queues outside banks and a shortage of currency, which hurt economic activity for a time. On the positive side, NCERT notes better tax compliance, more savings in the formal financial system and more digital payment.</p>
<p>A <b>cashless</b> transaction moves digital information between accounts instead of notes and coins. Jan Dhan accounts, Aadhaar-enabled payment systems and e-wallets have helped it to spread in India. Paying digitally does not change the functions of money: it only transfers a <b>bank deposit</b>, which is already part of M₁.</p>
"""),
],
"diagrams": [
("barter", "Barter needs a double coincidence of wants. Money removes the need for it by separating sale from purchase.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-ba" xmlns="http://www.w3.org/2000/svg">
<title id="t-ba">Barter fails without a double coincidence of wants; with money the weaver sells cloth to anyone and buys rice from the farmer</title>
<defs><marker id="ba-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="280" y="24" font-weight="700" font-size="14" fill="#b42318">Barter: no exchange takes place</text>
<rect x="30" y="40" width="170" height="70" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/><text x="115" y="62" font-weight="700">Weaver</text><text x="115" y="81">has cloth</text><text x="115" y="99">wants rice</text>
<rect x="360" y="40" width="170" height="70" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/><text x="445" y="62" font-weight="700">Farmer</text><text x="445" y="81">has rice</text><text x="445" y="99">wants shoes, not cloth</text>
<path d="M208 75 L352 75" stroke="#9ca3af" stroke-width="2" stroke-dasharray="6 5"/>
<circle cx="280" cy="75" r="14" fill="#fff" stroke="#b42318" stroke-width="2"/><path d="M274 69 L286 81 M286 69 L274 81" stroke="#b42318" stroke-width="2.4"/>
<line x1="30" y1="140" x2="530" y2="140" stroke="#d1d5db"/>
<text x="280" y="168" font-weight="700" font-size="14" fill="#15803d">With money: two separate, easy exchanges</text>
<rect x="20" y="206" width="130" height="58" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.6"/><text x="85" y="231" font-weight="700">Any buyer</text><text x="85" y="250">wants cloth</text>
<rect x="215" y="206" width="130" height="58" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/><text x="280" y="231" font-weight="700">Weaver</text><text x="280" y="250">wants rice</text>
<rect x="410" y="206" width="130" height="58" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/><text x="475" y="231" font-weight="700">Farmer</text><text x="475" y="250">has rice</text>
<g stroke="#374151" stroke-width="2"><line x1="212" y1="222" x2="154" y2="222" marker-end="url(#ba-a)"/><line x1="153" y1="248" x2="211" y2="248" marker-end="url(#ba-a)"/><line x1="348" y1="222" x2="406" y2="222" marker-end="url(#ba-a)"/><line x1="407" y1="248" x2="349" y2="248" marker-end="url(#ba-a)"/></g>
<text x="183" y="209">cloth</text><text x="183" y="270">money</text><text x="377" y="209">money</text><text x="377" y="270">rice</text>
<text x="183" y="300" font-weight="700">1. Sale</text><text x="377" y="300" font-weight="700">2. Purchase</text>
</g>
</svg>
"""),
("credit-creation", "Money creation with an initial deposit of ₹1,000 and LRR = 20%. Each loan returns to the banks as the next deposit. Bar lengths are to scale.", """
<svg viewBox="0 0 560 350" role="img" aria-labelledby="t-cc" xmlns="http://www.w3.org/2000/svg">
<title id="t-cc">Three rounds of deposits of 1000, 800 and 640 rupees split into reserves and loans, with totals of 5000, 1000 and 4000</title>
<defs><marker id="cc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<rect x="150" y="12" width="14" height="14" fill="#f59e0b"/><text x="170" y="24">Reserve kept (20%)</text>
<rect x="320" y="12" width="14" height="14" fill="#93c5fd"/><text x="340" y="24">Loan given (80%)</text>
<g stroke="#9ca3af" stroke-dasharray="4 4"><path d="M240 82 L240 112 M540 82 L540 112 M300 152 L300 182 M540 152 L540 182"/></g>
<g stroke="#1f2937" stroke-width="1">
<rect x="165" y="42" width="75" height="40" fill="#f59e0b"/><rect x="240" y="42" width="300" height="40" fill="#93c5fd"/>
<rect x="240" y="112" width="60" height="40" fill="#f59e0b"/><rect x="300" y="112" width="240" height="40" fill="#93c5fd"/>
<rect x="300" y="182" width="48" height="40" fill="#f59e0b"/><rect x="348" y="182" width="192" height="40" fill="#93c5fd"/>
</g>
<g text-anchor="middle" font-weight="700"><text x="202" y="67">₹200</text><text x="390" y="67">₹800</text><text x="270" y="137">₹160</text><text x="420" y="137">₹640</text><text x="324" y="207">₹128</text><text x="444" y="207">₹512</text></g>
<text x="12" y="58" font-weight="700">Round 1</text><text x="12" y="76">deposit ₹1,000</text>
<text x="12" y="128" font-weight="700">Round 2</text><text x="12" y="146">deposit ₹800</text>
<text x="12" y="198" font-weight="700">Round 3</text><text x="12" y="216">deposit ₹640</text>
<g stroke="#374151" stroke-width="2"><line x1="300" y1="85" x2="300" y2="108" marker-end="url(#cc-a)"/><line x1="360" y1="155" x2="360" y2="178" marker-end="url(#cc-a)"/><line x1="420" y1="225" x2="420" y2="248" marker-end="url(#cc-a)"/></g>
<text x="312" y="101">loan is spent and deposited again</text><text x="372" y="171">spent and deposited again</text><text x="432" y="243">and so on</text>
<rect x="12" y="262" width="536" height="74" rx="8" fill="#f8fafc" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="280" y="285" text-anchor="middle" font-weight="700">When the process ends</text>
<text x="280" y="305" text-anchor="middle">Total deposits ₹5,000 = Reserves ₹1,000 + Loans ₹4,000</text>
<text x="280" y="325" text-anchor="middle">Money multiplier = 1 ÷ 0.20 = 5</text>
</g>
</svg>
"""),
("balance-sheet", "Balance sheet of the banking system before and after money creation (LRR = 20%). Assets always equal liabilities.", """
<svg viewBox="0 0 560 270" role="img" aria-labelledby="t-bs" xmlns="http://www.w3.org/2000/svg">
<title id="t-bs">Before: reserves 1000, deposits 1000. After: reserves 1000 and loans 4000, deposits 5000</title>
<defs><marker id="bs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#1a3a6b"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="129" y="24" text-anchor="middle" font-weight="700" font-size="14">Before lending (₹)</text>
<text x="431" y="24" text-anchor="middle" font-weight="700" font-size="14">After lending ends (₹)</text>
<g fill="#fff" stroke="#1a3a6b" stroke-width="1.6"><rect x="12" y="38" width="234" height="152"/><rect x="314" y="38" width="234" height="152"/></g>
<g fill="#1a3a6b"><rect x="12" y="38" width="234" height="28"/><rect x="314" y="38" width="234" height="28"/></g>
<g fill="#fff" font-weight="700" text-anchor="middle"><text x="70" y="57">Assets</text><text x="187" y="57">Liabilities</text><text x="372" y="57">Assets</text><text x="489" y="57">Liabilities</text></g>
<g stroke="#1a3a6b" stroke-width="1.4"><line x1="129" y1="38" x2="129" y2="190"/><line x1="431" y1="38" x2="431" y2="190"/><line x1="12" y1="156" x2="246" y2="156"/><line x1="314" y1="156" x2="548" y2="156"/></g>
<text x="20" y="92">Reserves</text><text x="122" y="92" text-anchor="end">1,000</text><text x="20" y="122">Loans</text><text x="122" y="122" text-anchor="end">0</text>
<text x="137" y="92">Deposits</text><text x="239" y="92" text-anchor="end">1,000</text>
<text x="322" y="92">Reserves</text><text x="424" y="92" text-anchor="end">1,000</text><text x="322" y="122" font-weight="700" fill="#1d4ed8">Loans</text><text x="424" y="122" text-anchor="end" font-weight="700" fill="#1d4ed8">4,000</text>
<text x="439" y="92" font-weight="700" fill="#1d4ed8">Deposits</text><text x="541" y="92" text-anchor="end" font-weight="700" fill="#1d4ed8">5,000</text>
<g font-weight="700"><text x="20" y="178">Total</text><text x="122" y="178" text-anchor="end">1,000</text><text x="137" y="178">Total</text><text x="239" y="178" text-anchor="end">1,000</text><text x="322" y="178">Total</text><text x="424" y="178" text-anchor="end">5,000</text><text x="439" y="178">Total</text><text x="541" y="178" text-anchor="end">5,000</text></g>
<line x1="256" y1="114" x2="304" y2="114" stroke="#1a3a6b" stroke-width="3" marker-end="url(#bs-a)"/>
<text x="129" y="216" text-anchor="middle">M₁ = 0 + 1,000 = 1,000</text><text x="431" y="216" text-anchor="middle">M₁ = 0 + 5,000 = 5,000</text>
<text x="280" y="250" text-anchor="middle" font-weight="700" fill="#15803d">Money created by lending = 5,000 − 1,000 = ₹4,000</text>
</g>
</svg>
"""),
("rbi-functions", "Functions of the central bank, with the instruments of credit control. Moral suasion is named in NCERT; the others are in the CBSE syllabus.", """
<svg viewBox="0 0 560 400" role="img" aria-labelledby="t-rb" xmlns="http://www.w3.org/2000/svg">
<title id="t-rb">Tree diagram of the functions of the Reserve Bank of India and the quantitative and qualitative instruments of credit control</title>
<g fill="none" stroke="#6b7280" stroke-width="1.8">
<path d="M280 50 L280 70 M74 70 L486 70 M74 70 L74 88 M212 70 L212 88 M349 70 L349 88 M486 70 L486 88"/>
<path d="M486 182 L486 206 M180 206 L486 206 M180 206 L180 226 M450 206 L450 226"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937" text-anchor="middle">
<rect x="150" y="14" width="260" height="36" rx="8" fill="#1a3a6b"/><text x="280" y="37" fill="#fff" font-weight="700" font-size="14">Central bank (RBI)</text>
<g stroke-width="1.6"><rect x="10" y="88" width="128" height="94" rx="8" fill="#fef3c7" stroke="#b45309"/><rect x="148" y="88" width="128" height="94" rx="8" fill="#dcfce7" stroke="#15803d"/><rect x="285" y="88" width="128" height="94" rx="8" fill="#f3e8ff" stroke="#7e22ce"/><rect x="422" y="88" width="128" height="94" rx="8" fill="#eff6ff" stroke="#1d4ed8"/></g>
<text x="74" y="109" font-weight="700">Bank of issue</text><text x="74" y="130">sole right to issue</text><text x="74" y="147">currency notes</text>
<text x="212" y="109" font-weight="700">Govt.'s bank</text><text x="212" y="130">banker, agent</text><text x="212" y="147">and adviser</text>
<text x="349" y="109" font-weight="700">Bankers' bank</text><text x="349" y="130">holds reserves,</text><text x="349" y="147">clearing house,</text><text x="349" y="164">lender of last resort</text>
<text x="486" y="109" font-weight="700">Credit control</text><text x="486" y="130">regulates volume</text><text x="486" y="147">and direction</text><text x="486" y="164">of credit</text>
<rect x="20" y="226" width="320" height="158" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="180" y="249" font-weight="700">Quantitative instruments</text><text x="180" y="267" fill="#4b5563">(total volume of credit)</text>
<g text-anchor="start"><text x="36" y="293">• Bank rate</text><text x="36" y="317">• Repo rate</text><text x="36" y="341">• Reverse repo rate</text><text x="36" y="365">• Open market operations</text><text x="208" y="293">• CRR</text><text x="208" y="317">• SLR</text></g>
<rect x="360" y="226" width="180" height="158" rx="8" fill="#f8fafc" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="450" y="249" font-weight="700">Qualitative instruments</text><text x="450" y="267" fill="#4b5563">(direction of credit)</text>
<g text-anchor="start"><text x="374" y="293">• Margin requirement</text><text x="374" y="317">• Moral suasion</text></g>
</g>
</svg>
"""),
("repo-chain", "How a change in the repo rate works its way to the price level. Write this chain in words in a 3- or 4-mark answer.", """
<svg viewBox="0 0 560 372" role="img" aria-labelledby="t-rc" xmlns="http://www.w3.org/2000/svg">
<title id="t-rc">Two flowcharts: a higher repo rate reduces credit and demand to check inflation; a lower repo rate raises credit and demand to check deflation</title>
<defs><marker id="rc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="142" y="24" font-weight="700" font-size="14" fill="#b42318">To check inflation</text><text x="418" y="24" font-weight="700" font-size="14" fill="#15803d">To check deflation</text>
<g fill="#fef2f2" stroke="#b42318" stroke-width="1.5"><rect x="17" y="38" width="250" height="38" rx="8"/><rect x="17" y="96" width="250" height="38" rx="8"/><rect x="17" y="154" width="250" height="38" rx="8"/><rect x="17" y="212" width="250" height="38" rx="8"/><rect x="17" y="270" width="250" height="38" rx="8"/></g>
<g fill="#f0fdf4" stroke="#15803d" stroke-width="1.5"><rect x="293" y="38" width="250" height="38" rx="8"/><rect x="293" y="96" width="250" height="38" rx="8"/><rect x="293" y="154" width="250" height="38" rx="8"/><rect x="293" y="212" width="250" height="38" rx="8"/><rect x="293" y="270" width="250" height="38" rx="8"/></g>
<g stroke="#374151" stroke-width="2"><line x1="142" y1="77" x2="142" y2="94" marker-end="url(#rc-a)"/><line x1="142" y1="135" x2="142" y2="152" marker-end="url(#rc-a)"/><line x1="142" y1="193" x2="142" y2="210" marker-end="url(#rc-a)"/><line x1="142" y1="251" x2="142" y2="268" marker-end="url(#rc-a)"/><line x1="142" y1="309" x2="142" y2="326" marker-end="url(#rc-a)"/><line x1="418" y1="77" x2="418" y2="94" marker-end="url(#rc-a)"/><line x1="418" y1="135" x2="418" y2="152" marker-end="url(#rc-a)"/><line x1="418" y1="193" x2="418" y2="210" marker-end="url(#rc-a)"/><line x1="418" y1="251" x2="418" y2="268" marker-end="url(#rc-a)"/><line x1="418" y1="309" x2="418" y2="326" marker-end="url(#rc-a)"/></g>
<text x="142" y="62" font-weight="700">RBI raises the repo rate</text><text x="142" y="120">Banks pay more to borrow from RBI</text><text x="142" y="178">Banks raise their lending rates</text><text x="142" y="236">People and firms borrow less</text><text x="142" y="294">Aggregate demand falls</text><text x="142" y="346" font-weight="700" fill="#b42318">Pressure on prices eases</text>
<text x="418" y="62" font-weight="700">RBI lowers the repo rate</text><text x="418" y="120">Banks pay less to borrow from RBI</text><text x="418" y="178">Banks lower their lending rates</text><text x="418" y="236">People and firms borrow more</text><text x="418" y="294">Aggregate demand rises</text><text x="418" y="346" font-weight="700" fill="#15803d">Output and prices recover</text>
</g>
</svg>
"""),
],
"formulas": [
("Money supply (M₁)", "Currency held by the public + Net demand deposits", "500 + 300 = 800"),
("Net demand deposits", "Total demand deposits − Inter-bank deposits", "340 − 40 = 300"),
("Legal reserve ratio", "(Required reserves ÷ Deposits) × 100", "(200 ÷ 1,000) × 100 = 20%"),
("Money multiplier", "1 ÷ LRR", "1 ÷ 0.20 = 5"),
("Total deposits", "Initial deposit × (1 ÷ LRR)", "1,000 × 5 = 5,000"),
("Total loans", "Total deposits − Initial deposit (held as reserves)", "5,000 − 1,000 = 4,000"),
("Margin", "Value of security − Loan given", "10 lakh − 7 lakh = 3 lakh"),
("Bank rate", "RBI's lending rate to banks (long-term needs)", "raise it → credit falls"),
("Repo rate", "RBI's lending rate to banks (short-term, against securities)", "raise it → credit falls"),
("Reverse repo rate", "Rate RBI pays when it borrows from banks", "raise it → credit falls"),
("CRR", "% of deposits kept as cash with the RBI", "raise it → credit falls"),
("SLR", "% of deposits kept with itself in liquid assets", "raise it → credit falls"),
("Open market operations", "RBI buys or sells government securities", "sell → credit falls"),
],
"worked": [
("State the two components of M₁. From the following data, calculate M₁ (₹ crore): currency held by the public 28,000; cash held by commercial banks 900; total demand deposits with commercial banks 19,500; inter-bank deposits included in them 1,500; time deposits 60,000. (3 marks)", """
<ol>
<li>M₁ = Currency held by the public + Net demand deposits of commercial banks.</li>
<li>Net demand deposits = 19,500 − 1,500 = 18,000 (inter-bank deposits are not held by the public).</li>
<li>M₁ = 28,000 + 18,000 = <b>₹46,000 crore</b>.</li>
</ol>
<p class="ans">Cash held by banks is left out because it is not with the public. Time deposits are left out because they cannot be withdrawn on demand.</p>
"""),
("“Money solves the problems of barter.” Justify the statement with three functions of money. (3 marks)", """
<ol>
<li><b>Medium of exchange:</b> goods are sold for money and money buys other goods, so a double coincidence of wants is not needed.</li>
<li><b>Measure of value:</b> every good has a price in one common unit, so we need not remember an exchange rate between each pair of goods.</li>
<li><b>Store of value:</b> money does not perish and is easy to store, so wealth can be saved for later use. Under barter, wealth had to be kept in goods that spoil.</li>
</ol>
"""),
("(a) Explain the process of money creation by commercial banks, taking an initial deposit of ₹2,000 crore and a legal reserve ratio of 25%. (b) What happens to total deposits if the ratio is raised to 40%? (4 + 2 = 6 marks)", """
<p><b>(a)</b> Banks keep 25% of each deposit as reserves and lend the rest. Loans are spent, and those who receive the money deposit it again in banks.</p>
<table><tr><th>Round</th><th>Deposit (₹ crore)</th><th>Reserve 25%</th><th>Loan</th></tr>
<tr><td>1</td><td>2,000</td><td>500</td><td>1,500</td></tr>
<tr><td>2</td><td>1,500</td><td>375</td><td>1,125</td></tr>
<tr><td>3</td><td>1,125</td><td>281.25</td><td>843.75</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td><b>Total</b></td><td><b>8,000</b></td><td><b>2,000</b></td><td><b>6,000</b></td></tr></table>
<ol>
<li>Money multiplier = 1 ÷ 0.25 = 4.</li>
<li>Total deposits = 2,000 × 4 = <b>₹8,000 crore</b>, of which loans are 8,000 − 2,000 = <b>₹6,000 crore</b>.</li>
<li>The process stops when the required reserves (25% of 8,000 = 2,000) equal the initial deposit.</li>
</ol>
<p><b>(b)</b> Multiplier = 1 ÷ 0.40 = 2.5, so total deposits = 2,000 × 2.5 = <b>₹5,000 crore</b>. They are ₹3,000 crore lower.</p>
<p class="ans">A higher reserve ratio leaves banks with less to lend in every round, so the multiplier and total money creation fall.</p>
"""),
("An initial deposit of ₹5,000 crore leads to total deposits of ₹40,000 crore in the banking system. (a) Find the legal reserve ratio. (b) If the ratio is reduced to 10%, by how much will total deposits rise? (3 marks)", """
<ol>
<li>Money multiplier = 40,000 ÷ 5,000 = 8.</li>
<li>(a) LRR = 1 ÷ 8 = 0.125 = <b>12.5%</b>.</li>
<li>(b) New multiplier = 1 ÷ 0.10 = 10, so total deposits = 5,000 × 10 = ₹50,000 crore. The rise is 50,000 − 40,000 = <b>₹10,000 crore</b>.</li>
</ol>
"""),
("Assertion (A): When the central bank sells government securities in the open market, the lending capacity of commercial banks falls. Reason (R): Payment for the securities reduces the reserves of commercial banks. Choose the correct option: (a) both are true and R explains A; (b) both are true but R does not explain A; (c) A is true, R is false; (d) A is false, R is true. (1 mark)", """
<p class="ans"><b>(a)</b> Both are true and R is the correct explanation of A. Buyers pay from their bank accounts, so reserves move from commercial banks to the central bank, and banks can lend less.</p>
"""),
("Distinguish between (a) CRR and SLR, and (b) repo rate and reverse repo rate. (4 marks)", """
<table><tr><th>CRR</th><th>SLR</th></tr>
<tr><td>Percentage of deposits kept <b>with the RBI</b>.</td><td>Percentage of deposits kept <b>by the bank itself</b>.</td></tr>
<tr><td>Kept only as cash.</td><td>Kept in liquid assets: cash, gold, approved government securities.</td></tr></table>
<table><tr><th>Repo rate</th><th>Reverse repo rate</th></tr>
<tr><td>Rate at which the RBI <b>lends</b> to commercial banks.</td><td>Rate at which the RBI <b>borrows</b> from commercial banks.</td></tr>
<tr><td>A rise makes borrowing from the RBI costlier, so banks raise lending rates.</td><td>A rise makes it attractive for banks to park funds with the RBI instead of lending.</td></tr></table>
<p class="ans">A rise in any of the four reduces the credit available to the public.</p>
"""),
("Prices in an economy are rising fast because of excess demand. Explain how the central bank can use (a) the repo rate and (b) open market operations to control the situation. (4 marks)", """
<ol>
<li><b>Repo rate</b> is the rate at which the central bank lends to commercial banks for short-term needs against securities. The central bank should <b>raise</b> it.</li>
<li>Borrowing becomes costlier for banks, so they raise their lending rates. Households and firms borrow and spend less, aggregate demand falls, and the pressure on prices eases.</li>
<li><b>Open market operations</b> are the purchase and sale of government securities by the central bank. It should <b>sell</b> securities.</li>
<li>Buyers pay from their bank accounts, so bank reserves fall. Banks have less to lend, credit and aggregate demand fall, and inflation is checked.</li>
</ol>
<p class="ans">Marks are given for the meaning, the direction of change and the chain of effects. Do not stop at “raise the repo rate”.</p>
"""),
("A commercial bank faces sudden heavy withdrawals and no other bank is willing to lend to it. Which function of the RBI can help the bank? Explain this function and its importance. (3 marks)", """
<ol>
<li>The RBI acts as the <b>lender of last resort</b>, which is part of its role as <b>bankers' bank</b>.</li>
<li>It lends to a commercial bank, against approved securities, when the bank cannot get funds from any other source.</li>
<li><b>Importance:</b> the bank can pay its depositors, public confidence is kept, and panic does not spread to other banks.</li>
</ol>
"""),
],
"mistakes": [
("Including all cash in money supply", "M₁ = all the currency issued by the RBI + demand deposits.", "M₁ = currency held by the public + net demand deposits. Cash held by banks is left out."),
("Treating money supply as a flow", "“Money supply is the money spent in a year.”", "It is a stock: the money held by the public at a point of time."),
("Using the percentage in the multiplier", "LRR = 20%, so multiplier = 1 ÷ 20 = 0.05.", "Change it to a fraction first: 1 ÷ 0.20 = 5."),
("Mixing up total deposits and loans", "Initial deposit 1,000, LRR 20%: “loans given = 5,000”.", "Total deposits = 5,000. Loans = 5,000 − 1,000 = 4,000."),
("Reversing open market operations", "“To control inflation the RBI buys securities.”", "It sells securities in inflation. Selling pulls money out of banks; buying puts money in."),
("Mixing up repo and reverse repo", "“Reverse repo is the rate at which banks borrow from the RBI.”", "Repo: the RBI lends to banks. Reverse repo: the RBI borrows from banks."),
("Saying CRR and SLR are both kept with the RBI", "“SLR is the cash that banks deposit with the RBI.”", "CRR is cash kept with the RBI. SLR is liquid assets the bank keeps with itself."),
],
"revision": [
"Barter needs a double coincidence of wants; money separates sale from purchase.",
"Functions of money: medium of exchange, measure of value, store of value, standard of deferred payments.",
"Fiat money has no intrinsic value; legal tender cannot be refused by law.",
"Demand deposits are money but not legal tender: a cheque can be refused.",
"Money supply is a stock. M₁ = currency held by the public + net demand deposits of commercial banks.",
"“Net” means inter-bank deposits are left out.",
"M₁ and M₂ are narrow money; M₃ and M₄ are broad money; M₁ is the most liquid.",
"Banks create money by lending: each loan comes back to the banking system as a new deposit.",
"Money multiplier = 1 ÷ LRR; a higher LRR means a smaller multiplier.",
"RBI (set up in 1935): bank of issue, government's bank, bankers' bank, controller of credit.",
"Coins and one-rupee notes are issued by the Government of India; all other notes by the RBI.",
"Lender of last resort: the RBI lends to a bank that cannot get funds from anywhere else.",
"CRR is cash with the RBI; SLR is liquid assets with the bank itself.",
"Repo: RBI lends to banks. Reverse repo: RBI borrows from banks.",
"Inflation: raise every rate, ratio and margin, and sell securities. Deflation: do the opposite.",
"Margin requirement = value of security − loan given; it is a qualitative instrument.",
],
"practice": [
("resources/economics-xii.html", "Class 12 Economics resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
