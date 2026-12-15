"""Class 12 Business Studies (054) — Chapter 3: Business Environment (NCERT, CBSE 2026–27 syllabus, Part A)."""

G = '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">'


def _svg(tid, title, w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{tid}">{title}</title>{G}{body}</g></svg>')


def _t(x, y, s, a="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" {extra}>{s}</text>'


B = 'font-weight="700"'
W = 'font-weight="700" fill="#fff"'


def _box(x, y, w, h, fill, stroke="#3a4a63"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'


def _arrow(mid):
    return (f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0 0 L10 5 L0 10 Z" fill="#3a4a63"/></marker></defs>')


def _layers():
    o = [_box(10, 10, 540, 380, "#e3edf9", "#1a3a6b"), _box(112, 92, 336, 216, "#dff2ec", "#237d69"),
         _box(205, 160, 150, 80, "#1a3a6b", "#1a3a6b"),
         _t(280, 196, "BUSINESS", extra=W), _t(280, 215, "FIRM", extra=W),
         _t(280, 36, "GENERAL FORCES", extra='font-weight="700" fill="#1a3a6b"'),
         _t(280, 53, "affect all firms, often indirectly", extra='font-size="12"'),
         _t(280, 116, "SPECIFIC FORCES", extra='font-weight="700" fill="#1c6353"'),
         _t(280, 132, "affect the individual firm directly", extra='font-size="12"')]
    for x, y, s in [(160, 204, "Investors"), (400, 204, "Customers"), (185, 272, "Suppliers"), (375, 272, "Competitors")]:
        o.append(_t(x, y, s, extra=B))
    for x, y, s in [(67, 120, "Economic"), (67, 290, "Social"), (493, 120, "Political"), (493, 290, "Legal"), (280, 350, "Technological")]:
        o.append(_t(x, y, s, extra=B))
    return _svg("be-lay", "Specific and general forces around a business firm", 560, 400, "".join(o))


def _dimensions():
    rows = [("Economic", "#1a3a6b", "Interest rates, inflation, income, value of the rupee", "Lower interest rate: more home and car loans"),
            ("Social", "#2b7a9a", "Customs, values, social trends, literacy, lifestyles", "Fitness trend: demand for gyms and organic food"),
            ("Technological", "#237d69", "Scientific improvements and innovations", "Online ticket booking by railways and airlines"),
            ("Political", "#8a5a12", "Stability, peace, attitude of government to business", "Stable government: investors gain confidence"),
            ("Legal", "#7a2e4d", "Laws, administrative orders, court judgments", "Statutory warning on cigarette packets")]
    o = []
    for i, (n, c, e, x) in enumerate(rows):
        y = 10 + i * 72
        o += [_box(10, y, 130, 60, c, c), _t(75, y + 35, n, extra=W), _box(150, y, 400, 60, "#f8fafc", c),
              _t(164, y + 25, e, "start", B), _t(164, y + 45, "Example: " + x[0].lower() + x[1:], "start")]
    return _svg("be-dim", "Five dimensions of business environment with elements and examples", 560, 370, "".join(o))


def _importance():
    o = [_arrow("be-a1"), _box(130, 10, 300, 52, "#1a3a6b", "#1a3a6b"),
         _t(280, 32, "Understand and scan", extra=W), _t(280, 50, "the business environment", extra=W)]
    its = [("Identify", "opportunities", "(first mover)"), ("Identify", "threats (early", "warnings)"), ("Tap useful", "resources", "(inputs)"),
           ("Cope with", "rapid", "changes"), ("Assist in", "planning and", "policy")]
    o.append('<path d="M280 62 L280 84 M60 84 L500 84" fill="none" stroke="#3a4a63" stroke-width="1.6"/>')
    for i, ls in enumerate(its):
        cx = 60 + i * 110
        o.append(f'<line x1="{cx}" y1="84" x2="{cx}" y2="108" stroke="#3a4a63" stroke-width="1.6" marker-end="url(#be-a1)"/>')
        o.append(_box(cx - 50, 110, 100, 76, "#eef4fc", "#1a3a6b"))
        o += [_t(cx, 134 + 18 * k, s, extra=B) for k, s in enumerate(ls)]
        o.append(f'<line x1="{cx}" y1="186" x2="{cx}" y2="208" stroke="#3a4a63" stroke-width="1.6"/>')
    o.append('<line x1="60" y1="208" x2="500" y2="208" stroke="#3a4a63" stroke-width="1.6"/>')
    o.append('<line x1="280" y1="208" x2="280" y2="232" stroke="#3a4a63" stroke-width="1.6" marker-end="url(#be-a1)"/>')
    o += [_box(130, 234, 300, 48, "#237d69", "#237d69"), _t(280, 263, "Improved performance of the business", extra=W)]
    return _svg("be-imp", "How understanding the environment helps a business", 560, 292, "".join(o))


def _demon():
    o = [_arrow("be-a2"), _box(90, 10, 380, 70, "#1a3a6b", "#1a3a6b"),
         _t(280, 32, "Demonetisation", extra=W), _t(280, 50, "announced on 8 November 2016", extra='fill="#fff"'),
         _t(280, 68, "₹500 and ₹1,000 notes ceased to be legal tender", extra='fill="#fff"'),
         '<line x1="280" y1="80" x2="280" y2="102" stroke="#3a4a63" stroke-width="1.6" marker-end="url(#be-a2)"/>',
         _box(90, 104, 380, 52, "#fff4d6", "#b98a1a"), _t(280, 126, "Aims: to curb corruption, counterfeit notes,", extra=B),
         _t(280, 144, "illegal use of high-value notes, and black money", extra=B),
         '<path d="M280 156 L280 180 M75 180 L485 180" fill="none" stroke="#3a4a63" stroke-width="1.6"/>']
    fs = [("1", "Tax", "administration", "measure"), ("2", "Tax evasion", "no longer", "tolerated"),
          ("3", "Savings enter", "the formal", "financial system"), ("4", "Less-cash or", "cash-lite", "economy")]
    for i, (n, *ls) in enumerate(fs):
        cx = [75, 212, 348, 485][i]
        o.append(f'<line x1="{cx}" y1="180" x2="{cx}" y2="202" stroke="#3a4a63" stroke-width="1.6" marker-end="url(#be-a2)"/>')
        o.append(_box(cx - 63, 204, 126, 92, "#dff2ec", "#237d69"))
        o.append(_t(cx, 224, n, extra='font-weight="700" fill="#237d69"'))
        o += [_t(cx, 244 + 18 * k, s, extra=B) for k, s in enumerate(ls)]
    o.append(_t(280, 318, "Four features of demonetisation", extra='fill="#4b5563"'))
    return _svg("be-dem", "Demonetisation: event, aims and four features", 560, 328, "".join(o))


CHAPTER = {
"slug": "business-environment",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 3,
"title": "Business Environment",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part A · Principles and Functions of Management",
"description": "CBSE Class 12 Business Studies Chapter 3 notes: meaning, features and importance of business environment, its five dimensions, and demonetisation, with diagrams and solved case studies.",
"glance": """
<p>No business works in isolation. Customers, competitors, governments, laws and new technology lie outside its control, yet they affect its results. This chapter explains what these outside forces are, why managers must study them, and how demonetisation changed the surroundings of Indian business.</p>
<ul>
  <li>The <b>seven features</b> of business environment, often tested through a case.</li>
  <li><b>Specific</b> and <b>general</b> forces, with examples.</li>
  <li>The <b>six points of importance</b>.</li>
  <li>The <b>five dimensions</b>: economic, social, technological, political and legal. Identify them by quoting the case.</li>
  <li><b>Demonetisation</b>: concept and four features.</li>
</ul>
""",
"concepts": [
("Meaning of business environment", """
<p><b>Business environment</b> means the sum total of all individuals, institutions and other forces that are <b>outside the control</b> of a business enterprise but may affect its performance.</p>
<p>Two parts of this definition earn the marks: the forces are <b>external</b>, and they <b>can affect performance</b>. A machine breakdown or a quarrel between two managers is internal, so it is not part of the environment.</p>
<p>Some examples of how outside forces act on a firm:</p>
<ul>
  <li>An increase in taxes can make things expensive to buy.</li>
  <li>A technological improvement can make existing products obsolete.</li>
  <li>Political uncertainty can create fear in the minds of investors.</li>
  <li>A change in fashion or taste can shift demand from existing products to new ones.</li>
  <li>More competition can reduce the profit margins of firms.</li>
</ul>
<p>The environment brings <b>opportunities</b> as well as <b>threats</b>. A business cannot control these forces, but it can watch them and respond in time.</p>
"""),
("Features of business environment", """
<ol>
  <li><b>Totality of external forces.</b> It is the sum of everything outside the firm, so it is <b>aggregative</b> in nature.</li>
  <li><b>Specific and general forces.</b> Specific forces affect an individual firm directly. General forces affect all firms, and so may affect an individual firm only indirectly.</li>
  <li><b>Inter-relatedness.</b> The parts are closely linked, and a change in one leads to changes in others. Example: longer life expectancy and greater awareness of health care raised the demand for fat-free cooking oil and health resorts. These new products and services, in turn, changed people's lifestyles.</li>
  <li><b>Dynamic nature.</b> It keeps on changing through new technology, shifts in consumer preferences or the entry of new competitors.</li>
  <li><b>Uncertainty.</b> Future events are hard to predict, especially when changes are very frequent, as in information technology or fashion.</li>
  <li><b>Complexity.</b> It is made up of many related and changing forces. It is easier to understand in parts than in its totality. For example, it is hard to say how much of a change in demand is due to social, economic, political, technological or legal factors.</li>
  <li><b>Relativity.</b> It differs from country to country, and even from region to region. Demand for sarees may be fairly high in India but almost non-existent in France.</li>
</ol>
<p><b>Dynamic, uncertain or complex?</b> If the case says conditions <i>keep changing</i>, write dynamic. If it says the change <i>could not be predicted</i>, write uncertainty. If <i>many factors act together</i> and are hard to separate, write complexity.</p>
"""),
("Specific and general forces", """
<table><tr><th>Basis</th><th>Specific forces</th><th>General forces</th></tr>
<tr><td>Meaning</td><td>Forces that affect an individual enterprise directly and immediately in its day-to-day working</td><td>Forces that have an impact on all business enterprises</td></tr>
<tr><td>Effect on one firm</td><td>Direct</td><td>Often only indirect</td></tr>
<tr><td>Examples</td><td>Investors, customers, competitors, suppliers</td><td>Economic, social, political, legal and technological conditions</td></tr></table>
<p style="margin-top:12px">If a bakery's flour supplier stops deliveries, only that supplier's buyers suffer: a <b>specific</b> force. If inflation raises prices across the country, every business is affected: a <b>general</b> force (Fig. 1).</p>
"""),
("Importance of business environment", """
<p>A business is closely linked with its surroundings. Managers who understand them, and adapt, gain in six ways (Fig. 3).</p>
<ol>
  <li><b>Identifying opportunities and getting the first-mover advantage.</b> Opportunities are positive external trends or changes that help a firm to improve its performance. A firm that spots them early can exploit them before its rivals. Maruti Udyog became the leader in the small-car market because it was the first to recognise the need for small cars, in an environment of rising petrol prices and a large middle-class population.</li>
  <li><b>Identifying threats and early warning signals.</b> Threats are external trends and changes that hinder performance. Suppose an Indian firm learns that a foreign multinational is about to enter the market with new substitutes. This warning gives it time to improve quality, cut production costs and advertise aggressively.</li>
  <li><b>Tapping useful resources.</b> The environment supplies inputs such as finance, machines, raw materials, power, water and labour. In return, the firm supplies goods and services to customers, taxes to the government and a return on investment to investors. Knowing what the environment can offer helps it to get the resources it needs, and to turn them into outputs the environment wants.</li>
  <li><b>Coping with rapid changes.</b> Markets are turbulent, brand loyalty is lower, customers are more demanding, technology changes quickly and competition is global. Managers must understand the environment to develop suitable courses of action.</li>
  <li><b>Assisting in planning and policy formulation.</b> Since the environment holds both opportunities and threats, studying it gives a basis for deciding the future course of action (planning) and guidelines for decision-making (policy). The entry of new rivals, for instance, makes a firm think afresh about how to deal with the situation.</li>
  <li><b>Improving performance.</b> The future of an enterprise is closely bound up with what happens around it. Firms that continuously monitor the environment and adopt suitable practices improve their present performance and also continue to succeed in the market for a longer period.</li>
</ol>
"""),
("Dimensions of business environment", """
<p>The <b>dimensions</b> are the five groups of factors that make up the general environment: economic, social, technological, political and legal (Fig. 2). They matter for decision-making and for improving performance.</p>
"""),
("1. Economic environment", """
<p>It covers factors such as <b>interest rates, inflation rates, changes in the disposable income of people, stock market indices and the value of the rupee</b>.</p>
<ul>
  <li>A fall in long-term interest rates helps construction companies and car makers, because people borrow to buy homes and cars.</li>
  <li>A rise in disposable income, due to growth in GDP, increases demand for products.</li>
  <li>High inflation raises costs such as raw materials, machinery and wages.</li>
</ul>
<p>Its main components include the role of the public and private sectors, rates of growth of GNP and per capita income, rates of saving and investment, volume of imports and exports, balance of payments and foreign exchange reserves, agricultural and industrial production, transport and communication facilities, money supply, public debt, and planned outlay.</p>
"""),
("2. Social environment", """
<p>It includes the social forces: <b>customs and traditions, values, social trends and society's expectations from business</b>.</p>
<ul>
  <li><b>Traditions</b> are social practices that have lasted for decades or even centuries. Diwali, Eid, Christmas and Guru Parv give business opportunities to makers of sweets, greeting cards and clothes.</li>
  <li><b>Values</b> are concepts that a society holds in high esteem, such as individual freedom, social justice, equality of opportunity and national integration.</li>
  <li><b>Social trends</b> bring opportunities and threats. The health-and-fitness trend created demand for organic food, gyms and food supplements, but it harmed businesses seen as unhealthy.</li>
</ul>
<p>Other elements are life expectancy, birth and death rates, population shifts, education and literacy, the presence of women in the workforce, consumption habits, concern with quality of life and the composition of the family.</p>
"""),
("3. Technological environment", """
<p>It includes forces relating to <b>scientific improvements and innovations</b> that provide new ways of producing goods and services, and new methods and techniques of operating a business.</p>
<ul>
  <li>Railways and airlines let passengers book tickets online.</li>
  <li>Retailers link directly with suppliers, who refill their stocks when needed.</li>
  <li>New products replace old ones: transistors replaced vacuum tubes, and diesel and electric engines replaced steam locomotives.</li>
</ul>
<p>So technology is an opportunity for the firm that adopts it, and a threat to the firm that ignores it.</p>
"""),
("4. Political environment", """
<p>It includes political conditions such as <b>general stability and peace</b> in the country, and the specific <b>attitudes that elected government representatives hold towards business</b>.</p>
<p>Stable political conditions make business activity more predictable and build confidence to invest in long-term projects. Instability can shake that confidence. Its elements include the political system, the ideologies of the major parties, the nature of political leadership, the extent of government intervention in business, and the country's relations with foreign countries.</p>
"""),
("5. Legal environment", """
<p>It includes <b>legislation passed by the government, administrative orders, court judgments, and the decisions of commissions and agencies</b> at the central, state or local level. Every firm must obey the law, so managers need to know the rules and regulations that apply to them.</p>
<ul>
  <li>Important laws include the Companies Act 2013, the Competition Act 2002 and the Consumer Protection Act 2019.</li>
  <li>Advertising of alcoholic drinks is prohibited.</li>
  <li>Cigarette packets must carry a statutory health warning.</li>
  <li>The packaging of baby food must inform the buyer that mother's milk is the best.</li>
</ul>
<p>Not knowing the law is no defence: non-compliance can land a firm in legal trouble.</p>
"""),
("How to identify a dimension in a case", """
<p>Ask: <b>where does the change come from?</b></p>
<ul>
  <li>Incomes, interest rates, prices or the rupee: <b>economic</b>.</li>
  <li>People's habits, beliefs, festivals or lifestyles: <b>social</b>.</li>
  <li>A new machine, process or application: <b>technological</b>.</li>
  <li>The stability or attitude of a government, or relations with another country: <b>political</b>.</li>
  <li>An Act, order, ban or court judgment that must be obeyed: <b>legal</b>.</li>
</ul>
<p>One event can touch two dimensions, because they are inter-related. Name each one and <b>quote the words</b> that point to it. The CBSE 2026–27 sample paper gives separate marks for identifying a dimension and for explaining it, so a bare name loses half the marks.</p>
"""),
("Demonetisation: concept", """
<p><b>Demonetisation</b> means withdrawing the status of <b>legal tender</b> from a currency note or coin, so that it can no longer be used as money in the ordinary way.</p>
<p>On <b>8 November 2016</b>, the Government of India announced that the two largest notes, <b>₹500 and ₹1,000</b>, would cease to be legal tender with immediate effect, except for a few specified purposes such as paying utility bills. About <b>86 per cent</b> of the money in circulation became invalid. People had to deposit the notes in banks, and limits were placed on cash withdrawals. In other words, restrictions were placed on the convertibility of domestic money and bank deposits.</p>
<p><b>Aims:</b> to curb corruption, counterfeit notes, the use of high-denomination notes for illegal activities, and especially the accumulation of <b>black money</b>, which is income not declared to the tax authorities.</p>
"""),
("Features of demonetisation", """
<ol>
  <li><b>Tax administration measure.</b> Cash from declared income could readily be deposited and exchanged for new notes. Those with black money had to declare their unaccounted wealth and pay tax at a penalty rate.</li>
  <li><b>Signal against tax evasion.</b> It showed that the government would no longer tolerate or accept tax evasion.</li>
  <li><b>Channelising savings into the formal financial system.</b> Cash lying at home came into banks. Although much of it might be withdrawn later, some could stay in new deposit schemes. Banks would then have more funds to lend, at lower interest rates.</li>
  <li><b>Less-cash or cash-lite economy.</b> More saving through banks and more digital payments make transactions easier to record, which improves tax compliance. This needs mobile phones, point-of-sale machines and internet access.</li>
</ol>
<p><b>Link with this chapter.</b> Demonetisation shows how one outside decision can touch several dimensions: a government decision (political), a change in what is legal tender (legal), a fall in cash in hand (economic), new payment habits (social) and digital payments (technological).</p>
"""),
],
"diagrams": [
("forces", "Business environment: specific forces act directly on the firm, general forces surround all firms.", _layers()),
("dimensions", "The five dimensions of business environment, with their main elements and an example of each.", _dimensions()),
("importance", "Importance of business environment: five gains, which together with regular monitoring improve performance.", _importance()),
("demonetisation", "Demonetisation: the event, its aims and its four features.", _demon()),
],
"formulas": [
("Business environment", "All external forces that may affect a firm", "Customers, laws, technology"),
("Specific forces", "Affect an individual firm directly", "Suppliers, competitors"),
("General forces", "Affect all firms", "Inflation, new laws"),
("Opportunity", "Positive external trend", "Growing middle class"),
("Threat", "External trend that hinders a firm", "New foreign rival"),
("First-mover advantage", "Gain from acting before rivals", "Maruti in small cars"),
("Economic environment", "Interest, inflation, income, rupee", "Loans become cheaper"),
("Social environment", "Customs, values, social trends", "Festival demand"),
("Technological environment", "Scientific improvements, innovations", "Online booking"),
("Political environment", "Stability, peace, attitude to business", "Change of government"),
("Legal environment", "Laws, orders, court judgments", "Companies Act 2013"),
("Legal tender", "Money that must be accepted by law", "Valid currency notes"),
("Demonetisation", "Ending the legal tender status of a currency", "₹500 and ₹1,000, 2016"),
("Black money", "Income not declared to tax authorities", "Unrecorded cash sales"),
],
"worked": [
("Which of the following is a specific force for a toy manufacturer? (a) A rise in the rate of inflation (b) A rival launching a similar toy at a lower price (c) An increase in the literacy rate (d) Political stability in the country (1 mark)", """
<p class="ans"><b>(b) A rival launching a similar toy at a lower price.</b> Competitors affect the individual firm directly. The other three are general forces, which affect all firms.</p>
"""),
("Assertion (A): Business environment is a relative concept. Reason (R): It differs from country to country and even from region to region. Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true. (1 mark)", """
<p class="ans"><b>(a) Both are true, and R explains A.</b> For example, sarees may have high demand in India but almost none in France.</p>
"""),
("Distinguish between the specific and general forces of business environment, with two examples of each. (3 marks)", """
<ol>
<li><b>Meaning.</b> Specific forces affect an individual enterprise directly and immediately in its day-to-day working. General forces have an impact on all business enterprises.</li>
<li><b>Effect on a single firm.</b> The effect of specific forces is direct. The effect of general forces may be only indirect.</li>
<li><b>Examples.</b> Specific: customers and suppliers. General: technological and legal conditions.</li>
</ol>
"""),
("Zoya sells mobile phone covers. She says, “New phone models arrive every few months, so my designs must keep changing. Nobody could have guessed that transparent covers would suddenly become the craze this year. And covers that sell well in Mumbai hardly sell in smaller towns.” Identify the three features of business environment highlighted, quoting the lines. (3 marks)", """
<ol>
<li><b>Dynamic nature:</b> “New phone models arrive every few months, so my designs must keep changing.” The environment keeps on changing with technology and consumer preferences.</li>
<li><b>Uncertainty:</b> “Nobody could have guessed that transparent covers would suddenly become the craze.” Future happenings are difficult to predict, especially in fashion.</li>
<li><b>Relativity:</b> “covers that sell well in Mumbai hardly sell in smaller towns.” The environment differs from region to region.</li>
</ol>
"""),
("Harit Motors makes electric scooters. Banks have lowered the interest rate on vehicle loans. Young buyers increasingly take pride in an eco-friendly lifestyle. A research laboratory has developed a battery that charges in half the time. A new government rule requires every battery to pass a safety test before sale. Identify and explain the dimensions of business environment involved. (4 marks)", """
<ol>
<li><b>Economic:</b> “Banks have lowered the interest rate on vehicle loans.” Interest rates, inflation and income are economic factors. Cheaper loans can raise demand for scooters.</li>
<li><b>Social:</b> “Young buyers increasingly take pride in an eco-friendly lifestyle.” This covers customs, values and social trends, and the trend favours electric vehicles.</li>
<li><b>Technological:</b> “developed a battery that charges in half the time.” This covers scientific improvements and innovations, which can improve the product.</li>
<li><b>Legal:</b> “A new government rule requires every battery to pass a safety test.” This covers laws and orders that a firm must obey.</li>
</ol>
"""),
("Swad Snacks regularly studies market trends. It noticed early that families wanted millet-based snacks and launched them before any rival. When it learnt that a large foreign company was planning to enter the market, it improved its quality and reduced its costs in advance. It also used its studies to decide its plans for the next three years. (a) State any three points of importance of business environment shown here, quoting the lines. (b) State one more point not shown in the case. (3 + 1 = 4 marks)", """
<p><b>(a)</b></p>
<ol>
<li><b>Identifying opportunities and getting the first-mover advantage:</b> “noticed early that families wanted millet-based snacks and launched them before any rival.”</li>
<li><b>Identifying threats and early warning signals:</b> “learnt that a large foreign company was planning to enter the market, it improved its quality and reduced its costs in advance.”</li>
<li><b>Assisting in planning and policy formulation:</b> “used its studies to decide its plans for the next three years.”</li>
</ol>
<p><b>(b) Tapping useful resources.</b> A firm that knows its environment can obtain the finance, raw materials and labour it needs, and can turn them into the outputs that customers want.</p>
"""),
("What is meant by demonetisation? Explain its four features. (2 + 4 = 6 marks)", """
<p><b>Meaning.</b> Demonetisation is the withdrawal of the legal tender status of a currency. On 8 November 2016, the Government of India announced that ₹500 and ₹1,000 notes would cease to be legal tender, except for a few specified purposes. It aimed to curb corruption, counterfeiting, illegal use of high-value notes and black money.</p>
<p><b>Features</b></p>
<ol>
<li><b>Tax administration measure.</b> Cash from declared income could be deposited and exchanged for new notes. Holders of black money had to declare it and pay tax at a penalty rate.</li>
<li><b>Tax evasion not tolerated.</b> It signalled that the government would no longer accept tax evasion.</li>
<li><b>Savings channelised into the formal financial system.</b> Cash came into bank deposits, which gave banks more funds to lend at lower interest rates.</li>
<li><b>Less-cash or cash-lite economy.</b> It encouraged digital transactions, which leave a record and so improve tax compliance.</li>
</ol>
"""),
("“A business must look beyond its own four walls.” In the light of this statement, state the meaning of business environment and explain its five dimensions with one example of each. (1 + 5 = 6 marks)", """
<p><b>Meaning.</b> Business environment is the sum total of all individuals, institutions and other forces that are outside the control of a business but may affect its performance.</p>
<ol>
<li><b>Economic.</b> Interest rates, inflation, disposable income, stock market indices and the value of the rupee. <i>Example:</i> a fall in long-term interest rates increases demand for homes bought on loans.</li>
<li><b>Social.</b> Customs, traditions, values and social trends. <i>Example:</i> festivals raise the sales of sweets and clothes.</li>
<li><b>Technological.</b> Scientific improvements and innovations that bring new products and methods. <i>Example:</i> airlines sell tickets online.</li>
<li><b>Political.</b> Stability and peace, and the attitude of elected representatives towards business. <i>Example:</i> a stable government builds confidence to invest in long-term projects.</li>
<li><b>Legal.</b> Laws, administrative orders, court judgments and decisions of commissions. <i>Example:</i> cigarette packets must carry a statutory warning.</li>
</ol>
<p class="ans"><b>Conclusion:</b> these forces lie outside the firm, but they affect its results, so managers must study them continuously.</p>
"""),
],
"mistakes": [
("Including internal factors", "“A machine breakdown in our factory is part of the business environment.”", "Only forces outside the control of the enterprise belong to its environment."),
("Mixing up specific and general forces", "“Inflation is a specific force because it affects my firm.”", "Inflation affects all firms, so it is a general force. Customers, suppliers, investors and competitors are specific forces."),
("Treating dynamic and uncertain as the same", "“The environment is dynamic because the future cannot be predicted.”", "Dynamic means it keeps changing. Uncertainty means future changes are hard to predict."),
("Confusing political with legal", "“The ban on alcohol advertising is a political factor.”", "A rule or Act that must be obeyed is legal. Stability and the attitude of the government are political."),
("Listing features when importance is asked", "“Importance: it is dynamic, complex and relative.”", "Importance is what a firm gains: opportunities, warnings, resources, coping with change, planning and performance."),
("Giving the wrong notes in demonetisation", "“₹500 and ₹2,000 notes were demonetised in 2016.”", "₹500 and ₹1,000 notes ceased to be legal tender. New ₹500 and ₹2,000 notes were then issued."),
("Naming a dimension without quoting the case", "“The dimension is social.” (and nothing more)", "Name it, quote the line that shows it, then explain it in one sentence."),
],
"revision": [
"Business environment: all individuals, institutions and forces outside a firm's control that may affect its performance.",
"Seven features: totality, specific and general forces, inter-relatedness, dynamic, uncertainty, complexity, relativity.",
"Specific forces: investors, customers, competitors, suppliers. They act directly on the firm.",
"General forces: economic, social, technological, political, legal. They affect all firms.",
"Dynamic = keeps changing. Uncertain = hard to predict. Relative = differs by place.",
"Six points of importance: opportunities, threats, resources, rapid changes, planning and policy, performance.",
"Opportunity + early action = first-mover advantage (Maruti in small cars).",
"Threat + early action = use of a warning signal (improve quality, cut costs, advertise).",
"Economic: interest rates, inflation, disposable income, stock market indices, value of the rupee.",
"Social: customs, values, trends, literacy, life expectancy, lifestyles.",
"Technological: scientific improvements and innovations. Political: stability and attitude to business.",
"Legal: Acts, administrative orders, court judgments, decisions of commissions.",
"Demonetisation: 8 November 2016, ₹500 and ₹1,000 notes, about 86% of the money in circulation.",
"Aims: to curb corruption, counterfeiting, illegal use of high-value notes and black money.",
"Four features: tax administration measure, no tolerance of tax evasion, savings into the formal system, cash-lite economy.",
"In a case: name the point, quote the line, explain it.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
