"""Class 12 Business Studies (054) — Chapter 6: Staffing (NCERT, CBSE 2026–27 syllabus, Part A)."""

B = 'font-weight="700"'
BLUE, GREEN, GOLD, RED = ("#dbeafe", "#1d4ed8"), ("#dcfce7", "#15803d"), ("#fef9c3", "#a16207"), ("#fee2e2", "#b42318")


def _svg(tid, title, h, body):
    return (f'<svg viewBox="0 0 480 {h}" role="img" aria-labelledby="{tid}" xmlns="http://www.w3.org/2000/svg">'
            f'<title id="{tid}">{title}</title><defs><marker id="{tid}-a" viewBox="0 0 10 10" refX="9" refY="5" '
            f'markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>'
            f'<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">{body}</g></svg>')


def _box(x, y, w, h, col, lines, fill=None):
    """Rounded box with centred lines; the first line is bold."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill or col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
    top = y + h / 2 - (len(lines) - 1) * 9.5 + 5
    for i, s in enumerate(lines):
        out += f'<text x="{x + w / 2}" y="{top + i * 19}" text-anchor="middle" {B if i == 0 else ""}>{s}</text>'
    return out


def _flow(tid, title, steps):
    """Vertical numbered flowchart."""
    out, y = "", 8
    for i, (col, head, sub) in enumerate(steps):
        out += (f'<rect x="40" y="{y}" width="400" height="48" rx="8" fill="{col[0]}" stroke="{col[1]}" stroke-width="1.6"/>'
                f'<circle cx="66" cy="{y + 24}" r="14" fill="#1e3a8a"/><text x="66" y="{y + 29}" text-anchor="middle" {B} fill="#fff">{i + 1}</text>'
                f'<text x="92" y="{y + 20}" {B} font-size="15">{head}</text><text x="92" y="{y + 39}">{sub}</text>')
        if i < len(steps) - 1:
            out += f'<path d="M240 {y + 48} V{y + 64}" fill="none" stroke="#374151" stroke-width="1.7" marker-end="url(#{tid}-a)"/>'
        y += 66
    return _svg(tid, title, y - 10, out)


def _line(d):
    return f'<path d="{d}" fill="none" stroke="#374151" stroke-width="1.7"/>'


def _tree(tid, title, root, left, right):
    """Root with two branches; each branch is (colour, [heading lines], [leaf, ...])."""
    out = _line("M240 46 V62 M118 78 V62 H362 V78") + _box(120, 8, 240, 38, GOLD, [root])
    n = max(len(left[2]), len(right[2]))
    for x, (col, head, leaves) in ((8, left), (252, right)):
        last = 150 + 42 * (len(leaves) - 1) + 17
        out += _line(f"M{x + 12} 130 V{last} " + " ".join(f"M{x + 12} {167 + 42 * i} H{x + 28}" for i in range(len(leaves))))
        out += _box(x, 78, 220, 52, col, head)
        for i, s in enumerate(leaves):
            out += (f'<rect x="{x + 28}" y="{150 + 42 * i}" width="192" height="34" rx="8" fill="#fff" stroke="{col[1]}" stroke-width="1.6"/>'
                    f'<text x="{x + 124}" y="{172 + 42 * i}" text-anchor="middle">{s}</text>')
    return _svg(tid, title, 150 + 42 * n, out)


CHAPTER = {
"slug": "staffing",
"class": "12", "subject": "Business Studies", "subject_slug": "business-studies", "number": 6,
"title": "Staffing",
"status": "draft",
"updated": "2026-12-16",
"unit": "Part A · Unit 6 · Principles and Functions of Management (Units 6–8 together: 20 marks)",
"description": "CBSE Class 12 Business Studies Chapter 6 notes: concept and importance of staffing, staffing and HRM, the staffing process, sources of recruitment, selection process, and training and development, with diagrams and model answers.",
"glance": """
<p>Organising creates the positions in an enterprise. <b>Staffing</b> fills them with suitable people and keeps them filled. This chapter explains what staffing is, why it matters, how it fits into human resource management, and the steps it follows. It then looks closely at its three main aspects: <b>recruitment, selection and training</b>. Board questions often describe a company hiring or training people and ask you to name the step, source, test or method, so learn the clue that marks each one.</p>
<ul>
  <li>Steps in the staffing process, in order.</li>
  <li>Internal and external sources of recruitment, with merits and limitations.</li>
  <li>Steps in the selection process, and what each selection test measures.</li>
  <li>Benefits of training to the organisation and to the employee; training compared with development.</li>
  <li>Identifying apprenticeship, internship, vestibule and induction training in a case.</li>
</ul>
""",
"concepts": [
("What is staffing?", """
<p><b>Staffing is the managerial function of filling, and keeping filled, the positions in the organisation structure.</b> In the simplest words, it is putting people to jobs. It begins with planning the workforce and goes on to recruitment, selection, training, development, promotion, compensation and performance appraisal.</p>
<p>Two parts of the definition earn marks:</p>
<ul>
  <li><b>Filling</b> positions: a new enterprise needs people for every job it has created.</li>
  <li><b>Keeping them filled</b>: people retire, resign, are promoted or transferred, and the business grows. So staffing is a <b>continuous</b> function.</li>
</ul>
"""),
("Importance of staffing", """
<p>Money, machines and materials produce nothing until people use them. The ability of an organisation to reach its goals therefore depends on the quality of its human resources. Proper staffing gives these benefits:</p>
<ol>
  <li><b>Competent personnel.</b> It helps to discover and obtain suitable people for various jobs.</li>
  <li><b>Higher performance.</b> It puts the <b>right person on the right job</b>.</li>
  <li><b>Continuous survival and growth.</b> It ensures this through <b>succession planning</b> for managers, so that someone is ready when a manager leaves.</li>
  <li><b>Optimum utilisation of human resources.</b> It avoids <b>overmanning</b>, which leaves people under-used and raises labour cost. It also warns management of shortages in advance, so work is not disrupted.</li>
  <li><b>Job satisfaction and morale.</b> Objective assessment and fair reward for contribution make employees feel that they are treated justly.</li>
</ol>
<p>If staffing is poor, the result is wasted materials, time and effort, with lower productivity and poor quality.</p>
"""),
("Staffing as a part of human resource management", """
<p>Staffing is performed by <b>all managers</b>. In a small organisation, managers themselves handle employees' salaries, welfare and working conditions. As the organisation grows, a separate <b>human resource department</b> is formed, with specialists in managing people. Human resource management (HRM) is wider than staffing, and <b>staffing is an inherent part of it</b>.</p>
<p>Staffing is therefore both a <b>function of management</b>, like planning or directing, and a <b>distinct functional area</b>, like marketing or finance. It is both a <b>line</b> activity and a <b>staff</b> activity: line managers perform it for their own teams, and HR specialists advise and support them.</p>
<p><b>Specialised duties of human resource management:</b></p>
<ul>
  <li>recruitment: the search for qualified people;</li>
  <li>analysing jobs and collecting information to prepare <b>job descriptions</b>;</li>
  <li>developing compensation and incentive plans;</li>
  <li>training and developing employees for efficient performance and career growth;</li>
  <li>maintaining labour relations and union–management relations;</li>
  <li>handling grievances and complaints;</li>
  <li>providing for the social security and welfare of employees;</li>
  <li>defending the company in lawsuits and avoiding legal complications.</li>
</ul>
<p><b>How HRM evolved.</b> With the trade union movement came the <b>labour welfare officer</b>, whose role was limited to basic welfare. The factory system employed thousands under one roof, so the <b>personnel officer</b> and then the <b>personnel manager</b> were appointed to handle hiring and employee matters. The human relations approach recognised people as the most valuable resource, and the role grew into that of the <b>human resource manager</b>.</p>
"""),
("The staffing process", """
<ol>
  <li><b>Estimating manpower requirements.</b> The organisation finds out how many persons it needs and of what type. <b>Workload analysis</b> shows the number and types of people needed for the planned work. <b>Workforce analysis</b> shows the number and types already available. Comparing the two shows whether the organisation is understaffed, overstaffed or optimally staffed. The need is then turned into a job description and a profile of the desired candidate: qualifications, experience and personality.</li>
  <li><b>Recruitment.</b> Prospective employees are searched for and stimulated to apply, giving a pool of candidates.</li>
  <li><b>Selection.</b> The best are chosen from that pool.</li>
  <li><b>Placement and orientation.</b> <b>Orientation</b> (or induction) introduces the selected employee to other employees and to the rules and policies of the organisation. <b>Placement</b> means the employee occupies the position for which he or she was selected.</li>
  <li><b>Training and development.</b> Employees' competence is raised and opportunities for career advancement are provided.</li>
  <li><b>Performance appraisal.</b> Current or past performance is evaluated against <b>predetermined standards</b>, and feedback is given. The employee must know the standards in advance.</li>
  <li><b>Promotion and career planning.</b> Employees are placed in positions of increased responsibility, usually with more pay and job satisfaction.</li>
  <li><b>Compensation.</b> Wages and salaries are fixed. <b>Direct</b> payments include wages, salaries, incentives, commissions and bonuses. <b>Indirect</b> payments are benefits such as employer-paid insurance and vacations.</li>
</ol>
<p>Direct payments may be <b>time based</b> (daily, weekly, monthly or annual) or <b>performance based</b> (for example, by piece work).</p>
<p><b>Step 1 in numbers.</b> A workshop plans 6,000 units a month and one worker makes 200, so it needs 6,000 ÷ 200 = 30 workers (workload analysis). It has 24 workers, of whom 2 are about to retire, leaving 22 (workforce analysis). It is understaffed by 8 and must fill 8 positions.</p>
<p>In small organisations, where the line manager does everything, steps 6 to 8 also form part of the staffing process.</p>
<p>Of these, <b>recruitment, selection and training</b> are called the three <b>aspects of staffing</b>.</p>
"""),
("Recruitment: meaning and internal sources", """
<p><b>Recruitment is the process of searching for prospective employees and stimulating them to apply for jobs in the organisation.</b> It covers identifying the possible sources of labour, judging how suitable they are, choosing the best ones and inviting applications.</p>
<p>There are two <b>internal sources</b>:</p>
<ul>
  <li><b>Transfer</b>: shifting an employee from one job, department or shift to another, usually <b>without a substantial change in responsibilities and status</b>. It is a <b>horizontal</b> movement.</li>
  <li><b>Promotion</b>: shifting an employee to a higher position with more responsibility, status, facilities and pay. It is a <b>vertical</b> movement.</li>
</ul>
<table>
<tr><th>Merits of internal sources</th><th>Limitations of internal sources</th></tr>
<tr><td><b>Motivates employees</b> to improve; one promotion at a higher level leads to a chain of promotions below</td><td><b>No fresh talent</b>: complete reliance on internal sources risks “inbreeding”, as no new blood comes in</td></tr>
<tr><td><b>Simpler, more reliable selection</b>, as candidates are already known to the organisation</td><td><b>Lethargy</b>: employees may slacken if they are sure of time-bound promotions</td></tr>
<tr><td><b>Transfers train</b> employees for higher jobs, and insiders need no induction training</td><td><b>Not possible for a new enterprise</b>, and no organisation can fill all its vacancies this way</td></tr>
<tr><td><b>Adjusts the workforce</b> by moving people from surplus to shortage departments</td><td><b>Less competition</b>: the spirit of competition among employees may be hampered</td></tr>
<tr><td><b>Cheaper</b> than outside recruitment</td><td><b>Lower productivity</b> if transfers are frequent</td></tr>
</table>
"""),
("External sources of recruitment", """
<ol>
  <li><b>Direct recruitment.</b> A notice on the enterprise's notice board gives details of the jobs. Job seekers assemble on the stated date and selection is done on the spot. It suits <b>casual vacancies of unskilled or semi-skilled workers</b>, who are paid on a daily-wage basis. It is cheap and useful in a rush of work.</li>
  <li><b>Casual callers.</b> Reputed organisations keep a <b>database of unsolicited applications</b> and screen it when vacancies arise. This reduces the cost of recruitment.</li>
  <li><b>Advertisement.</b> Notices in newspapers or trade and professional journals are used mostly for senior positions. The choice is wide, but a <b>flood of responses</b>, often from quite unsuitable candidates, may follow.</li>
  <li><b>Employment exchanges.</b> Run by the government, they link job seekers and employers, mainly for unskilled and skilled operative jobs. Their records are often not up to date.</li>
  <li><b>Placement agencies and management consultants.</b> Placement agencies match employers with job seekers across the country, for a fee. Management consultancy firms specialise in <b>middle and top-level executives</b>.</li>
  <li><b>Campus recruitment.</b> Firms keep in close touch with colleges, technical and management institutes to recruit for professional and technical jobs.</li>
  <li><b>Recommendations of employees.</b> Present employees, or their friends and relatives, introduce applicants whose background is fairly well known.</li>
  <li><b>Labour contractors.</b> They supply unskilled workers at short notice. If the contractor leaves, the workers he supplied may follow.</li>
  <li><b>Advertising on television.</b> The job and the profile of the organisation are telecast together.</li>
  <li><b>Web publishing.</b> Job websites carry details of both job seekers and openings.</li>
</ol>
<table>
<tr><th>Merits of external sources</th><th>Limitations of external sources</th></tr>
<tr><td><b>Qualified personnel</b>: attracts trained people</td><td><b>Dissatisfaction among existing staff</b>, who feel their chances of promotion are reduced</td></tr>
<tr><td><b>Wider choice</b> for management</td><td><b>Lengthy process</b>: vacancies are notified and applications awaited</td></tr>
<tr><td><b>Fresh talent</b> when insiders lack the skill</td><td><b>Costly process</b>: advertising and processing applications cost money</td></tr>
<tr><td><b>Competitive spirit</b>: insiders work harder to match outsiders</td><td></td></tr>
</table>
"""),
("Selection: meaning and process", """
<p><b>Selection is the process of identifying and choosing the best person out of a number of prospective candidates for a job.</b> Candidates pass through a series of stages and the unsuitable ones are dropped, so it is often described as a negative process. Recruitment, which tries to attract as many applicants as possible, is described as a positive one.</p>
<ol>
  <li><b>Preliminary screening.</b> Unqualified or unfit job seekers are eliminated on the basis of the <b>application forms</b>. A preliminary interview may reject misfits for reasons that did not appear in the form.</li>
  <li><b>Selection tests.</b> These are paper-and-pencil tests or exercises that measure certain characteristics, from manual skill to intelligence and personality.</li>
  <li><b>Employment interview.</b> A formal, in-depth conversation to judge the applicant's suitability. The applicant can also seek information from the interviewer.</li>
  <li><b>Reference and background checks.</b> Referees such as previous employers, teachers and known persons are contacted to verify information.</li>
  <li><b>Selection decision.</b> The final choice is made from those who passed the tests, interviews and checks. The views of the <b>concerned manager</b> are considered, as he or she will be responsible for the new employee.</li>
  <li><b>Medical examination.</b> It comes <b>after the decision but before the job offer</b>. The offer is made only if the candidate is declared fit.</li>
  <li><b>Job offer.</b> A <b>letter of appointment</b> confirms the offer and gives a date by which the person must report for duty.</li>
  <li><b>Contract of employment.</b> After acceptance, the candidate fills in an <b>attestation form</b> with certain vital details, which are kept for future reference. A written contract sets out job title, duties, date of joining, pay, allowances, hours of work, leave rules, grievance and disciplinary procedures, and termination.</li>
</ol>
"""),
("Selection tests", """
<table>
<tr><th>Test</th><th>What it measures</th><th>Example</th></tr>
<tr><td><b>Intelligence test</b></td><td>Level of intelligence (IQ); ability to learn, judge and decide</td><td>Reasoning questions for trainee managers</td></tr>
<tr><td><b>Aptitude test</b></td><td><b>Potential</b> for learning new skills</td><td>Can this beginner learn to code?</td></tr>
<tr><td><b>Personality test</b></td><td>Emotions, reactions, maturity and value system; overall personality, so it is hard to design and apply</td><td>How a candidate reacts to pressure</td></tr>
<tr><td><b>Trade test</b></td><td><b>Existing</b> skills, knowledge and proficiency in a trade</td><td>A typist types a page</td></tr>
<tr><td><b>Interest test</b></td><td>Pattern of interests or involvement</td><td>Which kinds of work a person enjoys</td></tr>
</table>
<p>Aptitude looks at what a person <b>can become</b> able to do. A trade test looks at what a person <b>can already</b> do.</p>
"""),
("Training and development: meaning and importance", """
<p><b>Training</b> is any process by which the aptitudes, skills and abilities of employees to perform <b>specific jobs</b> are increased. <b>Development</b> refers to learning opportunities designed to help employees <b>grow</b>. <b>Education</b> is the process of increasing the knowledge and understanding of employees; it is broader than training.</p>
<table>
<tr><th>Basis</th><th>Training</th><th>Development</th></tr>
<tr><td><b>Meaning</b></td><td>Process of increasing knowledge and skills</td><td>Process of learning and growth</td></tr>
<tr><td><b>Purpose</b></td><td>To enable the employee to do the job better</td><td>To enable the overall growth of the employee</td></tr>
<tr><td><b>Orientation</b></td><td>Job oriented</td><td>Career oriented</td></tr>
</table>
<p><b>Benefits to the organisation</b></p>
<ul>
  <li>Training is <b>systematic learning</b>. It is better than hit-and-trial methods, which waste effort and money.</li>
  <li>It raises <b>productivity</b> in quantity and quality, leading to higher profits.</li>
  <li>It equips the <b>future manager</b> to take over in an emergency.</li>
  <li>It raises morale and reduces <b>absenteeism and employee turnover</b>.</li>
  <li>It helps in responding to a <b>fast-changing</b> environment, technological and economic.</li>
</ul>
<p><b>Benefits to the employee</b></p>
<ul>
  <li>Better skills and knowledge lead to a <b>better career</b>.</li>
  <li>Better performance helps the employee to <b>earn more</b>.</li>
  <li>The employee handles machines more efficiently, so there are <b>fewer accidents</b>.</li>
  <li><b>Satisfaction and morale</b> increase.</li>
</ul>
"""),
("Methods of training", """
<p><b>On-the-job methods</b> are used <b>at the workplace</b> while the employee is doing the job: <b>learning by doing</b>. <b>Off-the-job methods</b> are used <b>away from the workplace</b>: <b>learning before doing</b>.</p>
<p><b>On the job</b></p>
<ul>
  <li><b>Apprenticeship training.</b> The trainee works under a <b>master worker</b> for a fixed period to acquire a higher level of skill. It suits skilled trades such as plumbers, electricians and iron workers.</li>
  <li><b>Internship training.</b> A <b>joint programme</b> in which educational institutions and business firms cooperate. Students continue their studies and also work for some time in a factory or office to gain practical knowledge.</li>
  <li><b>Coaching.</b> The superior guides and instructs the trainee as a coach, sets agreed goals and reviews progress periodically.</li>
  <li><b>Job rotation.</b> The trainee is shifted from one department or job to another and gets a broader understanding of the business.</li>
</ul>
<p><b>Off the job</b></p>
<ul>
  <li><b>Vestibule training.</b> Employees learn on the <b>actual type of equipment</b> they will use, but <b>away from the work floor</b>, in a room set up like the real workplace. It suits sophisticated machinery, where a learner's error on the shop floor would be costly or dangerous.</li>
  <li><b>Classroom lectures or conferences</b> convey specific information, rules, procedures or methods.</li>
  <li><b>Films</b> demonstrate skills that other methods cannot show easily.</li>
  <li><b>Case study.</b> Trainees analyse real problems that managers have faced and suggest solutions.</li>
  <li><b>Computer modelling</b> imitates the realities of a job, so mistakes can be made without real-life cost.</li>
  <li><b>Programmed instruction</b> breaks information into meaningful units, arranged from simple to complex, with questions to answer along the way.</li>
</ul>
<p><b>Induction training</b> is given to a <b>new employee</b> on joining. It introduces colleagues, superiors and subordinates, and the rules and policies of the organisation. It helps the person settle in quickly. It does not teach the technical skill of the job.</p>
"""),
],
"diagrams": [
("staffing-process", "The staffing process: eight steps in order. Steps 2, 3 and 5 are the three aspects of staffing.",
 _flow("t-sp", "Flowchart of the eight steps of the staffing process", [
    (GOLD, "Estimating manpower requirements", "how many people, and of what type?"),
    (GREEN, "Recruitment", "create a pool of candidates"),
    (GREEN, "Selection", "choose the best from the pool"),
    (BLUE, "Placement and orientation", "occupy the post; meet people, learn rules"),
    (GREEN, "Training and development", "raise skills; help employees to grow"),
    (BLUE, "Performance appraisal", "compare performance with set standards"),
    (BLUE, "Promotion and career planning", "move to greater responsibility"),
    (BLUE, "Compensation", "direct and indirect payments"),
 ])),
("recruitment-sources", "Sources of recruitment: two internal and ten external.",
 _tree("t-rs", "Tree chart of internal and external sources of recruitment", "Sources of recruitment",
       (GREEN, ["Internal sources", "within the organisation"], ["Transfer", "Promotion"]),
       (BLUE, ["External sources", "outside the organisation"], ["Direct recruitment", "Casual callers", "Advertisement", "Employment exchange",
        "Agencies, consultants", "Campus recruitment", "Employees' referrals", "Labour contractors", "Television", "Web publishing"]))),
("selection-process", "The selection process: the medical examination comes after the decision and before the job offer.",
 _flow("t-se", "Flowchart of the eight steps of the selection process", [
    (GOLD, "Preliminary screening", "unfit candidates dropped from the forms"),
    (GOLD, "Selection tests", "intelligence, aptitude, trade and others"),
    (GOLD, "Employment interview", "formal, in-depth conversation"),
    (GOLD, "Reference and background checks", "verify the information given"),
    (GREEN, "Selection decision", "concerned manager's view is considered"),
    (BLUE, "Medical examination", "fitness test before the job offer"),
    (BLUE, "Job offer", "letter of appointment, reporting date"),
    (BLUE, "Contract of employment", "terms and conditions in writing"),
 ])),
("training-methods", "Methods of training. Vestibule is off the job; apprenticeship and internship are on the job.",
 _tree("t-tm", "Tree chart of on-the-job and off-the-job methods of training", "Methods of training",
       (GREEN, ["On the job", "learning by doing"], ["Apprenticeship", "Internship", "Coaching", "Job rotation"]),
       (BLUE, ["Off the job", "learning before doing"], ["Vestibule training", "Lectures, conferences", "Films", "Case study",
        "Computer modelling", "Programmed instruction"]))),
],
"formulas": [
("Staffing", "filling, and keeping filled, positions in the structure", "hiring a supervisor when one retires"),
("Workload analysis", "number and type of people needed", "6,000 units ÷ 200 per worker = 30 workers"),
("Workforce analysis", "number and type of people available", "24 workers − 2 retiring = 22"),
("Recruitment", "searching for candidates and stimulating them to apply", "campus visit, job website"),
("Transfer", "horizontal shift; similar status", "Delhi branch → Jaipur branch, same post"),
("Promotion", "vertical shift; more responsibility and pay", "salesperson → sales supervisor"),
("Selection", "choosing the best person from the candidates", "screening, tests, interview"),
("Orientation (induction)", "introducing employee to people, rules, policies", "first-day office tour"),
("Training", "increasing skills for a specific job", "learning a new billing software"),
("Development", "learning opportunities for overall growth", "leadership programme"),
("Vestibule training", "real type of equipment, away from the work floor", "separate room with the same type of machines"),
("Performance appraisal", "performance judged against set standards", "yearly review with feedback"),
],
"worked": [
("Which selection test would you use to find (a) whether a fresh graduate can learn a new programming language, and (b) how well an experienced welder can weld? (1 mark)", """
<p class="ans">(a) <b>Aptitude test</b>: it measures the potential for learning new skills. (b) <b>Trade test</b>: it measures existing skill and proficiency.</p>
"""),
("“Staffing is a continuous function.” Do you agree? Give reasons. (3 marks)", """
<p class="ans">Yes. Staffing means filling <b>and keeping filled</b> the positions in the organisation structure. Existing employees retire, resign, or are promoted and transferred, so their posts fall vacant. Growth and new technology also create new jobs and the need for fresh skills. An organisation must therefore keep recruiting, selecting and training people throughout its life, and not only when it is set up.</p>
"""),
("State any three benefits of training to the employees. (3 marks)", """
<ol>
<li><b>Better career:</b> improved skills and knowledge open up better career opportunities.</li>
<li><b>Higher earnings:</b> improved performance helps the individual to earn more.</li>
<li><b>Fewer accidents:</b> a trained employee handles machines more efficiently and so is less prone to accidents.</li>
</ol>
<p>(Increased satisfaction and morale is also correct.) The question asks about <b>employees</b>, so do not write benefits such as higher profits.</p>
"""),
("Zenith Lifts has installed costly computer-controlled machines. Management does not want workers to learn on the shop floor, as errors could cause accidents and damage. It sets up a separate room with the same type of machines. (a) Name the training method. (b) Is it on the job or off the job? (c) Give two reasons why it suits this case. (4 marks)", """
<ol>
<li>(a) <b>Vestibule training</b>. The clue is the same type of equipment in a separate room.</li>
<li>(b) It is an <b>off-the-job</b> method, because learning takes place away from the actual work floor.</li>
<li>(c) <b>Safety and cost:</b> errors made while learning do not cause accidents or damage on the shop floor.</li>
<li><b>Realistic learning:</b> workers handle the type of sophisticated machine they will later use, and regular production is not disturbed.</li>
</ol>
"""),
("Distinguish between training and development on any four bases. (4 marks)", """
<table>
<tr><th>Basis</th><th>Training</th><th>Development</th></tr>
<tr><td><b>Meaning</b></td><td>Process of increasing knowledge and skills</td><td>Process of learning and growth</td></tr>
<tr><td><b>Purpose</b></td><td>To help the employee do the present job better</td><td>To help the overall growth of the employee</td></tr>
<tr><td><b>Orientation</b></td><td>Job oriented</td><td>Career oriented</td></tr>
<tr><td><b>Scope</b></td><td>Narrower: limited to the skills of a specific job</td><td>Wider: includes training and the growth of personality</td></tr>
</table>
"""),
("A garment firm plans to make 9,000 shirts next month. One tailor can stitch 150 shirts a month. The firm has 52 tailors, of whom 4 have resigned and will leave this week. (a) How many tailors must it arrange? (b) Name the step of the staffing process and the two analyses used. (c) Suggest one suitable external source, with a reason. (4 marks)", """
<ol>
<li>(a) Tailors needed = 9,000 ÷ 150 = <b>60</b>. Tailors available = 52 − 4 = <b>48</b>. Shortage = 60 − 48 = <b>12 tailors</b>.</li>
<li>(b) The step is <b>estimating manpower requirements</b>. The need of 60 comes from <b>workload analysis</b>, and the 48 available from <b>workforce analysis</b>.</li>
<li>(c) <b>Employment exchange</b>: it keeps records of job seekers and is suitable for skilled operative jobs such as tailoring. (Recommendations of present employees is also acceptable, as the applicants' background is known.)</li>
</ol>
"""),
("“Filling vacancies from within is cheaper, but it cannot be the only source.” Explain three merits and three limitations of internal sources of recruitment. (6 marks)", """
<p>Internal sources are <b>transfers</b> and <b>promotions</b>.</p>
<p><b>Merits</b></p>
<ol>
<li><b>Motivation:</b> a promotion at a higher level leads to a chain of promotions below. Employees improve their performance and stay loyal in the hope of rising.</li>
<li><b>Simpler selection:</b> candidates are already known to the organisation, so their evaluation is more reliable and no induction training is needed.</li>
<li><b>Economy:</b> no money is spent on advertisements or agencies. Surplus staff can also be shifted to departments that are short of people.</li>
</ol>
<p><b>Limitations</b></p>
<ol>
<li><b>No fresh talent:</b> new ideas do not enter the organisation, and complete reliance leads to inbreeding.</li>
<li><b>Lethargy:</b> employees may not work hard if they are sure of time-bound promotions.</li>
<li><b>Limited use:</b> a new enterprise has no employees to promote or transfer, and no organisation can fill all its vacancies from within.</li>
</ol>
<p class="ans">So an organisation should use <b>both</b> sources: internal ones for economy and motivation, and external ones for fresh talent and wider choice.</p>
"""),
("Ananya applied for the post of accounts officer. Her application form was checked, she took a written test, and she then had a formal, in-depth conversation with a panel. The firm next wrote to her former employer to verify her details. Identify the four steps completed, quoting the clues, and explain the steps that remain. (6 marks)", """
<p><b>Steps completed</b></p>
<ol>
<li><b>Preliminary screening:</b> “application form was checked”.</li>
<li><b>Selection test:</b> “took a written test”.</li>
<li><b>Employment interview:</b> “formal, in-depth conversation with a panel”.</li>
<li><b>Reference and background check:</b> “wrote to her former employer”.</li>
</ol>
<p><b>Steps that remain</b></p>
<ol start="5">
<li><b>Selection decision:</b> the final choice is made from those who passed the earlier stages. The views of the concerned manager are considered.</li>
<li><b>Medical examination:</b> she takes a medical fitness test before the offer is made.</li>
<li><b>Job offer:</b> if she is fit, a letter of appointment is given, with a date for reporting on duty.</li>
<li><b>Contract of employment:</b> after she accepts, the attestation form is filled in. A written contract then sets out job title, duties, pay, hours of work, leave and termination rules.</li>
</ol>
"""),
],
"mistakes": [
("Recruitment and selection mixed up", "Recruitment means choosing the best candidate.", "Recruitment searches for candidates and stimulates them to apply. Selection chooses the best from them."),
("Aptitude and trade tests swapped", "A trade test measures the potential to learn new skills.", "An aptitude test measures potential to learn. A trade test measures existing skill."),
("Medical examination in the wrong place", "Job offer, then medical examination.", "Selection decision → medical examination → job offer → contract of employment."),
("Vestibule training misplaced", "Vestibule training is on the job because real machines are used.", "It is off the job: the same type of equipment is used, but away from the work floor."),
("Apprenticeship and internship confused", "An internship trains a plumber under a master worker.", "Master worker and skilled trade: apprenticeship. Institute and firm cooperating for students: internship."),
("Benefits listed for the wrong party", "Writing “higher profits” as a benefit of training to the employee.", "Higher profits go to the organisation. For the employee write better career, higher earnings, fewer accidents, more satisfaction."),
("Training and development treated as one", "Development teaches the skills of a specific job.", "Training is job oriented. Development is career oriented and aims at overall growth."),
],
"revision": [
"Staffing = filling, and keeping filled, the positions in the organisation structure; it is continuous.",
"Importance: competent personnel, higher performance, survival and growth, optimum utilisation, job satisfaction and morale.",
"Staffing is a part of HRM, and it is both a line and a staff activity.",
"Evolution: labour welfare officer → personnel officer → personnel manager → human resource manager.",
"Process: estimate → recruit → select → place and orient → train → appraise → promote → compensate.",
"Workload analysis = people needed; workforce analysis = people available.",
"Three aspects of staffing: recruitment, selection and training.",
"Internal sources: transfer (horizontal) and promotion (vertical).",
"External merits: qualified personnel, wider choice, fresh talent, competitive spirit.",
"External limitations: dissatisfaction among existing staff, lengthy process, costly process.",
"Clues: notice board = direct recruitment; unsolicited applications = casual callers; institutes = campus recruitment.",
"Selection: screening → tests → interview → reference checks → decision → medical → job offer → contract.",
"Tests: intelligence (IQ), aptitude (potential), personality (emotions, values), trade (existing skill), interest.",
"On the job: apprenticeship, internship, coaching, job rotation. Learning by doing.",
"Off the job: vestibule, lectures, films, case study, computer modelling, programmed instruction. Learning before doing.",
"Training is job oriented; development is career oriented; induction introduces a new employee to people and rules.",
],
"practice": [
("resources/business-xii.html", "Class 12 Business Studies resources"),
("mock-zone/", "Mock Zone: practice papers"),
("formula-board/", "Formula Board revision cards"),
],
}
