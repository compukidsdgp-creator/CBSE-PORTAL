"""Class 12 Business Studies (054) — Chapter 12: Consumer Protection (NCERT, CBSE 2026–27 syllabus, Part B)."""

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


def _arr(tid, d):
    return f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.8" marker-end="url(#{tid}-a)"/>'


def _txt(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>'


def _consumer():
    t = "t-cn"
    out = (_box(12, 8, 290, 62, BLUE, ["Was there a consideration?", "paid, promised, partly paid,", "or deferred payment"])
           + _box(12, 116, 290, 62, BLUE, ["Commercial purpose?", "or bought for resale?"])
           + _box(12, 224, 290, 62, GREEN, ["CONSUMER", "the buyer, and any user who has", "the buyer's approval"])
           + _box(358, 8, 114, 62, RED, ["Not a", "consumer"]) + _box(358, 116, 114, 62, RED, ["Not a", "consumer"])
           + _arr(t, "M157 70 V113") + _arr(t, "M157 178 V221") + _arr(t, "M302 39 H355") + _arr(t, "M302 147 H355")
           + _txt(168, 97, "Yes", "start", B) + _txt(168, 205, "No", "start", B)
           + _txt(328, 31, "No", extra=B) + _txt(328, 139, "Yes", extra=B))
    return _svg(t, "Decision chart to test whether a person is a consumer under the Consumer Protection Act, 2019", 294, out)


RIGHTS = [("1. Right to safety", "no hazardous goods or", "services"),
          ("2. Right to be informed", "ingredients, price, quantity,", "dates, directions for use"),
          ("3. Right to be assured", "(right to choose) variety at", "competitive prices"),
          ("4. Right to be heard", "complaint is listened to;", "grievance cells"),
          ("5. Right to seek redressal", "replacement, removal of", "defect, compensation"),
          ("6. Consumer education", "know your rights and", "reliefs all through life")]


def _rights():
    t = "t-rt"
    out = _box(110, 8, 260, 40, GOLD, ["Six rights of a consumer"]) + '<path d="M240 48 V288" stroke="#374151" stroke-width="1.8"/>'
    for i, r in enumerate(RIGHTS):
        x, y = (0 if i % 2 == 0 else 1), 66 + 84 * (i // 2)
        bx = 4 if x == 0 else 252
        out += _box(bx, y, 224, 72, BLUE if i % 2 == 0 else GREEN, list(r))
        out += f'<path d="M240 {y + 36} H{228 if x == 0 else 252}" stroke="#374151" stroke-width="1.8"/>'
    out = out.replace('M240 48 V288', f'M240 48 V{66 + 84 * 2 + 36}')
    return _svg(t, "Chart of the six consumer rights under the Consumer Protection Act, 2019", 314, out)


def _ladder():
    t = "t-ld"
    rows = [(GOLD, ["Supreme Court of India"], 40, "within 30 days"),
            (RED, ["National Commission", "above ₹10 crore", "since Dec 2021: above ₹2 crore"], 70, "within 30 days"),
            (BLUE, ["State Commission", "above ₹1 crore, up to ₹10 crore", "since Dec 2021: above ₹50 lakh, up to ₹2 crore"], 70, "within 45 days"),
            (GREEN, ["District Commission", "up to ₹1 crore", "since Dec 2021: up to ₹50 lakh"], 70, None)]
    out, y = "", 8
    for col, lines, h, lab in rows:
        out += _box(60, y, 360, h, col, lines)
        if lab:
            out += _arr(t, f"M240 {y + h + 46} V{y + h + 3}") + _txt(252, y + h + 29, "appeal " + lab, "start", B)
        y += h + 46
    return _svg(t, "Three-tier redressal machinery with money limits and the time allowed for appeal", y - 38, out)


def _flow():
    t = "t-fl"
    out = (_box(8, 8, 290, 44, BLUE, ["Written complaint is filed"])
           + _box(8, 84, 290, 44, BLUE, ["Commission admits the complaint"])
           + _box(8, 160, 290, 44, GOLD, ["Is a settlement possible?"])
           + _box(8, 246, 290, 66, BLUE, ["Commission examines the proof", "Goods: sample tested in a laboratory", "Services: evidence and records"])
           + _box(8, 344, 290, 48, GREEN, ["Order is passed", "relief granted if the case is proved"])
           + _box(352, 151, 120, 62, GOLD, ["Mediation", "both agree", "in writing"])
           + _box(352, 76, 120, 44, GREEN, ["Settled", "dispute ends"])
           + _box(352, 337, 120, 62, RED, ["Appeal", "to the next", "higher level"])
           + _arr(t, "M153 52 V81") + _arr(t, "M153 128 V157") + _arr(t, "M153 204 V243") + _arr(t, "M153 312 V341")
           + _arr(t, "M298 182 H349") + _arr(t, "M412 151 V123") + _arr(t, "M412 213 V279 H301")
           + _arr(t, "M298 368 H349")
           + _txt(323, 174, "Yes", extra=B) + _txt(163, 230, "No", "start", B) + _txt(404, 240, "fails", "end", B)
           + _txt(153, 416, "If nobody appeals, the order is final.", extra=B))
    return _svg(t, "Flowchart of how a consumer complaint moves from filing to order and appeal", 426, out)


CHAPTER = {
"slug": "consumer-protection",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 12,
"title": "Consumer Protection",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part B · Unit 12 · Business Finance and Marketing (Units 11–12 together: 15 marks)",
"description": "CBSE Class 12 Business Studies Chapter 12 notes: Consumer Protection Act 2019, who is a consumer, six rights, responsibilities, who can file a complaint, three-tier redressal, remedies and NGOs, with charts and model answers.",
"glance": """
<p><b>Consumer protection</b> means safeguarding buyers from unfair treatment by sellers and giving them a remedy when things go wrong. This chapter explains why protection is needed, who counts as a consumer under the <b>Consumer Protection Act, 2019</b>, the rights and responsibilities of a consumer, and how a complaint is filed and settled. Most questions are short cases: find the clue, name the right, responsibility or commission, then explain it.</p>
<ul>
  <li>Importance of consumer protection for consumers and for business.</li>
  <li>The six rights, identified from a case.</li>
  <li>Responsibilities of a consumer.</li>
  <li>Three-tier redressal machinery: money limits and appeals.</li>
  <li>Remedies available, and the role of consumer organisations and NGOs.</li>
</ul>
""",
"concepts": [
("Concept of consumer protection", """
<p>The old rule of the market was <b>caveat emptor</b>, “let the buyer beware”. With competition and new laws, the rule has shifted to <b>caveat venditor</b>, “let the seller beware”. The consumer is called the king of a free market, yet a single buyer is still weak against a large firm.</p>
<p>Consumer protection covers protection from <b>malpractices</b> such as:</p>
<ul>
  <li>adulterated, sub-standard, defective, duplicate or spurious (fake) goods;</li>
  <li>faulty weights and measures, so that the buyer gets less than he or she pays for;</li>
  <li>hoarding and black marketing, which create scarcity and raise prices;</li>
  <li>charging more than the <b>maximum retail price (MRP)</b>;</li>
  <li>misleading advertisements, and services below the agreed quality.</li>
</ul>
<p>It also includes <b>educating</b> consumers about their rights and helping them to get their grievances settled.</p>
"""),
("Importance from the consumers' point of view", """
<ol>
  <li><b>Consumers' ignorance.</b> Many consumers do not know their rights or the reliefs open to them. They have to be educated.</li>
  <li><b>Unorganised consumers.</b> Consumers are scattered, and consumer organisations are not yet strong enough everywhere. Till then, the law must protect them.</li>
  <li><b>Widespread exploitation.</b> Unsafe products, adulteration, false advertisements, hoarding and black marketing are common. Consumers need protection against them.</li>
</ol>
"""),
("Importance from the point of view of business", """
<ol>
  <li><b>Long-term interest of business.</b> Satisfied customers buy again and bring new customers. In a competitive market, profit in the long run comes from customer satisfaction.</li>
  <li><b>Business uses society's resources.</b> It must therefore supply goods and services that are in the public interest and keep the public's confidence.</li>
  <li><b>Social responsibility.</b> A business has duties to many interest groups. Consumers are one of the most important, because firms earn by selling to them.</li>
  <li><b>Moral justification.</b> It is the moral duty of a firm to avoid unfair practices such as defective or unsafe products, adulteration and false advertising.</li>
  <li><b>Government intervention.</b> A firm that exploits consumers invites government action, which damages its image. It is wiser to follow good practices voluntarily.</li>
</ol>
"""),
("The Consumer Protection Act, 2019, and who is a consumer", """
<p>The <b>Consumer Protection Act, 2019</b> replaced the Act of 1986. It aims to protect and promote consumers' interests through <b>speedy and inexpensive redressal</b> of grievances.</p>
<p><b>Scope:</b> it extends to the whole of India. It applies to all kinds of business: manufacturers and traders, goods and services, large and small firms, and <b>e-commerce</b> firms.</p>
<p><b>A consumer is a person who:</b></p>
<ul>
  <li>buys goods, or hires or avails a service, for a <b>consideration</b>. This may be paid, promised, partly paid and partly promised, or under a scheme of deferred payment; or</li>
  <li><b>uses the goods, or benefits from the service, with the approval of the buyer</b>.</li>
</ul>
<p>The definition covers <b>offline and online</b> transactions, teleshopping, direct selling and multi-level marketing.</p>
<p><b>Not a consumer:</b> a person who obtains goods for <b>resale</b>, or goods or services for a <b>commercial purpose</b>. The Act makes one exception. Goods used by a person only to earn a livelihood through <b>self-employment</b> are not treated as bought for a commercial purpose. So a tailor who buys one sewing machine for his own work is a consumer.</p>
"""),
("Terms used in the Act", """
<ul>
  <li><b>Defect:</b> a fault, imperfection or shortcoming in the quality, quantity, potency, purity or standard of <b>goods</b>.</li>
  <li><b>Deficiency:</b> a fault or shortcoming in the quality or manner of performance of a <b>service</b>. It includes negligence and holding back relevant information.</li>
  <li><b>Unfair trade practice:</b> promoting sales by a deceptive method, such as falsely stating the quality, quantity or standard of goods or services.</li>
  <li><b>Restrictive trade practice:</b> manipulating price or supply so that an unjustified cost falls on the consumer.</li>
  <li><b>Spurious goods:</b> goods falsely claimed to be genuine.</li>
  <li><b>Product liability:</b> the responsibility of a manufacturer, seller or service provider to compensate a consumer for harm caused by a defective product or a deficient service.</li>
</ul>
"""),
("Rights of a consumer", """
<p>Six rights are to be learnt. The examples show the clue to look for in a case.</p>
<ol>
  <li><b>Right to safety.</b> Protection against goods and services that are <b>hazardous to life, health and property</b>. Example: a sub-standard electrical appliance may cause injury, so buy one with the ISI mark.</li>
  <li><b>Right to be informed.</b> Complete information about the product: ingredients, date of manufacture, price, quantity and directions for use. The law therefore requires these details on the <b>package and label</b>.</li>
  <li><b>Right to be assured (right to choose).</b> Access to a <b>variety of products at competitive prices</b>. Sellers should offer a range in quality, brand, price and size, and should not force a choice.</li>
  <li><b>Right to be heard.</b> The right to <b>complain</b> when dissatisfied and to have the complaint considered. Firms set up customer service and grievance cells for this.</li>
  <li><b>Right to seek redressal.</b> The right to <b>get relief</b> against a defective product, deficient service, unfair or restrictive trade practice or exploitation: replacement, removal of defect or compensation.</li>
  <li><b>Right to consumer education.</b> The right to <b>acquire knowledge</b> and be a well-informed consumer throughout life, aware of rights and reliefs. Many NGOs and some firms help with this.</li>
</ol>
<p><b>Name to write:</b> the latest NCERT text uses “Right to be assured”; its summary and older books say “Right to choose”. Write “Right to be assured (Right to choose)”.</p>
"""),
("Responsibilities of a consumer", """
<p>Rights work only when consumers also act responsibly. A consumer should:</p>
<ol>
  <li><b>be aware</b> of the goods and services available, so as to choose wisely;</li>
  <li>buy only <b>standardised goods</b> that carry a quality mark;</li>
  <li>learn the <b>risks</b> of a product, follow the manufacturer's instructions and use it safely;</li>
  <li><b>read labels</b> for price, net weight, and manufacturing and expiry dates;</li>
  <li><b>assert</b> himself or herself to get a fair deal;</li>
  <li><b>be honest</b>: choose only legal goods and services, and discourage black marketing and hoarding;</li>
  <li>ask for a <b>cash memo</b>, which is the proof of purchase;</li>
  <li><b>file a complaint</b> in an appropriate consumer commission for a shortcoming, even when the amount is small;</li>
  <li><b>form consumer societies</b> that educate and protect consumers;</li>
  <li><b>respect the environment</b> by avoiding waste, littering and pollution.</li>
</ol>
<table>
<tr><th>Quality mark</th><th>Found on</th></tr>
<tr><td><b>ISI</b></td><td>Electrical goods and many other industrial products</td></tr>
<tr><td><b>FPO</b></td><td>Processed fruit and food products (NCERT). Food packets now carry the FSSAI logo and licence number</td></tr>
<tr><td><b>Hallmark</b></td><td>Gold and silver jewellery</td></tr>
<tr><td><b>Agmark</b></td><td>Agricultural products</td></tr>
<tr><td><b>Eco-mark</b></td><td>Environment-friendly products</td></tr>
</table>
"""),
("Ways and means of consumer protection", """
<ol>
  <li><b>Self-regulation by business.</b> Responsible firms follow ethical standards and set up customer service and grievance cells.</li>
  <li><b>Business associations.</b> Bodies such as <b>FICCI</b> and <b>CII</b> lay down codes of conduct for their members in dealing with customers.</li>
  <li><b>Consumer awareness.</b> An informed consumer can raise a voice against exploitation. The Department of Consumer Affairs runs the campaign <b>“Jago Grahak Jago”</b>.</li>
  <li><b>Consumer organisations.</b> They educate consumers and can force firms to give up malpractices.</li>
  <li><b>Government.</b> It protects consumers through laws, a national consumer helpline (1800-11-4000; short code 1915) and the redressal machinery.</li>
</ol>
<p>The Act of 2019 is the most important of these laws. Others include the Indian Contract Act, 1872; the Sale of Goods Act, 1930; the Agricultural Produce (Grading and Marking) Act, 1937; the Essential Commodities Act, 1955; the Trade Marks Act, 1999; and the Competition Act, 2002.</p>
<p>NCERT also lists three older laws that have since been replaced: the Prevention of Food Adulteration Act, 1954 (now the Food Safety and Standards Act, 2006), the Standards of Weights and Measures Act, 1976 (now the Legal Metrology Act, 2009) and the Bureau of Indian Standards Act, 1986 (now the Act of 2016).</p>
<p>The Act also provides for a <b>Central Consumer Protection Authority (CCPA)</b>. It <b>regulates</b> violations of consumer rights, unfair trade practices, and false or misleading advertisements. The CBSE 2026–27 sample paper asked about this body in a case on “dark patterns”, which are website designs that trick shoppers.</p>
"""),
("Who can file a complaint, and against what", """
<p>A <b>complaint</b> is a written allegation made to obtain relief. It can be filed by:</p>
<ul>
  <li>a <b>consumer</b>, or <b>one or more consumers</b> on behalf of many who have the same interest;</li>
  <li>a <b>registered voluntary consumer association</b>;</li>
  <li>the <b>Central Government or a State Government</b>;</li>
  <li>the <b>Central Authority</b> (CCPA);</li>
  <li>the <b>legal heir or representative</b> of a consumer who has died;</li>
  <li>the <b>parent or legal guardian</b> of a consumer who is a minor.</li>
</ul>
<p><b>Against whom:</b> a manufacturer, trader, seller or service provider, including an online seller.</p>
<p><b>Against what:</b> defective goods, deficient services, an unfair or restrictive trade practice, overcharging, and goods or services that are hazardous to life and safety.</p>
<p>The Act lets a consumer file where he or she <b>lives or works</b>. Normally the complaint must be filed within <b>two years</b> of the cause of action.</p>
"""),
("Redressal machinery: the three tiers", """
<p>Jurisdiction depends on the <b>value of goods or services paid as consideration</b>. It does not depend on the compensation claimed.</p>
<table>
<tr><th>Point</th><th>District Commission</th><th>State Commission</th><th>National Commission</th></tr>
<tr><td><b>Set up by</b></td><td>State Government</td><td>State Government</td><td>Central Government</td></tr>
<tr><td><b>Limit in the Act and NCERT</b></td><td>Up to ₹1 crore</td><td>Above ₹1 crore, up to ₹10 crore</td><td>Above ₹10 crore</td></tr>
<tr><td><b>Limit since December 2021</b></td><td>Up to ₹50 lakh</td><td>Above ₹50 lakh, up to ₹2 crore</td><td>Above ₹2 crore</td></tr>
<tr><td><b>Appeal goes to</b></td><td>State Commission, within <b>45 days</b></td><td>National Commission, within <b>30 days</b></td><td>Supreme Court, within <b>30 days</b></td></tr>
</table>
<p><b>Which limits should you write?</b> NCERT prints the limits in the Act of 2019. The Central Government lowered them through rules notified in December 2021. In an answer, give the NCERT limits and add one line on the revision.</p>
<p><b>How a complaint is settled</b></p>
<ul>
  <li><b>Mediation.</b> At the first hearing or later, if a settlement seems possible, the commission may ask the parties to agree in writing, within five days, to mediation. If it fails, the case goes on.</li>
  <li><b>Goods:</b> if the defect needs testing, a sealed sample is sent to a <b>laboratory</b>.</li>
  <li><b>Services:</b> the commission decides on evidence and can call for the service provider's records.</li>
  <li><b>Time:</b> the Act aims at a decision within <b>three months</b> of the opposite party receiving notice, or <b>five months</b> if goods have to be tested.</li>
  <li><b>Finality:</b> an order against which no one appeals is <b>final</b>.</li>
</ul>
<p>The Supreme Court hears appeals only against orders the National Commission passed in cases that were <b>first filed before it</b>.</p>
"""),
("Remedies available to a consumer", """
<p>If the commission is satisfied that the complaint is genuine, it can order the opposite party to:</p>
<ol>
  <li><b>remove the defect</b> in goods or the deficiency in service;</li>
  <li><b>replace</b> the defective product with a new one, free from defect;</li>
  <li><b>refund</b> the price paid for the product or the charges paid for the service;</li>
  <li>pay reasonable <b>compensation</b> for loss or injury due to its negligence;</li>
  <li>pay <b>punitive damages</b> in appropriate circumstances;</li>
  <li><b>discontinue</b> the unfair or restrictive trade practice and not repeat it;</li>
  <li><b>not offer</b> hazardous goods for sale;</li>
  <li><b>withdraw</b> hazardous goods from sale;</li>
  <li><b>stop manufacturing</b> hazardous goods and stop offering hazardous services;</li>
  <li>pay compensation in a <b>product liability</b> action.</li>
</ol>
<p>The Act also allows orders for <b>corrective advertisements</b> and for <b>adequate costs</b> to be paid to the consumer.</p>
"""),
("Role of consumer organisations and NGOs", """
<p><b>Non-governmental organisations (NGOs)</b> are non-profit bodies that aim at the welfare of people. They have a constitution of their own and are free from government interference. In consumer protection they:</p>
<ol>
  <li><b>educate</b> the public about consumer rights through training programmes, seminars and workshops;</li>
  <li><b>publish</b> periodicals on consumer problems, legal reporting and the reliefs available;</li>
  <li>carry out <b>comparative testing</b> of competing brands in accredited laboratories and publish the results;</li>
  <li><b>encourage</b> consumers to protest against unscrupulous, exploitative and unfair practices;</li>
  <li>give <b>legal assistance</b>, such as aid and legal advice;</li>
  <li><b>file complaints</b> in consumer commissions on behalf of consumers;</li>
  <li><b>take the initiative</b> in filing cases in the interest of the general public, not for one individual.</li>
</ol>
<p><b>Examples:</b> Consumer Unity and Trust Society (CUTS), Jaipur; VOICE, Delhi; Consumer Education and Research Centre (CERC), Ahmedabad.</p>
"""),
],
"diagrams": [
("who-is-a-consumer", "Test for a consumer. Goods used only to earn a livelihood by self-employment are not counted as a commercial purpose.", _consumer()),
("six-rights", "The six rights of a consumer, with the clue for each.", _rights()),
("three-tier-redressal", "Three-tier redressal machinery. The first limit in each box is the one in the Act and NCERT; the second is the revised limit.", _ladder()),
("complaint-flow", "How a complaint moves through a consumer commission.", _flow()),
],
"formulas": [
("Caveat emptor", "let the buyer beware", "the old rule of the market"),
("Caveat venditor", "let the seller beware", "the present approach"),
("Consumer", "buys goods or avails services for a consideration", "also a user with the buyer's approval"),
("Defect", "shortcoming in goods", "a fan that stops working"),
("Deficiency", "shortcoming in a service", "a late or careless repair"),
("Unfair trade practice", "deceptive method of promoting sales", "a false claim of quality"),
("Restrictive trade practice", "manipulating price or supply", "holding back stock to raise the price"),
("Product liability", "duty to compensate for harm by a product", "injury from a faulty cooker"),
("District Commission", "consideration up to ₹1 crore", "revised: up to ₹50 lakh"),
("State Commission", "above ₹1 crore, up to ₹10 crore", "revised: above ₹50 lakh, up to ₹2 crore"),
("National Commission", "above ₹10 crore", "revised: above ₹2 crore"),
("CCPA", "Central Consumer Protection Authority", "acts on misleading advertisements"),
("Mediation", "settlement with the help of a neutral person", "needs written consent of both parties"),
],
"worked": [
("Anita gave her father a mobile phone that she had bought. It stopped working within a week. Can her father file a complaint under the Consumer Protection Act, 2019? Give a reason. (1 mark)", """
<p class="ans"><b>Yes.</b> A person who uses goods <b>with the approval of the buyer</b> is also a consumer, so her father can file the complaint.</p>
"""),
("A shopping website adds a paid membership to the basket without the buyer's clear consent. Name the authority set up under the Act of 2019 to regulate such unfair trade practices. (1 mark)", """
<p class="ans">The <b>Central Consumer Protection Authority (CCPA)</b>.</p>
"""),
("It is proposed that every restaurant should state on its menu the kind of oil used in each dish. Name and explain the consumer right this supports. State one responsibility of the customer linked to it. (3 marks)", """
<p><b>Right:</b> Right to be informed.</p>
<p><b>Explanation:</b> a consumer has the right to complete information about the product he or she intends to buy, such as its ingredients, date of manufacture, price, quantity and directions for use. The type of oil is information about ingredients. With it, the customer can make a proper choice.</p>
<p class="ans"><b>Responsibility:</b> to read the menu or label carefully before buying.</p>
"""),
("State, with reasons, which commission should hear each case under the limits given in the Act of 2019: (a) Rohan paid ₹45 lakh for a flat and claims ₹1.2 crore in all. (b) Meera paid ₹1.6 crore for a house with serious defects. (c) A family paid ₹12 crore for a villa that was never handed over. (3 marks)", """
<p>Jurisdiction depends on the <b>value paid as consideration</b>, not on the amount claimed.</p>
<table>
<tr><th>Case</th><th>Consideration paid</th><th>Commission</th></tr>
<tr><td>(a)</td><td>₹45 lakh, which is not more than ₹1 crore. The claim of ₹1.2 crore is ignored</td><td><b>District Commission</b></td></tr>
<tr><td>(b)</td><td>₹1.6 crore, which is above ₹1 crore but not above ₹10 crore</td><td><b>State Commission</b></td></tr>
<tr><td>(c)</td><td>₹12 crore, which is above ₹10 crore</td><td><b>National Commission</b></td></tr>
</table>
<p class="ans">Under the limits revised in December 2021 (₹50 lakh and ₹2 crore), the answers remain the same.</p>
"""),
("Kabir bought a room heater that carried no quality mark and did not ask for a bill. It gave him an electric shock on the first day. He complained to the shopkeeper, who refused to listen. (a) Identify two consumer rights that were denied to Kabir. (b) State two responsibilities that he did not fulfil. (4 marks)", """
<p><b>(a) Rights denied</b></p>
<ul>
<li><b>Right to safety:</b> a consumer must be protected against goods that are hazardous to life, health and property. The heater gave an electric shock.</li>
<li><b>Right to be heard:</b> a dissatisfied consumer has the right to complain and to have the complaint considered. The shopkeeper refused to listen.</li>
</ul>
<p><b>(b) Responsibilities not fulfilled</b></p>
<ul>
<li>He should have bought only <b>standardised goods</b>. The ISI mark on electrical goods gives an assurance of quality.</li>
<li>He should have asked for a <b>cash memo</b>, which is the proof of purchase needed for a complaint.</li>
</ul>
<p class="ans">Give the right or responsibility first, then the line of the case that proves it.</p>
"""),
("“Consumer protection is good for business too.” Explain any four points in support of this statement. (4 marks)", """
<ol>
<li><b>Long-term interest:</b> satisfied customers buy again and recommend the firm to others, so profits last.</li>
<li><b>Use of society's resources:</b> business runs on resources that belong to society. It must supply goods that serve the public interest.</li>
<li><b>Social responsibility:</b> consumers are an important interest group, and a firm earns by selling to them. Their interests must be looked after.</li>
<li><b>Government intervention:</b> exploitation invites government action and spoils the firm's image. Voluntary good practice avoids this.</li>
</ol>
<p class="ans">Moral justification is the fifth point. Write any four, each with a heading and one line of explanation.</p>
"""),
("Dev's complaint about a washing machine was rejected by the District Commission on 1 March. (a) Where can he appeal, and by which date? (b) If he loses there too, what is the next step? (c) Name any four reliefs he may get if his complaint is accepted. (6 marks)", """
<p><b>(a)</b> He can appeal to the <b>State Commission within 45 days</b> of the order. Counting 45 days after 1 March gives 30 days up to 31 March and 15 more in April, so the last date is <b>15 April</b>.</p>
<p><b>(b)</b> He can appeal to the <b>National Commission within 30 days</b> of the State Commission's order. If he does not appeal, that order becomes final.</p>
<p><b>(c)</b> Any four reliefs:</p>
<ul>
<li>removal of the defect in the machine;</li>
<li>replacement with a new machine, free from defect;</li>
<li>refund of the price paid;</li>
<li>reasonable compensation for loss or injury suffered due to the negligence of the opposite party.</li>
</ul>
<p class="ans">Marks: (a) 1 + 1, (b) 2, (c) ½ × 4 = 2. Total 6.</p>
"""),
("Explain any six functions of consumer organisations and NGOs in protecting the interests of consumers. (6 marks)", """
<ol>
<li><b>Educating the public</b> about consumer rights through training programmes, seminars and workshops.</li>
<li><b>Publishing periodicals</b> that give knowledge about consumer problems, legal reporting and reliefs available.</li>
<li><b>Comparative testing</b> of competing brands in accredited laboratories, and publishing the results for the benefit of consumers.</li>
<li><b>Encouraging consumers to protest</b> strongly against unscrupulous, exploitative and unfair trade practices of sellers.</li>
<li><b>Providing legal assistance</b> in the form of aid and legal advice.</li>
<li><b>Filing complaints</b> in the appropriate consumer commissions on behalf of consumers.</li>
</ol>
<p class="ans">Example to add: CUTS, Jaipur. A seventh point is filing cases in the interest of the general public, not of one individual.</p>
"""),
],
"mistakes": [
("Using the Act of 1986", "Complaints are filed under the Consumer Protection Act, 1986, in the District Forum up to ₹20 lakh.", "Use the Act of 2019: District Commission, up to ₹1 crore in NCERT (₹50 lakh since December 2021)."),
("Adding the compensation claimed", "Paid ₹45 lakh, claims ₹1.2 crore, so the State Commission.", "Only the consideration paid counts. ₹45 lakh goes to the District Commission."),
("Same time limit for every appeal", "All appeals are to be filed within 30 days.", "District to State: 45 days. State to National, and National to Supreme Court: 30 days."),
("Right to be heard and right to seek redressal", "He complained at the shop, so he used the right to seek redressal.", "Complaining is the right to be heard. Getting relief, such as a refund, is the right to seek redressal."),
("Only the buyer is a consumer", "The user did not pay, so the user cannot complain.", "A user who has the buyer's approval is also a consumer."),
("Resale buyer called a consumer", "A shopkeeper who buys 50 fans to sell is a consumer.", "Goods bought for resale or a commercial purpose are excluded."),
("CCPA treated as a commission", "The consumer appeals to the CCPA against the District Commission.", "The CCPA regulates unfair practices and false advertisements. Appeals go to the State Commission."),
],
"revision": [
"Caveat emptor: let the buyer beware. Caveat venditor: let the seller beware.",
"Importance for consumers: ignorance, unorganised, widespread exploitation.",
"Importance for business: long-term interest, society's resources, social responsibility, moral duty, government intervention.",
"The Act of 2019 replaced the Act of 1986 and covers e-commerce.",
"Consumer: buys for a consideration, or uses with the buyer's approval. Resale and commercial purpose are excluded.",
"Six rights: safety, informed, assured (choose), heard, seek redressal, consumer education.",
"Defect is in goods; deficiency is in a service.",
"Marks: ISI electrical, FPO food, Hallmark jewellery, Agmark agricultural, Eco-mark environment-friendly.",
"Cash memo is the proof of purchase.",
"District Commission: up to ₹1 crore. State: above ₹1 crore to ₹10 crore. National: above ₹10 crore.",
"Revised in December 2021: up to ₹50 lakh; above ₹50 lakh to ₹2 crore; above ₹2 crore.",
"Appeals: 45 days to the State Commission; 30 days to the National Commission; 30 days to the Supreme Court.",
"The value paid as consideration decides the commission, not the compensation claimed.",
"Reliefs: remove defect, replace, refund, compensate, punitive damages, stop unfair practice, withdraw hazardous goods.",
"CCPA regulates violations of rights, unfair trade practices and misleading advertisements.",
"NGOs: educate, publish, test, encourage protest, legal aid, file complaints, public-interest cases.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
