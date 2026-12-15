"""Class 12 Economics — Macro Chapter 5: Balance of Payments and Foreign Exchange (NCERT, CBSE 2026–27 syllabus, Part A Unit 5)."""

CHAPTER = {
"slug": "balance-of-payments-and-foreign-exchange",
"class": "12", "subject": "Economics", "subject_slug": "economics", "number": 5,
"title": "Balance of Payments and Foreign Exchange",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Part A · Unit 5 · Introductory Macroeconomics (6 marks)",
"description": "CBSE Class 12 Economics notes on Balance of Payments and Foreign Exchange: current and capital account, BoP surplus and deficit, autonomous and accommodating transactions, exchange rate determination, and fixed, flexible and managed floating rates, with diagrams and solved numericals.",
"glance": """
<p>This unit carries <b>6 of the 80 theory marks</b>. It has two halves. The first is the <b>balance of payments</b>: the record of a country's dealings with the rest of the world. The second is the <b>foreign exchange rate</b>: the price at which one currency is exchanged for another. The link between them is simple. Every entry in the balance of payments brings foreign currency in or takes it out, so it changes the supply of, or the demand for, foreign currency.</p>
<ul>
  <li>Put a transaction in the current or capital account, on the credit or debit side, <b>with a reason</b>.</li>
  <li>Calculate balance of trade, net invisibles and current account balance.</li>
  <li>Distinguish autonomous from accommodating transactions, and explain a BoP deficit.</li>
  <li>Show with a diagram how the exchange rate is determined, and what makes it change.</li>
  <li>Compare fixed, flexible and managed floating rates; depreciation and devaluation.</li>
</ul>
""",
"concepts": [
("The open economy", """
<p>An <b>open economy</b> trades with other countries. It is linked to them in three ways:</p>
<ul>
  <li><b>Output market:</b> people can choose between domestic and foreign goods.</li>
  <li><b>Financial market:</b> people can choose between domestic and foreign assets.</li>
  <li><b>Labour market:</b> firms can choose where to produce, and workers where to work.</li>
</ul>
<p>Foreign sellers want to be paid in a currency they can use. So these links need a <b>record</b> of payments (the balance of payments) and a <b>price</b> for currencies (the exchange rate).</p>
"""),
("What the balance of payments is", """
<p>The <b>balance of payments (BoP)</b> records the transactions in <b>goods, services and assets</b> between the <b>residents</b> of a country and the rest of the world during a given period, usually a year.</p>
<ul>
  <li><b>Credit (+):</b> a transaction that brings foreign exchange <b>into</b> the country, e.g. exports or a loan received from abroad.</li>
  <li><b>Debit (−):</b> a transaction that takes foreign exchange <b>out</b>, e.g. imports or a loan given to a foreigner.</li>
</ul>
<p>It has two main accounts, the <b>current account</b> and the <b>capital account</b> (Fig. 1).</p>
"""),
("Current account", """
<p>The <b>current account</b> records trade in goods and services, and transfer payments. These items do not change the country's foreign assets or liabilities.</p>
<ol>
  <li><b>Trade in goods</b> (visible trade) – exports and imports of goods.</li>
  <li><b>Trade in services</b> – this has two parts. <b>Non-factor income</b> comes from the sale of services such as shipping, banking, tourism and software. <b>Factor income</b> is earnings on labour, land and capital: wages, rent, interest and profits.</li>
  <li><b>Transfer payments</b> – receipts for which nothing is given in return: <b>gifts, remittances and grants</b>. They may come from a government or from private persons.</li>
</ol>
<p>Goods can be seen crossing the border. The other items cannot, so services, income and transfers together are called <b>invisibles</b>.</p>
<p class="eq">Balance of trade (BoT)<br>= Exports of goods − Imports of goods</p>
<p class="eq">Net invisibles<br>= Net services + Net income<br>+ Net transfers</p>
<p class="eq">Current account balance<br>= BoT + Net invisibles</p>
<ul>
  <li><b>Surplus:</b> receipts are more than payments. The nation is a <b>lender</b> to other countries.</li>
  <li><b>Balanced:</b> receipts equal payments.</li>
  <li><b>Deficit:</b> payments are more than receipts. The nation is a <b>borrower</b> from other countries.</li>
</ul>
<p>A country may have a trade deficit and still have a current account surplus, if its net invisibles are large enough.</p>
"""),
("Capital account", """
<p>The <b>capital account</b> records all international transactions in <b>assets</b>. An asset is any form in which wealth can be held: money, shares, bonds, government debt, property. These transactions <b>change the country's foreign assets or liabilities</b>.</p>
<ul>
  <li><b>Foreign investment.</b> In <b>foreign direct investment (FDI)</b> the investor gets control over a business, e.g. a Japanese company sets up a factory in India. Investment by <b>foreign institutional investors (FII)</b> is the purchase of shares and bonds without control. It is also called portfolio investment.</li>
  <li><b>External borrowings and assistance</b> – commercial loans from abroad, and loans on easy terms from foreign governments and institutions.</li>
  <li><b>Other items</b>, such as deposits of non-resident Indians (NRIs) in Indian banks.</li>
</ul>
<p><b>Credit or debit?</b> When an Indian sells an asset to a foreigner, foreign exchange comes in: <b>credit</b>. When an Indian buys an asset abroad, foreign exchange goes out: <b>debit</b>. The account is in surplus when inflows are more than outflows, and in deficit when they are less.</p>
<p><b>The quick test.</b> Ask: does the transaction change foreign assets or liabilities? If yes, capital account. If no, current account. So a loan from abroad goes in the capital account, but the <b>interest</b> paid on it is factor income and goes in the current account.</p>
<p><b>The new format.</b> Following the IMF's manual BPM6, the RBI also publishes three accounts: current, financial and capital. Trade in shares and bonds now falls in the <b>financial account</b>. The CBSE syllabus and NCERT work with the two-account format, so use it in your answers.</p>
"""),
("BoP deficit and surplus", """
<p>A person who spends more than they earn must sell something they own or borrow. The same is true of a country. A <b>current account deficit</b> has to be paid for by a net inflow of capital, by using reserves of foreign exchange, or by both.</p>
<p>If the capital inflow is exactly equal to the current account deficit, reserves do not change. The country is then in <b>balance of payments equilibrium</b>.</p>
<p>If it is not equal, the central bank comes in. These dealings are called <b>official reserve transactions</b>.</p>
<ul>
  <li><b>BoP deficit:</b> the RBI <b>sells</b> foreign exchange from its reserves (official reserve sale). Reserves <b>fall</b>.</li>
  <li><b>BoP surplus:</b> the RBI <b>buys</b> foreign exchange. Reserves <b>rise</b>.</li>
</ul>
<p class="eq">Overall balance<br>= Current account balance<br>+ Capital account balance<br>(excluding reserves)</p>
<p><b>Running example</b> ($ billion; drawn to scale in Fig. 2):</p>
<table><tr><th>Current account</th><th>Capital account</th></tr>
<tr><td>Exports of goods 450, imports of goods 650<br><b>Balance of trade: −200</b></td><td>FDI (net): +20</td></tr>
<tr><td>Services (net): +120<br>Income (net): −40<br>Transfers (net): +70<br><b>Net invisibles: +150</b></td><td>FII (net): −5<br>External borrowings (net): +15</td></tr>
<tr><td><b>Balance: −50</b></td><td><b>Balance: +30</b></td></tr></table>
<p>Overall balance = −50 + 30 = <b>−20</b>. It is a BoP deficit of $20 billion, and the RBI meets it by selling $20 billion from its reserves.</p>
<p><b>Why we say the BoP always balances.</b> Once the reserve sale is also recorded (+20), the total is −50 + 30 + 20 = <b>0</b>. So in the accounting sense the BoP is always balanced. When we speak of a deficit or surplus, we mean the balance <b>before</b> official reserve transactions.</p>
<p>In practice, not every transaction can be recorded accurately. A balancing item called <b>errors and omissions</b> covers the difference.</p>
"""),
("Autonomous and accommodating transactions", """
<table><tr><th>Autonomous transactions</th><th>Accommodating transactions</th></tr>
<tr><td>Made for their own reason, such as earning profit. They do not depend on the state of the BoP.</td><td>Made <b>because</b> there is a gap in the BoP. Their size depends on that gap.</td></tr>
<tr><td>Called <b>above the line</b> items.</td><td>Called <b>below the line</b> items.</td></tr>
<tr><td>Cause a BoP deficit or surplus.</td><td>Finance a deficit or absorb a surplus.</td></tr>
<tr><td>Take place in both the current and the capital account, e.g. exports, FDI.</td><td>Official reserve transactions, e.g. RBI sells dollars.</td></tr></table>
<p>This gives the exact definition. The BoP is in <b>deficit</b> when autonomous receipts are <b>less</b> than autonomous payments, and in <b>surplus</b> when they are more.</p>
<p><b>Is a current account deficit always bad?</b> No. If the money from abroad is used for investment, it raises future output, which can repay it. A deficit caused by high consumption is a worry, because debt rises but capacity does not.</p>
"""),
("Foreign exchange market and the exchange rate", """
<p>The <b>foreign exchange market</b> is the market in which national currencies are traded for one another. Its main participants are commercial banks, foreign exchange brokers and other authorised dealers, and the central banks.</p>
<p>The <b>foreign exchange rate</b> is the <b>price of one currency in terms of another</b>. If $1 costs ₹80, the exchange rate is ₹80 per dollar.</p>
<p><b>Demand for foreign exchange</b> (people who have rupees and need dollars) comes from:</p>
<ul>
  <li>imports of goods and services, including foreign travel and study abroad;</li>
  <li>gifts and transfers sent abroad;</li>
  <li>purchase of foreign assets, and repayment of foreign loans.</li>
</ul>
<p><b>Why the demand curve slopes down.</b> If the rate rises from ₹80 to ₹90, a $10 book costs an Indian ₹900 and not ₹800. Imports become dearer, so people buy less of them and need fewer dollars.</p>
<p><b>Supply of foreign exchange</b> comes from:</p>
<ul>
  <li>exports of goods and services, including foreign tourists in India;</li>
  <li>gifts and remittances received from abroad;</li>
  <li>foreigners buying Indian assets, and loans received from abroad.</li>
</ul>
<p><b>Why the supply curve slopes up.</b> At ₹80 per dollar, a shirt priced ₹800 costs an American $10. At ₹100 it costs only $8. Indian goods become cheaper abroad, so exports rise. The supply of dollars rises too, provided foreign demand is elastic enough.</p>
"""),
("Flexible exchange rate: how the market fixes it", """
<p>A <b>flexible</b> (or <b>floating</b>) <b>exchange rate</b> is determined by the market forces of <b>demand and supply</b>. In a completely flexible system the central bank does not intervene, so official reserve transactions are zero.</p>
<p>In Fig. 3 the two curves cross at <b>e</b>, so the equilibrium rate is ₹80.</p>
<ul>
  <li><b>At ₹90</b> supply is more than demand. Sellers of dollars compete, and the rate falls back to ₹80.</li>
  <li><b>At ₹70</b> demand is more than supply. Buyers of dollars compete, and the rate rises to ₹80.</li>
</ul>
<p><b>When the curves shift</b> (Fig. 4):</p>
<ul>
  <li><b>Depreciation:</b> if demand for dollars rises, the rate goes up, say to ₹85. One dollar now costs more rupees, so the rupee has <b>lost</b> value.</li>
  <li><b>Appreciation:</b> if supply of dollars rises, the rate comes down, say to ₹75. One dollar costs fewer rupees, so the rupee has <b>gained</b> value.</li>
</ul>
<p><b>Effect on trade.</b> Depreciation makes our exports cheaper for foreigners and our imports dearer for us, so it tends to raise exports and reduce imports. Appreciation does the opposite.</p>
"""),
("What makes a flexible rate change", """
<ul>
  <li><b>Income.</b> When India's income rises, Indians buy more imports. Demand for dollars rises and the rupee tends to depreciate. When foreign incomes rise, India's exports and the supply of dollars rise.</li>
  <li><b>Interest rates.</b> Funds move to countries that pay more. If India's interest rates rise and those in the USA do not, foreigners buy more Indian bonds. The supply of dollars rises and the rupee appreciates.</li>
  <li><b>Speculation.</b> Currency is also an asset. Suppose $1 costs ₹80 and people expect ₹84 next month. ₹80,000 buys $1,000 today, which will fetch ₹84,000: a gain of ₹4,000. Everyone who expects this buys dollars now. Demand rises, the rupee depreciates, and the belief comes true by itself.</li>
</ul>
<p><b>In the long run</b> the <b>purchasing power parity (PPP)</b> theory is used. If there are no trade barriers, the rate should adjust until the same product costs the same in every country, apart from transport cost. If a shirt costs ₹400 in India and $5 in the USA, the rate should be 400 ÷ 5 = ₹80. If the Indian price rises to ₹480 and the US price stays the same, it becomes 480 ÷ 5 = ₹96. So the currency of the country with higher inflation depreciates.</p>
"""),
("Fixed exchange rate", """
<p>In a <b>fixed exchange rate</b> system the <b>government fixes</b> the rate at a particular level. The central bank must then buy or sell foreign exchange to hold it there (Fig. 5).</p>
<ul>
  <li><b>Fixed above equilibrium</b> (₹90 when the market rate is ₹80): often done to encourage exports. Supply of dollars is more than demand. The RBI <b>buys</b> the excess, and reserves rise.</li>
  <li><b>Fixed below equilibrium</b> (₹70): demand is more than supply. The RBI must <b>sell</b> dollars from its reserves. If it cannot, a <b>black market</b> in dollars may develop.</li>
</ul>
<p><b>Devaluation</b> is an increase in the fixed rate by government action, which makes the domestic currency cheaper. <b>Revaluation</b> is a decrease in the fixed rate, which makes it dearer. India devalued the rupee in July 1991 during its balance of payments crisis.</p>
"""),
("Merits and demerits of the two systems", """
<table><tr><th></th><th>Fixed rate</th><th>Flexible rate</th></tr>
<tr><td><b>Merits</b></td><td>Stable and certain, so traders and investors can plan.<br>Little scope for speculation while people trust the fixed rate.</td><td>No need to hold large reserves.<br>BoP deficits and surpluses are corrected automatically.<br>The central bank is free to follow its own monetary policy.</td></tr>
<tr><td><b>Demerits</b></td><td>Large reserves are needed to defend the rate.<br>If reserves look too small, people expect devaluation and rush to buy foreign currency: a <b>speculative attack</b>.<br>The rate may be far from its true market value.</td><td>Uncertainty for exporters, importers and investors.<br>Speculation can cause sharp swings.<br>Depreciation makes imports such as oil dearer and can add to inflation.</td></tr></table>
<p><b>How a flexible rate corrects a BoP deficit:</b> demand for dollars is more than supply → the rupee depreciates → exports rise and imports fall → the gap closes.</p>
"""),
("Managed floating", """
<p><b>Managed floating</b> is a <b>mixture of the flexible system (the float part) and the fixed system (the managed part)</b>. The market determines the rate, but the central bank buys and sells foreign currency to <b>moderate</b> its movements. It is also called <b>dirty floating</b>.</p>
<ul>
  <li>If the rupee falls too fast, the RBI <b>sells</b> dollars. Supply rises and the fall slows down.</li>
  <li>If the rupee rises too fast, the RBI <b>buys</b> dollars. Demand rises and exporters are protected.</li>
</ul>
<p>So under managed floating official reserve transactions are <b>not zero</b>. Unlike the fixed system, there is no announced rate to defend. India follows this system today.</p>
"""),
],
"diagrams": [
("bop-components", "Components of the balance of payments in the two-account format used by NCERT.", """
<svg viewBox="0 0 560 334" role="img" aria-labelledby="t-bc" xmlns="http://www.w3.org/2000/svg">
<title id="t-bc">Tree diagram: balance of payments divided into current account, with goods and invisibles, and capital account, with investment and borrowings</title>
<defs><marker id="t-bc-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<rect x="190" y="10" width="180" height="36" rx="8" fill="#f1f5f9" stroke="#334155" stroke-width="1.6"/>
<text x="280" y="33" text-anchor="middle" font-weight="700" font-size="15">Balance of payments</text>
<path d="M280 46 V62 H140 V78" fill="none" stroke="#374151" stroke-width="1.6"/>
<path d="M280 62 H458 V78" fill="none" stroke="#374151" stroke-width="1.6"/>
<rect x="50" y="78" width="180" height="36" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="140" y="101" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-size="14.5">Current account</text>
<rect x="368" y="78" width="180" height="36" rx="8" fill="#ffedd5" stroke="#b45309" stroke-width="1.6"/>
<text x="458" y="101" text-anchor="middle" font-weight="700" fill="#b45309" font-size="14.5">Capital account</text>
<path d="M140 114 V130 H66 V146" fill="none" stroke="#374151" stroke-width="1.6"/>
<path d="M140 130 H246 V146" fill="none" stroke="#374151" stroke-width="1.6"/>
<path d="M458 114 V146" fill="none" stroke="#374151" stroke-width="1.6"/>
<rect x="6" y="146" width="120" height="44" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="66" y="164" text-anchor="middle" font-weight="700">Trade in goods</text>
<text x="66" y="181" text-anchor="middle">(visibles)</text>
<rect x="6" y="198" width="120" height="66" rx="8" fill="#fff" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="66" y="220" text-anchor="middle">exports of goods</text>
<text x="66" y="238" text-anchor="middle">minus</text>
<text x="66" y="256" text-anchor="middle">imports of goods</text>
<rect x="138" y="146" width="216" height="44" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="246" y="164" text-anchor="middle" font-weight="700">Invisibles</text>
<text x="246" y="181" text-anchor="middle">(services, income, transfers)</text>
<rect x="138" y="198" width="216" height="126" rx="8" fill="#fff" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="246" y="219" text-anchor="middle" font-weight="700">Non-factor services</text>
<text x="246" y="236" text-anchor="middle">shipping, tourism, software</text>
<text x="246" y="259" text-anchor="middle" font-weight="700">Factor income</text>
<text x="246" y="276" text-anchor="middle">wages, interest, profits</text>
<text x="246" y="299" text-anchor="middle" font-weight="700">Transfers</text>
<text x="246" y="316" text-anchor="middle">remittances, gifts, grants</text>
<rect x="368" y="146" width="180" height="178" rx="8" fill="#fff" stroke="#b45309" stroke-width="1.6"/>
<text x="458" y="166" text-anchor="middle" font-weight="700">Foreign investment</text>
<text x="458" y="183" text-anchor="middle">FDI and FII</text>
<text x="458" y="207" text-anchor="middle" font-weight="700">External borrowings</text>
<text x="458" y="224" text-anchor="middle">and assistance</text>
<text x="458" y="248" text-anchor="middle" font-weight="700">Other items</text>
<text x="458" y="265" text-anchor="middle">e.g. NRI deposits</text>
<text x="458" y="293" text-anchor="middle" font-weight="700" fill="#b45309">All change foreign</text>
<text x="458" y="310" text-anchor="middle" font-weight="700" fill="#b45309">assets or liabilities</text>
<text x="66" y="286" text-anchor="middle" font-weight="700" fill="#1d4ed8">= balance</text>
<text x="66" y="303" text-anchor="middle" font-weight="700" fill="#1d4ed8">of trade</text>
</g>
</svg>
"""),
("bop-balance", "From the balance of trade to a balanced BoP, using the running example. The sale of reserves fills the last gap.", """
<svg viewBox="0 0 576 290" role="img" aria-labelledby="t-wf" xmlns="http://www.w3.org/2000/svg">
<title id="t-wf">Step chart: trade balance minus 200, invisibles plus 150, current account minus 50, capital account plus 30, overall balance minus 20, reserves sold plus 20</title>
<defs><marker id="t-wf-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<rect x="18" y="74" width="68" height="200" fill="#fee2e2" stroke="#b42318" stroke-width="1.6"/>
<text x="52" y="36" text-anchor="middle" font-weight="700">Balance</text>
<text x="52" y="53" text-anchor="middle" font-weight="700">of trade</text>
<text x="52" y="179" text-anchor="middle" font-weight="700" fill="#b42318" font-size="15">−200</text>
<path d="M86 274 H112" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="4 4"/>
<rect x="112" y="124" width="68" height="150" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>
<text x="146" y="36" text-anchor="middle" font-weight="700">Net</text>
<text x="146" y="53" text-anchor="middle" font-weight="700">invisibles</text>
<text x="146" y="204" text-anchor="middle" font-weight="700" fill="#15803d" font-size="15">+150</text>
<path d="M180 124 H206" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="4 4"/>
<rect x="206" y="74" width="68" height="50" fill="#fecaca" stroke="#b42318" stroke-width="1.6"/>
<text x="240" y="36" text-anchor="middle" font-weight="700">Current</text>
<text x="240" y="53" text-anchor="middle" font-weight="700">account</text>
<text x="240" y="104" text-anchor="middle" font-weight="700" fill="#b42318" font-size="15">−50</text>
<path d="M274 124 H300" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="4 4"/>
<rect x="300" y="94" width="68" height="30" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>
<text x="334" y="36" text-anchor="middle" font-weight="700">Capital</text>
<text x="334" y="53" text-anchor="middle" font-weight="700">account</text>
<text x="334" y="114" text-anchor="middle" font-weight="700" fill="#15803d" font-size="15">+30</text>
<path d="M368 94 H394" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="4 4"/>
<rect x="394" y="74" width="68" height="20" fill="#fecaca" stroke="#b42318" stroke-width="1.6"/>
<text x="428" y="36" text-anchor="middle" font-weight="700">Overall</text>
<text x="428" y="53" text-anchor="middle" font-weight="700">balance</text>
<text x="428" y="112" text-anchor="middle" font-weight="700" fill="#b42318" font-size="15">−20</text>
<rect x="488" y="74" width="68" height="20" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
<text x="522" y="36" text-anchor="middle" font-weight="700">Reserves</text>
<text x="522" y="53" text-anchor="middle" font-weight="700">sold</text>
<text x="522" y="112" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-size="15">+20</text>
<path d="M6 74 H566" fill="none" stroke="#374151" stroke-width="1.8"/>
<text x="570" y="67" text-anchor="end" font-weight="700">0</text>
<text x="206" y="184">Current account = −200 + 150 = −50</text>
<text x="206" y="206" font-weight="700" fill="#b42318">Overall balance = −50 + 30 = −20 (deficit)</text>
<text x="206" y="228" font-weight="700" fill="#1d4ed8">Sale of reserves = +20, so the total is 0</text>
<text x="206" y="262" fill="#4b5563">$ billion; heights drawn to scale</text>
</g>
</svg>
"""),
("equilibrium-rate", "Determination of the exchange rate in a free market. Label both axes, both curves and the equilibrium point.", """
<svg viewBox="0 0 560 346" role="img" aria-labelledby="t-eq" xmlns="http://www.w3.org/2000/svg">
<title id="t-eq">Demand and supply of US dollars crossing at an equilibrium exchange rate of 80 rupees per dollar, with excess supply at 90 and excess demand at 70</title>
<defs><marker id="t-eq-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M96 54 V300 H432" fill="none" stroke="#374151" stroke-width="2"/>
<text x="261" y="338" text-anchor="middle" font-weight="700">Quantity of US $</text>
<text x="91" y="316" text-anchor="end">O</text>
<text x="96" y="32" text-anchor="middle" font-weight="700">Exchange rate (₹ per $)</text>
<path d="M96 185.7 H261.0 V300" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M96 128.6 H327.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M96 242.9 H327.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M135.6 77.1 L366.6 277.1" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M135.6 294.3 L386.4 77.1" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="261.0" cy="185.7" r="4.5" fill="#111827"/>
<text x="275" y="190.7" font-weight="700">e (equilibrium)</text>
<text x="88" y="133.6" text-anchor="end">₹90</text>
<text x="88" y="190.7" text-anchor="end" font-weight="700">₹80</text>
<text x="88" y="247.9" text-anchor="end">₹70</text>
<text x="392.4" y="81.1" font-weight="700" fill="#1d4ed8" font-size="16">S</text>
<text x="372.6" y="283.1" font-weight="700" fill="#b42318" font-size="16">D</text>
<text x="261" y="119.6" text-anchor="middle" font-weight="700" fill="#1d4ed8">excess supply</text>
<text stroke="#fff" stroke-width="6" paint-order="stroke" x="261" y="262.9" text-anchor="middle" font-weight="700" fill="#b42318">excess demand</text>
<text x="261" y="317" text-anchor="middle">Q</text>
<path d="M428.4 122.9 V174.3" fill="none" stroke="#374151" stroke-width="2" marker-end="url(#t-eq-a)"/>
<path d="M428.4 248.6 V197.1" fill="none" stroke="#374151" stroke-width="2" marker-end="url(#t-eq-a)"/>
<text x="440.4" y="145">rate falls</text>
<text x="440.4" y="236.4">rate rises</text>
</g>
</svg>
"""),
("shifts", "Changes in a flexible exchange rate. A higher rate in ₹ per $ means a weaker rupee.", """
<svg viewBox="0 0 576 372" role="img" aria-labelledby="t-sh" xmlns="http://www.w3.org/2000/svg">
<title id="t-sh">Two graphs: a rise in demand for dollars moves the rate from 80 to 85 and the rupee depreciates; a rise in supply moves it from 80 to 75 and the rupee appreciates</title>
<defs><marker id="t-sh-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M48 80 V276 H244" fill="none" stroke="#374151" stroke-width="2"/>
<text x="143" y="314" text-anchor="middle" font-weight="700">Quantity of US $</text>
<text x="43" y="292" text-anchor="end">O</text>
<text x="143" y="24" text-anchor="middle" font-weight="700" font-size="14.5">Demand for $ rises</text>
<text x="12" y="58" font-weight="700">₹ per $</text>
<path d="M70.8 99.6 L203.8 257.9" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M105.0 95.0 L219.0 230.8" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M74.6 267.0 L215.2 99.6" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M48 185.5 H143.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M48 162.9 H162.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="42" y="190.5" text-anchor="end">80</text>
<text x="42" y="167.9" text-anchor="end" font-weight="700">85</text>
<circle cx="143.0" cy="185.5" r="4.5" fill="#111827"/>
<circle cx="162.0" cy="162.9" r="4.5" fill="#111827"/>
<path d="M101.3 130.3 H130.5" fill="none" stroke="#374151" stroke-width="2" marker-end="url(#t-sh-a)"/>
<text x="208.8" y="263.9" font-weight="700" fill="#b42318" font-size="15">D</text>
<text x="224" y="234.8" font-weight="700" fill="#b42318" font-size="15">D₁</text>
<text x="220.2" y="103.6" font-weight="700" fill="#1d4ed8" font-size="15">S</text>
<text x="162" y="152.9" text-anchor="middle" font-weight="700">e₁</text>
<text x="143" y="204.5" text-anchor="middle" font-weight="700">e</text>
<path d="M338 80 V276 H534" fill="none" stroke="#374151" stroke-width="2"/>
<text x="433" y="314" text-anchor="middle" font-weight="700">Quantity of US $</text>
<text x="333" y="292" text-anchor="end">O</text>
<text x="433" y="24" text-anchor="middle" font-weight="700" font-size="14.5">Supply of $ rises</text>
<text x="302" y="58" font-weight="700">₹ per $</text>
<path d="M360.8 271.5 L493.8 113.1" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M402.6 267.0 L509.0 140.3" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M364.6 104.1 L493.8 257.9" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M338 185.5 H433.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M338 208.1 H452.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<text x="332" y="190.5" text-anchor="end">80</text>
<text x="332" y="213.1" text-anchor="end" font-weight="700">75</text>
<circle cx="433.0" cy="185.5" r="4.5" fill="#111827"/>
<circle cx="452.0" cy="208.1" r="4.5" fill="#111827"/>
<path d="M390.4 240.7 H420.5" fill="none" stroke="#374151" stroke-width="2" marker-end="url(#t-sh-a)"/>
<text x="498.8" y="117.1" font-weight="700" fill="#1d4ed8" font-size="15">S</text>
<text x="514" y="144.3" font-weight="700" fill="#1d4ed8" font-size="15">S₁</text>
<text x="498.8" y="263.9" font-weight="700" fill="#b42318" font-size="15">D</text>
<text x="452" y="228.1" text-anchor="middle" font-weight="700">e₁</text>
<text x="433" y="176.5" text-anchor="middle" font-weight="700">e</text>
<text x="143" y="342" text-anchor="middle">Rate rises from ₹80 to ₹85:</text>
<text x="143" y="360" text-anchor="middle" font-weight="700" fill="#b42318">rupee depreciates</text>
<text x="433" y="342" text-anchor="middle">Rate falls from ₹80 to ₹75:</text>
<text x="433" y="360" text-anchor="middle" font-weight="700" fill="#15803d">rupee appreciates</text>
</g>
</svg>
"""),
("fixed-rate", "Fixed exchange rates when the equilibrium rate is ₹80. The gap AB is the amount the RBI has to buy or sell.", """
<svg viewBox="0 0 576 372" role="img" aria-labelledby="t-fx" xmlns="http://www.w3.org/2000/svg">
<title id="t-fx">Two graphs of a fixed exchange rate: at 90, above the equilibrium of 80, there is excess supply of dollars; at 70, below equilibrium, there is excess demand</title>
<defs><marker id="t-fx-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M48 80 V276 H244" fill="none" stroke="#374151" stroke-width="2"/>
<text x="143" y="314" text-anchor="middle" font-weight="700">Quantity of US $</text>
<text x="43" y="292" text-anchor="end">O</text>
<text x="143" y="24" text-anchor="middle" font-weight="700" font-size="14.5">Fixed above equilibrium</text>
<text x="12" y="58" font-weight="700">₹ per $</text>
<path d="M48 185.5 H143.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M48 140.3 H105.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M70.8 99.6 L203.8 257.9" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M70.8 271.5 L215.2 99.6" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M105.0 140.3 H181.0" fill="none" stroke="#15803d" stroke-width="5"/>
<circle cx="143.0" cy="185.5" r="4.5" fill="#111827"/>
<circle cx="105.0" cy="140.3" r="4.5" fill="#111827"/>
<circle cx="181.0" cy="140.3" r="4.5" fill="#111827"/>
<path d="M105.0 140.3 V276" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M181.0 140.3 V276" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="42" y="190.5" text-anchor="end">80</text>
<text x="42" y="145.3" text-anchor="end" font-weight="700">90</text>
<text x="220.2" y="103.6" font-weight="700" fill="#1d4ed8" font-size="15">S</text>
<text x="208.8" y="263.9" font-weight="700" fill="#b42318" font-size="15">D</text>
<text x="143" y="206.5" text-anchor="middle" font-weight="700">e</text>
<text x="98" y="158.3" text-anchor="end" font-weight="700">A</text>
<text x="188" y="158.3" font-weight="700">B</text>
<text x="143" y="130.3" text-anchor="middle" font-weight="700" fill="#15803d">surplus</text>
<path d="M338 80 V276 H534" fill="none" stroke="#374151" stroke-width="2"/>
<text x="433" y="314" text-anchor="middle" font-weight="700">Quantity of US $</text>
<text x="333" y="292" text-anchor="end">O</text>
<text x="433" y="24" text-anchor="middle" font-weight="700" font-size="14.5">Fixed below equilibrium</text>
<text x="302" y="58" font-weight="700">₹ per $</text>
<path d="M338 185.5 H433.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M338 230.8 H395.0" fill="none" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M360.8 99.6 L493.8 257.9" fill="none" stroke="#b42318" stroke-width="2.6"/>
<path d="M360.8 271.5 L505.2 99.6" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M395.0 230.8 H471.0" fill="none" stroke="#b45309" stroke-width="5"/>
<circle cx="433.0" cy="185.5" r="4.5" fill="#111827"/>
<circle cx="395.0" cy="230.8" r="4.5" fill="#111827"/>
<circle cx="471.0" cy="230.8" r="4.5" fill="#111827"/>
<path d="M395.0 230.8 V276" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M471.0 230.8 V276" fill="none" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="332" y="190.5" text-anchor="end">80</text>
<text x="332" y="235.8" text-anchor="end" font-weight="700">70</text>
<text x="510.2" y="103.6" font-weight="700" fill="#1d4ed8" font-size="15">S</text>
<text x="498.8" y="263.9" font-weight="700" fill="#b42318" font-size="15">D</text>
<text x="433" y="175.5" text-anchor="middle" font-weight="700">e</text>
<text x="388" y="221.8" text-anchor="end" font-weight="700">A</text>
<text x="478" y="221.8" font-weight="700">B</text>
<text x="433" y="250.8" text-anchor="middle" font-weight="700" fill="#b45309">shortage</text>
<text x="143" y="342" text-anchor="middle">Excess supply AB of dollars:</text>
<text x="143" y="360" text-anchor="middle" font-weight="700" fill="#15803d">RBI buys, reserves rise</text>
<text x="433" y="342" text-anchor="middle">Excess demand AB for dollars:</text>
<text x="433" y="360" text-anchor="middle" font-weight="700" fill="#b45309">RBI sells, reserves fall</text>
</g>
</svg>
"""),
],
"formulas": [
("Balance of trade (BoT)", "exports of goods − imports of goods", "450 − 650 = −200"),
("Net invisibles", "net services + net income + net transfers", "120 − 40 + 70 = +150"),
("Current account balance", "BoT + net invisibles", "−200 + 150 = −50"),
("Capital account balance", "capital inflows − capital outflows", "20 − 5 + 15 = +30"),
("Overall balance", "current + capital account (excluding reserves)", "−50 + 30 = −20"),
("BoP identity", "overall balance + official reserve sale = 0", "−20 + 20 = 0"),
("BoP deficit", "autonomous receipts < autonomous payments", "reserves fall"),
("BoP surplus", "autonomous receipts > autonomous payments", "reserves rise"),
("Exchange rate", "price of one currency in terms of another", "₹80 per $"),
("Depreciation / appreciation", "market forces lower / raise the currency's value", "₹80 → ₹85 / ₹80 → ₹75"),
("Devaluation / revaluation", "government lowers / raises the fixed value", "₹80 → ₹90 / ₹80 → ₹70"),
("PPP exchange rate", "price in India ÷ price in the USA", "400 ÷ 5 = ₹80 per $"),
],
"worked": [
("Which of the following is recorded on the debit side of India's capital account? (a) Export of software to the USA; (b) purchase of a factory in Kenya by an Indian company; (c) a gift received from a relative in Canada; (d) a car plant set up in India by a Korean company. (1 mark)", """
<p class="ans"><b>(b) Purchase of a factory in Kenya by an Indian company.</b> It is the purchase of a foreign asset, so it belongs to the capital account, and foreign exchange goes out, so it is a debit. (a) and (c) are current account credits. (d) is a capital account credit.</p>
"""),
("State, with a reason, the account (current or capital) and the side (credit or debit) of India's balance of payments in which each is recorded: (a) money sent home by an Indian settled in Dubai to his family; (b) a loan taken by an Indian firm from a bank in Japan; (c) interest paid on that loan. (3 marks)", """
<ol>
<li><b>(a) Current account, credit.</b> It is a transfer for which nothing is given in return, and it brings foreign exchange into India.</li>
<li><b>(b) Capital account, credit.</b> It increases India's foreign liabilities and brings foreign exchange in.</li>
<li><b>(c) Current account, debit.</b> Interest is factor income paid abroad. It does not reduce the loan, and foreign exchange goes out.</li>
</ol>
<p class="ans">One mark for each part. Write the reason every time: the account alone does not earn full marks.</p>
"""),
("From the following data ($ billion), calculate (a) balance of trade, (b) current account balance, (c) overall balance of payments: exports of goods 360; imports of goods 520; exports of services 210; imports of services 130; net income from abroad −25; net transfers from abroad 75; net FDI 30; net FII investment −12; net external borrowings 18. What happens to foreign exchange reserves? (4 marks)", """
<ol>
<li>(a) Balance of trade = 360 − 520 = <b>−$160 billion</b> (deficit).</li>
<li>Net services = 210 − 130 = 80. Net invisibles = 80 − 25 + 75 = 130.</li>
<li>(b) Current account balance = −160 + 130 = <b>−$30 billion</b> (deficit).</li>
<li>Capital account balance = 30 − 12 + 18 = 36.</li>
<li>(c) Overall balance = −30 + 36 = <b>+$6 billion</b> (surplus).</li>
</ol>
<p class="ans">The RBI buys the extra $6 billion, so <b>reserves rise by $6 billion</b>. Notice that a country can have a current account deficit and a BoP surplus in the same year. Services are not part of the balance of trade.</p>
"""),
("“The balance of payments is always balanced, yet a country may have a BoP deficit.” Explain, using the difference between autonomous and accommodating transactions. (4 marks)", """
<ol>
<li><b>Autonomous transactions</b> are made for reasons of their own, such as profit, whatever the state of the BoP. Examples are exports, imports and FDI. They are “above the line” items.</li>
<li>If autonomous receipts are less than autonomous payments, there is a <b>BoP deficit</b>.</li>
<li><b>Accommodating transactions</b> are made to fill this gap. The central bank sells foreign exchange from its reserves. They are “below the line” items.</li>
<li>When both kinds are added, total receipts equal total payments. Suppose autonomous receipts are $500 billion and payments are $520 billion. The deficit is $20 billion. A reserve sale of $20 billion makes the total zero.</li>
</ol>
<p class="ans">So the BoP balances in the <b>accounting</b> sense, but not in the <b>autonomous</b> sense. The deficit is measured before the accommodating items.</p>
"""),
("The exchange rate changes from ₹80 per dollar to ₹84 per dollar. (a) Has the rupee appreciated or depreciated? (b) How does this affect an Indian student who must pay a fee of $20,000 in the USA? (c) How does it affect the dollar price of an Indian carpet that sells for ₹16,800, and India's exports? (4 marks)", """
<ol>
<li>(a) One dollar now costs more rupees, so the rupee has <b>depreciated</b>.</li>
<li>(b) Fee before = 20,000 × 80 = ₹16,00,000. Fee after = 20,000 × 84 = ₹16,80,000. The student pays <b>₹80,000 more</b>.</li>
<li>(c) Price before = 16,800 ÷ 80 = $210. Price after = 16,800 ÷ 84 = $200. The carpet is <b>$10 cheaper</b> for an American buyer.</li>
<li>Indian goods become cheaper abroad, so exports tend to rise.</li>
</ol>
"""),
("(a) Explain, with the help of a diagram, how the exchange rate is determined in a free market. (b) What happens to the rupee if Indian demand for foreign travel rises? (4 + 2 = 6 marks)", """
<ol>
<li><b>(a) Diagram:</b> draw Fig. 3 with the rate (₹ per $) on the vertical axis and the quantity of dollars on the horizontal axis.</li>
<li><b>Demand</b> for dollars comes from imports, transfers sent abroad and purchase of foreign assets. The curve slopes <b>down</b>, because a higher rate makes imports dearer and reduces the demand for dollars.</li>
<li><b>Supply</b> of dollars comes from exports, transfers received and foreign investment in India. The curve slopes <b>up</b>, because a higher rate makes Indian goods cheaper abroad and exports rise.</li>
<li><b>Equilibrium</b> is at e, where demand equals supply. At a higher rate there is excess supply and the rate falls. At a lower rate there is excess demand and the rate rises. The market returns to e.</li>
<li><b>(b)</b> Travellers need more dollars, so the demand curve shifts to the <b>right</b>. Supply is unchanged, so the rate rises (Fig. 4, left).</li>
<li>More rupees are needed for each dollar: the rupee <b>depreciates</b>.</li>
</ol>
<p class="ans">Part (a): one mark for the labelled diagram and one each for demand, supply and equilibrium. Part (b): one mark for the shift and one for the result.</p>
"""),
("Distinguish between devaluation and depreciation of a currency. (3 marks)", """
<table><tr><th>Devaluation</th><th>Depreciation</th></tr>
<tr><td>Fall in the value of the domestic currency by <b>government decision</b>.</td><td>Fall in its value due to <b>market forces</b> of demand and supply.</td></tr>
<tr><td>Takes place under the <b>fixed</b> exchange rate system.</td><td>Takes place under the <b>flexible</b> exchange rate system.</td></tr>
<tr><td>Happens at one time, when the government announces it.</td><td>Can happen every day, as demand and supply change.</td></tr></table>
<p class="ans">Both make exports cheaper and imports dearer. Each clear point of difference earns one mark.</p>
"""),
("Foreign investors sell a large amount of Indian shares and take their money home. (a) Explain the effect on the exchange rate of the rupee. (b) How can the RBI act under managed floating? (c) How would its role be different under a completely flexible system? (4 marks)", """
<ol>
<li>(a) The investors receive rupees for their shares and exchange them for dollars. The <b>demand for dollars rises</b>, the rate in ₹ per $ goes up, and the rupee <b>depreciates</b>. <b>(2 marks)</b></li>
<li>(b) The RBI can <b>sell dollars</b> from its reserves. The supply of dollars rises, which slows down the fall of the rupee. The RBI moderates the movement but does not fix the rate. <b>(1 mark)</b></li>
<li>(c) Under a completely flexible system the RBI would <b>not intervene</b>. The rupee would fall until demand and supply of dollars were equal again, and reserves would not change. <b>(1 mark)</b></li>
</ol>
"""),
],
"mistakes": [
("Reading the rate the wrong way round", "“The rate rose from ₹80 to ₹85 per dollar, so the rupee appreciated.”", "More rupees are needed for one dollar, so the rupee depreciated. The dollar appreciated."),
("Putting services in the balance of trade", "Balance of trade = exports − imports of goods and services.", "Balance of trade covers goods only. Services, income and transfers are invisibles."),
("Recording loan interest in the capital account", "“Interest on a foreign loan is a capital account item.”", "The loan is a capital account item. Interest is factor income, so it goes in the current account."),
("Mixing up devaluation and depreciation", "“The rupee was devalued because demand for dollars rose.”", "Market forces cause depreciation. Devaluation is a government decision under a fixed rate."),
("Treating a current account deficit as a BoP deficit", "“The current account is in deficit, so the BoP is in deficit.”", "The BoP is in deficit only if net capital inflow does not cover the current account deficit."),
("Reversing the RBI's action", "“In a BoP deficit the RBI buys dollars.”", "In a deficit dollars are short, so the RBI sells dollars and reserves fall."),
("Unlabelled axes in the diagram", "Axes marked only “price” and “quantity”.", "Vertical axis: exchange rate (₹ per $). Horizontal axis: quantity of US dollars demanded and supplied."),
],
"revision": [
"BoP: record of transactions in goods, services and assets between residents and the rest of the world, usually for a year.",
"Credit: foreign exchange comes in. Debit: foreign exchange goes out.",
"Current account: goods, services, factor income and transfers.",
"Capital account: FDI, FII, external borrowings and assistance, NRI deposits.",
"Test: changes foreign assets or liabilities → capital account. Does not → current account.",
"Balance of trade = exports of goods − imports of goods.",
"Current account balance = balance of trade + net invisibles.",
"Current account surplus: the nation is a lender. Deficit: the nation is a borrower.",
"Autonomous: above the line, independent of the BoP gap. Accommodating: below the line, fills the gap.",
"BoP deficit: RBI sells foreign exchange, reserves fall. Surplus: RBI buys, reserves rise.",
"Exchange rate: the price of one currency in terms of another.",
"Demand for dollars slopes down (imports become dearer); supply slopes up (exports become cheaper abroad).",
"₹ per $ goes up: rupee depreciates. ₹ per $ goes down: rupee appreciates.",
"Depreciation and appreciation: market forces. Devaluation and revaluation: government decision.",
"Flexible rate: corrects the BoP automatically but is uncertain. Fixed rate: stable but needs large reserves.",
"Managed floating: the market sets the rate and the central bank moderates it; also called dirty floating.",
],
"practice": [
("resources/economics-xii.html", "Class 12 Economics resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
