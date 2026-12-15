"""Class 12 Business Studies (054) — Chapter 1: Nature and Significance of Management (NCERT, CBSE 2026–27 syllabus, Part A)."""

G = '<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">'


def _svg(tid, title, w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{tid}">{title}</title>{G}{body}</g></svg>')


def _t(x, y, s, a="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" {extra}>{s}</text>'


B = 'font-weight="700"'


def _levels():
    # triangle: apex (180,20), base (20,320)-(340,320); cuts at y=120 and y=220
    def half(y):
        return 160 * (y - 20) / 300
    o = []
    bands = [(20, 120, "#1a3a6b"), (120, 220, "#2b7a9a"), (220, 320, "#237d69")]
    for y1, y2, c in bands:
        a, b = half(y1), half(y2)
        o.append(f'<path d="M{180 - a:.1f} {y1} L{180 + a:.1f} {y1} L{180 + b:.1f} {y2} L{180 - b:.1f} {y2} Z" fill="{c}" stroke="#fff" stroke-width="3"/>')
    w = 'font-weight="700" fill="#fff"'
    o += [_t(180, 90, "TOP", extra=w), _t(180, 106, "LEVEL", extra=w),
          _t(180, 166, "MIDDLE", extra=w), _t(180, 184, "LEVEL", extra=w),
          _t(180, 262, "SUPERVISORY OR", extra=w), _t(180, 280, "OPERATIONAL LEVEL", extra=w)]
    rows = [(70, "Chairman, CEO, COO,", "President, Vice-President", "Sets overall goals and strategies"),
            (170, "Division or department heads,", "e.g. production manager", "Links top and supervisory levels"),
            (270, "Foremen,", "supervisors", "Directly oversees the workforce")]
    for y, l1, l2, job in rows:
        x = 180 + half(y)
        o.append(f'<line x1="{x:.1f}" y1="{y}" x2="352" y2="{y}" stroke="#6b7280" stroke-width="1.3"/>')
        o += [_t(358, y - 12, l1, "start", B), _t(358, y + 5, l2, "start", B), _t(358, y + 23, job, "start")]
    o.append(_t(290, 346, "Authority and responsibility increase from the bottom to the top.", extra='font-style="italic"'))
    return _svg("t-lev", "Levels of management", 580, 358, "".join(o))


def _functions():
    import math
    cx, cy, r = 260, 200, 138
    names = [("Planning", "what, how, who"), ("Organising", "duties, resources"), ("Staffing", "right people"),
             ("Directing", "lead, motivate"), ("Controlling", "compare, correct")]
    cols = ["#1a3a6b", "#2b7a9a", "#237d69", "#8a5a12", "#6b4aa0"]
    o = ['<defs><marker id="fna" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>']
    pts = [(cx + r * 1.18 * math.sin(2 * math.pi * i / 5), cy - r * math.cos(2 * math.pi * i / 5)) for i in range(5)]
    hw, hh = 66, 25

    def edge(p, q):  # point where the line p→q leaves the box around p
        dx, dy = q[0] - p[0], q[1] - p[1]
        k = min((hw + 5) / abs(dx) if dx else 9, (hh + 5) / abs(dy) if dy else 9)
        return p[0] + dx * k, p[1] + dy * k
    for i in range(5):
        a, b = pts[i], pts[(i + 1) % 5]
        s, e = edge(a, b), edge(b, a)
        o.append(f'<line x1="{s[0]:.1f}" y1="{s[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="#374151" stroke-width="1.8" marker-end="url(#fna)"/>')
        c = edge(a, (cx, cy))
        o.append(f'<line x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{cx}" y2="{cy}" stroke="#c9a227" stroke-width="2" stroke-dasharray="5 4"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="78" ry="38" fill="#fbf3d9" stroke="#c9a227" stroke-width="2.4"/>')
    o += [_t(cx, cy - 3, "COORDINATION", extra=B), _t(cx, cy + 15, "binds them all")]
    for (n, s), (x, y), c in zip(names, pts, cols):
        o.append(f'<rect x="{x - hw:.1f}" y="{y - hh:.1f}" width="{2 * hw}" height="{2 * hh}" rx="10" fill="{c}"/>')
        o += [_t(f"{x:.1f}", f"{y - 4:.1f}", n, extra='font-weight="700" fill="#fff" font-size="14"'),
              _t(f"{x:.1f}", f"{y + 14:.1f}", s, extra='fill="#fff" font-size="12"')]
    return _svg("t-fn", "Functions of management bound together by coordination", 520, 362, "".join(o))


def _grid():
    o = []
    cells = [(130, 60, "#fff4d6", "#b7860b", "Effective, not efficient", ["Target met, but at a", "higher cost"]),
             (345, 60, "#e3f4ee", "#237d69", "Effective and efficient", ["Target met on time, at", "minimum cost: THE AIM"]),
             (130, 170, "#fdecea", "#b42318", "Neither", ["Target missed and", "resources wasted"]),
             (345, 170, "#fff4d6", "#b7860b", "Efficient, not effective", ["Low cost, but the", "target is missed"])]
    for x, y, f, s, h, ls in cells:
        o.append(f'<rect x="{x}" y="{y}" width="205" height="100" rx="8" fill="{f}" stroke="{s}" stroke-width="1.8"/>')
        o.append(_t(x + 102, y + 32, h, extra=B + ' font-size="14"'))
        o += [_t(x + 102, y + 56 + 18 * i, l) for i, l in enumerate(ls)]
    o += [_t(340, 22, "EFFICIENCY (is the cost kept to a minimum?)", extra=B),
          _t(232, 48, "No"), _t(447, 48, "Yes"),
          _t(8, 150, "EFFECTIVE-", "start", B), _t(8, 166, "NESS", "start", B), _t(8, 182, "(is the goal", "start"), _t(8, 198, "achieved?)", "start"),
          _t(122, 114, "Yes", "end"), _t(122, 224, "No", "end")]
    return _svg("t-ee", "Effectiveness and efficiency grid", 560, 282, "".join(o))


def _objectives():
    o = []
    heads = [(95, "#1a3a6b", "Organisational", ["Survival: earn enough", "to cover costs", "Profit: cover costs and", "risks of the business", "Growth: sales, staff,", "products, capital"]),
             (280, "#237d69", "Social", ["Quality goods at", "fair prices", "Jobs for the", "disadvantaged", "Eco-friendly methods", "of production"]),
             (465, "#8a5a12", "Personal", ["Financial needs:", "salary and perks", "Social needs:", "peer recognition", "Higher-level needs:", "growth, development"])]
    o.append('<rect x="165" y="10" width="230" height="36" rx="10" fill="#fbf3d9" stroke="#c9a227" stroke-width="2"/>' + _t(280, 33, "Objectives of management", extra=B + ' font-size="14"'))
    o.append('<path d="M280 46 V82 M95 82 V64 H465 V82" fill="none" stroke="#374151" stroke-width="1.6"/>')
    for x, c, h, ls in heads:
        o.append(f'<rect x="{x - 85}" y="82" width="170" height="34" rx="8" fill="{c}"/>' + _t(x, 104, h, extra='font-weight="700" fill="#fff" font-size="14"'))
        o.append(f'<rect x="{x - 85}" y="122" width="170" height="154" rx="8" fill="#f8fafc" stroke="{c}" stroke-width="1.5"/>')
        for i, l in enumerate(ls):
            o.append(_t(x, 144 + 18 * i + 10 * (i // 2), l))
    return _svg("t-ob", "Objectives of management", 560, 288, "".join(o))


CHAPTER = {
"slug": "nature-and-significance-of-management",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 1,
"title": "Nature and Significance of Management",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part A · Principles and Functions of Management",
"description": "CBSE Class 12 Business Studies Chapter 1 notes: effectiveness and efficiency, characteristics, objectives and importance of management, art, science or profession, levels, functions and coordination.",
"glance": """
<p>Management gets things done through people, so that goals are achieved <b>effectively</b> and <b>efficiently</b>. This chapter explains what management is, why it matters, whether it is an art, a science or a profession, who does it, and how coordination holds it together.</p>
<ul>
  <li>Tell <b>effectiveness</b> from <b>efficiency</b> in a case.</li>
  <li>Identify the <b>characteristic</b>, <b>objective</b> or <b>importance</b> shown in a case, quoting the line.</li>
  <li>Test management against each feature of art, science and profession.</li>
  <li>Match designations and duties to the three <b>levels</b>.</li>
  <li>Explain the features and importance of <b>coordination</b>.</li>
</ul>
""",
"concepts": [
("What management means", """
<p>Every organisation, whether a school, a hospital or a steel plant, brings people together for a common purpose. Someone must decide the goals, divide the work and keep everyone moving in the same direction. That work is management.</p>
<p class="eq" style="white-space:normal"><b>Management</b> is the process of getting things done with the aim of achieving goals effectively and efficiently.</p>
<p>Three terms carry the definition:</p>
<ul>
  <li><b>Process</b>: the primary functions that management performs to get things done, namely planning, organising, staffing, directing and controlling.</li>
  <li><b>Effectiveness</b>: doing the <b>right task</b>, completing it and achieving the goal. It looks at the <b>end result</b>.</li>
  <li><b>Efficiency</b>: doing the task <b>correctly and at minimum cost</b>. It compares inputs (money, materials, equipment, people) with output. If fewer resources give the same benefit, or the same resources give more benefit, efficiency has risen.</li>
</ul>
"""),
("Effectiveness versus efficiency", """
<p>The two are different, but they are related. Management needs <b>both</b>, in balance (Fig. 1).</p>
<table><tr><th>Basis</th><th>Effectiveness</th><th>Efficiency</th></tr>
<tr><td>Meaning</td><td>Achieving the goal on time</td><td>Using the least resources for the task</td></tr>
<tr><td>Focus</td><td>End result</td><td>Cost and benefit</td></tr>
<tr><td>Question asked</td><td>Is the target met?</td><td>Is the cost kept low?</td></tr></table>
<ul style="margin-top:12px">
  <li><b>Effective but not efficient.</b> A factory faces power cuts, so the manager runs double shifts. The yearly target is met, but at a higher production cost.</li>
  <li><b>Efficient but not effective.</b> A firm cuts its costs but does not produce the target quantity. Its goods do not reach the market, demand falls and competitors enter.</li>
</ul>
<p>It is usually easier to be effective while ignoring efficiency. But high efficiency together with high effectiveness is what management aims for. Poor management is due to both <b>inefficiency and ineffectiveness</b>.</p>
"""),
("Characteristics of management", """
<ol>
  <li><b>Goal-oriented process.</b> An organisation has basic goals, which are the reason it exists. Management unites the efforts of different individuals towards them.</li>
  <li><b>All-pervasive.</b> Its activities are common to all organisations, whether economic, social or political, large or small, in every country. How they are carried out may differ with culture, tradition and history.</li>
  <li><b>Multidimensional.</b> It has three dimensions:
    <ul><li><b>Management of work:</b> work is translated into goals to be achieved, and the means of achieving them are decided.</li>
    <li><b>Management of people:</b> dealing with employees as individuals with different needs, and also as a group.</li>
    <li><b>Management of operations:</b> running the production process that turns inputs into the output people want. It is linked with the other two.</li></ul></li>
  <li><b>Continuous process.</b> The functions are a series of continuous, composite but separate functions, performed by all managers all the time.</li>
  <li><b>Group activity.</b> People join with different purposes but work for a common goal. This needs teamwork and coordination.</li>
  <li><b>Dynamic function.</b> An organisation must adapt to a changing social, economic and political environment. Example: a global fast-food chain changes its menu to suit Indian tastes.</li>
  <li><b>Intangible force.</b> Management cannot be seen, but its presence can be <b>felt</b>: targets are met, employees are satisfied, and there is order instead of chaos.</li>
</ol>
"""),
("Objectives of management", """
<p>Objectives are the desired results of any activity. They fall into three groups (Fig. 2).</p>
<p><b>1. Organisational (economic) objectives.</b> Management must use human and material resources to the best advantage, while considering the interest of all stakeholders.</p>
<ul>
  <li><b>Survival:</b> the business must earn enough revenue to <b>cover its costs</b>.</li>
  <li><b>Profit:</b> covering costs is not enough. Profit is a vital <b>incentive</b> for continued successful operation, and it covers the costs and <b>risks</b> of the business.</li>
  <li><b>Growth:</b> to stay in the industry, a business must use its growth potential. Indicators of growth are <b>sales volume, number of employees, number of products and capital investment</b>.</li>
</ul>
<p><b>2. Social objectives.</b> Every organisation is part of society, so it should create benefit for it. Examples are environment-friendly production, employment for the disadvantaged sections, and basic amenities such as schools and crèches for employees' children.</p>
<p><b>3. Personal objectives.</b> People join an organisation to meet their own needs: <b>financial</b> needs (competitive salary, perks), <b>social</b> needs (peer recognition) and <b>higher-level</b> needs (personal growth and development). Management must <b>reconcile</b> personal goals with organisational objectives.</p>
"""),
("Importance of management", """
<ol>
  <li><b>Helps in achieving group goals.</b> It gives a common direction to individual effort.</li>
  <li><b>Increases efficiency.</b> Better planning, organising, staffing, directing and controlling reduce costs and raise productivity.</li>
  <li><b>Creates a dynamic organisation.</b> People often resist change, because it may mean moving from a familiar, secure setting to a new and more challenging one. Management helps them adapt, so that the organisation keeps its competitive edge.</li>
  <li><b>Helps in achieving personal objectives.</b> Through motivation and leadership, managers build team spirit, cooperation and commitment to group success.</li>
  <li><b>Helps in the development of society.</b> It provides good-quality products and services, creates jobs and adopts new technology for the greater good of people.</li>
</ol>
<p><b>Objective or importance?</b> Objectives are the <b>results management aims at</b>. Importance is <b>what good management does</b> for the group, the members and society.</p>
"""),
("Management as an art", """
<p><b>Art</b> is the skilful and personal application of existing knowledge to achieve desired results. It is learnt through study, observation and experience.</p>
<table><tr><th>Feature of art</th><th>Does management have it?</th></tr>
<tr><td>Existence of theoretical knowledge</td><td>Yes. There is a lot of literature on marketing, finance, human resources and so on.</td></tr>
<tr><td>Personalised application</td><td>Yes. Two managers with the same knowledge apply it differently, according to the situation.</td></tr>
<tr><td>Based on practice and creativity</td><td>Yes. A manager improves with practice and devises his or her own style.</td></tr></table>
<p style="margin-top:12px"><b>Verdict:</b> management satisfies all the features, so it <b>is an art</b>.</p>
"""),
("Management as a science", """
<p><b>Science</b> is a systematised body of knowledge that explains certain general truths or the operation of general laws.</p>
<table><tr><th>Feature of science</th><th>Does management have it?</th></tr>
<tr><td>Systematised body of knowledge</td><td>Yes. It has its own theory, principles and vocabulary. It also draws on economics, sociology, psychology and mathematics.</td></tr>
<tr><td>Principles based on experimentation</td><td>Partly. Its principles grew from repeated observation and experiment in different organisations. But it deals with human beings, so outcomes cannot be predicted or repeated exactly.</td></tr>
<tr><td>Universal validity</td><td>Partly. The principles are not as exact as those of physics or chemistry, and must be modified for the situation.</td></tr></table>
<p style="margin-top:12px"><b>Verdict:</b> management is an <b>inexact science</b>. Art and science are not opposites here: they <b>complement</b> each other. The principles are the science, and applying them skilfully is the art.</p>
"""),
("Management as a profession", """
<table><tr><th>Feature of a profession</th><th>Does management have it?</th></tr>
<tr><td>Well-defined body of knowledge</td><td>Yes. It is taught in colleges and institutes such as the IIMs, and set out in books and journals.</td></tr>
<tr><td>Restricted entry</td><td>No. Anyone can be called a manager, whatever the qualification. A degree or diploma is desirable, not compulsory.</td></tr>
<tr><td>Professional association</td><td>Not fully. Bodies such as the <b>All India Management Association (AIMA)</b> exist, but membership is not compulsory.</td></tr>
<tr><td>Ethical code of conduct</td><td>Not fully. AIMA has a code for its members, but it has no statutory backing.</td></tr>
<tr><td>Service motive</td><td>Partly. Its basic purpose is to help the organisation achieve its stated goal, such as profit. Yet good management, with good products at reasonable prices, also serves society.</td></tr></table>
<p style="margin-top:12px"><b>Verdict:</b> management does not meet the exact criteria, so it is <b>not a full-fledged profession</b>, though it has some features of one.</p>
"""),
("Levels of management", """
<p>A chain of authority and responsibility links people from top to bottom. It creates three levels (Fig. 3).</p>
<ul>
  <li><b>Top management</b> (chairman, chief executive officer, chief operating officer, president, vice-president). They integrate diverse elements and coordinate departments towards overall objectives. They <b>analyse the business environment</b> and its implications for the survival of the firm, and formulate <b>overall goals and strategies</b>. They are responsible for the welfare and survival of the organisation and for its impact on society.</li>
  <li><b>Middle management</b> (division and department heads, e.g. production manager). They are the <b>link</b> between top and supervisory managers, and are responsible for the activities of operational managers. They (i) <b>interpret the policies</b> framed by top management, (ii) make sure their department has the necessary personnel, (iii) assign duties and responsibilities, (iv) motivate people to achieve the objectives, and (v) cooperate with other departments.</li>
  <li><b>Supervisory or operational management</b> (foremen, supervisors). They <b>directly oversee the workforce</b> and pass on the instructions of middle management. Their authority is limited by the plans drawn up by top management. They maintain the <b>quality of output</b>, <b>minimise wastage</b> and maintain <b>safety standards</b>.</li>
</ul>
"""),
("Functions of management", """
<ol>
  <li><b>Planning:</b> deciding in advance <b>what is to be done and who is to do it</b>. It sets goals and a way of achieving them. It cannot prevent problems, but it can predict them and prepare <b>contingency plans</b>.</li>
  <li><b>Organising:</b> assigning duties, grouping tasks, establishing <b>authority</b> and allocating the resources needed to carry out a plan.</li>
  <li><b>Staffing:</b> finding the <b>right people for the right job</b>. It is also called the <b>human resource function</b>, and covers recruitment, selection, placement and training.</li>
  <li><b>Directing:</b> <b>leading, influencing and motivating</b> employees to perform. Motivation and leadership are two key components. A good manager directs through praise and criticism in a way that brings out the best in people.</li>
  <li><b>Controlling:</b> monitoring performance towards goals. It sets <b>standards</b>, measures performance, compares the two and takes <b>corrective action</b>.</li>
</ol>
<p>The functions are discussed in this order, but in practice they are interrelated and carried out together. All managers perform them, though for different amounts of time: <b>top managers spend more time on planning and organising</b> than managers at lower levels do.</p>
"""),
("Coordination: the essence of management", """
<p><b>Coordination</b> is the process by which a manager <b>synchronises</b> the activities of different departments. It is the force that binds all the other functions (Fig. 4), so it is called the <b>essence of management</b>, not a separate sixth function.</p>
<p><b>Characteristics</b></p>
<ol>
  <li><b>Integrates group efforts:</b> it unifies diverse interests into purposeful work.</li>
  <li><b>Ensures unity of action:</b> it binds departments so that all action aims at the organisation's goals.</li>
  <li><b>Continuous process:</b> it begins at planning and continues till controlling.</li>
  <li><b>All-pervasive function:</b> it is needed at all levels, because departments depend on one another. Without it there is overlapping and chaos.</li>
  <li><b>Responsibility of all managers:</b> top managers coordinate with subordinates to carry out policies, middle managers coordinate with both top and first-line managers, and operational managers coordinate the work of their workers.</li>
  <li><b>Deliberate function:</b> a manager must coordinate efforts consciously. Cooperation alone lacks direction, while coordination without cooperation may cause dissatisfaction.</li>
</ol>
<p><b>Importance</b></p>
<ol>
  <li><b>Growth in size:</b> more employees bring different habits, backgrounds and goals, which must be harmonised with the goals of the organisation.</li>
  <li><b>Functional differentiation:</b> finance, production, marketing and human resource departments may pursue their own objectives in isolation, and conflict. Coordination links them.</li>
  <li><b>Specialisation:</b> specialists often believe that only they can judge matters in their own field. Coordination reconciles their approaches and opinions.</li>
</ol>
"""),
],
"diagrams": [
("grid", "Effectiveness and efficiency: four possible results. Good management aims for the green box.", _grid()),
("objectives", "The three groups of management objectives, with examples.", _objectives()),
("levels", "The three levels of management, with typical designations and the main job of each.", _levels()),
("functions", "The five functions form a continuous process, and coordination binds them.", _functions()),
],
"formulas": [
("Management", "Getting things done effectively and efficiently", "Running a hospital"),
("Effectiveness", "Doing the right task; achieving the goal", "Order completed on time"),
("Efficiency", "Doing the task at minimum cost", "Same output, less fabric"),
("Survival", "Revenue covers costs", "New café paying its bills"),
("Growth", "Expansion over time", "Higher sales, more products"),
("Art", "Skilful, personal application of knowledge", "Each manager's own style"),
("Science", "Systematised body of knowledge", "Tested principles"),
("Profession", "Specialised knowledge with restricted entry", "Law, medicine"),
("Planning", "Deciding in advance: what, how, by whom", "Setting sales targets"),
("Organising", "Grouping tasks, fixing authority, resources", "Creating departments"),
("Staffing", "Right people for the right job", "Recruitment, training"),
("Directing", "Leading, influencing, motivating", "Praising good work"),
("Controlling", "Comparing with standards, correcting", "Checking monthly sales"),
("Coordination", "Synchronising departments' activities", "Sales informs production"),
],
"worked": [
("Neelam works at a biscuit factory. She directly oversees the workers on the packing line, checks the quality of the packets and sees that wastage is kept low. She works at which level of management? (a) Top (b) Middle (c) Supervisory (d) Both top and middle (1 mark)", """
<p class="ans"><b>(c) Supervisory</b> (or operational) level. Supervisors directly oversee the workforce, maintain the quality of output and minimise wastage.</p>
"""),
("Assertion (A): Coordination is called the essence of management. Reason (R): Coordination is a separate function that is performed only by top management. Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true. (1 mark)", """
<p class="ans"><b>(c) A is true, but R is false.</b> Coordination is the force that binds all the functions. It is not a separate function, and it is the responsibility of <b>all</b> managers at every level.</p>
"""),
("Nita and Farhan each had to get 200 school bags stitched in 10 days, at a cost of not more than ₹250 a bag. Nita delivered 200 bags on time, but spent ₹56,000. Farhan spent ₹240 a bag, but completed only 170 bags in 10 days. Comment on the effectiveness and efficiency of each. (3 marks)", """
<ol>
<li><b>Nita.</b> Cost per bag = ₹56,000 ÷ 200 = <b>₹280</b>, which is more than ₹250. She met the target on time, so she was <b>effective</b>. But she spent ₹56,000 − ₹50,000 = ₹6,000 extra, so she was <b>not efficient</b>.</li>
<li><b>Farhan.</b> His cost of ₹240 a bag was below the limit, so he was <b>efficient</b>. But he fell short by 200 − 170 = 30 bags, so he was <b>not effective</b>.</li>
<li><b>Conclusion.</b> Management needs both: the target met, at the minimum cost.</li>
</ol>
"""),
("“Management is multidimensional.” Explain the three dimensions. (3 marks)", """
<ol>
<li><b>Management of work.</b> Every organisation exists to perform some work, such as treating patients in a hospital. Management turns this work into goals and decides the means of achieving them.</li>
<li><b>Management of people.</b> It deals with employees as individuals with different needs, and also as a group. It makes their strengths effective and their weaknesses irrelevant.</li>
<li><b>Management of operations.</b> It manages the production process that turns inputs into the output needed for consumption. This links the management of work with the management of people.</li>
</ol>
"""),
("Suryodaya Lamps Ltd. earned enough in its first years only to meet its costs. It now earns a good surplus, and has used this to add two new products and raise its number of employees from 80 to 140. It uses recycled packaging and trains and employs persons with disabilities. Identify the objectives of management achieved by the company, quoting the lines. (4 marks)", """
<ol>
<li><b>Survival</b> (organisational): “earned enough in its first years only to meet its costs”. The revenue covered the costs.</li>
<li><b>Profit</b> (organisational): “It now earns a good surplus”. This covers risk and gives an incentive to continue.</li>
<li><b>Growth</b> (organisational): “add two new products and raise its number of employees from 80 to 140”. Both are indicators of growth.</li>
<li><b>Social objective:</b> “uses recycled packaging and trains and employs persons with disabilities”. The company creates benefit for society.</li>
</ol>
"""),
("At Trendy Footwear Ltd., the marketing department promised buyers 5,000 pairs by Diwali without asking the production department, which could make only 3,500. The finance department had not been told of the order, so it had not arranged funds for extra leather. Each department blamed the others. (a) Which concept of management is missing? (b) Explain any three points that show its importance to the company. (1 + 3 = 4 marks)", """
<p><b>(a) Coordination</b>: the departments are not synchronising their activities.</p>
<p><b>(b) Importance</b></p>
<ol>
<li><b>Growth in size.</b> As a firm grows, it employs more people with different habits and goals. Coordination harmonises their goals with those of the organisation.</li>
<li><b>Functional differentiation.</b> Marketing, production and finance are working in isolation here. Coordination links departments that depend on one another, so a promise is made only after checking capacity and funds.</li>
<li><b>Specialisation.</b> Specialists tend to think that only they can judge matters in their field. Coordination reconciles their views and avoids blame and conflict.</li>
</ol>
"""),
("“Management is not a full-fledged profession.” Do you agree? Give reasons based on the features of a profession. (6 marks)", """
<p><b>Yes, I agree.</b> Management has some features of a profession, but not all.</p>
<ol>
<li><b>Well-defined body of knowledge (present).</b> Management has its own principles and literature, and is taught in colleges and institutes such as the IIMs.</li>
<li><b>Restricted entry (absent).</b> A doctor or a chartered accountant must have a prescribed qualification. Anyone can be appointed a manager, though a degree is desirable.</li>
<li><b>Professional association (not fully present).</b> Advocates must join the Bar Council to practise. Managers may join AIMA, but it is not compulsory.</li>
<li><b>Ethical code of conduct (not fully present).</b> AIMA has laid down a code for its members, but it has no statutory backing.</li>
<li><b>Service motive (partly present).</b> A profession exists mainly to serve its clients. Management first helps the organisation to achieve its own goals, though good products at reasonable prices also serve society.</li>
</ol>
<p class="ans"><b>Conclusion:</b> since entry is open and neither membership nor a code is compulsory, management does not meet the exact criteria of a profession.</p>
"""),
("Anil is the chief executive officer of a dairy company, Bina heads its production department and Chetan is a foreman. Name the level at which each works, and state any three functions performed by each. (1½ + 4½ = 6 marks)", """
<p><b>Levels:</b> Anil: <b>top</b>. Bina: <b>middle</b>. Chetan: <b>supervisory or operational</b>.</p>
<p><b>Anil</b></p>
<ul><li>He analyses the business environment, such as new competitors or food laws, and its effect on the survival of the company.</li>
<li>He formulates the overall goals and strategies.</li>
<li>He coordinates the different departments towards the overall objectives.</li></ul>
<p><b>Bina</b></p>
<ul><li>She interprets the policies framed by top management for her department.</li>
<li>She makes sure her department has the necessary personnel.</li>
<li>She assigns duties and responsibilities to them, and motivates them to achieve the objectives.</li></ul>
<p><b>Chetan</b></p>
<ul><li>He directly oversees the efforts of the workers and passes on instructions from middle management.</li>
<li>He maintains the quality of output and keeps the wastage of milk and packing material low.</li>
<li>He sees that safety standards are maintained on the shop floor.</li></ul>
"""),
],
"mistakes": [
("Mixing up effectiveness and efficiency", "“Finishing the order on time shows efficiency.”", "Meeting the target on time is effectiveness. Keeping the cost to a minimum is efficiency."),
("Calling coordination the sixth function", "“Management has six functions, including coordination.”", "There are five functions. Coordination is the essence of management and runs through all of them."),
("Using cooperation and coordination as one idea", "“Coordination means employees helping each other.”", "Cooperation is voluntary help. Coordination is a deliberate effort by managers to synchronise activities."),
("Confusing survival with profit", "“The firm just covers its costs, so it has met its profit objective.”", "Covering costs is survival. Profit is the surplus that also covers risks."),
("Calling management an exact science", "“Management principles give the same result everywhere, like physics.”", "It is an inexact science: it deals with people, so its principles must suit the situation."),
("Placing department heads at the top level", "“The production manager is in top management.”", "Heads of departments are middle managers. CEO, COO and president are at the top."),
("Naming the concept without quoting the case", "“The characteristic is ‘dynamic’.” (and nothing more)", "Name it, quote the line from the case that shows it, then explain it in a sentence or two."),
],
"revision": [
"Management: the process of getting things done, effectively and efficiently.",
"Effectiveness = end result (goal achieved). Efficiency = minimum cost. Both are needed.",
"Seven characteristics: goal-oriented, all-pervasive, multidimensional, continuous, group activity, dynamic, intangible force.",
"Three dimensions: management of work, of people and of operations.",
"Organisational objectives: survival, profit and growth. The others are social and personal.",
"Growth indicators: sales volume, number of employees, number of products, capital investment.",
"Importance: group goals, efficiency, dynamic organisation, personal objectives, development of society.",
"Art: theoretical knowledge, personalised application, practice and creativity. Management has all three.",
"Management is an inexact science, because it deals with human beings. Art and science complement each other.",
"Profession: five features. Entry is not restricted and AIMA membership is not compulsory, so it is not full-fledged.",
"Top level: analyses the environment; sets goals and strategies (CEO, COO, president).",
"Middle level: interprets policies; the link between top and supervisory levels (department heads).",
"Supervisory level: oversees workers; quality, less wastage, safety (foremen, supervisors).",
"Five functions: planning, organising, staffing, directing, controlling.",
"Coordination: group effort, unity of action, continuous, all-pervasive, every manager's responsibility, deliberate.",
"Coordination matters because of growth in size, functional differentiation and specialisation.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
