"""Class 12 Business Studies (054) — Chapter 11: Marketing (NCERT, CBSE 2026–27 syllabus, Part B)."""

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


def _philosophies():
    t = "t-ph"
    rows = [("Production concept", "Quantity of product", "Volume of production", BLUE),
            ("Product concept", "Quality and features", "Product quality", BLUE),
            ("Selling concept", "Existing product", "Sales volume", BLUE),
            ("Marketing concept", "Customer needs", "Customer satisfaction", GREEN),
            ("Societal concept", "Needs and society", "Satisfaction + welfare", GOLD)]
    out = _txt(84, 22, "Philosophy", extra=B) + _txt(244, 22, "Main focus", extra=B) + _txt(398, 22, "Profit through", extra=B)
    for i, (a, b, c, col) in enumerate(rows):
        y = 34 + 58 * i
        out += _box(4, y, 154, 44, col, [a])
        for x, w, s in ((170, 148, b), (330, 146, c)):
            out += (f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="8" fill="#fff" stroke="{col[1]}" stroke-width="1.4"/>'
                    + _txt(x + w / 2, y + 27, s, extra='font-size="13"'))
    for x, s, c in ((6, "Starts in the factory", BLUE), (170, "Starts in the market", GREEN), (330, "Market and society", GOLD)):
        out += f'<rect x="{x}" y="334" width="13" height="13" fill="{c[0]}" stroke="{c[1]}"/>' + _txt(x + 18, 345, s, "start", 'font-size="13"')
    return _svg(t, "Five marketing management philosophies with their main focus and the way each earns profit", 356, out)


def _mix():
    t = "t-mx"
    q = [(6, 8, BLUE, "PRODUCT", ["Branding", "Packaging and labelling", "Quality, design, warranty"]),
         (280, 8, GREEN, "PRICE", ["Price level, margins", "Discounts", "Credit terms"]),
         (6, 210, GOLD, "PLACE", ["Channels of distribution", "Transport, warehousing", "Orders, inventory"]),
         (280, 210, RED, "PROMOTION", ["Advertising, selling", "Sales promotion", "Public relations"])]
    out = "".join(_arr(t, d) for d in ("M103 98 V152 H165", "M377 98 V152 H315", "M103 210 V166 H165", "M377 210 V166 H315"))
    for x, y, c, h, ls in q:
        out += _box(x, y, 194, 90, c, [h] + ls)
    out += ('<ellipse cx="240" cy="159" rx="72" ry="36" fill="#1e3a8a"/>'
            + _txt(240, 155, "Target market", extra=f'{B} fill="#fff"') + _txt(240, 173, "customers", extra='fill="#fff"'))
    return _svg(t, "The four Ps of the marketing mix directed at the target market", 308, out)


def _price():
    t = "t-pr"
    out = (_box(130, 8, 220, 44, RED, ["Ceiling: utility and demand", "the most a buyer will pay"])
           + '<rect x="130" y="52" width="220" height="136" fill="#f0fdf4" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 4"/>'
           + _txt(240, 106, "The price is fixed", extra=f'{B} font-size="15"') + _txt(240, 126, "somewhere in this range", extra=f'{B} font-size="15"')
           + _box(130, 188, 220, 44, BLUE, ["Floor: product cost", "fixed, variable, semi-variable"])
           + _box(4, 62, 98, 48, GOLD, ["Competition"]) + _box(4, 130, 98, 48, GOLD, ["Law and", "government"])
           + _box(378, 62, 98, 48, GOLD, ["Pricing", "objectives"]) + _box(378, 130, 98, 48, GOLD, ["Marketing", "methods"])
           + _arr(t, "M102 86 H127") + _arr(t, "M102 154 H127") + _arr(t, "M378 86 H353") + _arr(t, "M378 154 H353"))
    return _svg(t, "Product cost sets the floor price and demand sets the ceiling; four other factors act between them", 240, out)


def _channels():
    t = "t-ch"
    nm = {"M": ("Manufacturer", GREEN), "A": ("Agent", GOLD), "W": ("Wholesaler", GOLD), "R": ("Retailer", GOLD), "C": ("Consumer", BLUE)}
    cols = [("Zero level", "(direct)", "MC"), ("One level", "", "MRC"), ("Two level", "", "MWRC"), ("Three level", "", "MAWRC")]
    pos = {"M": 52, "A": 116, "W": 180, "R": 244, "C": 308}
    out = ""
    for i, (h, s, path) in enumerate(cols):
        x = 4 + 120 * i
        out += _txt(x + 56, 18, h, extra=B) + _txt(x + 56, 36, s)
        for j, k in enumerate(path):
            n, c = nm[k]
            out += (f'<rect x="{x}" y="{pos[k]}" width="112" height="38" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.6"/>'
                    + _txt(x + 56, pos[k] + 24, n))
            if j:
                out += _arr(t, f"M{x + 56} {pos[path[j - 1]] + 38} V{pos[k] - 3}")
    return _svg(t, "Four channels of distribution: zero, one, two and three level", 354, out)


def _promo():
    t = "t-pm"
    rows = [("Advertising", BLUE, "Paid, impersonal, identified sponsor", "TV, newspaper, internet, hoarding"),
            ("Personal selling", GREEN, "Oral, face to face, flexible", "a salesperson shows a product"),
            ("Sales promotion", GOLD, "Short-term incentive to buy now", "rebate, sample, contest"),
            ("Public relations", RED, "Protects and builds the image", "press relations, corporate news")]
    out = _box(150, 6, 180, 38, ("#e0e7ff", "#3730a3"), ["Promotion mix"]) + '<path d="M150 25 H12 V284" fill="none" stroke="#374151" stroke-width="1.8"/>'
    for i, (n, c, a, b) in enumerate(rows):
        y = 60 + 66 * i
        out += _arr(t, f"M12 {y + 27} H27") + _box(30, y, 138, 54, c, [n])
        out += (f'<rect x="168" y="{y}" width="306" height="54" rx="8" fill="#fff" stroke="{c[1]}" stroke-width="1.6"/>'
                + _txt(180, y + 23, a, "start", B) + _txt(180, y + 42, b, "start"))
    return _svg(t, "Four elements of the promotion mix with their nature and examples", 320, out.replace("V284", "V285"))


CHAPTER = {
"slug": "marketing",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 11,
"title": "Marketing",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part B · Unit 11 · Business Finance and Marketing (Units 11–12 together: 15 marks)",
"description": "CBSE Class 12 Business Studies Chapter 11 notes: marketing concept, functions and philosophies, marketing mix, branding, packaging, labelling, pricing, channels of distribution and promotion, with charts and model answers.",
"glance": """
<p>Marketing begins <b>before</b> a product is made and continues <b>after</b> it is sold. This chapter explains what marketing is, the functions it covers, and the five philosophies that guide firms. It then takes up the <b>four Ps</b> one by one: product, price, place and promotion. Most questions are cases. Find the line that gives the clue, name the concept, and explain it in NCERT terms.</p>
<ul>
  <li>Identify a marketing philosophy from a case.</li>
  <li>Functions of marketing, and marketing against selling.</li>
  <li>Branding, packaging and labelling: meaning, functions, advantages.</li>
  <li>Factors determining price; components of physical distribution.</li>
  <li>Promotion mix: advertising, personal selling, sales promotion, public relations.</li>
</ul>
""",
"concepts": [
("Market and marketing: meaning and features", """
<p>Traditionally, a <b>market</b> is a place where buyers and sellers meet. In marketing, it means the set of <b>actual and potential buyers</b> of a product or service.</p>
<p><b>Marketing</b> is a <b>social process</b> in which people exchange goods and services for money, or for something of value to them. Its features are:</p>
<ol>
  <li><b>Needs and wants.</b> Marketing helps people obtain what they need and want. A <i>need</i> is basic (food); a <i>want</i> is the form it takes (a dosa or a sandwich).</li>
  <li><b>Creating a market offering.</b> This is a complete offer: a product or service with given features, at a given price, available at a given place.</li>
  <li><b>Customer value.</b> Buyers compare the benefits of a product with its cost. The marketer must add to its value.</li>
  <li><b>Exchange mechanism.</b> Exchange needs at least two parties. Each must have something of value, be able to communicate and deliver, be free to accept or reject the offer, and be willing to deal with the other.</li>
</ol>
<p>Besides goods and services, ideas, persons, places, events and experiences can also be marketed.</p>
<p><b>Marketing management</b> is the planning, organising, directing and controlling of activities that bring about exchange. It involves choosing a <b>target market</b>, getting, keeping and growing customers, and creating <b>superior value</b> for them.</p>
"""),
("Marketing and selling: the differences", """
<table>
<tr><th>Basis</th><th>Selling</th><th>Marketing</th></tr>
<tr><td><b>Scope</b></td><td>Only a part of marketing</td><td>A wider term that includes selling</td></tr>
<tr><td><b>Focus</b></td><td>Transfer of title and possession from seller to buyer</td><td>Maximum satisfaction of the customer's needs and wants</td></tr>
<tr><td><b>Profit</b></td><td>Through maximum sales</td><td>Through customer satisfaction</td></tr>
<tr><td><b>Start and end</b></td><td>Starts after production, ends with the sale</td><td>Starts well before production, continues after the sale</td></tr>
<tr><td><b>Emphasis</b></td><td>Bending the customer to suit the product</td><td>Developing the product to suit the customer</td></tr>
<tr><td><b>Strategies</b></td><td>Promotion and persuasion</td><td>Integrated effort on product, price, place and promotion</td></tr>
</table>
"""),
("Functions of marketing", """
<ol>
  <li><b>Gathering and analysing market information</b> to learn customer needs and spot opportunities.</li>
  <li><b>Marketing planning:</b> a plan to reach a target, such as raising market share from 10% to 16%, with an action programme.</li>
  <li><b>Product designing and development:</b> a good design makes the product attractive and competitive.</li>
  <li><b>Standardisation and grading.</b> <i>Standardisation</i> means producing to fixed specifications, so that output is uniform. <i>Grading</i> means sorting products into classes by quality or size, mainly for farm produce.</li>
  <li><b>Packaging and labelling.</b></li>
  <li><b>Branding.</b></li>
  <li><b>Customer support services:</b> after-sales service, handling complaints, credit, maintenance, technical help.</li>
  <li><b>Pricing of products.</b></li>
  <li><b>Promotion:</b> informing and persuading customers.</li>
  <li><b>Physical distribution.</b></li>
  <li><b>Transportation:</b> moving goods from the place of production to the place of use.</li>
  <li><b>Storage or warehousing:</b> filling the time gap between production and sale.</li>
</ol>
"""),
("Marketing management philosophies", """
<ul>
  <li><b>Production concept.</b> Buyers are believed to favour products that are <b>easily available and affordable</b>. The firm produces on a large scale and cuts cost. It may neglect quality.</li>
  <li><b>Product concept.</b> Buyers are believed to favour <b>superior quality and features</b>. The firm keeps improving the product. It may forget what need the product serves.</li>
  <li><b>Selling concept.</b> Customers are believed not to buy enough unless they are <b>persuaded</b>. The firm uses aggressive selling and promotion to sell what it already has.</li>
  <li><b>Marketing concept.</b> The firm finds out the needs of its <b>target market</b> and satisfies them better than competitors. Products are made because customers want them.</li>
  <li><b>Societal marketing concept.</b> The firm satisfies needs in a way that also protects the <b>long-term well-being of consumers and society</b>. It adds social, ethical and ecological concerns, such as pollution and scarce resources, to the marketing concept.</li>
</ul>
<table>
<tr><th>Philosophy</th><th>Starting point</th><th>Means</th></tr>
<tr><td>Production</td><td>Factory</td><td>Availability and affordability</td></tr>
<tr><td>Product</td><td>Factory</td><td>Product improvements</td></tr>
<tr><td>Selling</td><td>Factory</td><td>Selling and promoting</td></tr>
<tr><td>Marketing</td><td>Market</td><td>Integrated marketing</td></tr>
<tr><td>Societal</td><td>Market, society</td><td>Integrated marketing</td></tr>
</table>
"""),
("Marketing mix: concept and elements", """
<p>The <b>marketing mix is the set of marketing tools a firm uses to pursue its marketing objectives in the target market</b>. These tools are <b>controllable</b>: the firm can decide them. The political or economic environment is not in its control.</p>
<ul>
  <li><b>Product:</b> goods, services or anything of value offered to the market.</li>
  <li><b>Price:</b> the money customers pay to obtain the product.</li>
  <li><b>Place (physical distribution):</b> making the product available to target customers.</li>
  <li><b>Promotion:</b> telling customers about the product and its merits, and persuading them to buy.</li>
</ul>
<p>Success depends on how well the four are <b>combined</b>, not on any one of them.</p>
"""),
("Product and its classification", """
<p>A <b>product</b> is a mixture of tangible and intangible attributes that can be exchanged for value and can satisfy needs. To the buyer it is a <b>bundle of utilities</b> giving three kinds of benefit: <b>functional, psychological and social</b>. A motorcycle gives transport (functional), pride (psychological) and acceptance by a group (social).</p>
<p><b>Consumer products</b> are bought for personal use. By <b>shopping effort</b> they are:</p>
<ul>
  <li><b>Convenience products:</b> bought often, at once and with little effort; low unit value. Examples: salt, newspapers.</li>
  <li><b>Shopping products:</b> buyers compare quality, price and style at several stores. Examples: clothes, furniture.</li>
  <li><b>Speciality products:</b> special features and strong brand loyalty; buyers make a special effort. Examples: rare art, antiques.</li>
</ul>
<p>By <b>durability</b> they are non-durable (soap), durable (refrigerator) and services (dry cleaning).</p>
<p><b>Industrial products</b> are used as inputs to make other products: materials and parts, capital items, and supplies and business services.</p>
"""),
("Branding", """
<p><b>Branding is the process of giving a name, sign, symbol or design to a product</b>, to identify it and set it apart from competitors' products. “Soap” is a <i>generic name</i>.</p>
<ul>
  <li><b>Brand:</b> a name, term, sign, symbol, design, or a combination of them.</li>
  <li><b>Brand name:</b> the part that can be <b>spoken</b>.</li>
  <li><b>Brand mark:</b> the part that can be <b>recognised but not spoken</b>, such as a symbol or colour scheme.</li>
  <li><b>Trade mark:</b> a brand, or part of it, given <b>legal protection</b>. No other firm can use it.</li>
</ul>
<p><b>Advantages to the marketer:</b> product differentiation; help in advertising and display; differential pricing; easier introduction of new products.</p>
<p><b>Advantages to the customer:</b> easy product identification; assurance of quality; status symbol.</p>
<p><b>A good brand name</b> is short and easy to say, spell and remember; suggests the product's benefits; is distinctive; suits packing, labelling and different media; can cover new products; can be registered; and does not go out of date.</p>
"""),
("Packaging and labelling", """
<p><b>Packaging is the act of designing and producing the container or wrapper of a product.</b> It has three levels:</p>
<ul>
  <li><b>Primary package:</b> the immediate container, such as a toothpaste tube.</li>
  <li><b>Secondary packaging:</b> extra protection kept until the product is used, such as the box around the tube.</li>
  <li><b>Transportation packaging:</b> for storing, identifying and transporting, such as a carton holding many boxes.</li>
</ul>
<p><b>Functions:</b> product identification, product protection, facilitating use of the product, product promotion.</p>
<p><b>Importance:</b> rising standards of health and sanitation; self-service outlets, where the package does part of the salesperson's work; innovational opportunity, such as milk that keeps without refrigeration; product differentiation.</p>
<p><b>Labelling is designing the label to be put on the package.</b> A label may be a simple tag or a complex graphic. <b>Its functions:</b></p>
<ol>
  <li>describes the product and specifies its contents;</li>
  <li>identifies the product or brand;</li>
  <li>helps in grading products;</li>
  <li>helps in promotion (“20% extra free”);</li>
  <li>gives information required by law, such as a statutory warning.</li>
</ol>
"""),
("Price and the factors determining it", """
<p><b>Price</b> is the amount of money paid by a buyer, or received by a seller, for a product or service. It regulates demand, and it is a main way in which firms compete.</p>
<ol>
  <li><b>Product cost</b> sets the <b>floor price</b>. Costs are <i>fixed</i> (rent), <i>variable</i> (raw material) and <i>semi-variable</i> (a salary plus commission). In the long run, price must cover total cost and leave a margin.</li>
  <li><b>Utility and demand</b> set the <b>upper limit</b>. A buyer pays at most up to the utility received. If demand is <b>inelastic</b>, the firm can fix a higher price.</li>
  <li><b>Extent of competition.</b> With little competition, the price tends towards the upper limit; with free competition, towards the lower limit.</li>
  <li><b>Government and legal regulations.</b> The government can declare a product essential and regulate its price, as it does for some medicines.</li>
  <li><b>Pricing objectives.</b> A firm may want maximum profit, market share leadership, survival in competition, or product quality leadership.</li>
  <li><b>Marketing methods used.</b> Distribution, salespersons, advertising, packaging, credit and customer services affect price. A firm that gives free home delivery has some freedom to charge more.</li>
</ol>
"""),
("Physical distribution: components and channels", """
<p><b>Physical distribution</b> covers all activities needed to <b>physically move goods from manufacturers to customers</b>. Its components are:</p>
<ol>
  <li><b>Order processing:</b> orders must be handled quickly and accurately; delay or wrong goods cause loss of goodwill.</li>
  <li><b>Transportation</b> carries goods to the place of sale and adds to their value.</li>
  <li><b>Warehousing:</b> storing and assorting goods to create <b>time utility</b>. More warehouses mean faster service but higher cost.</li>
  <li><b>Inventory control:</b> deciding the level of stock. High stock gives better service but ties up capital.</li>
</ol>
<p><b>Channels of distribution</b> are the firms and individuals who help move goods, and their title, from producer to consumer.</p>
<ul>
  <li><b>Direct (zero level):</b> manufacturer → customer, through own outlets, the internet or own sales force.</li>
  <li><b>Indirect:</b> one level (retailer), two level (wholesaler, retailer), three level (agent, wholesaler, retailer). Two level is the most common for consumer goods.</li>
</ul>
<p><b>Functions of middlemen:</b> sorting, accumulation, allocation into small lots, assorting, product promotion, negotiation, risk taking.</p>
<p><b>Choice of channel depends on</b> product, company, competitive, market and environmental factors. Perishable or complex products, and a few buyers in one area, suit <b>short</b> channels. Many scattered buyers with small orders need <b>long</b> ones.</p>
"""),
("Promotion and advertising", """
<p><b>Promotion</b> is communication meant to <b>inform potential customers about a product and persuade them to buy it</b>. The <b>promotion mix</b> is the combination of promotional tools a firm uses.</p>
<p><b>Advertising is an impersonal form of communication, paid for by an identified sponsor, to promote goods or services.</b></p>
<ul>
  <li><b>Merits:</b> mass reach; enhances customer satisfaction and confidence; expressiveness; economy, as the cost per person is low.</li>
  <li><b>Limitations:</b> less forceful; no immediate feedback; inflexible; less effective when there are too many advertisements.</li>
</ul>
<p><b>Objections, and replies to them</b></p>
<ol>
  <li><b>Adds to cost.</b> Reply: demand rises, production grows and cost per unit falls.</li>
  <li><b>Undermines social values.</b> Reply: it informs; the buyer makes the final choice.</li>
  <li><b>Confuses the buyer.</b> Reply: buyers can analyse information before they buy.</li>
  <li><b>Encourages sale of inferior products.</b> Reply: quality is relative, and false claims can be prosecuted.</li>
</ol>
"""),
("Personal selling, and how it differs from advertising", """
<p><b>Personal selling is the oral presentation of a message in conversation with prospective customers, for the purpose of making sales.</b> Its merits are flexibility, direct feedback and minimum wastage of effort. It also builds lasting relationships.</p>
<table>
<tr><th>Basis</th><th>Advertising</th><th>Personal selling</th></tr>
<tr><td><b>Form</b></td><td>Impersonal</td><td>Personal</td></tr>
<tr><td><b>Message</b></td><td>Same for all; inflexible</td><td>Adjusted to each customer; flexible</td></tr>
<tr><td><b>Reach</b></td><td>Masses</td><td>A limited number of people</td></tr>
<tr><td><b>Cost per person</b></td><td>Very low</td><td>Quite high</td></tr>
<tr><td><b>Time</b></td><td>Covers the market quickly</td><td>Takes much longer</td></tr>
<tr><td><b>Feedback</b></td><td>No direct feedback</td><td>Direct and immediate</td></tr>
<tr><td><b>Most useful for</b></td><td>Creating interest; large numbers of consumers</td><td>The decision stage; industrial buyers and middlemen</td></tr>
</table>
"""),
("Sales promotion and public relations", """
<p><b>Sales promotion</b> means <b>short-term incentives</b> that encourage buyers to buy <b>immediately</b>. It attracts attention, helps in launching new products and supports the other tools. Used too often, it suggests a crisis and can spoil the product's image.</p>
<p><b>Techniques:</b> rebate; discount; refund; product combination (a free item with a purchase); quantity gift; instant draw and assigned gift; lucky draw; usable benefit; full finance at 0%; sampling; contests.</p>
<p><b>Public relations (PR)</b> means managing <b>public opinion</b> of the organisation among customers, suppliers, dealers and the general public. A PR department handles:</p>
<ol>
  <li><b>press relations:</b> giving the media correct facts;</li>
  <li><b>product publicity:</b> launches, news conferences, sponsoring events;</li>
  <li><b>corporate communication:</b> newsletters, annual reports;</li>
  <li><b>lobbying:</b> dealing with government on laws affecting the business;</li>
  <li><b>counselling:</b> advising management on public issues.</li>
</ol>
<p>PR builds <b>awareness</b> and <b>credibility</b>, stimulates the sales force and lowers promotion cost. <i>Publicity</i> is news about a firm or product that is <b>not paid for</b> and has <b>no identified sponsor</b>. It is credible, but the firm cannot control it.</p>
"""),
],
"diagrams": [
("philosophies", "Five philosophies compared. Read the focus first: it is the usual clue in a case.", _philosophies()),
("marketing-mix", "The marketing mix: four controllable tools, all aimed at the target market.", _mix()),
("price-range", "Cost gives the lowest price and demand the highest. Four other factors decide the point in between.", _price()),
("channels", "Channels of distribution. Count only the middlemen to find the level.", _channels()),
("promotion-mix", "The promotion mix as listed in the CBSE syllabus.", _promo()),
],
"formulas": [
("Marketing", "social process of exchanging goods and services for something of value", "from market research to after-sales service"),
("Marketing concept", "satisfy target customers' needs better than competitors", "bags designed after a survey of students"),
("Societal marketing", "customer satisfaction + society's well-being", "jute bags with fair wages"),
("Marketing mix", "product + price + place + promotion", "tools the firm can control"),
("Brand mark", "part of a brand recognised but not spoken", "a symbol or colour scheme"),
("Trade mark", "brand with legal protection", "other firms cannot use it"),
("Packaging levels", "primary → secondary → transportation", "tube → box → carton"),
("Price range", "floor = product cost; ceiling = utility and demand", "competition works in between"),
("Physical distribution", "orders, transport, warehousing, inventory", "goods moved from factory to shop"),
("Channel level", "number of middlemen between maker and buyer", "wholesaler + retailer = two level"),
("Advertising", "impersonal, paid, identified sponsor", "a newspaper advertisement"),
("Sales promotion", "short-term incentive to buy now", "rebate, sampling"),
("Public relations", "managing public opinion of the firm", "press release"),
],
"worked": [
("Distinguish between a brand name and a brand mark. (1 mark)", """
<p class="ans">A <b>brand name</b> is the part of a brand that can be spoken. A <b>brand mark</b> is the part that can be recognised but not spoken, such as a symbol, design or colour scheme.</p>
"""),
("A biscuit maker sells to a few wholesalers. They sell to retailers, who sell to consumers. Name the channel. Give one reason why it suits biscuits. (2 marks)", """
<p class="ans">It is a <b>two-level channel</b>: manufacturer → wholesaler → retailer → consumer. Biscuits are low-priced and bought often, in small lots, by a very large number of scattered buyers. Wholesalers and retailers let the firm reach a wide area.</p>
"""),
("Sunita grows tomatoes. She (a) sorts them by size and quality, (b) keeps them in cold storage until the price improves, and (c) sends them by truck to the city. Identify and explain the three functions of marketing. (3 marks)", """
<ol>
<li><b>(a) Grading:</b> products are classified into groups by quality, size or other important features. Buyers get the quality they want, and better grades earn better prices.</li>
<li><b>(b) Storage or warehousing:</b> goods are stored to fill the gap between the time of production and the time of sale.</li>
<li><b>(c) Transportation:</b> goods are physically moved from the place of production to the place where they are needed.</li>
</ol>
"""),
("“A juice company sells its drink in a bottle. The bottle is in a paper sleeve, and 24 bottles go into one carton.” Identify the three levels of packaging and state any one function of packaging. (4 marks)", """
<ol>
<li><b>Primary package:</b> the bottle, as it is the immediate container.</li>
<li><b>Secondary packaging:</b> the paper sleeve, an extra layer kept until the product is ready for use.</li>
<li><b>Transportation packaging:</b> the carton of 24 bottles, needed for storage, identification and transport.</li>
<li><b>Function — product protection:</b> packaging protects the contents from spoilage, breakage, leakage and damage.</li>
</ol>
"""),
("Riya's firm asked students what they disliked in school bags. It then made light bags with a bottle pocket. The bags are made of recycled cloth, and factory waste is treated before release. (a) Identify the marketing philosophy. (b) How does it differ from the marketing concept? (c) Quote the lines. (4 marks)", """
<ol>
<li><b>(a)</b> The <b>societal marketing concept</b>.</li>
<li><b>(b)</b> The marketing concept aims at profit through customer satisfaction. The societal concept keeps this aim and <b>adds the long-term well-being of society</b>, including ethical and ecological issues. Its starting point is the market and society.</li>
<li><b>(c)</b> Customer needs: “asked students what they disliked in school bags”. Social concern: “made of recycled cloth, and factory waste is treated before release”.</li>
</ol>
"""),
("Explain any four differences between advertising and personal selling. (4 marks)", """
<table>
<tr><th>Basis</th><th>Advertising</th><th>Personal selling</th></tr>
<tr><td><b>Form</b></td><td>An impersonal form of communication</td><td>A personal, face-to-face form</td></tr>
<tr><td><b>Message</b></td><td>The same message goes to all customers</td><td>The sales talk is adjusted to each customer</td></tr>
<tr><td><b>Reach</b></td><td>Reaches masses of people</td><td>Contacts only a limited number</td></tr>
<tr><td><b>Feedback</b></td><td>Gives no direct feedback</td><td>Gives direct and immediate feedback</td></tr>
</table>
"""),
("“Money spent on advertising is a waste.” Do you agree? Give arguments. (5 marks)", """
<p>Critics say that advertising is a waste. Their main objections can be answered:</p>
<ol>
<li><b>It adds to cost.</b> The cost is passed on to buyers. But advertising raises demand and production, so the cost per unit may fall.</li>
<li><b>It undermines social values.</b> It is said to promote materialism. But it only informs people about products that may improve their lives. The buyer makes the final choice.</li>
<li><b>It confuses buyers.</b> Many brands make similar claims. But buyers can analyse the information, and use other sources, before buying.</li>
<li><b>It encourages inferior products.</b> But advertising sells both good and poor products, and quality is relative. False claims can be prosecuted.</li>
</ol>
<p class="ans"><b>Conclusion:</b> I do not agree. Most criticisms are only partly true. Used honestly, advertising reaches many people at a low cost per person and supports growth. It is <b>not a social waste</b>.</p>
"""),
("A company is launching an electric cooker. Its cost is ₹1,800 per unit. Buyers are ready to pay up to ₹2,600. Two rivals sell similar cookers at ₹2,300. The company gives a free home demonstration. It wants the largest market share. Explain five factors that will determine the price, using the case. (6 marks)", """
<ol>
<li><b>Product cost:</b> ₹1,800 is the floor. In the long run the price must cover total cost and leave a margin.</li>
<li><b>Utility and demand:</b> ₹2,600 is the ceiling, as buyers will not pay more than the utility they expect.</li>
<li><b>Extent of competition:</b> with rivals at ₹2,300, the company must consider their price, quality and likely reaction.</li>
<li><b>Pricing objective:</b> to gain <b>market share leadership</b>, it should keep the price low enough to attract more buyers.</li>
<li><b>Marketing methods used:</b> the free home demonstration is an added service. It gives some freedom to charge more than a rival.</li>
</ol>
<p class="ans"><b>Conclusion:</b> the price must lie between ₹1,800 and ₹2,600. To win market share, a price <b>at or slightly below ₹2,300</b> is suitable. It still leaves a margin of up to ₹500 per unit (₹2,300 − ₹1,800).</p>
"""),
],
"mistakes": [
("Using marketing and selling as one term", "Marketing means selling goods to customers.", "Selling is only a part of marketing. Marketing starts before production and continues after the sale."),
("Production concept for product concept", "“The firm keeps adding new features” is the production concept.", "Better quality and features: product concept. Large volume, low cost, easy availability: production concept."),
("Missing the societal concept", "Writing “marketing concept” when the case also mentions pollution or fair wages.", "Customer needs + welfare of society = societal marketing concept."),
("Packaging and labelling mixed up", "The label protects the product.", "The package protects. The label describes, identifies, grades, promotes and gives legal information."),
("Counting the channel level wrongly", "Manufacturer → retailer → consumer is a two-level channel.", "Count only middlemen. One retailer = one-level channel."),
("Advertising and publicity treated as the same", "Publicity is paid for by an identified sponsor.", "That is advertising. Publicity is not paid for and has no identified sponsor."),
("Sales promotion used for promotion", "Promotion means discounts and free gifts.", "Promotion is the whole P. Sales promotion (short-term incentives) is only one of its tools."),
],
"revision": [
"Market in marketing = actual and potential buyers.",
"Features of marketing: needs and wants, market offering, customer value, exchange mechanism.",
"Selling: profit through sales volume. Marketing: profit through customer satisfaction.",
"Standardisation = uniform output; grading = sorting by quality or size.",
"Production concept: available and affordable. Product concept: quality and features.",
"Selling concept: persuade. Marketing concept: satisfy needs. Societal: needs + society's welfare.",
"Marketing mix = 4 Ps: product, price, place, promotion. All are controllable.",
"Product gives functional, psychological and social benefits.",
"Brand name is spoken; brand mark is only recognised; trade mark has legal protection.",
"Packaging levels: primary, secondary, transportation.",
"Packaging functions: identification, protection, facilitating use, promotion.",
"Label: describes, identifies, grades, promotes, gives legal information.",
"Price: cost is the floor, demand is the ceiling; then competition, law, objectives, marketing methods.",
"Physical distribution: order processing, transportation, warehousing, inventory control.",
"Promotion mix: advertising, personal selling, sales promotion, public relations.",
"PR department: press relations, product publicity, corporate communication, lobbying, counselling.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
