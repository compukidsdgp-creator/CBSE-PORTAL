"""Class 12 Economics — Macro Chapter 1: National Income and Related Aggregates (NCERT, CBSE 2026–27 syllabus, Part A Unit 1)."""

CHAPTER = {
"slug": "national-income-and-related-aggregates",
"class": "12", "subject": "Economics", "subject_slug": "economics", "number": 1,
"title": "National Income and Related Aggregates",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Part A · Unit 1 · Introductory Macroeconomics (10 marks)",
"description": "CBSE Class 12 Economics notes on National Income and Related Aggregates: final and intermediate goods, stocks and flows, circular flow, value added, expenditure and income methods, GDP, GNP, NDP, NNP, real and nominal GDP, GDP deflator and welfare — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>This unit carries <b>10 of the 80 theory marks</b>. It answers one question: how do we measure everything an economy produces in a year, without leaving anything out or counting anything twice? You learn the basic terms, follow income round the circular flow, measure national income by three methods that must agree, convert one aggregate into another, and then ask whether a bigger GDP really means people are better off.</p>
<ul>
  <li>Numericals on National Income (NNP at factor cost) by the value added, expenditure and income methods.</li>
  <li>Final or intermediate good? Stock or flow? — always with a reason.</li>
  <li>“Will it be included in national income or domestic income?” — with a reason.</li>
  <li>Real GDP, nominal GDP and the GDP deflator — meaning and a short numerical.</li>
  <li>Why GDP may not be a true index of welfare — three limitations with examples.</li>
</ul>
""",
"concepts": [
("What is macroeconomics?", """
<p><b>Macroeconomics</b> studies the economy as a whole: total output, total employment and the general price level. <b>Microeconomics</b> studies individual units such as one consumer, one firm or one market. Macroeconomics grew into a separate branch after the <b>Great Depression of 1929</b>, when output and employment collapsed in many countries, and after John Maynard Keynes published <i>The General Theory of Employment, Interest and Money</i> in <b>1936</b>.</p>
<p>For study, an economy is divided into four sectors: <b>households</b>, <b>firms</b>, the <b>government</b> and the <b>external sector</b> (rest of the world).</p>
"""),
("Final goods and intermediate goods", """
<p>A <b>final good</b> has reached its final user and will not pass through any more stages of production in the economy. An <b>intermediate good</b> is bought by one firm from another for resale, or is used up as an input in the same year — steel sheets used to make cars, for example.</p>
<p><b>It is the use that decides, not the good itself.</b> Tea leaves bought by a household are final. The same tea leaves bought by a tea stall are intermediate, because they go into the tea it sells. Final goods are of two kinds (Fig. 1):</p>
<ul>
  <li><b>Consumption goods</b> satisfy wants directly: food, clothing, recreation services. Televisions and cars bought by households last for years, so they are called <b>consumer durables</b>.</li>
  <li><b>Capital goods</b> are durable goods that help to produce other goods: machines, tools, factory buildings. They are not transformed in production, but they gradually wear out.</li>
</ul>
<p>Only final goods are counted in GDP. The value of a final good already contains the value of the intermediate goods used in it, so adding both would be <b>double counting</b>.</p>
"""),
("Stocks and flows", """
<p>A <b>stock</b> is measured at a <b>point of time</b>; a <b>flow</b> is measured over a <b>period of time</b>. Water in a tank at this moment is a stock; water entering from the tap per minute is a flow.</p>
<table><tr><th>Stock</th><th>Flow</th></tr>
<tr><td>Wealth, capital, money supply, inventory, population on 1 March</td><td>Income, output, profit, investment, depreciation, change in inventory, births in a year</td></tr></table>
<p>Capital is a stock. <b>Net investment</b> is the flow that adds to it during the year, just as tap water adds to the tank.</p>
"""),
("Gross investment, depreciation and net investment", """
<p><b>Gross investment</b> is the part of the year's final output that consists of capital goods (including additions to inventories). Some of it only replaces worn-out capital. This annual allowance for normal wear and tear and expected obsolescence is <b>depreciation</b>, or <b>consumption of fixed capital</b>. A simple estimate is cost ÷ useful life: a ₹20 lakh machine that lasts 20 years depreciates by ₹1 lakh a year.</p>
<p class="eq">Net investment<br>= Gross investment − Depreciation</p>
<p>Depreciation covers <b>expected</b> wear and tear. Sudden destruction of capital by an accident or natural calamity is not part of it. An economy that puts more of its output into capital goods today has fewer consumption goods now, but can produce more in future.</p>
"""),
("Circular flow of income: the two-sector model", """
<p>Take a simple economy with only households and firms: no government, no foreign trade and no saving. Households own the four factors of production and supply them to firms. Firms pay <b>rent</b> for land, <b>wages</b> for labour, <b>interest</b> for capital and <b>profit</b> for entrepreneurship.</p>
<ul>
  <li><b>Real flow:</b> factor services move from households to firms; goods and services move from firms to households.</li>
  <li><b>Money flow:</b> factor payments move from firms to households; consumption expenditure moves back from households to firms.</li>
</ul>
<p>Since nothing is saved, households spend all they earn. Nothing leaks out, so the same amount goes round and round. We can measure it at any of three points (Fig. 2): as <b>expenditure</b> (A), as <b>value of output</b> (B) or as <b>factor income</b> (C). All three must give the same total. This is the idea behind the three methods.</p>
"""),
("Domestic or national? The meaning of NFIA", """
<p><b>Domestic</b> aggregates (GDP, NDP) cover production <b>within the domestic territory</b> by anybody, resident or not. <b>National</b> aggregates (GNP, NNP) cover the income of a country's <b>normal residents</b>, wherever they earn it. A normal resident is a person or institution whose centre of economic interest lies in that country.</p>
<p class="eq">NFIA<br>= Factor income from abroad<br>− Factor income to abroad</p>
<p class="eq">GNP = GDP + NFIA</p>
<p>Wages earned by an Indian working temporarily in Saudi Arabia add to India's NFIA. Profits sent home by a Korean-owned car factory in India are part of India's GDP, but are subtracted to get GNP. <b>Net factor income from abroad (NFIA)</b> can therefore be positive, zero or negative.</p>
"""),
("Market price, basic price and factor cost", """
<p>The price a buyer pays is not what the factors of production receive, because indirect taxes raise it and subsidies lower it.</p>
<p class="eq">Net indirect taxes (NIT)<br>= Indirect taxes − Subsidies</p>
<p class="eq">Factor cost (FC)<br>= Market price (MP) − NIT</p>
<p>Official Indian statistics, as revised in January 2015, split these taxes into two parts. <b>Production taxes</b> do not depend on the volume produced (land revenue, stamp and registration fees). <b>Product taxes</b> are charged per unit of the product (excise duty, GST, customs duties).</p>
<ul>
  <li>GVA at factor cost + net production taxes = <b>GVA at basic prices</b></li>
  <li>GVA at basic prices + net product taxes = <b>GVA at market prices</b></li>
</ul>
<p>India now reports GVA at basic prices, and the headline figure is GDP at market prices. If a question gives net product taxes and net production taxes separately, NIT is their <b>sum</b>.</p>
"""),
("Method 1: Product or value added method", """
<p><b>Value added</b> is what a firm itself contributes to output.</p>
<p class="eq">Value of output<br>= Sales + Change in stock</p>
<p class="eq">Gross value added<br>= Value of output<br>− Intermediate consumption</p>
<p class="eq">Change in stock<br>= Closing stock − Opening stock</p>
<p><b>Example:</b> farmers grow wheat worth ₹100 using no inputs, and sell ₹50 of it to bakers. Bakers use it to make bread worth ₹200.</p>
<table><tr><th>₹</th><th>Farmers</th><th>Bakers</th><th>Total</th></tr>
<tr><td>Value of output</td><td>100</td><td>200</td><td>300</td></tr>
<tr><td>Intermediate goods</td><td>0</td><td>50</td><td>50</td></tr>
<tr><td><b>Value added</b></td><td>100</td><td>150</td><td><b>250</b></td></tr></table>
<p>The economy produced ₹250, not ₹300: the ₹50 of wheat used up in the bread must not be counted twice. The sum of gross value added (GVA) by all firms in the domestic territory is GDP. Subtract depreciation to get net value added.</p>
<p><b>Steps:</b> classify producing units into the primary, secondary and tertiary sectors → find GVA at MP of each → add to get GDP at MP → subtract depreciation and NIT → add NFIA to reach <b>NNP at FC</b>.</p>
<p><b>Precautions:</b> include own-account production (such as grain kept by a farmer for self-consumption) and the imputed rent of owner-occupied houses; exclude the sale of second-hand goods, since they were counted when first produced, but include the dealer's <b>commission</b>, which is payment for a new service; do not add intermediate goods separately.</p>
"""),
("Inventories: planned and unplanned change", """
<p><b>Inventory</b> is the stock of unsold finished goods, semi-finished goods and raw materials that a firm carries from one year to the next. Inventory is a stock; <b>change in inventory is a flow</b> and is treated as investment.</p>
<p class="eq">Change in inventory<br>= Production − Sales</p>
<p>Suppose a shirt firm starts with 100 shirts, produces 1,000 and expects to sell 1,000. If only 600 are sold, its stock rises to 500: an <b>unplanned accumulation</b> of 400. If 1,050 are sold, its stock falls to 50: an <b>unplanned decumulation</b> of 50. If it deliberately produces 1,100 to raise its stock from 100 to 200, that is a <b>planned</b> accumulation.</p>
"""),
("Method 2: Expenditure method", """
<p>Every final good is bought by someone, or is added to the producer's own stock. So we add up <b>final expenditure</b>:</p>
<p class="eq">GDP at MP = C + I + G + (X − M)</p>
<ul>
  <li><b>C</b> — private final consumption expenditure (PFCE).</li>
  <li><b>I</b> — gross domestic capital formation = gross domestic fixed capital formation + change in stock. Fixed investment includes machinery, factory buildings and new houses.</li>
  <li><b>G</b> — government final consumption expenditure (GFCE).</li>
  <li><b>X − M</b> — net exports. Exports are produced here, so they are added. Imports are already inside C, I and G but were produced abroad, so they are subtracted.</li>
</ul>
<p>In the wheat–bread example, final expenditure is ₹200 on bread + ₹50 on the wheat not sold to bakers = ₹250, the same answer as before.</p>
<p><b>Precautions:</b> exclude expenditure on intermediate goods, on second-hand goods, on shares and bonds (only a change of ownership) and on government <b>transfer payments</b> such as scholarships and old-age pensions.</p>
"""),
("Method 3: Income method", """
<p>Value added is paid out to the factors that created it. Adding all factor incomes generated in the domestic territory gives <b>NDP at FC</b>, also called <b>domestic income</b>:</p>
<p class="eq">NDP at FC<br>= Compensation of employees<br>+ Operating surplus<br>+ Mixed income</p>
<ul>
  <li><b>Compensation of employees:</b> wages and salaries in cash and in kind, plus the <b>employer's</b> contribution to social security. The employee's own contribution is already part of wages, so it is not added again.</li>
  <li><b>Operating surplus:</b> rent and royalty + interest + profit. Profit = corporate tax + dividend + undistributed profits (retained earnings).</li>
  <li><b>Mixed income of the self-employed:</b> earnings of farmers, shopkeepers or doctors working for themselves, where wages, rent, interest and profit cannot be separated.</li>
</ul>
<p class="eq">National Income (NNP at FC)<br>= NDP at FC + NFIA</p>
<p>NCERT writes the same idea as GDP ≡ W + P + In + R: wages + <b>gross</b> profits + interest + rent. Because gross profit includes depreciation, that sum is gross.</p>
<p><b>Precautions:</b> exclude transfer incomes (scholarships, gifts, donations), capital gains and lottery winnings, and income from second-hand sales; include the imputed rent of self-occupied houses.</p>
"""),
("Why the three methods give the same answer", """
<p>Firm A grows cotton worth ₹50 without buying inputs and sells it to firm B, which makes cloth and sells it to consumers for ₹200. A pays ₹20 as wages and keeps ₹30 as profit; B pays ₹60 as wages and keeps ₹90.</p>
<ul>
  <li><b>Value added:</b> 50 + (200 − 50) = ₹200.</li>
  <li><b>Expenditure:</b> consumers spend ₹200 on cloth, the only final good.</li>
  <li><b>Income:</b> wages (20 + 60) + profits (30 + 90) = 80 + 120 = ₹200.</li>
</ul>
<p>What is produced is either sold or added to stock, and the value created is paid out as factor income. The three methods therefore look at one flow from three sides (Fig. 3).</p>
"""),
("Moving between the aggregates", """
<p>There are eight aggregates, but only <b>three adjustments</b> (Fig. 4):</p>
<ul>
  <li><b>Gross → Net:</b> subtract depreciation.</li>
  <li><b>Domestic → National:</b> add NFIA.</li>
  <li><b>Market price → Factor cost:</b> subtract NIT.</li>
</ul>
<p>To go the other way, reverse the sign. <b>NNP at FC is National Income.</b></p>
<p class="eq">NNP at FC<br>= GDP at MP − Depreciation<br>+ NFIA − NIT</p>
<p><i>Note:</i> NCERT goes on to define personal income, personal disposable income and national disposable income. The CBSE 2026–27 unit list names only GDP, NDP, GNP and NNP at market price and factor cost, so master these eight first.</p>
"""),
("Nominal GDP, real GDP and the GDP deflator", """
<p><b>Nominal GDP</b> values this year's output at <b>current</b> prices. <b>Real GDP</b> values the same output at <b>base-year</b> (constant) prices. Nominal GDP can rise only because prices rise, so real GDP is the right measure for comparing output between years.</p>
<p><b>Example:</b> an economy produces only bread: 100 loaves at ₹10 in 2000 (the base year) and 110 loaves at ₹15 in 2001. For 2001, nominal GDP = 110 × 15 = ₹1,650 and real GDP = 110 × 10 = ₹1,100 (Fig. 5). Output grew by 10%, not by 65%.</p>
<p class="eq">GDP deflator<br>= (Nominal GDP ÷ Real GDP) × 100</p>
<p>Here it is 1,650 ÷ 1,100 × 100 = <b>150</b>: prices are 1.5 times the base-year level. A deflator above 100 means prices have risen since the base year; below 100 means they have fallen; in the base year itself it is 100.</p>
<p>It differs from the <b>consumer price index (CPI)</b>. The deflator covers all goods produced in the country, leaves out imported goods and uses weights that change with output. The CPI covers a fixed basket bought by consumers, which may include imports.</p>
"""),
("GDP and welfare", """
<p><b>Welfare</b> means the material well-being of people. Higher real GDP usually means more goods and services per person, but GDP may still be a poor index of welfare for three reasons:</p>
<ul>
  <li><b>Distribution of GDP:</b> GDP may rise while most people become poorer. Suppose 100 people earn ₹10 each (GDP ₹1,000). Next year 90 people earn ₹9 and 10 people earn ₹20. GDP is now 810 + 200 = ₹1,010, yet 90% of the people are worse off by 10%.</li>
  <li><b>Non-monetary exchanges:</b> unpaid household work and barter are not recorded because no money is paid, so GDP <b>underestimates</b> production and welfare, especially in remote, less developed areas.</li>
  <li><b>Externalities:</b> benefits or harms caused to others for which no one is paid or penalised. An oil refinery adds to GDP but may pollute a river and harm fishermen. This <b>negative externality</b> is not subtracted, so GDP overestimates welfare. A <b>positive externality</b>, such as the benefit passers-by get from a well-kept garden, is not added, so GDP underestimates welfare.</li>
</ul>
<p>Real GDP is therefore a useful but incomplete index of welfare.</p>
"""),
],
"diagrams": [
("goods", "Classification of goods: only the final goods on the right are added up in GDP.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-gd" xmlns="http://www.w3.org/2000/svg">
<title id="t-gd">Tree diagram classifying goods into intermediate and final goods, and final goods into consumption and capital goods</title>
<g fill="none" stroke="#6b7280" stroke-width="1.8">
<path d="M280 52 L280 72 M130 72 L390 72 M130 72 L130 92 M390 72 L390 92"/>
<path d="M390 146 L390 168 M280 168 L465 168 M280 168 L280 188 M465 168 L465 188"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<rect x="195" y="14" width="170" height="38" rx="8" fill="#1a3a6b"/><text x="280" y="38" fill="#fff" font-weight="700">Goods produced</text>
<rect x="30" y="92" width="200" height="54" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/><text x="130" y="115" font-weight="700">Intermediate goods</text><text x="130" y="134">for resale or used up as inputs</text>
<rect x="290" y="92" width="200" height="54" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/><text x="390" y="115" font-weight="700">Final goods</text><text x="390" y="134">have reached the final user</text>
<rect x="192" y="188" width="176" height="74" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.6"/><text x="280" y="210" font-weight="700">Consumption goods</text><text x="280" y="229">food, clothes, TV set</text><text x="280" y="248">bought by households</text>
<rect x="378" y="188" width="174" height="74" rx="8" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.6"/><text x="465" y="210" font-weight="700">Capital goods</text><text x="465" y="229">machines, tools,</text><text x="465" y="248">factory buildings</text>
<text x="95" y="170" fill="#b45309">not added separately:</text><text x="95" y="188" fill="#b45309">avoids double counting</text>
<text x="372" y="296" fill="#15803d" font-weight="700">value of final goods and services = GDP</text>
</g>
</svg>
"""),
("circular", "Circular flow of income in a two-sector economy. The flow can be measured at A (expenditure), B (output) or C (factor income).", """
<svg viewBox="0 0 560 370" role="img" aria-labelledby="t-cf" xmlns="http://www.w3.org/2000/svg">
<title id="t-cf">Circular flow of income between households and firms with real flows and money flows</title>
<defs>
<marker id="cfg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#15803d"/></marker>
<marker id="cfb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#b45309"/></marker>
</defs>
<g fill="none" stroke-width="2.4">
<path d="M50 138 L50 42 L510 42 L510 136" stroke="#15803d" marker-end="url(#cfg)"/>
<path d="M440 138 L440 94 L120 94 L120 136" stroke="#b45309" stroke-dasharray="7 4" marker-end="url(#cfb)"/>
<path d="M120 212 L120 256 L440 256 L440 214" stroke="#b45309" stroke-dasharray="7 4" marker-end="url(#cfb)"/>
<path d="M510 212 L510 308 L50 308 L50 214" stroke="#15803d" marker-end="url(#cfg)"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<rect x="20" y="138" width="136" height="74" rx="10" fill="#1a3a6b"/><text x="88" y="170" fill="#fff" font-weight="700" font-size="14">HOUSEHOLDS</text><text x="88" y="190" fill="#fff" font-size="12">own the factors</text>
<rect x="404" y="138" width="136" height="74" rx="10" fill="#1a3a6b"/><text x="472" y="170" fill="#fff" font-weight="700" font-size="14">FIRMS</text><text x="472" y="190" fill="#fff" font-size="12">produce output</text>
<text x="280" y="32">Factor services: land, labour, capital, enterprise</text>
<text x="280" y="72">Factor payments: rent, wages, interest, profit</text>
<text x="310" y="278">Consumption expenditure</text>
<text x="280" y="328">Goods and services</text>
<g font-weight="700" fill="#fff"><circle cx="205" cy="256" r="13" fill="#b91c1c"/><text x="205" y="261">A</text><circle cx="402" cy="175" r="13" fill="#b91c1c"/><text x="402" y="180">B</text><circle cx="205" cy="94" r="13" fill="#b91c1c"/><text x="205" y="99">C</text></g>
<text x="274" y="180">A = B = C</text>
<line x1="130" y1="354" x2="166" y2="354" stroke="#15803d" stroke-width="2.4"/><text x="202" y="358">real flow</text>
<line x1="290" y1="354" x2="326" y2="354" stroke="#b45309" stroke-width="2.4" stroke-dasharray="7 4"/><text x="372" y="358">money flow</text>
</g>
</svg>
"""),
("methods", "The three methods side by side. All of them arrive at the same National Income.", """
<svg viewBox="0 0 640 440" role="img" aria-labelledby="t-mt" xmlns="http://www.w3.org/2000/svg">
<title id="t-mt">Flowchart of the value added, expenditure and income methods leading to NNP at factor cost</title>
<defs><marker id="mta" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b7280"/></marker></defs>
<g fill="none" stroke="#6b7280" stroke-width="1.8">
<path d="M108 218 L108 244" marker-end="url(#mta)"/><path d="M320 218 L320 244" marker-end="url(#mta)"/><path d="M532 218 L532 322" marker-end="url(#mta)"/><path d="M214 284 L214 322" marker-end="url(#mta)"/><path d="M320 362 L320 394" marker-end="url(#mta)"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<rect x="10" y="12" width="196" height="34" rx="8" fill="#1a3a6b"/><text x="108" y="34" fill="#fff" font-weight="700">1 · Value added</text>
<rect x="222" y="12" width="196" height="34" rx="8" fill="#1a3a6b"/><text x="320" y="34" fill="#fff" font-weight="700">2 · Expenditure</text>
<rect x="434" y="12" width="196" height="34" rx="8" fill="#1a3a6b"/><text x="532" y="34" fill="#fff" font-weight="700">3 · Income</text>
<rect x="10" y="54" width="196" height="164" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.4"/>
<text x="108" y="78" font-weight="700">GVA at MP of each sector:</text>
<text x="108" y="99">primary</text>
<text x="108" y="120">+ secondary</text>
<text x="108" y="141">+ tertiary</text>
<text x="108" y="183">(value of output −</text>
<text x="108" y="204">intermediate consumption)</text>
<rect x="222" y="54" width="196" height="164" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.4"/>
<text x="320" y="78" font-weight="700">Final expenditure:</text>
<text x="320" y="99">private consumption (C)</text>
<text x="320" y="120">+ investment (I)</text>
<text x="320" y="141">+ government</text>
<text x="320" y="162">consumption (G)</text>
<text x="320" y="183">+ exports (X)</text>
<text x="320" y="204">− imports (M)</text>
<rect x="434" y="54" width="196" height="164" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.4"/>
<text x="532" y="78" font-weight="700">Factor incomes:</text>
<text x="532" y="99">compensation of</text>
<text x="532" y="120">employees</text>
<text x="532" y="141">+ operating surplus</text>
<text x="532" y="162">(rent, interest, profit)</text>
<text x="532" y="183">+ mixed income of</text>
<text x="532" y="204">the self-employed</text>
<rect x="10" y="246" width="408" height="38" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/><text x="214" y="270" font-weight="700">GDP at MP</text>
<text x="224" y="311" text-anchor="start" fill="#1d4ed8" font-weight="700">− Depreciation − NIT</text>
<rect x="10" y="324" width="620" height="38" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/><text x="320" y="348" font-weight="700">NDP at FC (domestic income)</text>
<text x="330" y="385" text-anchor="start" fill="#1d4ed8" font-weight="700">+ NFIA</text>
<rect x="170" y="396" width="300" height="36" rx="8" fill="#fde68a" stroke="#b45309" stroke-width="2"/><text x="320" y="419" font-weight="700">NNP at FC = National Income</text>
</g>
</svg>
"""),
("ladder", "Moving between the eight aggregates. Go down or right with the sign shown; reverse the sign to come back.", """
<svg viewBox="0 0 560 410" role="img" aria-labelledby="t-ld" xmlns="http://www.w3.org/2000/svg">
<title id="t-ld">Conversion map between GDP, GNP, NNP and NDP at market price and factor cost</title>
<defs><marker id="lda" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#1d4ed8"/></marker></defs>
<g fill="none" stroke="#1d4ed8" stroke-width="2">
<path d="M190 68 L368 68" marker-end="url(#lda)"/><path d="M190 164 L368 164" marker-end="url(#lda)"/><path d="M190 260 L368 260" marker-end="url(#lda)"/><path d="M190 356 L368 356" marker-end="url(#lda)"/>
<path d="M115 92 L115 138" marker-end="url(#lda)"/><path d="M115 188 L115 234" marker-end="url(#lda)"/><path d="M115 284 L115 330" marker-end="url(#lda)"/>
<path d="M445 92 L445 138" marker-end="url(#lda)"/><path d="M445 188 L445 234" marker-end="url(#lda)"/><path d="M445 284 L445 330" marker-end="url(#lda)"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<text x="115" y="26" font-weight="700" fill="#1a3a6b">At market price (MP)</text><text x="445" y="26" font-weight="700" fill="#1a3a6b">At factor cost (FC)</text>
<g fill="#eff6ff" stroke="#1a3a6b" stroke-width="1.6">
<rect x="40" y="44" width="150" height="48" rx="8"/><rect x="40" y="140" width="150" height="48" rx="8"/><rect x="40" y="236" width="150" height="48" rx="8"/><rect x="40" y="332" width="150" height="48" rx="8"/>
<rect x="370" y="44" width="150" height="48" rx="8"/><rect x="370" y="140" width="150" height="48" rx="8"/><rect x="370" y="332" width="150" height="48" rx="8"/></g>
<rect x="370" y="236" width="150" height="48" rx="8" fill="#fde68a" stroke="#b45309" stroke-width="2.2"/>
<g font-weight="700"><text x="115" y="73">GDP at MP</text><text x="115" y="169">GNP at MP</text><text x="115" y="265">NNP at MP</text><text x="115" y="361">NDP at MP</text>
<text x="445" y="73">GDP at FC</text><text x="445" y="169">GNP at FC</text><text x="445" y="257">NNP at FC</text><text x="445" y="361">NDP at FC</text></g>
<text x="445" y="275" font-size="12.5">= National Income</text>
<g fill="#1d4ed8" font-weight="700" font-size="13"><text x="280" y="60">− NIT</text><text x="280" y="156">− NIT</text><text x="280" y="252">− NIT</text><text x="280" y="348">− NIT</text>
<g text-anchor="start"><text x="125" y="120">+ NFIA</text><text x="125" y="216">− Depreciation</text><text x="125" y="312">− NFIA</text></g>
<g text-anchor="end"><text x="435" y="120">+ NFIA</text><text x="435" y="216">− Depreciation</text><text x="435" y="312">− NFIA</text></g></g>
</g>
</svg>
"""),
("realnominal", "Bread economy: nominal GDP jumps by 65%, but real GDP (at 2000 prices) grows by only 10%.", """
<svg viewBox="0 0 560 345" role="img" aria-labelledby="t-rn" xmlns="http://www.w3.org/2000/svg">
<title id="t-rn">Bar graph of nominal and real GDP of a bread economy in 2000 and 2001</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<line x1="80" y1="210" x2="540" y2="210" stroke="#e5e7eb"/><text x="72" y="214" text-anchor="end">500</text>
<line x1="80" y1="150" x2="540" y2="150" stroke="#e5e7eb"/><text x="72" y="154" text-anchor="end">1,000</text>
<line x1="80" y1="90" x2="540" y2="90" stroke="#e5e7eb"/><text x="72" y="94" text-anchor="end">1,500</text>
<text x="72" y="274" text-anchor="end">0</text>
<rect x="130" y="150" width="60" height="120" fill="#1a3a6b"/><text x="160" y="143" font-weight="700" fill="#1a3a6b">₹1,000</text>
<rect x="200" y="150" width="60" height="120" fill="#c9a227"/><text x="230" y="143" font-weight="700" fill="#7a5f00">₹1,000</text>
<rect x="360" y="72" width="60" height="198" fill="#1a3a6b"/><text x="390" y="65" font-weight="700" fill="#1a3a6b">₹1,650</text>
<rect x="430" y="138" width="60" height="132" fill="#c9a227"/><text x="460" y="131" font-weight="700" fill="#7a5f00">₹1,100</text>
<path d="M80 40 L80 270 L540 270" fill="none" stroke="#3a4a63" stroke-width="2"/>
<text x="22" y="155" transform="rotate(-90 22 155)">GDP (₹)</text>
<text x="195" y="290" font-weight="700">2000 (base year)</text><text x="195" y="307">100 loaves at ₹10</text>
<text x="425" y="290" font-weight="700">2001</text><text x="425" y="307">110 loaves at ₹15</text>
<rect x="130" y="324" width="14" height="14" fill="#1a3a6b"/><text x="152" y="336" text-anchor="start">Nominal GDP</text>
<rect x="290" y="324" width="14" height="14" fill="#c9a227"/><text x="312" y="336" text-anchor="start">Real GDP (2000 prices)</text>
</g></svg>
"""),
],
"formulas": [
("Net investment", "Gross investment − Depreciation", "500 − 80 = 420"),
("Value of output", "Sales + Change in stock (closing − opening)", "800 + (90 − 60) = 830"),
("Gross value added (MP)", "Value of output − Intermediate consumption", "200 − 50 = 150 (baker)"),
("GDP at MP (expenditure)", "C + I + G + (X − M)", "700 + 230 + 180 + (60 − 80) = 1,090"),
("Gross domestic capital formation", "Gross domestic fixed capital formation + Change in stock", "210 + 20 = 230"),
("NDP at FC (income)", "Compensation of employees + Operating surplus + Mixed income", "480 + 320 + 140 = 940"),
("Operating surplus", "Rent and royalty + Interest + Profit", "70 + 90 + 160 = 320"),
("Profit", "Corporate tax + Dividend + Undistributed profits", "50 + 70 + 40 = 160"),
("NFIA", "Factor income from abroad − Factor income to abroad", "30 − 40 = −10"),
("Net indirect taxes", "Indirect taxes − Subsidies (or net product taxes + net production taxes)", "110 − 20 = 90"),
("GNP at MP", "GDP at MP + NFIA", "1,090 + (−10) = 1,080"),
("National Income", "NNP at FC = GDP at MP − Depreciation + NFIA − NIT", "1,090 − 60 − 10 − 90 = 930"),
("GDP deflator", "(Nominal GDP ÷ Real GDP) × 100", "(1,650 ÷ 1,100) × 100 = 150"),
("Real GDP", "(Nominal GDP ÷ Deflator) × 100", "(4,200 ÷ 140) × 100 = 3,000"),
],
"worked": [
("Classify each as a final or an intermediate good, giving a reason: (i) milk bought by a household, (ii) milk bought by a sweet shop, (iii) a sewing machine bought by a tailor's shop for its own use. (3 marks)", """
<ol>
<li><b>Final (consumption) good:</b> the household is the final user, and the milk goes into no further production for sale.</li>
<li><b>Intermediate good:</b> the shop uses up the milk in making sweets for sale in the same year.</li>
<li><b>Final (capital) good:</b> the tailor is its final user. It helps to make clothes for several years but is not itself used up or resold in the year.</li>
</ol>
"""),
("From the following data of a firm (₹ lakh), calculate (a) gross value added at market price and (b) net value added at factor cost: sales 800, opening stock 60, closing stock 90, purchase of intermediate goods 350, depreciation 40, indirect taxes 65, subsidies 15. (3 marks)", """
<ol>
<li>Value of output = Sales + (Closing stock − Opening stock) = 800 + (90 − 60) = 830.</li>
<li>(a) GVA at MP = 830 − 350 = <b>₹480 lakh</b>.</li>
<li>(b) NIT = 65 − 15 = 50. NVA at FC = 480 − 40 − 50 = <b>₹390 lakh</b>.</li>
</ol>
"""),
("Firm A grows cotton without buying any inputs and sells all of it to firm B for ₹300 crore. B makes cloth and sells it to consumers for ₹800 crore. A pays wages of 180 and earns a profit of 120. B pays wages of 310, rent of 40 and interest of 30, and earns a profit of 120. Show that all three methods give the same GDP, and explain why. (Ignore depreciation, taxes and foreign trade.) (4 marks)", """
<ol>
<li><b>Value added:</b> A = 300 − 0 = 300; B = 800 − 300 = 500. GDP = 300 + 500 = <b>₹800 crore</b>.</li>
<li><b>Expenditure:</b> cloth is the only final good. Consumers spend <b>₹800 crore</b>.</li>
<li><b>Income:</b> wages (180 + 310 = 490) + rent 40 + interest 30 + profit (120 + 120 = 240) = <b>₹800 crore</b>.</li>
</ol>
<p class="ans"><b>Why:</b> each firm's value added is fully paid out as factor income, and the total value added is contained in the price of the final good that consumers buy. The same flow is measured as production, as expenditure and as income.</p>
"""),
("Calculate National Income by (a) the expenditure method and (b) the income method (₹ crore): private final consumption expenditure 700; government final consumption expenditure 180; gross domestic fixed capital formation 210; change in stock 20; exports 60; imports 80; consumption of fixed capital 60; net indirect taxes 90; net factor income from abroad (−)10; compensation of employees 480; rent 70; interest 90; profit 160; mixed income of the self-employed 140. (6 marks)", """
<p><b>(a) Expenditure method</b></p>
<ol>
<li>GDP at MP = PFCE + GFCE + (fixed capital formation + change in stock) + (X − M)</li>
<li>= 700 + 180 + (210 + 20) + (60 − 80) = 1,090.</li>
<li>NNP at FC = GDP at MP − Depreciation + NFIA − NIT = 1,090 − 60 + (−10) − 90 = <b>₹930 crore</b>.</li>
</ol>
<p><b>(b) Income method</b></p>
<ol>
<li>Operating surplus = rent + interest + profit = 70 + 90 + 160 = 320.</li>
<li>NDP at FC = 480 + 320 + 140 = 940.</li>
<li>NNP at FC = NDP at FC + NFIA = 940 + (−10) = <b>₹930 crore</b>.</li>
</ol>
<p class="ans">Both methods give National Income = ₹930 crore. Write the formula first in each part: it earns marks even if a later sum goes wrong.</p>
"""),
("GDP at market price is ₹2,400 crore, net factor income from abroad is ₹60 crore, indirect taxes are ₹280 crore, subsidies are ₹70 crore and National Income is ₹2,090 crore. Find the consumption of fixed capital. (3 marks)", """
<ol>
<li>NIT = 280 − 70 = 210.</li>
<li>National Income = GDP at MP − Depreciation + NFIA − NIT</li>
<li>2,090 = 2,400 − D + 60 − 210 = 2,250 − D, so D = 2,250 − 2,090 = <b>₹160 crore</b>.</li>
</ol>
"""),
("State with reasons how each is treated in India's domestic income and national income: (i) salary paid to an Indian resident working in the Embassy of Japan in New Delhi, (ii) profit earned by a branch of a foreign bank in India, (iii) scholarships given by the government, (iv) commission paid to a dealer on the sale of a second-hand car. (4 marks)", """
<ol>
<li><b>Not in domestic income, but included in national income.</b> A foreign embassy is not part of India's domestic territory. An Indian resident earns the salary, so it is factor income from abroad.</li>
<li><b>Included in domestic income, but not in national income.</b> It is earned within India's domestic territory, but it belongs to non-residents, so it is deducted as factor income to abroad.</li>
<li><b>Included in neither.</b> It is a transfer payment: no good or service is produced in return.</li>
<li><b>Included in both.</b> The commission is a payment for the dealer's service in the current year. (The price of the car itself is excluded, because the car was counted in the year it was produced.)</li>
</ol>
"""),
("Nominal GDP of a country is ₹4,200 crore and the GDP deflator is 140. Real GDP in the previous year was ₹2,800 crore. Find this year's real GDP and the rate of growth of real GDP. Why is real GDP used for this comparison? (3 marks)", """
<ol>
<li>Real GDP = (Nominal GDP ÷ Deflator) × 100 = (4,200 ÷ 140) × 100 = <b>₹3,000 crore</b>.</li>
<li>Growth = (3,000 − 2,800) ÷ 2,800 × 100 = 200 ÷ 2,800 × 100 ≈ <b>7.14%</b>.</li>
<li>Real GDP is valued at constant base-year prices, so it changes only when the quantity of output changes. Nominal GDP also changes when prices change.</li>
</ol>
"""),
("“A rise in real GDP always means a rise in the welfare of the people.” Do you agree? Give reasons with examples. (4 marks)", """
<p class="ans">I do not agree. Real GDP shows the volume of goods and services produced, which helps welfare, but it can mislead for three reasons.</p>
<ol>
<li><b>Distribution:</b> the increase may go to a few rich people while the majority earn the same or less. GDP rises, but the welfare of most people does not.</li>
<li><b>Non-monetary exchanges:</b> unpaid household work and barter add to well-being but are not recorded, so GDP underestimates welfare.</li>
<li><b>Externalities:</b> a factory that pollutes a river adds its output to GDP, but the harm to people who live by the river is not deducted. GDP then overestimates welfare.</li>
</ol>
<p class="ans"><b>Conclusion:</b> real GDP is a useful but incomplete index of welfare.</p>
"""),
],
"mistakes": [
("Deciding final or intermediate by the good's name", "“Milk is always a final good.”", "Look at the use: final if bought by a household to drink, intermediate if bought by a sweet shop to make sweets."),
("Giving change in stock the wrong sign", "Change in stock = Opening stock − Closing stock.", "Change in stock = Closing stock − Opening stock; add it to sales to get the value of output."),
("Forgetting that NFIA can be negative", "NDP at FC 940, NFIA (−)10, so NNP at FC = 950.", "NNP at FC = 940 + (−10) = 930. Write the bracket before you add."),
("Starting the income method at the wrong aggregate", "Compensation + operating surplus + mixed income = GDP at MP, then subtracting depreciation and NIT.", "That sum is NDP at FC. Only NFIA has to be added to reach National Income."),
("Adding parts of profit twice", "Operating surplus = rent + interest + profit + dividend + corporate tax.", "Profit already contains corporate tax, dividend and undistributed profits. Add the total or the three parts, never both."),
("Adding imports in the expenditure method", "GDP = C + I + G + X + M.", "GDP = C + I + G + X − M, because imports were produced abroad."),
("Including transfers and second-hand sales", "Counting a scholarship or the price of an old car in national income.", "Exclude both: no current production. Include only the dealer's commission."),
],
"revision": [
"Use decides: a good is final or intermediate according to who uses it and how.",
"Stock: at a point of time (capital, wealth). Flow: over a period of time (income, investment).",
"Net investment = Gross investment − Depreciation; it is the flow that adds to the stock of capital.",
"Depreciation covers normal, expected wear and tear, not sudden loss by accident or calamity.",
"Factor payments: land – rent, labour – wages, capital – interest, entrepreneurship – profit.",
"Real flow: factor services and goods. Money flow: factor payments and consumption expenditure.",
"Change in inventory = Production − Sales = Closing stock − Opening stock.",
"GVA at MP = Sales + Change in stock − Intermediate consumption.",
"GDP at MP = C + I + G + (X − M).",
"NDP at FC = Compensation of employees + Operating surplus + Mixed income.",
"Gross → Net: − Depreciation. Domestic → National: + NFIA. MP → FC: − NIT.",
"National Income = NNP at FC.",
"GVA at FC + net production taxes = GVA at basic prices; + net product taxes = GVA at MP.",
"Excluded: transfer payments, second-hand goods, shares and bonds, intermediate goods.",
"Included: imputed rent of own house, output kept for self-consumption, dealer's commission.",
"GDP deflator = Nominal ÷ Real × 100; above 100 means prices have risen since the base year.",
],
"practice": [
("resources/economics-xii.html", "Class 12 Economics resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
