"""Class 12 Economics — Macro Chapter 3: Determination of Income and Employment (NCERT, CBSE 2026–27 syllabus, Part A Unit 3)."""

CHAPTER = {
"slug": "determination-of-income-and-employment",
"class": "12", "subject": "Economics", "subject_slug": "economics", "number": 3,
"title": "Determination of Income and Employment",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Part A · Unit 3 · Introductory Macroeconomics (12 marks)",
"description": "CBSE Class 12 Economics notes on Determination of Income and Employment: aggregate demand, propensity to consume and save, short-run equilibrium output, the investment multiplier, full employment, and the problems of excess and deficient demand with measures to correct them.",
"glance": """
<p>This is the <b>heaviest macroeconomics unit: 12 of the 80 theory marks</b>. It asks what decides how much an economy produces. Keynes's answer is demand: in the short run, with prices fixed, firms produce what people plan to buy. You learn to build aggregate demand from consumption and investment, find the equilibrium level of income, trace the multiplier, and deal with too much or too little demand.</p>
<ul>
  <li>Numericals on MPC, MPS, APC, APS and the consumption and saving functions.</li>
  <li>Equilibrium income by the AD = AS and S = I approaches, and what happens when they are not equal.</li>
  <li>Investment multiplier: formula, rounds of spending and diagram.</li>
  <li>Full employment, involuntary unemployment and under-employment equilibrium.</li>
  <li>Excess and deficient demand: meaning, gap diagram and correction through government spending, taxes and money supply.</li>
</ul>
""",
"concepts": [
("The Keynesian model: what we assume", """
<p>The chapter uses the ideas of John Maynard Keynes to explain income in the <b>short run</b>. To keep the reasoning clear, some things are held constant (<i>ceteris paribus</i>, “other things remaining equal”):</p>
<ul>
  <li>The <b>price level is fixed</b>, and firms are ready to supply whatever is demanded at that price.</li>
  <li>The <b>rate of interest</b> is constant.</li>
  <li>The economy has <b>two sectors</b>, households and firms. With no government and no taxes, households' disposable income equals national income (Y).</li>
</ul>
"""),
("Ex ante and ex post", """
<p><b>Ex ante</b> means <b>planned</b> or intended; <b>ex post</b> means <b>actual</b> or realised. Suppose a firm plans to add goods worth ₹200 to its stock this year, but sales are unexpectedly high and it sells an extra ₹50 from stock. Ex ante investment is ₹200; ex post investment is ₹150. The difference, −₹50, is an <b>unplanned change in inventories</b>.</p>
<p>National income accounts record ex post values. The theory of income determination works with <b>ex ante</b> values, because it is plans that decide whether output will rise or fall.</p>
"""),
("Aggregate demand and its components", """
<p><b>Aggregate demand (AD)</b> is the total value of final goods and services that all sectors of an economy plan to buy at a given level of income during a period. It has four components:</p>
<ul>
  <li><b>Private consumption expenditure (C)</b> – planned spending of households. It depends mainly on income.</li>
  <li><b>Private investment expenditure (I)</b> – planned spending of firms on capital goods and additions to stock.</li>
  <li><b>Government expenditure (G)</b> – planned purchases of final goods and services by the government.</li>
  <li><b>Net exports (X − M)</b> – foreign demand for our goods minus our demand for foreign goods.</li>
</ul>
<p class="eq">AD = C + I + G + (X − M)</p>
<p>In the two-sector model only the first two remain: <b>AD = C + I</b>.</p>
<p><b>Aggregate supply (AS)</b> is the value of final goods and services that firms plan to produce. This value is paid out as factor incomes, so AS equals national income Y. Income is either consumed or saved, so <b>AS = Y = C + S</b>. On a graph with equal scales, AS is the <b>45° line</b>, because every point on it has equal values on the two axes.</p>
"""),
("The consumption function", """
<p>The <b>consumption function</b> (propensity to consume) shows the relation between consumption and income:</p>
<p class="eq">C = C̄ + cY</p>
<ul>
  <li><b>C̄ – autonomous consumption:</b> consumption that does not depend on income. It is positive even when Y = 0, because people must eat; they use past savings or borrow.</li>
  <li><b>cY – induced consumption:</b> the part that rises with income. Here c is the marginal propensity to consume.</li>
</ul>
<p>Our running example for this chapter is <b>C = 100 + 0.75Y</b> (₹ crore):</p>
<table><tr><th>Y</th><th>C</th><th>S = Y − C</th><th>APC = C/Y</th><th>APS = S/Y</th></tr>
<tr><td>0</td><td>100</td><td>−100</td><td>–</td><td>–</td></tr>
<tr><td>200</td><td>250</td><td>−50</td><td>1.25</td><td>−0.25</td></tr>
<tr><td>400</td><td>400</td><td>0</td><td>1.00</td><td>0</td></tr>
<tr><td>600</td><td>550</td><td>50</td><td>0.92</td><td>0.08</td></tr>
<tr><td>800</td><td>700</td><td>100</td><td>0.875</td><td>0.125</td></tr>
<tr><td>1,000</td><td>850</td><td>150</td><td>0.85</td><td>0.15</td></tr></table>
<p>Each rise of ₹200 crore in income raises consumption by ₹150 crore. At Y = 400, consumption equals income and saving is zero. This is the <b>break-even point</b> (Fig. 1). Below it there is <b>dissaving</b>; above it there is positive saving.</p>
"""),
("Propensities to consume and save", """
<ul>
  <li><b>Marginal propensity to consume (MPC)</b> = ΔC ÷ ΔY: the change in consumption per unit change in income. It is the <b>slope</b> of the consumption line.</li>
  <li><b>Average propensity to consume (APC)</b> = C ÷ Y: consumption per unit of income.</li>
  <li><b>Marginal propensity to save (MPS)</b> = ΔS ÷ ΔY: the change in saving per unit change in income.</li>
  <li><b>Average propensity to save (APS)</b> = S ÷ Y: saving per unit of income.</li>
</ul>
<p>Since Y = C + S, any change in income must also be split between the two: ΔY = ΔC + ΔS. Dividing the first by Y and the second by ΔY gives:</p>
<p class="eq">APC + APS = 1<br>MPC + MPS = 1</p>
<p><b>Values to remember.</b> MPC and MPS lie between 0 and 1. APC is <b>more than 1</b> below the break-even income, equal to 1 at break-even, and less than 1 above it. It falls as income rises, but never becomes zero while there is some consumption. APS is <b>negative</b> below break-even, zero at break-even and positive above it. On a straight consumption line MPC is constant, although APC keeps changing.</p>
"""),
("The saving function", """
<p>Subtract the consumption function from income:</p>
<p class="eq">S = Y − C = −C̄ + (1 − c)Y</p>
<p>Here (1 − c) is the MPS. For our example, <b>S = −100 + 0.25Y</b>. The intercept is <b>negative</b>: at zero income the whole of autonomous consumption is paid for by dissaving.</p>
<p><b>Drawing the saving curve from the consumption curve:</b> start at −C̄ on the vertical axis, mark the break-even income on the horizontal axis (where C meets the 45° line), and join the two points with a straight line.</p>
"""),
("Investment and the AD line", """
<p><b>Investment</b> is the addition to the stock of physical capital (machines, buildings, roads) and to the inventories of producers. <b>Induced investment</b> depends on income; <b>autonomous investment</b> does not. In this model firms are assumed to plan the same investment at every level of income, so I = Ī, and the investment line is <b>horizontal</b>. In reality, a higher rate of interest or scarce credit reduces investment.</p>
<p class="eq">AD = C̄ + Ī + cY = Ā + cY</p>
<p>Ā = C̄ + Ī is <b>autonomous expenditure</b>. The AD line starts at Ā and has the same slope as the consumption line, so the two are <b>parallel</b> (Fig. 2). With Ī = 100, AD = 200 + 0.75Y.</p>
"""),
("Short-run equilibrium output", """
<p>The economy is in equilibrium when planned demand equals planned output. No firm then has a reason to change production.</p>
<p><b>Approach 1: AD = AS.</b></p>
<p class="eq">Y = Ā + cY  ⇒  Y = Ā ÷ (1 − c)</p>
<p>In our example, Y = 200 ÷ 0.25 = <b>₹800 crore</b>.</p>
<p><b>Approach 2: S = I.</b> Since C + S = C + I at equilibrium, planned saving must equal planned investment: −100 + 0.25Y = 100, so Y = <b>800</b> again. The two approaches always give the same income (Fig. 3).</p>
<p><b>How the economy reaches equilibrium:</b></p>
<ul>
  <li><b>If AD &gt; AS (I &gt; S)</b>, people plan to buy more than is produced. Firms' stocks fall below the planned level, so they employ more workers and raise output. Income rises until AD = AS.</li>
  <li><b>If AD &lt; AS (S &gt; I)</b>, goods remain unsold and stocks pile up above the planned level. Firms cut output and employment. Income falls until AD = AS.</li>
</ul>
<p>Output is therefore decided by demand alone, as long as the price is fixed and firms can supply more at that price. This is the <b>principle of effective demand</b>. <b>Effective demand</b> is the level of aggregate demand at which it equals aggregate supply.</p>
"""),
("Shifts of the AD line", """
<ul>
  <li><b>A change in autonomous expenditure</b> (C̄ or Ī) moves the whole line up or down <b>in parallel</b>, because the intercept changes and the slope does not.</li>
  <li><b>A change in MPC</b> swings the line about its intercept. A higher MPC makes it steeper; a lower MPC makes it flatter.</li>
</ul>
"""),
("The investment multiplier and its mechanism", """
<p>The <b>investment multiplier (k)</b> is the ratio of the change in equilibrium income to the change in investment that caused it.</p>
<p class="eq">k = ΔY ÷ ΔI<br>= 1 ÷ (1 − MPC) = 1 ÷ MPS</p>
<p>Let investment rise by ₹100 crore with MPC = 0.75. Producers of capital goods earn ₹100 crore more. They spend 75% of it, and that spending becomes the income of others, who again spend 75% of what they receive:</p>
<table><tr><th>Round</th><th>Rise in income</th><th>Rise in consumption</th><th>Rise in saving</th></tr>
<tr><td>1</td><td>100.00</td><td>75.00</td><td>25.00</td></tr>
<tr><td>2</td><td>75.00</td><td>56.25</td><td>18.75</td></tr>
<tr><td>3</td><td>56.25</td><td>42.19</td><td>14.06</td></tr>
<tr><td>…</td><td>…</td><td>…</td><td>…</td></tr>
<tr><td><b>Total</b></td><td><b>400</b></td><td><b>300</b></td><td><b>100</b></td></tr></table>
<p>The additions form a decreasing geometric series: 100(1 + 0.75 + 0.75² + …) = 100 ÷ (1 − 0.75) = <b>400</b>. So k = 4 and income rises from 800 to 1,200 (Fig. 4). The process ends when the extra <b>saving equals the extra investment</b> (₹100 crore).</p>
<p><b>The multiplier varies directly with MPC and inversely with MPS.</b> If MPC = 0, k = 1. As MPC approaches 1, k approaches infinity. The multiplier also works <b>backwards</b>: a ₹100 crore fall in investment lowers income by ₹400 crore.</p>
"""),
("The paradox of thrift", """
<p>If everyone tries to save a larger share of income, will total saving rise? In this model it does not: it <b>stays the same or falls</b>. Take our economy (Ā = 200) and let MPC fall from 0.75 to 0.5. AD swings down, and equilibrium income falls from 800 to 200 ÷ 0.5 = 400. Saving was 800 − 700 = 100. It is now 400 − (100 + 0.5 × 400) = <b>100</b>, no higher than before. People save a bigger fraction of a smaller income. What is wise for one family can lower income for the whole economy.</p>
"""),
("Full employment and involuntary unemployment", """
<p><b>Full employment</b> is a situation in which all those who are able and willing to work at the prevailing wage rate find work. The full-employment level of income is the output produced when all factors of production are fully employed. Some people may still be between jobs or learning new skills; this is compatible with full employment.</p>
<p><b>Involuntary unemployment</b> exists when people are able and willing to work at the existing wage rate <b>but do not get work</b>. A person who refuses work at that wage is <i>voluntarily</i> unemployed and is not counted.</p>
<p><b>Equilibrium does not guarantee full employment.</b> AD = AS only says that whatever is produced is sold. Equilibrium can be at full employment, below it (<b>under-employment equilibrium</b>) or beyond it.</p>
"""),
("Excess demand and the inflationary gap", """
<p><b>Excess demand</b> is the situation in which AD is more than the AS corresponding to full employment. The amount of the excess, measured <b>at the full-employment level of income</b>, is the <b>inflationary gap</b> (Fig. 5).</p>
<p><b>Effects.</b> All resources are already in use, so real output and employment cannot rise further. The extra demand pushes up <b>prices</b>; only the money value of output grows.</p>
"""),
("Deficient demand and the deflationary gap", """
<p><b>Deficient demand</b> is the situation in which AD is less than the AS corresponding to full employment. The shortfall at the full-employment level of income is the <b>deflationary gap</b>.</p>
<p><b>Effects.</b> Goods remain unsold, so firms reduce output and lay off workers. Income falls, involuntary unemployment appears and, over time, prices tend to fall.</p>
"""),
("Measures to correct excess and deficient demand", """
<p>The syllabus names three levers. The first two belong to the government (<b>fiscal policy</b>); the third belongs to the central bank (<b>monetary policy</b>).</p>
<table><tr><th>Lever</th><th>Excess demand: reduce AD</th><th>Deficient demand: raise AD</th></tr>
<tr><td><b>Government spending</b></td><td>Reduce it. Demand and, through the multiplier, incomes fall.</td><td>Raise it, e.g. on roads, schools and irrigation. Jobs and incomes are created.</td></tr>
<tr><td><b>Taxes</b></td><td>Raise them. Disposable income and consumption fall.</td><td>Reduce them. Households and firms have more to spend.</td></tr>
<tr><td><b>Money supply and credit</b></td><td>Reduce it: raise bank rate, repo rate, reverse repo rate, CRR, SLR and margin requirement; <b>sell</b> government securities.</td><td>Increase it: lower these rates, ratios and the margin; <b>buy</b> government securities.</td></tr></table>
<p>With the government included, AD = C̄ + c(Y − T) + Ī + G, where T is tax. A change in G affects demand directly. A change in T works through disposable income, so part of it only changes saving.</p>
<p>Always write the full chain: <i>higher repo rate → costlier loans from banks → less borrowing → less consumption and investment → AD falls → excess demand is corrected</i>.</p>
"""),
],
"diagrams": [
("consumption-saving", "Consumption and saving functions on the same income axis. Both show the break-even income, ₹400 crore. Below it there is dissaving; above it, saving.", """
<svg viewBox="0 0 560 524" role="img" aria-labelledby="t-cf" xmlns="http://www.w3.org/2000/svg">
<title id="t-cf">Consumption line cutting the 45 degree line at the break-even income of 400, with the saving line below cutting the income axis at the same income</title>
<defs><marker id="cf-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker><marker id="cf-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#b42318"/></marker><marker id="cf-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#15803d"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="84" y="20" font-weight="700">Consumption (₹ crore)</text>
<line x1="84" y1="344" x2="84" y2="30" stroke="#1f2937" stroke-width="1.6" marker-end="url(#cf-a)"/>
<line x1="84" y1="344" x2="424" y2="344" stroke="#1f2937" stroke-width="1.6" marker-end="url(#cf-a)"/>
<text x="430" y="348">Income (Y)</text>
<text x="70" y="360" text-anchor="middle">0</text>
<path d="M84.0 344.0 L84.0 314.0 L204.0 224.0Z" fill="#fecaca"/><path d="M204.0 224.0 L384.0 44.0 L384.0 89.0Z" fill="#bbf7d0"/>
<line x1="84" y1="344" x2="384" y2="44" stroke="#6b7280" stroke-width="2" stroke-dasharray="6 5"/>
<line x1="84" y1="314" x2="384" y2="89" stroke="#1d4ed8" stroke-width="2.6"/>
<text x="392" y="48" fill="#4b5563">C = Y (45° line)</text>
<text x="392" y="95" fill="#1d4ed8" font-weight="700">C = 100 + 0.75Y</text>
<text x="76" y="318" text-anchor="end">100</text>
<text x="76" y="228" text-anchor="end">400</text>
<line x1="84" y1="224" x2="204" y2="224" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="204" y1="224" x2="204" y2="470" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="204" cy="224" r="4.2" fill="#1f2937"/>
<text x="218" y="244" font-weight="700">B: break-even point (C = Y)</text>
<line x1="111" y1="305" x2="111" y2="261.5" stroke="#b42318" stroke-width="1"/>
<text x="93" y="257" fill="#b42318" font-weight="700">dissaving</text>
<line x1="324" y1="119" x2="333" y2="164" stroke="#15803d" stroke-width="1"/>
<text x="333" y="180.5" text-anchor="middle" fill="#15803d" font-weight="700">saving</text>
<text x="84" y="400" font-weight="700">Saving (₹ crore)</text>
<line x1="84" y1="512" x2="84" y2="410" stroke="#1f2937" stroke-width="1.6" marker-end="url(#cf-a)"/>
<line x1="84" y1="470" x2="424" y2="470" stroke="#1f2937" stroke-width="1.6" marker-end="url(#cf-a)"/>
<text x="430" y="474">Income (Y)</text>
<line x1="84" y1="500" x2="384" y2="425" stroke="#7e22ce" stroke-width="2.6"/>
<text x="392" y="427" fill="#7e22ce" font-weight="700">S = −100 + 0.25Y</text>
<text x="76" y="504" text-anchor="end">−100</text>
<text x="76" y="474" text-anchor="end">0</text>
<circle cx="204" cy="470" r="4.2" fill="#1f2937"/>
<text x="210" y="488">Y = 400, S = 0</text>
</g>
</svg>
"""),
("aggregate-demand", "The AD line is the vertical sum of the C and I lines. It is parallel to the C line because investment is the same at every income.", """
<svg viewBox="0 0 560 368" role="img" aria-labelledby="t-ad" xmlns="http://www.w3.org/2000/svg">
<title id="t-ad">Aggregate demand line drawn parallel to and above the consumption line by the amount of autonomous investment, which is a horizontal line</title>
<defs><marker id="ad-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="84" y="20" font-weight="700">C, I, AD (₹ crore)</text>
<line x1="84" y1="340" x2="84" y2="32" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ad-a)"/>
<line x1="84" y1="340" x2="400" y2="340" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ad-a)"/>
<text x="406" y="344">Income (Y)</text>
<text x="70" y="356" text-anchor="middle">0</text>
<line x1="84" y1="274" x2="381" y2="51.2" stroke="#b42318" stroke-width="2.6"/>
<line x1="84" y1="307" x2="381" y2="84.2" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="84" y1="307" x2="381" y2="307" stroke="#15803d" stroke-width="2.6"/>
<text x="389" y="55.2" fill="#b42318" font-weight="700">AD = C + I</text>
<text x="389" y="88.2" fill="#1d4ed8" font-weight="700">C = 100 + 0.75Y</text>
<text x="389" y="311" fill="#15803d" font-weight="700">I = 100</text>
<text x="76" y="278" text-anchor="end">200</text>
<text x="76" y="311" text-anchor="end">100</text>
<line x1="282" y1="127.1" x2="282" y2="156.8" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ad-a)" marker-start="url(#ad-a)"/>
<line x1="286" y1="146.9" x2="308.4" y2="194.8" stroke="#6b7280" stroke-width="1"/>
<text x="268.8" y="209.7">gap between AD and C</text>
<text x="268.8" y="226.7">= investment (100)</text>
</g>
</svg>
"""),
("equilibrium", "Equilibrium income by two approaches: AD = AS (above) and S = I (below). Draw the two panels one under the other so that E falls on the same income.", """
<svg viewBox="0 0 580 526" role="img" aria-labelledby="t-eq" xmlns="http://www.w3.org/2000/svg">
<title id="t-eq">Equilibrium income of 800 where aggregate demand cuts the 45 degree line, and directly below it where saving equals investment</title>
<defs><marker id="eq-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="84" y="20" font-weight="700">AD, AS (₹ crore)</text>
<line x1="84" y1="344" x2="84" y2="30" stroke="#1f2937" stroke-width="1.6" marker-end="url(#eq-a)"/>
<line x1="84" y1="344" x2="434" y2="344" stroke="#1f2937" stroke-width="1.6" marker-end="url(#eq-a)"/>
<text x="440" y="348">Income (Y)</text>
<text x="70" y="360" text-anchor="middle">0</text>
<line x1="84" y1="344" x2="386.4" y2="41.6" stroke="#374151" stroke-width="2.2"/>
<line x1="84" y1="288" x2="386.4" y2="61.2" stroke="#b42318" stroke-width="2.6"/>
<text x="394.4" y="45.6" font-weight="700">AS = Y (45° line)</text>
<text x="394.4" y="71.2" fill="#b42318" font-weight="700">AD = C + I</text>
<text x="76" y="292" text-anchor="end">200</text>
<text x="76" y="124" text-anchor="end">800</text>
<line x1="84" y1="120" x2="308" y2="120" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="308" y1="120" x2="308" y2="478" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="308" cy="120" r="4.2" fill="#1f2937"/>
<text x="320" y="140" font-weight="700">E (AD = AS)</text>
<text x="201.6" y="307.6" text-anchor="middle" fill="#b42318" font-weight="700">AD &gt; AS:</text>
<text x="201.6" y="324.6" text-anchor="middle">stocks fall, output rises</text>
<text x="316.4" y="204" fill="#1d4ed8" font-weight="700">AD &lt; AS:</text>
<text x="316.4" y="221">stocks pile up, output falls</text>
<text x="84" y="400" font-weight="700">S, I (₹ crore)</text>
<line x1="84" y1="516" x2="84" y2="410" stroke="#1f2937" stroke-width="1.6" marker-end="url(#eq-a)"/>
<line x1="84" y1="478" x2="434" y2="478" stroke="#1f2937" stroke-width="1.6" marker-end="url(#eq-a)"/>
<text x="440" y="482">Income (Y)</text>
<line x1="84" y1="506" x2="386.4" y2="430.4" stroke="#7e22ce" stroke-width="2.6"/>
<line x1="84" y1="450" x2="386.4" y2="450" stroke="#15803d" stroke-width="2.6"/>
<text x="394.4" y="424.4" fill="#7e22ce" font-weight="700">S = −100 + 0.25Y</text>
<text x="394.4" y="456" fill="#15803d" font-weight="700">I = 100</text>
<text x="76" y="454" text-anchor="end">100</text>
<text x="76" y="510" text-anchor="end">−100</text>
<circle cx="308" cy="450" r="4.2" fill="#1f2937"/>
<text x="300" y="442" text-anchor="end" font-weight="700">E (S = I)</text>
<text x="308" y="496" text-anchor="middle" font-weight="700">Y = 800</text>
</g>
</svg>
"""),
("multiplier", "Multiplier: investment rises by ₹100 crore, AD shifts up in parallel, and income rises by ₹400 crore (MPC = 0.75, k = 4).", """
<svg viewBox="0 0 590 404" role="img" aria-labelledby="t-mu" xmlns="http://www.w3.org/2000/svg">
<title id="t-mu">A rise in investment of 100 shifts the aggregate demand line up in parallel and raises equilibrium income from 800 to 1200</title>
<defs><marker id="mu-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker><marker id="mu-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="84" y="20" font-weight="700">AD, AS (₹ crore)</text>
<line x1="84" y1="376" x2="84" y2="30" stroke="#1f2937" stroke-width="1.6" marker-end="url(#mu-a)"/>
<line x1="84" y1="376" x2="436" y2="376" stroke="#1f2937" stroke-width="1.6" marker-end="url(#mu-a)"/>
<text x="442" y="380">Income (Y)</text>
<text x="70" y="392" text-anchor="middle">0</text>
<line x1="84" y1="376" x2="420" y2="40" stroke="#374151" stroke-width="2.2"/>
<line x1="84" y1="328" x2="420" y2="76" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="84" y1="304" x2="420" y2="52" stroke="#b42318" stroke-width="2.6"/>
<text x="428" y="40" font-weight="700">AS = Y (45° line)</text>
<text x="428" y="62" fill="#b42318" font-weight="700">AD₂ = 300 + 0.75Y</text>
<text x="428" y="84" fill="#1d4ed8" font-weight="700">AD₁ = 200 + 0.75Y</text>
<text x="76" y="335" text-anchor="end">200</text>
<text x="76" y="305" text-anchor="end">300</text>
<line x1="276" y1="184" x2="276" y2="376" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="276" cy="184" r="4.2" fill="#1d4ed8"/>
<text x="276" y="393" text-anchor="middle" font-weight="700">800</text>
<line x1="372" y1="88" x2="372" y2="376" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="372" cy="88" r="4.2" fill="#b42318"/>
<text x="372" y="393" text-anchor="middle" font-weight="700">1,200</text>
<text x="284" y="202" fill="#1d4ed8" font-weight="700">E₁</text>
<text x="364" y="78" text-anchor="end" fill="#b42318" font-weight="700">E₂</text>
<line x1="204" y1="238" x2="204" y2="214" stroke="#1f2937" stroke-width="2" marker-end="url(#mu-a)"/>
<line x1="201.1" y1="222.4" x2="180" y2="186.4" stroke="#6b7280" stroke-width="1"/>
<text x="187.2" y="179.2" text-anchor="end" font-weight="700">ΔI = 100</text>
<line x1="278.9" y1="349.6" x2="369.1" y2="349.6" stroke="#b45309" stroke-width="2.2" marker-end="url(#mu-o)"/>
<text x="324" y="341.6" text-anchor="middle" fill="#b45309" font-weight="700">ΔY = 400</text>
</g>
</svg>
"""),
("gaps", "Excess and deficient demand. Measure the gap AB vertically at the full-employment income Y*, not at the equilibrium income Y₁.", """
<svg viewBox="0 0 580 386" role="img" aria-labelledby="t-gp" xmlns="http://www.w3.org/2000/svg">
<title id="t-gp">Two diagrams. Left: aggregate demand above the level needed for full employment gives an inflationary gap AB. Right: aggregate demand below it gives a deflationary gap AB</title>
<defs><marker id="gp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="140" y="20" text-anchor="middle" fill="#b42318" font-weight="700" font-size="14">Excess demand</text>
<text x="34" y="48" font-weight="700">AD, AS</text>
<line x1="40" y1="280" x2="40" y2="56" stroke="#1f2937" stroke-width="1.6" marker-end="url(#gp-a)"/>
<line x1="40" y1="280" x2="254" y2="280" stroke="#1f2937" stroke-width="1.6" marker-end="url(#gp-a)"/>
<text x="262" y="284">Y</text>
<text x="30" y="294" text-anchor="middle">0</text>
<line x1="40" y1="280" x2="240" y2="80" stroke="#374151" stroke-width="2.2"/>
<text x="236" y="72" text-anchor="middle" font-weight="700">AS</text>
<line x1="40" y1="195" x2="240" y2="95" stroke="#b42318" stroke-width="2.6"/>
<line x1="40" y1="225" x2="240" y2="125" stroke="#6b7280" stroke-width="1.8" stroke-dasharray="6 4"/>
<text x="245" y="95" fill="#b42318" font-weight="700">AD</text>
<text x="245" y="133" fill="#4b5563" font-weight="700">AD′</text>
<line x1="150" y1="140" x2="150" y2="280" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="210" y1="110" x2="210" y2="280" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="150" y1="140" x2="150" y2="170" stroke="#b45309" stroke-width="4"/>
<circle cx="150" cy="140" r="4.2" fill="#1f2937"/>
<circle cx="150" cy="170" r="4.2" fill="#1f2937"/>
<circle cx="210" cy="110" r="4.2" fill="#b42318"/>
<text x="142" y="131" text-anchor="middle" font-weight="700">A</text>
<text x="161" y="185" text-anchor="middle" font-weight="700">B</text>
<text x="204" y="100" text-anchor="middle" fill="#b42318" font-weight="700">E</text>
<text x="150" y="298" text-anchor="middle" font-weight="700">Y*</text>
<text x="210" y="298" text-anchor="middle" fill="#b42318" font-weight="700">Y₁</text>
<text x="435" y="20" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-size="14">Deficient demand</text>
<text x="329" y="48" font-weight="700">AD, AS</text>
<line x1="335" y1="280" x2="335" y2="56" stroke="#1f2937" stroke-width="1.6" marker-end="url(#gp-a)"/>
<line x1="335" y1="280" x2="549" y2="280" stroke="#1f2937" stroke-width="1.6" marker-end="url(#gp-a)"/>
<text x="557" y="284">Y</text>
<text x="325" y="294" text-anchor="middle">0</text>
<line x1="335" y1="280" x2="535" y2="80" stroke="#374151" stroke-width="2.2"/>
<text x="531" y="72" text-anchor="middle" font-weight="700">AS</text>
<line x1="335" y1="235" x2="535" y2="135" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="335" y1="205" x2="535" y2="105" stroke="#6b7280" stroke-width="1.8" stroke-dasharray="6 4"/>
<text x="540" y="141" fill="#1d4ed8" font-weight="700">AD</text>
<text x="540" y="105" fill="#4b5563" font-weight="700">AD′</text>
<line x1="485" y1="130" x2="485" y2="280" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="425" y1="190" x2="425" y2="280" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="485" y1="130" x2="485" y2="160" stroke="#b45309" stroke-width="4"/>
<circle cx="485" cy="130" r="4.2" fill="#1f2937"/>
<circle cx="485" cy="160" r="4.2" fill="#1f2937"/>
<circle cx="425" cy="190" r="4.2" fill="#1d4ed8"/>
<text x="485" y="121" text-anchor="middle" font-weight="700">A</text>
<text x="496" y="175" text-anchor="middle" font-weight="700">B</text>
<text x="419" y="180" text-anchor="middle" fill="#1d4ed8" font-weight="700">E</text>
<text x="485" y="298" text-anchor="middle" font-weight="700">Y*</text>
<text x="425" y="298" text-anchor="middle" fill="#1d4ed8" font-weight="700">Y₁</text>
<text x="140" y="324" text-anchor="middle" fill="#b45309" font-weight="700">AB = inflationary gap</text>
<text x="435" y="324" text-anchor="middle" fill="#b45309" font-weight="700">AB = deflationary gap</text>
<text x="140" y="343" text-anchor="middle">Y₁ lies beyond Y*</text>
<text x="435" y="343" text-anchor="middle">Y₁ lies short of Y*</text>
<text x="287" y="372" text-anchor="middle" font-size="12.5">Y* = full-employment income   ·   AD′ = demand needed for full employment</text>
</g>
</svg>
"""),
],
"formulas": [
("Aggregate demand", "AD = C + I + G + (X − M)", "two-sector: AD = C + I"),
("Aggregate supply", "AS = Y = C + S", "800 = 700 + 100"),
("Consumption function", "C = C̄ + cY", "C = 100 + 0.75Y"),
("Saving function", "S = −C̄ + (1 − c)Y", "S = −100 + 0.25Y"),
("APC and APS", "C ÷ Y and S ÷ Y; APC + APS = 1", "0.875 + 0.125 = 1"),
("MPC and MPS", "ΔC ÷ ΔY and ΔS ÷ ΔY; MPC + MPS = 1", "0.75 + 0.25 = 1"),
("Break-even income", "C = Y, so Y = C̄ ÷ (1 − c)", "100 ÷ 0.25 = 400"),
("Equilibrium income", "AD = AS or S = I; Y = Ā ÷ (1 − c)", "200 ÷ 0.25 = 800"),
("Investment multiplier", "k = ΔY ÷ ΔI = 1 ÷ (1 − MPC) = 1 ÷ MPS", "1 ÷ 0.25 = 4"),
("Inflationary gap", "AD at full employment − AS at full employment", "AD 900, AS 800: gap 100"),
("Deflationary gap", "AS at full employment − AD at full employment", "AS 1,000, AD 950: gap 50"),
],
"worked": [
("Assertion (A): The average propensity to consume can be greater than one. Reason (R): At income levels below the break-even point, consumption is more than income. Choose the correct option: (a) both are true and R explains A; (b) both are true but R does not explain A; (c) A is true, R is false; (d) A is false, R is true. (1 mark)", """
<p class="ans"><b>(a)</b> APC = C ÷ Y. Below break-even C is greater than Y because of autonomous consumption, so APC is more than 1. The reason explains the assertion.</p>
"""),
("Income is ₹0, 100, 200 and 300 crore, and consumption at these levels is ₹60, 140, 220 and 300 crore. (a) Calculate MPC, and APC at each positive income. (b) Write the consumption and saving functions. (c) Identify the break-even income. (4 marks)", """
<table><tr><th>Y</th><th>C</th><th>S = Y − C</th><th>APC</th><th>MPC = ΔC ÷ ΔY</th></tr>
<tr><td>0</td><td>60</td><td>−60</td><td>–</td><td>–</td></tr>
<tr><td>100</td><td>140</td><td>−40</td><td>1.40</td><td>80 ÷ 100 = 0.8</td></tr>
<tr><td>200</td><td>220</td><td>−20</td><td>1.10</td><td>0.8</td></tr>
<tr><td>300</td><td>300</td><td>0</td><td>1.00</td><td>0.8</td></tr></table>
<ol>
<li>(b) Autonomous consumption is 60 (C when Y = 0) and MPC = 0.8, so <b>C = 60 + 0.8Y</b>.</li>
<li>MPS = 1 − 0.8 = 0.2, so <b>S = −60 + 0.2Y</b>.</li>
<li>(c) S = 0 at <b>Y = ₹300 crore</b>. Check: 60 ÷ 0.2 = 300.</li>
</ol>
"""),
("In an economy autonomous expenditure (Ā) is ₹600 crore, the marginal propensity to save is 0.25 and the level of income is ₹3,000 crore. Calculate ex ante aggregate demand. Is the economy in equilibrium? Give a reason. (3 marks)", """
<ol>
<li>MPC = 1 − 0.25 = 0.75.</li>
<li>AD = Ā + cY = 600 + 0.75 × 3,000 = 600 + 2,250 = <b>₹2,850 crore</b>.</li>
<li>AS = Y = ₹3,000 crore. AD is less than AS by ₹150 crore, so the economy is <b>not in equilibrium</b>.</li>
</ol>
<p class="ans">Unsold stocks of ₹150 crore pile up, so firms cut output until income falls to the equilibrium level, 600 ÷ 0.25 = ₹2,400 crore.</p>
"""),
("In an economy C = 200 + 0.75Y, autonomous investment is ₹300 crore and the full-employment level of income is ₹2,400 crore. (a) Find the equilibrium level of income. (b) Is there excess demand or deficient demand? Find the gap. (4 marks)", """
<ol>
<li>At equilibrium Y = C + I = 200 + 0.75Y + 300.</li>
<li>0.25Y = 500, so <b>Y = ₹2,000 crore</b>.</li>
<li>Equilibrium income (2,000) is less than full-employment income (2,400), so there is <b>deficient demand</b>.</li>
<li>AD at full employment = 200 + 0.75 × 2,400 + 300 = 2,300. Deflationary gap = 2,400 − 2,300 = <b>₹100 crore</b>.</li>
</ol>
<p class="ans">Check with the multiplier: k = 4, and 100 × 4 = 400 = 2,400 − 2,000. The gap is ₹100 crore, not the ₹400 crore difference in income.</p>
"""),
("Explain, with the help of a diagram, how the equilibrium level of income is determined using the saving and investment approach. What happens when planned saving is more than planned investment? (6 marks)", """
<ol>
<li><b>Condition.</b> Equilibrium income is the level at which planned (ex ante) saving equals planned investment: S = I.</li>
<li><b>Why it is the same as AD = AS.</b> AD = C + I and AS = C + S. When AD = AS, C cancels out and S = I.</li>
<li><b>Diagram.</b> Draw the lower panel of Fig. 3. The I line is horizontal because investment is autonomous. The S line starts at −C̄ and slopes upward. They meet at E, which gives the equilibrium income.</li>
<li><b>Example.</b> With S = −100 + 0.25Y and I = 100, 0.25Y = 200 and Y = ₹800 crore.</li>
<li><b>When S &gt; I.</b> Households plan to spend less than is needed to buy the output that firms planned to sell, that is, AD &lt; AS. Goods remain unsold and stocks rise above the planned level.</li>
<li>Firms reduce production and employment. Income falls, and saving falls with it, until S = I again at E.</li>
</ol>
<p class="ans">Label both axes, both curves, the point E and the equilibrium income. A diagram without labels loses marks.</p>
"""),
("Investment in an economy increases by ₹1,000 crore and MPC is 0.8. Explain the working of the multiplier and calculate the total increase in income and in saving. (4 marks)", """
<ol>
<li>The extra investment first raises the income of those who produce capital goods by ₹1,000 crore.</li>
<li>They spend 80% of it, ₹800 crore, which is income for others. These people spend 80% of ₹800 crore = ₹640 crore, then ₹512 crore is spent, and so on. Each round is smaller because 20% is saved.</li>
<li>k = 1 ÷ (1 − 0.8) = 5. Total increase in income = 5 × 1,000 = <b>₹5,000 crore</b>.</li>
<li>Increase in saving = MPS × ΔY = 0.2 × 5,000 = <b>₹1,000 crore</b>, equal to the increase in investment.</li>
</ol>
"""),
("“An economy can be in equilibrium and still have people without work.” Do you agree? Give reasons. (3 marks)", """
<ol>
<li>Yes. Equilibrium only requires AD = AS, that is, planned spending equals planned output.</li>
<li>This can happen at an income below the full-employment level. Firms sell all that they produce, so they have no reason to hire more workers.</li>
<li>Those who are able and willing to work at the existing wage rate, but are not hired, are <b>involuntarily unemployed</b>. The situation is called <b>under-employment equilibrium</b>, and its cause is deficient demand.</li>
</ol>
"""),
("What is meant by deficient demand? Explain how (a) government spending and (b) open market operations can be used to correct it. (4 marks)", """
<ol>
<li><b>Deficient demand</b> is the situation in which aggregate demand is less than the aggregate supply corresponding to full employment.</li>
<li><b>Government spending</b> should be <b>increased</b>, for example on roads, railways and schools. This is a direct addition to AD. It also creates incomes, which lead to more consumption through the multiplier.</li>
<li><b>Open market operations</b> are the purchase and sale of government securities by the central bank. It should <b>buy</b> securities.</li>
<li>Its payments add to the reserves of commercial banks. Banks can lend more, so households and firms borrow and spend more, and AD rises towards the full-employment level.</li>
</ol>
"""),
],
"mistakes": [
("Reading the gap at the wrong income", "Full-employment income 2,400, equilibrium 2,000: “deflationary gap = 400”.", "Find AD at full employment: 2,300. Gap = 2,400 − 2,300 = 100."),
("Forgetting the minus sign in the saving function", "C = 100 + 0.75Y, so S = 100 + 0.25Y.", "S = −100 + 0.25Y. The intercept is −C̄."),
("Saying APC must lie between 0 and 1", "“APC can never be more than 1.”", "MPC lies between 0 and 1. APC is more than 1 below the break-even income."),
("Treating equilibrium as full employment", "“AD = AS, so all resources are fully employed.”", "Equilibrium can be below, at or beyond full employment."),
("Describing adjustment without inventories", "“When AD is more than AS, income rises.” (no reason given)", "Stocks fall below the planned level, so firms raise output and employment until AD = AS."),
("Using MPC instead of 1 − MPC", "MPC = 0.8, so k = 1 ÷ 0.8 = 1.25.", "k = 1 ÷ (1 − 0.8) = 1 ÷ 0.2 = 5."),
("Claiming that excess demand raises real output", "“Excess demand increases output and employment.”", "Resources are already fully employed, so prices rise; real output and employment do not."),
],
"revision": [
"Ex ante = planned; ex post = actual. Income determination uses ex ante values.",
"AD = C + I + G + (X − M); in a two-sector economy AD = C + I.",
"AS = Y = C + S, shown by the 45° line.",
"C = C̄ + cY: autonomous consumption plus induced consumption.",
"S = −C̄ + (1 − c)Y: the saving curve starts below the origin.",
"MPC + MPS = 1 and APC + APS = 1.",
"Break-even point: C = Y, S = 0, APC = 1, APS = 0.",
"APC can be more than 1 and APS can be negative; MPC and MPS lie between 0 and 1.",
"The AD line is parallel to the C line when investment is autonomous.",
"Equilibrium: AD = AS or S = I, with ex ante values; Y = Ā ÷ (1 − c).",
"AD > AS: stocks fall, output rises. AD < AS: stocks pile up, output falls.",
"k = ΔY ÷ ΔI = 1 ÷ (1 − MPC) = 1 ÷ MPS; least value 1, highest value infinity.",
"Paradox of thrift: if everyone tries to save more, total saving stays the same or falls.",
"Involuntary unemployment: able and willing to work at the existing wage, but no work.",
"Inflationary and deflationary gaps are measured at the full-employment level of income.",
"Excess demand: cut G, raise taxes, reduce money supply. Deficient demand: do the opposite.",
],
"practice": [
("resources/economics-xii.html", "Class 12 Economics resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
