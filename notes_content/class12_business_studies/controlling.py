"""Class 12 Business Studies (054) — Chapter 8: Controlling (NCERT, CBSE 2026–27 syllabus, Part A)."""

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
    top = y + h / 2 - (len(lines) - 1) * 9.5 + 5
    for i, s in enumerate(lines):
        out += f'<text x="{x + w / 2}" y="{top + i * 19}" text-anchor="middle" {B if i == 0 else ""}>{s}</text>'
    return out


def _arr(tid, d, dash=""):
    return f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.8" {dash} marker-end="url(#{tid}-a)"/>'


def _txt(x, y, s, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {extra}>{s}</text>'


def _process():
    t, out, y = "t-cp", "", 8
    steps = [(GOLD, "Setting performance standards", "the benchmarks, taken from plans"),
             (BLUE, "Measuring actual performance", "objective, reliable, in the same units"),
             (BLUE, "Comparing actual with standard", "the difference is the deviation"),
             (BLUE, "Analysing deviations", "is it within limits? what caused it?"),
             (GREEN, "Taking corrective action", "only if it goes beyond the limits")]
    for i, (col, head, sub) in enumerate(steps):
        out += (f'<rect x="12" y="{y}" width="336" height="50" rx="8" fill="{col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
                f'<circle cx="38" cy="{y + 25}" r="14" fill="#1e3a8a"/>'
                + _txt(38, y + 30, i + 1, extra=f'{B} fill="#fff"')
                + _txt(62, y + 21, head, "start", f'{B} font-size="15"') + _txt(62, y + 40, sub, "start"))
        if i < 4:
            out += _arr(t, f"M180 {y + 50} V{y + 71}")
        y += 72
    out += _arr(t, "M348 321 H384 V33 H351", 'stroke-dasharray="6 4"')
    for i, s in enumerate(["Feedback:", "revise the", "standards if", "needed, and", "plan better", "next time"]):
        out += _txt(392, 130 + 19 * i, s, "start", B if i == 0 else "")
    return _svg(t, "Flowchart of the five steps of the controlling process with a feedback arrow to step 1", y - 12, out)


def _cycle():
    t = "t-pc"
    out = (_box(20, 12, 190, 76, GOLD, ["PLANNING", "sets goals and", "standards"])
           + _box(270, 12, 190, 76, BLUE, ["ACTION", "organising, staffing,", "directing"])
           + _box(270, 168, 190, 76, GREEN, ["CONTROLLING", "measures, compares,", "corrects"])
           + _box(20, 168, 190, 76, RED, ["DEVIATIONS", "and their causes", "become known"])
           + _arr(t, "M210 50 H267") + _arr(t, "M365 88 V165") + _arr(t, "M270 206 H213") + _arr(t, "M115 168 V91")
           + _txt(355, 124, "results are", "end") + _txt(355, 142, "measured", "end")
           + _txt(125, 124, "better plans", "start") + _txt(125, 142, "next time", "start"))
    return _svg(t, "Cycle linking planning, action, controlling and deviations back to planning", 256, out)


def _mbe():
    t = "t-me"
    out = (_box(120, 8, 240, 38, BLUE, ["Deviation found"])
           + _arr(t, "M240 46 V69")
           + f'<path d="M240 72 L384 122 L240 172 L96 122Z" fill="{GOLD[0]}" stroke="{GOLD[1]}" stroke-width="1.6"/>'
           + _txt(240, 118, "Within the", extra=B) + _txt(240, 137, "permissible limit?", extra=B)
           + _arr(t, "M96 122 H72 V215") + _txt(64, 112, "Yes", extra=B)
           + _arr(t, "M384 122 H408 V215") + _txt(416, 112, "No", extra=B)
           + _box(8, 218, 204, 76, GREEN, ["Not reported", "routine matter, handled", "by subordinates"])
           + _box(268, 218, 204, 76, RED, ["Report to management", "find the cause and take", "corrective action"])
           + _arr(t, "M370 294 V329")
           + _box(148, 332, 324, 58, GOLD, ["Still cannot be corrected?", "Revise the standard"]))
    return _svg(t, "Decision chart for management by exception", 400, out)


DATA = [("Week 1", 0.5), ("Week 2", 1.2), ("Week 3", 1.0), ("Week 4", 5.0), ("Week 5", 0.8)]


def _chart():
    t, base, k = "t-lc", 250, 36
    Y = lambda v: base - k * v
    out = (f'<rect x="62" y="{Y(2)}" width="400" height="{2 * k}" fill="{GREEN[0]}" fill-opacity=".75"/>')
    for v in range(0, 7):
        out += (f'<line x1="57" y1="{Y(v)}" x2="62" y2="{Y(v)}" stroke="#374151" stroke-width="1.4"/>' + _txt(52, Y(v) + 5, v, "end"))
    out += (f'<path d="M62 {Y(6.2)} V{base} H462" fill="none" stroke="#374151" stroke-width="1.6"/>'
            f'<line x1="62" y1="{Y(2)}" x2="462" y2="{Y(2)}" stroke="{RED[1]}" stroke-width="2" stroke-dasharray="7 4"/>')
    for i, (lab, v) in enumerate(DATA):
        x = 84 + 78 * i
        c = RED if v > 2 else BLUE
        out += (f'<rect x="{x}" y="{Y(v)}" width="44" height="{k * v}" fill="{c[1]}" fill-opacity=".85"/>'
                + _txt(x + 22, Y(v) - 6, f"{v:g}%", extra=B) + _txt(x + 22, base + 20, lab))
    out += (_txt(72, Y(2) - 9 - 32, "Permissible limit: 2%", "start", f'{B} fill="{RED[1]}"')
            + f'<line x1="76" y1="{Y(2) - 35}" x2="76" y2="{Y(2) - 2}" stroke="{RED[1]}" stroke-width="1.2"/>'
            + _txt(304, Y(5) + 18, "Exception:", "end", B) + _txt(304, Y(5) + 37, "report it", "end")
            + f'<text transform="translate(20 {Y(3)}) rotate(-90)" text-anchor="middle">labour cost above plan (%)</text>')
    return _svg(t, "Bar chart of weekly labour-cost deviation against a 2 per cent permissible limit", 282, out)


CHAPTER = {
"slug": "controlling",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 8,
"title": "Controlling",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part A · Unit 8 · Principles and Functions of Management (Units 6–8 together: 20 marks)",
"description": "CBSE Class 12 Business Studies Chapter 8 notes: concept, importance and limitations of controlling, its relationship with planning, and the five steps of the controlling process, with diagrams and model answers.",
"glance": """
<p>A plan is only a hope until someone checks whether it is being followed. <b>Controlling</b> is that check: it compares actual performance with the standards set in the plan and corrects what has gone wrong. This chapter covers the concept and importance of controlling, its close link with planning, and the <b>five steps</b> of the controlling process. Case questions usually describe a manager comparing results with targets and ask you to name the step or the principle used.</p>
<ul>
  <li>Six points of importance of controlling, often tested through a case.</li>
  <li>“Planning is looking ahead and controlling is looking back”: comment.</li>
  <li>Five steps of the controlling process, in order.</li>
  <li>Critical point control and management by exception, with their advantages.</li>
  <li>Causes of deviations and the matching corrective action.</li>
</ul>
""",
"concepts": [
("What is controlling?", """
<p><b>Controlling means ensuring that the activities in an organisation are performed according to the plans.</b> It also ensures that resources are used effectively and efficiently to achieve predetermined goals. A manager who controls measures what has been done, compares it with the standard, and corrects any difference.</p>
<p>Its nature is usually explained through these features:</p>
<ul>
  <li><b>Goal-oriented.</b> Its purpose is to see that results match the goals that were set.</li>
  <li><b>Pervasive.</b> Managers at the <b>top, middle and lower</b> levels all control the work under them. It is needed in a school, hospital, club or army unit as much as in a business.</li>
  <li><b>Continuous.</b> Performance is reviewed again and again, not once a year.</li>
  <li><b>Both backward-looking and forward-looking.</b> It studies past performance in order to improve future performance.</li>
</ul>
<p><b>Controlling is not the last function of management.</b> It finds out how far actual performance differs from the standard, why it differs, and what should be done. This information goes back into planning. Controlling therefore <b>completes one cycle of the management process and improves planning in the next cycle</b>.</p>
"""),
("Importance of controlling", """
<ol>
  <li><b>Accomplishing organisational goals.</b> Controlling measures progress towards the goals, brings deviations to light and indicates corrective action. It keeps the organisation on the right track.</li>
  <li><b>Judging accuracy of standards.</b> A good control system shows whether the standards are accurate and objective. It keeps a check on changes inside and outside the organisation and helps to <b>review and revise the standards</b> in their light.</li>
  <li><b>Making efficient use of resources.</b> Each activity is performed according to predetermined standards and norms, so wastage and spoilage are reduced.</li>
  <li><b>Improving employee motivation.</b> Employees know <b>well in advance</b> what is expected of them and the standards by which they will be appraised. This motivates them to perform better.</li>
  <li><b>Ensuring order and discipline.</b> Close and continuous checking <b>minimises dishonest behaviour</b>. For example, a firm that suspects fraud may track work on its office computers and so detect the theft.</li>
  <li><b>Facilitating coordination in action.</b> Every department and employee is governed by predetermined standards that are coordinated with one another. This gives direction to all efforts and ensures that overall objectives are met.</li>
</ol>
<p><b>Clues in a case:</b> “revised the targets as the market had changed” is judging accuracy of standards. “Knew in advance how they would be appraised” is employee motivation. “Less scrap” is efficient use of resources.</p>
"""),
("Limitations of controlling", """
<ol>
  <li><b>Difficulty in setting quantitative standards.</b> Control loses some of its effectiveness when standards cannot be expressed in numbers, as with <b>employee morale, job satisfaction and human behaviour</b>. Measuring and comparing then become difficult.</li>
  <li><b>Little control over external factors.</b> An enterprise cannot control <b>government policies, technological changes or competition</b>.</li>
  <li><b>Resistance from employees.</b> Employees may see control as a restriction on their freedom. For instance, they may object to being watched through closed-circuit television (CCTV) cameras.</li>
  <li><b>Costly affair.</b> Control needs much expenditure, time and effort. A small enterprise may not be able to afford an expensive system. The cost of installing and operating a control system <b>should not exceed the benefits</b> derived from it.</li>
</ol>
"""),
("Relationship between planning and controlling", """
<p>Planning and controlling are called the <b>inseparable twins of management</b>.</p>
<ul>
  <li><b>Controlling needs planning.</b> Standards are the basis of controlling, and they are provided by planning. Without standards, managers have nothing to compare with, so <b>controlling without planning is blind</b>.</li>
  <li><b>Planning needs controlling.</b> Once a plan is in operation, it has to be monitored, deviations identified and corrections made. <b>Planning without controlling is meaningless</b>.</li>
</ul>
<p><b>How they differ.</b> Planning is basically an <b>intellectual process</b> of thinking, articulating and analysis, used to <b>prescribe</b> a course of action. Controlling is <b>evaluative</b>: it checks whether decisions have been translated into the desired action.</p>
<p><b>“Planning is looking ahead and controlling is looking back.”</b> This statement is only <b>partially correct</b>.</p>
<table>
<tr><th></th><th>Looking ahead</th><th>Looking back</th></tr>
<tr><td><b>Planning</b></td><td>Plans are made for the future and rest on forecasts about future conditions.</td><td>Plans are guided by <b>past experience</b> and by the problems found while controlling.</td></tr>
<tr><td><b>Controlling</b></td><td><b>Corrective action</b> aims to improve future performance.</td><td>It is like a post-mortem of past activities to find deviations from the standards.</td></tr>
</table>
<p>So both functions look back as well as ahead. They <b>reinforce each other</b> in two ways:</p>
<ol>
  <li>Planning based on facts makes controlling <b>easier and more effective</b>.</li>
  <li>Controlling improves <b>future planning</b> by providing information derived from past experience.</li>
</ol>
"""),
("Controlling process, Step 1: setting performance standards", """
<p>Controlling is a systematic process of <b>five steps</b>: setting standards, measuring actual performance, comparing the two, analysing deviations, and taking corrective action.</p>
<p><b>Standards are the criteria against which actual performance is measured.</b> They serve as benchmarks.</p>
<ul>
  <li><b>Quantitative standards</b> are set in numbers: cost to be incurred, revenue to be earned, units to be produced and sold, time to be spent on a task.</li>
  <li><b>Qualitative standards</b> cover aims such as improving goodwill or the motivation of employees. Even here the manager should look for something measurable. A self-service restaurant can judge customer satisfaction by the time customers wait for a table, the time taken to place an order, and the time taken to collect it.</li>
</ul>
<p>Standards should be as <b>precise</b> as possible. “Reduce defects” is vague. “Reduce defects from 10 to 5 in every 1,000 pieces by the end of the quarter” can be checked. Standards should also be <b>flexible</b>, so that they can be modified when the business environment changes.</p>
<table>
<tr><th>Functional area</th><th>Standards used to judge performance</th></tr>
<tr><td><b>Production</b></td><td>Quantity, quality, cost, individual job performance</td></tr>
<tr><td><b>Marketing</b></td><td>Sales volume, sales expense, advertising expenditure, individual salesperson's performance</td></tr>
<tr><td><b>Human resource management</b></td><td>Labour relations, labour turnover, labour absenteeism</td></tr>
<tr><td><b>Finance and accounting</b></td><td>Capital expenditure, inventories, flow of capital, liquidity</td></tr>
</table>
"""),
("Steps 2 and 3: measuring and comparing performance", """
<p><b>Step 2: Measurement of actual performance.</b> Performance should be measured in an <b>objective and reliable</b> manner, and in the <b>same units</b> as the standards, so that comparison is easy. Techniques include <b>personal observation, sample checking and performance reports</b>.</p>
<ul>
  <li><b>When?</b> Generally after the task is completed. Wherever possible, it should also be done <b>during</b> the work. An assembler can check each part before fitting it, and a factory can monitor gas levels continuously for safety.</li>
  <li><b>An employee's performance</b> may be judged from a report prepared by the superior.</li>
  <li><b>A company's performance</b> may be judged from ratios calculated at intervals, such as gross profit ratio, net profit ratio and return on investment.</li>
  <li><b>Departments:</b> marketing can be judged by units sold and increase in market share. Production can be judged by pieces produced and defective pieces in a batch.</li>
  <li><b>How many?</b> A small organisation may check every piece. A large one examines some pieces taken at random, which is called <b>sample checking</b>.</li>
</ul>
<p><b>Step 3: Comparing actual performance with standards.</b> The difference between the two is the <b>deviation</b>. Comparison is easier when standards are quantitative, for example units produced in a week against the standard weekly output.</p>
<p class="eq">Deviation = Actual performance − Standard performance</p>
<p class="eq">Deviation (%) = (Deviation ÷ Standard) × 100</p>
"""),
("Step 4: analysing deviations", """
<p>Some deviation can be expected in every activity. The manager therefore decides the <b>acceptable range</b> of deviation first, and gives priority to deviations in the key areas of the business. Two principles help.</p>
<p><b>1. Critical point control.</b> It is neither economical nor easy to check every activity. Control should focus on <b>key result areas (KRAs)</b>, which are critical to the success of the organisation. If something goes wrong there, the entire organisation suffers.</p>
<p><b>Example.</b> A firm finds labour cost 5% above plan and postal charges 15% above plan. Suppose the plan allowed ₹8,00,000 for labour and ₹20,000 for postage. The extra labour cost is ₹40,000, while the extra postage is only ₹3,000. The smaller percentage is the bigger problem, so labour cost is the critical point.</p>
<p><b>2. Management by exception</b> (control by exception). It is based on the belief that <b>an attempt to control everything results in controlling nothing</b>. Only <b>significant deviations, which go beyond the permissible limit</b>, are brought to the notice of management.</p>
<p><b>Example.</b> The plan accepts an increase of up to 2% in labour cost. A rise of 1.5% is not reported to management. A rise of 5% is reported and receives immediate attention.</p>
<p><b>Advantages of the two principles</b></p>
<ul>
  <li>They <b>save the time and effort</b> of managers, who deal only with significant deviations.</li>
  <li>They <b>focus managerial attention</b> on important areas, so managerial talent is better used.</li>
  <li>Routine problems are left to subordinates. This <b>facilitates delegation</b> and <b>increases morale</b>.</li>
  <li>They <b>identify critical problems</b> that need timely action.</li>
</ul>
<p><b>Telling them apart:</b> critical point control asks <b>where</b> to look (key areas). Management by exception asks <b>how big</b> the deviation is (beyond the limit).</p>
<p><b>Finding the cause.</b> Deviations may arise from unrealistic standards, a defective process, inadequate resources, structural drawbacks, organisational constraints or environmental factors beyond the organisation's control. The exact cause must be identified, or the corrective action will not be appropriate.</p>
"""),
("Step 5: taking corrective action", """
<p>If deviations are <b>within acceptable limits</b>, no corrective action is needed. If they <b>go beyond the acceptable range</b>, especially in important areas, management must act at once so that they do not occur again. For example, if a production target is missed, workers may be trained. If a project is behind schedule, extra workers and equipment may be assigned and overtime permitted.</p>
<table>
<tr><th>Cause of deviation</th><th>Corrective action</th></tr>
<tr><td>Defective material</td><td>Change the quality specification for the material used</td></tr>
<tr><td>Defective machinery</td><td>Repair the machine, or replace it if it cannot be repaired</td></tr>
<tr><td>Obsolete machinery</td><td>Undertake technological upgradation of machinery</td></tr>
<tr><td>Defective process</td><td>Modify the existing process</td></tr>
<tr><td>Defective physical conditions of work</td><td>Improve the physical conditions of work</td></tr>
</table>
<p>If the deviation <b>cannot be corrected through managerial action</b>, the <b>standards may have to be revised</b>.</p>
"""),
("Naming the step in a case", """
<table>
<tr><th>Words in the case</th><th>Step</th></tr>
<tr><td>“A target of 500 units a day was fixed”</td><td>Setting performance standards</td></tr>
<tr><td>“Random samples were checked”, “daily reports were collected”</td><td>Measurement of actual performance</td></tr>
<tr><td>“Output was found to be 50 units short of the target”</td><td>Comparing actual performance with standards</td></tr>
<tr><td>“The shortfall was traced to an old machine”</td><td>Analysing deviations</td></tr>
<tr><td>“The machine was replaced”, “workers were trained”</td><td>Taking corrective action</td></tr>
</table>
<p>If the question asks for the <b>next</b> step, find the last step completed in the case and name the one after it.</p>
<p><b>Syllabus note.</b> Techniques of managerial control, such as budgetary control, ratio analysis and PERT/CPM, may appear in older books. The 2026–27 syllabus for this unit does not list them, so they are not covered here.</p>
"""),
],
"diagrams": [
("controlling-process", "The controlling process: five steps, with feedback that improves the standards and the next plan.", _process()),
("planning-controlling", "Planning and controlling form a cycle: planning gives the standards, and controlling gives the information for better plans.", _cycle()),
("management-by-exception", "Management by exception: only deviations beyond the permissible limit go to management.", _mbe()),
("labour-cost-chart", "An example with a 2% limit on the rise in labour cost. Only Week 4 is an exception and is reported to management.", _chart()),
],
"formulas": [
("Controlling", "ensuring that activities are performed as per plans", "sales checked against target"),
("Standard", "criterion against which actual performance is measured", "500 units a day"),
("Deviation", "actual performance − standard performance", "450 − 500 = −50 units"),
("Deviation (%)", "(deviation ÷ standard) × 100", "(−50 ÷ 500) × 100 = −10%"),
("Sample checking", "examining some pieces taken at random", "20 bulbs tested from a lot of 1,000"),
("Key result areas (KRAs)", "areas critical to the success of the organisation", "labour cost in a garment factory"),
("Critical point control", "control focuses on key result areas", "labour cost before postal charges"),
("Management by exception", "only significant deviations go to management", "limit 2%: report 5%, not 1.5%"),
("Corrective action", "step taken so that the deviation does not recur", "replacing a machine beyond repair"),
("Revision of standards", "done when the deviation cannot be corrected", "lowering an unrealistic target"),
],
"worked": [
("What is the term for the difference between standard performance and actual performance? In which step of the controlling process is it found? (1 mark)", """
<p class="ans">It is called <b>deviation</b>. It is found in the third step, <b>comparing actual performance with standards</b>.</p>
"""),
("Give any three standards that a company can use to judge the performance of its Finance and Accounting department. Why should standards be flexible? (3 marks)", """
<p class="ans"><b>Standards:</b> (i) capital expenditure, (ii) inventories, (iii) liquidity. (Flow of capital is also correct.)</p>
<p class="ans"><b>Flexibility:</b> the internal and external business environment keeps changing. Flexible standards can be modified when it changes, so performance is not judged against a figure that no longer makes sense.</p>
"""),
("“An attempt to control everything results in controlling nothing.” Name and explain the related principle with an example, and give two of its advantages. (4 marks)", """
<ol>
<li><b>Principle:</b> management by exception (control by exception).</li>
<li><b>Explanation:</b> a manager who tries to check every small deviation has no time left for the serious ones. Only significant deviations, which go beyond the permissible limit, should be brought to the notice of management.</li>
<li><b>Example:</b> if a rise of up to 2% in labour cost is acceptable, a rise of 1% is ignored by top management, but a rise of 5% is reported at once.</li>
<li><b>Advantages:</b> (i) it saves managers' time and effort, as they deal with significant deviations only; (ii) routine problems are left to subordinates, which facilitates delegation and increases their morale.</li>
</ol>
"""),
("“Planning is looking ahead and controlling is looking back.” Do you agree? Give reasons. (4 marks)", """
<p>The statement is only <b>partially correct</b>.</p>
<ol>
<li><b>Planning looks ahead:</b> plans are prepared for the future and are based on forecasts about future conditions.</li>
<li><b>Planning also looks back:</b> it is guided by past experience and by the problems identified through controlling.</li>
<li><b>Controlling looks back:</b> it reviews past activities to find deviations from the standards.</li>
<li><b>Controlling also looks ahead:</b> corrective action is taken to improve future performance.</li>
</ol>
<p class="ans">So planning and controlling are <b>both backward-looking and forward-looking</b> functions.</p>
"""),
("A furniture company's planned and actual costs for March are: labour ₹6,00,000 and ₹6,36,000; raw material ₹9,00,000 and ₹9,18,000; stationery ₹10,000 and ₹11,200. The permissible limit for any increase is 3%. (a) Calculate the deviation in each item, in rupees and per cent. (b) Which items will be reported to management under management by exception? (c) Which item is the critical point, and why? (4 marks)", """
<ol>
<li>(a) <table>
<tr><th>Item</th><th>Deviation (₹)</th><th>Deviation (%)</th></tr>
<tr><td>Labour</td><td>6,36,000 − 6,00,000 = 36,000</td><td>36,000 ÷ 6,00,000 × 100 = <b>6%</b></td></tr>
<tr><td>Raw material</td><td>9,18,000 − 9,00,000 = 18,000</td><td>18,000 ÷ 9,00,000 × 100 = <b>2%</b></td></tr>
<tr><td>Stationery</td><td>11,200 − 10,000 = 1,200</td><td>1,200 ÷ 10,000 × 100 = <b>12%</b></td></tr>
</table></li>
<li>(b) <b>Labour (6%) and stationery (12%)</b> exceed the 3% limit and are reported. Raw material (2%) is within the limit.</li>
<li>(c) <b>Labour cost</b> is the critical point. It is a key result area, and its extra ₹36,000 hurts the company far more than ₹1,200 on stationery, although the stationery percentage is higher. This is <b>critical point control</b>.</li>
</ol>
"""),
("At Sunrise Bakers, each baker is told the daily target and how the work will be appraised before the month begins. Norms for flour and butter are followed strictly, so spoilage has fallen. When a new oven made the old target too easy, the review system revealed this and the target was raised. Identify three points of importance of controlling, quoting the lines. (3 marks)", """
<ol>
<li><b>Improving employee motivation:</b> “told the daily target and how the work will be appraised before the month begins”.</li>
<li><b>Making efficient use of resources:</b> “spoilage has fallen”.</li>
<li><b>Judging accuracy of standards:</b> “the review system revealed this and the target was raised”.</li>
</ol>
"""),
("Kiran Toys fixed a target of 800 toys a day. At the end of the week the supervisor counted the output and found an average of 720 toys a day, against a permissible shortfall of 5%. The problem was traced to a moulding machine that broke down often. (a) Identify the steps of the controlling process completed, quoting the lines. (b) Is the deviation within the limit? (c) Explain the step that should follow and suggest a suitable action. (6 marks)", """
<p><b>(a) Steps completed</b></p>
<ol>
<li><b>Setting performance standards:</b> “fixed a target of 800 toys a day”.</li>
<li><b>Measurement of actual performance:</b> “the supervisor counted the output”.</li>
<li><b>Comparing actual performance with standards:</b> “found an average of 720 toys a day”, compared with the target of 800.</li>
<li><b>Analysing deviations:</b> “traced to a moulding machine that broke down often”.</li>
</ol>
<p><b>(b)</b> Deviation = 720 − 800 = −80 toys. As a percentage, 80 ÷ 800 × 100 = <b>10% shortfall</b>. This is beyond the 5% limit, so it needs attention.</p>
<p><b>(c)</b> The next step is <b>taking corrective action</b>. When a deviation goes beyond the acceptable range, management must act immediately so that it does not occur again. The cause here is defective machinery. The machine should be <b>repaired, or replaced if it cannot be repaired</b>. If managerial action cannot correct a deviation, the standard itself may have to be revised.</p>
"""),
("Explain how planning and controlling are related. Why are they called inseparable twins of management? (6 marks)", """
<ol>
<li><b>Planning provides the standards.</b> Controlling compares actual performance with standards, and these come from planning. A sales target of ₹10 lakh, for example, is set in the plan and later used to judge the month's sales.</li>
<li><b>Controlling without planning is blind.</b> If there are no standards, managers have nothing to compare with and cannot say whether performance is good or poor.</li>
<li><b>Planning without controlling is meaningless.</b> A plan does not ensure results by itself. It must be monitored, deviations found and corrections made.</li>
<li><b>They differ in nature.</b> Planning is an intellectual process that prescribes a course of action. Controlling is evaluative: it checks whether decisions have become the desired action.</li>
<li><b>Both look back and ahead.</b> Planning uses past experience to decide for the future. Controlling studies the past to improve future performance.</li>
<li><b>They reinforce each other.</b> Planning based on facts makes controlling easier and more effective. Controlling improves future planning with information from past experience.</li>
</ol>
<p class="ans">Each is incomplete and ineffective without the other, so they are called <b>inseparable twins of management</b>.</p>
"""),
],
"mistakes": [
("Calling controlling the last function", "Controlling is the end of the management process.", "It completes one cycle and gives feedback that improves planning in the next cycle."),
("Agreeing fully with “looking ahead, looking back”", "Yes, planning only looks ahead and controlling only looks back.", "Partially correct: both functions look back and ahead. Give one reason for each of the four parts."),
("Mixing up the two principles", "Critical point control means reporting only large deviations.", "Critical point control: focus on key result areas. Management by exception: report only deviations beyond the limit."),
("Wrong order of steps", "Analysing deviations, then comparing performance.", "Set → measure → compare → analyse → correct. A deviation must be found before it can be analysed."),
("Acting on every deviation", "Corrective action is always taken when there is a deviation.", "It is needed only when the deviation goes beyond acceptable limits."),
("Thinking all standards are numerical", "Standards must be set in quantitative terms only.", "Standards may be quantitative or qualitative. Precise, measurable standards are preferred."),
("Naming the point without the clue", "“The importance is motivation.”", "Name the point in full and quote the line from the case that shows it. The quotation is often asked for."),
],
"revision": [
"Controlling = ensuring that activities are performed as per plans.",
"Nature: goal-oriented, pervasive, continuous, and both backward-looking and forward-looking.",
"Controlling completes one management cycle and improves planning in the next.",
"Importance: goals, accuracy of standards, efficient use of resources, motivation, order and discipline, coordination.",
"Limitations: hard to set quantitative standards, external factors, employee resistance, cost.",
"Planning without controlling is meaningless; controlling without planning is blind.",
"Planning is prescriptive; controlling is evaluative. Both look back and ahead.",
"Process: set standards → measure → compare → analyse deviations → take corrective action.",
"Standards may be quantitative or qualitative; keep them precise and flexible.",
"Measure in the same units as the standards: observation, sample checking, performance reports.",
"Deviation = actual performance − standard performance.",
"Critical point control: focus on key result areas (KRAs).",
"Management by exception: report only deviations beyond the permissible limit.",
"Labour cost up 5% may matter more than postal charges up 15%.",
"Match the cause and the cure: obsolete machinery → technological upgradation; defective process → modify the process.",
"If managerial action cannot correct the deviation, revise the standards.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
