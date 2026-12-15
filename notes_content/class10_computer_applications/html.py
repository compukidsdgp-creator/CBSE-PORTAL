"""Class 10 Computer Applications (165) — Chapter 2: HTML (CBSE 2026–27 syllabus, Unit 2: HTML, 25 marks)."""
import html as _h
import re as _re


def _listing(m):
    """A code listing: each line keeps its indent, and long lines wrap with a hanging indent on phones."""
    rows = []
    for ln in m.group(1).split("\n"):
        pad = len(ln) - len(ln.lstrip())
        rows.append(f'<span style="display:block;padding-left:{pad + 3}ch;text-indent:-3ch">{_h.escape(ln.strip(), quote=False)}</span>')
    return ('<p class="eq" style="font-family:Consolas,Menlo,monospace;font-size:.9rem;line-height:1.6;white-space:normal;overflow-wrap:anywhere">'
            + "\n".join(rows) + "</p>")


def _fmt(s):
    """[[code]] = inline code, ~~~ blocks = code listing. Keeps the HTML tags shown on the page readable in this file."""
    s = _re.sub(r"~~~\n(.*?)\n~~~", _listing, s, flags=_re.S)
    return _re.sub(r"\[\[(.*?)\]\]", lambda m: '<code style="font-family:Consolas,Menlo,monospace;font-size:.92em;font-weight:600;overflow-wrap:anywhere">'
                   + _h.escape(m.group(1), quote=False) + "</code>", s)


CHAPTER = {
"slug": "html",
"class": "10", "subject": "Computer Applications", "subject_slug": "computer-applications", "number": 2,
"title": "HTML",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Unit 2 · HTML (25 marks)",
"description": "CBSE Class 10 Computer Applications (165) HTML notes: page structure, text tags, lists, font, images, audio and video, tables with rowspan and colspan, forms, links and CSS — with tested code, output diagrams and model answers.",
"glance": _fmt("""
<p>HTML is the largest theory unit: 25 of the 50 theory marks. You learn to build a web page with tags, then style it with CSS. Questions ask you to write code, correct code, or predict its output, so spelling and punctuation matter. Type every example in a text editor and open it in a browser; seeing the output is the quickest way to remember a tag.</p>
<ul>
  <li>Attributes of [[<body>]] and [[<font>]], and the comment syntax.</li>
  <li>Lists with [[type]] and [[start]].</li>
  <li>Tables with [[rowspan]] and [[colspan]].</li>
  <li>Links, images, audio, video, [[<sub>]] and [[<sup>]].</li>
  <li>Form controls, and CSS rules for colour, font and border.</li>
</ul>
"""),
"concepts": [(t, _fmt(b)) for t, b in [
("What HTML is, and how to make a page", """
<p><b>HTML (HyperText Markup Language)</b> is the language used to create web pages. It is a markup language, not a programming language: it marks what each part of the page <i>is</i>, such as a heading, a list or a link.</p>
<ol>
  <li>Type the code in a text editor such as Notepad.</li>
  <li>Save the file with the extension <b>.html</b> or <b>.htm</b>.</li>
  <li>Open the file in a web browser to see the page.</li>
  <li>After a change, save again and <b>refresh</b> the browser.</li>
</ol>
"""),
("Tags, elements and attributes", """
<p>A <b>tag</b> is a keyword in angle brackets. An <b>element</b> is the opening tag, its content and the closing tag together. An <b>attribute</b> gives extra information about an element. It is written as name="value" <b>inside the opening tag</b>.</p>
~~~
<font color="red">Hello</font>
~~~
<ul>
  <li><b>Container tags</b> have an opening and a closing tag, e.g. [[<p>…</p>]].</li>
  <li><b>Empty tags</b> have no content and no closing tag, e.g. [[<br>]], [[<hr>]], [[<img>]], [[<input>]].</li>
</ul>
<p>Tag names are not case-sensitive. Close nested tags in reverse order: [[<b><i>Hi</i></b>]].</p>
"""),
("Structure of an HTML document", """
~~~
<html>
<head>
  <title>My School</title>
</head>
<body>
  <h1>Welcome</h1>
</body>
</html>
~~~
<p>[[<html>]] encloses the whole page. [[<head>]] holds information about the page. [[<title>]], written inside the head, gives the text on the browser tab. [[<body>]] holds everything shown in the browser window (Fig. 1).</p>
<p>Attributes of [[<body>]]:</p>
<table>
<tr><th>Attribute</th><th>What it sets</th></tr>
<tr><td>bgcolor</td><td>Background colour of the page</td></tr>
<tr><td>background</td><td>Background image (its file name)</td></tr>
<tr><td>text</td><td>Colour of the text</td></tr>
<tr><td>link</td><td>Colour of unvisited links</td></tr>
<tr><td>vlink</td><td>Colour of visited links</td></tr>
<tr><td>alink</td><td>Colour of an active link, i.e. while it is being clicked</td></tr>
</table>
<p>A colour may be a name ([[red]]) or a hexadecimal code ([[#FF0000]]), written as # with two digits each for red, green and blue. In code, always use the American spelling <b>color</b>.</p>
"""),
("Text tags", """
<ul>
  <li>[[<h1>]] to [[<h6>]]: headings. h1 is the largest, h6 the smallest.</li>
  <li>[[<p>]]: paragraph, with space before and after.</li>
  <li>[[<br>]]: line break, with no extra space. [[<hr>]]: horizontal line.</li>
  <li>[[<b>]] bold, [[<i>]] italic, [[<u>]] underlined.</li>
  <li>[[<sub>]] lowers text: [[H<sub>2</sub>O]] shows H₂O. [[<sup>]] raises it: [[x<sup>2</sup>]] shows x².</li>
  <li>[[<!-- note -->]]: a <b>comment</b>. The browser does not display it. It explains the code to people who read it later.</li>
</ul>
<p>A browser treats several spaces or line breaks in the code as one space, so use [[<br>]] or [[<p>]] to start a new line.</p>
<p>The <b>font tag</b> changes how text looks. [[face]] sets the typeface, [[size]] takes 1 to 7 (default 3) and [[color]] sets the colour.</p>
~~~
<font face="Arial" size="5" color="blue">Notice</font>
~~~
"""),
("Lists", """
<ul>
  <li><b>Unordered list</b> [[<ul>]]: bullets, used when order does not matter. [[type]] is disc (default), circle or square.</li>
  <li><b>Ordered list</b> [[<ol>]]: numbered, for steps or ranks. [[type]] is 1 (default), A, a, I or i. [[start]] gives the starting position and is always a <b>number</b>.</li>
  <li><b>Definition list</b> [[<dl>]]: terms with meanings. [[<dt>]] is the term and [[<dd>]] its description.</li>
</ul>
<p>Each item of [[<ul>]] and [[<ol>]] goes in [[<li>]]. With [[type="A" start="3"]] the first label is C, the third letter (Fig. 2).</p>
~~~
<ol type="A" start="3">
  <li>Pen</li>
  <li>Book</li>
</ol>
~~~
<p>For a <b>nested list</b>, write the inner list inside an [[<li>]] of the outer one, before that item closes:</p>
~~~
<ol>
  <li>Fruits
    <ul><li>Mango</li><li>Apple</li></ul>
  </li>
  <li>Grains</li>
</ol>
~~~
"""),
("Images, audio and video", """
~~~
<img src="flag.jpg" width="200" height="120"
     alt="Indian flag">
~~~
<p>[[src]] is the source, i.e. the file name or address. [[width]] and [[height]] are in pixels. [[alt]] is the alternative text shown if the image cannot load; screen readers also read it aloud to blind users.</p>
~~~
<audio controls>
  <source src="song.mp3" type="audio/mpeg">
</audio>
<video width="320" height="240" controls>
  <source src="lab.mp4" type="video/mp4">
</video>
~~~
<p>[[controls]] shows the play, pause and volume buttons. Text placed before [[</audio>]] or [[</video>]] appears only in browsers that do not support the tag.</p>
"""),
("Tables", """
<p>[[<table>]] holds the table, [[<tr>]] makes a row, [[<th>]] a heading cell (bold and centred) and [[<td>]] a data cell. Add [[border="1"]] to show the lines. A table is written <b>row by row</b>.</p>
<ul>
  <li>[[colspan="2"]]: the cell stretches across 2 <b>columns</b> (sideways).</li>
  <li>[[rowspan="2"]]: the cell stretches down 2 <b>rows</b>.</li>
</ul>
~~~
<table border="1">
  <tr><th rowspan="2">Name</th>
      <th colspan="2">Marks</th></tr>
  <tr><th>Theory</th><th>Practical</th></tr>
  <tr><td>Asha</td><td>45</td><td>48</td></tr>
</table>
~~~
<p>Row 2 has only two cells because “Name” already fills its first place (Fig. 3). Check each row this way: add the columns its cells cover and any place filled from the row above. Every row must give the same total, here 3.</p>
"""),
("Links", """
<p>A <b>hyperlink</b> is text or an image that opens another page, or another part of the same page, when clicked. Links join separate pages into a website. They use the anchor tag [[<a>]]; [[href]] (hypertext reference) gives the destination.</p>
~~~
<a href="about.html">About us</a>
<a href="https://www.cbse.gov.in">CBSE</a>
<a href="mailto:info@example.com">Write to us</a>
<a href="index.html"><img src="home.png" alt="Home"></a>
~~~
<p>The third opens the user's email program with the address filled in. The fourth makes an image the link. To jump within a page, give the target element an [[id]], as in [[<h2 id="fees">]], and link to it with [[<a href="#fees">]].</p>
<p>[[target]] decides where the page opens: [[_self]] (same tab, the default), [[_blank]] (new tab or window), [[_parent]] (parent frame) or [[_top]] (full window, out of all frames).</p>
"""),
("Forms", """
<p>A <b>form</b> collects data from the user. Its controls are written inside [[<form>]]. [[name]] identifies the data sent to the server. [[value]] is the data sent for a radio button or checkbox (Fig. 4).</p>
<table>
<tr><th>Control</th><th>Code</th></tr>
<tr><td>Text box</td><td>[[<input type="text" name="sname">]]</td></tr>
<tr><td>Password (typing is hidden)</td><td>[[<input type="password" name="pw">]]</td></tr>
<tr><td>Radio button (choose one)</td><td>[[<input type="radio" name="cls" value="X">]]</td></tr>
<tr><td>Checkbox (choose any number)</td><td>[[<input type="checkbox" name="club" value="Art">]]</td></tr>
<tr><td>Combo box (drop-down)</td><td>[[<select name="city">]] with [[<option>]] items</td></tr>
<tr><td>List (several items visible)</td><td>[[<select name="city" size="3">]] with [[<option>]] items</td></tr>
<tr><td>Submit button</td><td>[[<input type="submit" value="Send">]]</td></tr>
</table>
<p>Radio buttons of one question must share the <b>same name</b>; otherwise several can be selected together.</p>
"""),
("Cascading Style Sheets (CSS)", """
<p><b>CSS</b> controls how a page looks, while HTML gives its structure. One style can be applied to many elements, so a design is quick to change and stays uniform. A rule has a <b>selector</b> and <b>property: value;</b> pairs inside braces.</p>
~~~
<style>
  h1 { color: red; text-align: center; }
</style>
~~~
<p>CSS can be written in three places:</p>
<ul>
  <li><b>Inline</b>, for one element: [[<p style="color: green;">]].</li>
  <li><b>Internal</b>, for one page: a [[<style>]] block inside the head, as above.</li>
  <li><b>External</b>, for many pages: a separate .css file, joined by writing [[<link rel="stylesheet" href="my.css">]] in the head.</li>
</ul>
<table>
<tr><th>Property</th><th>Example and meaning</th></tr>
<tr><td>color</td><td>[[color: blue;]] text colour</td></tr>
<tr><td>background-color</td><td>[[background-color: yellow;]]</td></tr>
<tr><td>border-style</td><td>[[border-style: solid;]] also dotted, dashed, double, none</td></tr>
<tr><td>margin</td><td>[[margin: 20px;]] space outside the border</td></tr>
<tr><td>width, height</td><td>[[width: 200px; height: 80px;]]</td></tr>
<tr><td>outline</td><td>[[outline: 2px solid red;]] a line outside the border; it takes up no space</td></tr>
<tr><td>font-family, font-style, font-size</td><td>[[font-family: Arial; font-style: italic; font-size: 16px;]]</td></tr>
<tr><td>text-align</td><td>[[text-align: right;]] also left, center, justify</td></tr>
<tr><td>float</td><td>[[float: left;]] moves an element to the left; text wraps around it</td></tr>
</table>
<p>Fig. 5 shows margin, border and outline on one element.</p>
"""),
]],
"diagrams": [
("structure", "Structure of an HTML document: the title goes to the browser tab; the body goes to the window.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-st" xmlns="http://www.w3.org/2000/svg">
<title id="t-st">Nested HTML, head, title and body elements and where each appears in the browser</title>
<defs><marker id="st-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#b45309"/></marker></defs>
<rect x="6" y="40" width="244" height="284" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
<rect x="20" y="72" width="216" height="88" rx="8" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
<rect x="32" y="102" width="192" height="32" rx="5" fill="#fff" stroke="#1d4ed8" stroke-width="1.4"/>
<rect x="20" y="168" width="216" height="130" rx="8" fill="#d9f2ea" stroke="#237d69" stroke-width="1.8"/>
<rect x="32" y="200" width="192" height="30" rx="5" fill="#fff" stroke="#237d69" stroke-width="1.4"/><rect x="32" y="238" width="192" height="30" rx="5" fill="#fff" stroke="#237d69" stroke-width="1.4"/>
<rect x="296" y="72" width="214" height="212" rx="8" fill="#fff" stroke="#334155" stroke-width="2"/>
<path d="M297 104 V80 Q297 73 304 73 H502 Q509 73 509 80 V104Z" fill="#cbd5e1"/>
<path d="M306 104 V86 Q306 80 312 80 H398 Q404 80 404 86 V104Z" fill="#fff"/>
<path d="M297 104 H509" stroke="#94a3b8"/>
<path d="M225 118 C266 118 264 92 302 92" fill="none" stroke="#b45309" stroke-width="2.2" marker-end="url(#st-a)"/>
<path d="M225 215 C270 215 266 150 306 146" fill="none" stroke="#b45309" stroke-width="2.2" marker-end="url(#st-a)"/>
<path d="M225 253 C270 253 266 190 306 185" fill="none" stroke="#b45309" stroke-width="2.2" marker-end="url(#st-a)"/>
<g font-family="Consolas,Menlo,monospace" font-size="13" font-weight="700" fill="#1f2937">
<text x="22" y="61">&lt;html&gt;</text><text x="22" y="316">&lt;/html&gt;</text>
<text x="30" y="92" fill="#1d4ed8">&lt;head&gt;</text><text x="30" y="151" fill="#1d4ed8">&lt;/head&gt;</text>
<text x="30" y="188" fill="#1b5e50">&lt;body&gt;</text>
<text x="40" y="122" font-size="11.5">&lt;title&gt;My School&lt;/title&gt;</text><text x="40" y="220" font-size="11.5">&lt;h1&gt;Welcome&lt;/h1&gt;</text><text x="40" y="258" font-size="11.5">&lt;p&gt;Our school…&lt;/p&gt;</text>
<text x="30" y="287" fill="#1b5e50">&lt;/body&gt;</text></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="128" y="26" text-anchor="middle" font-size="14" font-weight="700">HTML code</text><text x="403" y="26" text-anchor="middle" font-size="14" font-weight="700">What the browser shows</text>
<text x="314" y="97" font-size="12">My School</text><text x="314" y="152" font-size="20" font-weight="700">Welcome</text><text x="314" y="189" font-size="13">Our school…</text>
<text x="403" y="306" text-anchor="middle" font-size="12.5" fill="#444">Title on the tab · body in the window</text></g>
</svg>
"""),
("lists", "The three kinds of list, with their code and output.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-li" xmlns="http://www.w3.org/2000/svg">
<title id="t-li">Code and output of an unordered, an ordered and a definition list</title>
<g stroke-width="1.8"><rect x="8" y="8" width="160" height="314" rx="10" fill="#eff6ff" stroke="#1d4ed8"/><rect x="180" y="8" width="160" height="314" rx="10" fill="#f0faf6" stroke="#237d69"/><rect x="352" y="8" width="160" height="314" rx="10" fill="#fffaf0" stroke="#a67c00"/></g>
<g fill="#fff" stroke="#cbd5e1"><rect x="18" y="212" width="140" height="98" rx="6"/><rect x="190" y="212" width="140" height="98" rx="6"/><rect x="362" y="212" width="140" height="98" rx="6"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" font-weight="700" text-anchor="middle"><text x="88" y="32" fill="#1d4ed8">Unordered list</text><text x="260" y="32" fill="#1b5e50">Ordered list</text><text x="432" y="32" fill="#7a5b00">Definition list</text></g>
<g font-family="Consolas,Menlo,monospace" font-size="12" fill="#1f2937">
<text x="20" y="62">&lt;ul type="square"&gt;</text><text x="30" y="82">&lt;li&gt;Pen&lt;/li&gt;</text><text x="30" y="102">&lt;li&gt;Book&lt;/li&gt;</text><text x="20" y="122">&lt;/ul&gt;</text>
<text x="192" y="62">&lt;ol type="A"</text><text x="216" y="82">start="3"&gt;</text><text x="202" y="102">&lt;li&gt;Pen&lt;/li&gt;</text><text x="202" y="122">&lt;li&gt;Book&lt;/li&gt;</text><text x="192" y="142">&lt;/ol&gt;</text>
<text x="364" y="62">&lt;dl&gt;</text><text x="374" y="82">&lt;dt&gt;Pen&lt;/dt&gt;</text><text x="374" y="102">&lt;dd&gt;Writes&lt;/dd&gt;</text><text x="374" y="122">&lt;dt&gt;Book&lt;/dt&gt;</text><text x="374" y="142">&lt;dd&gt;Is read&lt;/dd&gt;</text><text x="364" y="162">&lt;/dl&gt;</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#5d5d5d" font-weight="700"><text x="20" y="202">Output</text><text x="192" y="202">Output</text><text x="364" y="202">Output</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="38" y="241" width="7" height="7"/><text x="56" y="250">Pen</text><rect x="38" y="267" width="7" height="7"/><text x="56" y="276">Book</text>
<text x="208" y="250">C.</text><text x="230" y="250">Pen</text><text x="208" y="276">D.</text><text x="230" y="276">Book</text>
<text x="374" y="234">Pen</text><text x="400" y="254">Writes</text><text x="374" y="276">Book</text><text x="400" y="296">Is read</text></g>
</svg>
"""),
("table-spans", "Output of the table code: rowspan joins cells downwards, colspan joins them sideways.", """
<svg viewBox="0 0 520 300" role="img" aria-labelledby="t-tb" xmlns="http://www.w3.org/2000/svg">
<title id="t-tb">A table with a rowspan cell called Name and a colspan cell called Marks</title>
<g stroke="#334155" stroke-width="2"><rect x="110" y="70" width="110" height="100" fill="#fdf1d2"/><rect x="220" y="70" width="240" height="50" fill="#dbeafe"/><rect x="220" y="120" width="120" height="50" fill="#f1f5f9"/><rect x="340" y="120" width="120" height="50" fill="#f1f5f9"/><rect x="110" y="170" width="110" height="50" fill="#fff"/><rect x="220" y="170" width="120" height="50" fill="#fff"/><rect x="340" y="170" width="120" height="50" fill="#fff"/></g>
<path d="M222 58 V50 H458 V58" fill="none" stroke="#1d4ed8" stroke-width="2"/><path d="M340 50 V38" stroke="#1d4ed8" stroke-width="2"/>
<path d="M140 68 V50" stroke="#a15c00" stroke-width="2"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<text x="165" y="125" font-weight="700">Name</text><text x="340" y="100" font-weight="700">Marks</text><text x="280" y="150" font-weight="700">Theory</text><text x="400" y="150" font-weight="700">Practical</text>
<text x="165" y="200">Asha</text><text x="280" y="200">45</text><text x="400" y="200">48</text>
<text x="340" y="28" font-size="13" font-weight="700" fill="#1d4ed8">colspan="2": covers 2 columns</text>
<text x="122" y="28" font-size="13" font-weight="700" fill="#8a4b00">rowspan="2":</text><text x="122" y="44" font-size="13" font-weight="700" fill="#8a4b00">covers 2 rows</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#5d5d5d"><text x="20" y="100">1st &lt;tr&gt;</text><text x="20" y="150">2nd &lt;tr&gt;</text><text x="20" y="200">3rd &lt;tr&gt;</text></g>
<g stroke="#94a3b8" stroke-width="1.4"><path d="M76 95 H106 M76 145 H106 M76 195 H106"/></g>
<rect x="60" y="244" width="400" height="36" rx="8" fill="#fffaf0" stroke="#c9a227" stroke-width="1.5"/>
<text x="260" y="267" font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">Every row fills 3 columns; “Name” fills the first one in row 2.</text>
</svg>
"""),
("form", "Form controls as they appear in a browser, with the tag that makes each one.", """
<svg viewBox="0 0 520 400" role="img" aria-labelledby="t-fm" xmlns="http://www.w3.org/2000/svg">
<title id="t-fm">A form with a text box, password box, radio buttons, checkboxes, combo box, list and submit button</title>
<rect x="10" y="10" width="272" height="380" rx="10" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
<g fill="#fff" stroke="#64748b" stroke-width="1.6"><rect x="98" y="30" width="168" height="28" rx="3"/><rect x="98" y="76" width="168" height="28" rx="3"/>
<circle cx="107" cy="136" r="8"/><circle cx="187" cy="136" r="8"/><rect x="99" y="172" width="16" height="16" rx="2"/><rect x="179" y="172" width="16" height="16" rx="2"/>
<rect x="98" y="212" width="168" height="28" rx="3"/><rect x="98" y="260" width="168" height="70" rx="3"/></g>
<circle cx="107" cy="136" r="4.4" fill="#1d4ed8"/><g fill="none" stroke="#1d4ed8" stroke-width="2.4"><path d="M102 180 l4 4 l7 -9 M182 180 l4 4 l7 -9"/></g>
<path d="M248 222 l6 7 l6 -7Z" fill="#334155"/>
<rect x="99" y="261" width="166" height="22" fill="#bfdbfe"/>
<rect x="98" y="346" width="76" height="30" rx="5" fill="#e2e8f0" stroke="#64748b" stroke-width="1.6"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937"><text x="22" y="49">Name</text><text x="22" y="95">Password</text><text x="22" y="141">Class</text><text x="22" y="185">Clubs</text><text x="22" y="231">City</text><text x="22" y="277">Sport</text>
<text x="106" y="49">Asha</text><text x="106" y="96" font-size="16">••••••</text><text x="121" y="141">IX</text><text x="201" y="141">X</text><text x="121" y="185">Art</text><text x="201" y="185">Music</text><text x="106" y="231">Delhi</text><text x="106" y="277">Cricket</text><text x="106" y="299">Hockey</text><text x="106" y="321">Chess</text><text x="136" y="366" text-anchor="middle">Send</text></g>
<g stroke="#94a3b8" stroke-width="1.4"><path d="M270 44 H298 M270 90 H298 M222 136 H298 M246 180 H298 M270 226 H298 M270 295 H298 M178 361 H298"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#1a3a6b"><text x="304" y="41">Text box</text><text x="304" y="87">Password box</text><text x="304" y="133">Radio buttons: one only</text><text x="304" y="177">Checkboxes: any number</text><text x="304" y="223">Combo box (drop-down)</text><text x="304" y="292">List</text><text x="304" y="358">Submit button</text></g>
<g font-family="Consolas,Menlo,monospace" font-size="12" fill="#444"><text x="304" y="58">&lt;input type="text"&gt;</text><text x="304" y="104">&lt;input type="password"&gt;</text><text x="304" y="150">&lt;input type="radio"&gt;</text><text x="304" y="194">&lt;input type="checkbox"&gt;</text><text x="304" y="240">&lt;select&gt;</text><text x="304" y="309">&lt;select size="3"&gt;</text><text x="304" y="375">&lt;input type="submit"&gt;</text></g>
</svg>
"""),
("css-box", "Margin, border and outline of an element (no padding is set here).", """
<svg viewBox="0 0 520 300" role="img" aria-labelledby="t-bx" xmlns="http://www.w3.org/2000/svg">
<title id="t-bx">CSS box showing width, height, border, outline and margin</title>
<defs><marker id="bx-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#334155"/></marker></defs>
<rect x="16" y="16" width="300" height="240" fill="#fff7e0" stroke="#c9a227" stroke-width="1.8" stroke-dasharray="6 4"/>
<rect x="57" y="57" width="218" height="158" fill="none" stroke="#dc2626" stroke-width="4"/>
<rect x="63" y="63" width="206" height="146" fill="#e8f1ff" stroke="#1a3a6b" stroke-width="8"/>
<g stroke="#334155" stroke-width="1.6"><path d="M69 180 H263" marker-start="url(#bx-a)" marker-end="url(#bx-a)"/><path d="M88 69 V203" marker-start="url(#bx-a)" marker-end="url(#bx-a)"/></g>
<g stroke="#6b7280" stroke-width="1.4"><path d="M302 40 L350 40"/><path d="M276 92 L350 92"/><path d="M269 144 L350 144"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="170" y="122" text-anchor="middle" font-size="15" font-weight="700">Content</text><text x="180" y="174" text-anchor="middle">width</text><text x="96" y="150">height</text>
<text x="356" y="38" font-weight="700" fill="#7a5b00">margin</text><text x="356" y="55">space outside</text>
<text x="356" y="90" font-weight="700" fill="#b42318">outline</text><text x="356" y="107">outside the border</text>
<text x="356" y="142" font-weight="700" fill="#1a3a6b">border</text><text x="356" y="159">edge of the element</text>
<text x="260" y="284" text-anchor="middle" font-size="12.5" fill="#444">The outline takes up no space of its own: it is drawn over the margin.</text></g>
</svg>
"""),
],
"formulas": [
("Comment", "<!-- text -->", "<!-- Main heading -->"),
("Body colours", '<body bgcolor="…" text="…">', '<body bgcolor="yellow" text="blue">'),
("Link colours", '<body link="…" vlink="…" alink="…">', '<body link="blue" vlink="purple" alink="red">'),
("Font", '<font face="…" size="…" color="…">', '<font face="Arial" size="4" color="red">'),
("Ordered list", '<ol type="…" start="…">', '<ol type="I" start="5"> begins at V'),
("Unordered list", '<ul type="disc | circle | square">', '<ul type="circle">'),
("Definition list", "<dl> <dt>…</dt> <dd>…</dd> </dl>", "<dt>CSS</dt> <dd>Styles a page</dd>"),
("Image", '<img src="…" width="…" height="…" alt="…">', '<img src="logo.jpg" alt="School logo">'),
("Audio / video", '<audio controls> <source src="…"> </audio>', '<source src="song.mp3">'),
("Table", "<table> <tr> <th> <td>", '<td rowspan="2">, <td colspan="3">'),
("Link", '<a href="…" target="…">text</a>', '<a href="page2.html" target="_blank">Next</a>'),
("Email link", '<a href="mailto:address">text</a>', '<a href="mailto:info@example.com">Mail</a>'),
("Combo box", "<select> <option>…</option> </select>", "<option>Delhi</option>"),
("CSS rule", "selector { property: value; }", "p { color: green; font-size: 16px; }"),
],
"worked": [(q, _fmt(a)) for q, a in [
('What label will the second item of a list that begins with <ol type="A" start="4"> have? (a) 5 (b) B (c) D (d) E (1 mark)', """
<p class="ans"><b>(d) E.</b> The list starts at the 4th letter, so the first item is D and the second is E.</p>
"""),
("How is a radio button different from a checkbox? Write the tag for each. (2 marks)", """
<p class="ans">A <b>radio button</b> lets the user choose <b>only one</b> option from a group whose buttons share the same name: [[<input type="radio" name="gender" value="F">]] <i>(1 mark)</i></p>
<p class="ans">A <b>checkbox</b> lets the user choose <b>none, one or many</b> options: [[<input type="checkbox" name="hobby" value="Music">]] <i>(1 mark)</i></p>
"""),
("Write code to show the image logo.jpg with the alternative text “School logo”, so that clicking it opens aboutus.html in a new tab. (2 marks)", """
~~~
<a href="aboutus.html" target="_blank">
  <img src="logo.jpg" alt="School logo">
</a>
~~~
<p class="ans">1 mark for the image with src and alt; 1 mark for placing it inside the anchor with href and target.</p>
"""),
('Each statement has an error. Rewrite it correctly. (i) <body backgroundcolor="pink"> (ii) <a src="home.html">Home</a> (iii) <font type="Arial" size="4">Hello</font> (3 marks)', """
<ol type="i">
<li>[[<body bgcolor="pink">]] — the attribute for the page colour is bgcolor.</li>
<li>[[<a href="home.html">Home</a>]] — a link uses href; src belongs to images and media.</li>
<li>[[<font face="Arial" size="4">Hello</font>]] — the typeface is set by face.</li>
</ol>
<p class="ans">One mark for each corrected statement.</p>
"""),
("Write HTML code to display: (i) CO₂ (ii) (a + b)² (iii) x₁ + y² (3 marks)", """
<ol type="i">
<li>[[CO<sub>2</sub>]]</li>
<li>[[(a + b)<sup>2</sup>]]</li>
<li>[[x<sub>1</sub> + y<sup>2</sup>]]</li>
</ol>
<p class="ans">One mark each. Use &lt;sub&gt; for text below the line and &lt;sup&gt; for text above it.</p>
"""),
("Write an internal style sheet so that the page background is light yellow, every h1 is blue and centred, and every paragraph is in Arial, 16 pixels, with a dotted border. (3 marks)", """
~~~
<style>
  body { background-color: lightyellow; }
  h1 { color: blue; text-align: center; }
  p { font-family: Arial; font-size: 16px;
      border-style: dotted; }
</style>
~~~
<p class="ans">One mark for each rule. Write the &lt;style&gt; block inside &lt;head&gt;.</p>
"""),
("Write the HTML code of a page titled “Sports” with a light green background and a bordered table. Row 1: one heading, “Sports Day Results”, across all three columns. Row 2: the headings Event, Winner, House. Row 3: Long jump, Asha, Red. Row 4: High jump, Kabir. “Red” is a single cell shared by rows 3 and 4. (4 marks)", """
<p>The table should look like this:</p>
<table><tr><th colspan="3">Sports Day Results</th></tr><tr><th>Event</th><th>Winner</th><th>House</th></tr><tr><td>Long jump</td><td>Asha</td><td rowspan="2">Red</td></tr><tr><td>High jump</td><td>Kabir</td></tr></table>
~~~
<html>
<head><title>Sports</title></head>
<body bgcolor="lightgreen">
<table border="1">
  <tr><th colspan="3">Sports Day Results</th></tr>
  <tr><th>Event</th><th>Winner</th>
      <th>House</th></tr>
  <tr><td>Long jump</td><td>Asha</td>
      <td rowspan="2">Red</td></tr>
  <tr><td>High jump</td><td>Kabir</td></tr>
</table>
</body>
</html>
~~~
<p class="ans">1 mark for the page structure, title and bgcolor; 1 for the bordered table with correct rows and cells; 1 for colspan; 1 for rowspan. Row 4 has only two &lt;td&gt; cells because “Red” already fills its third column.</p>
"""),
("Write the HTML code of a form that has (i) a text box for the name and a password box, (ii) radio buttons for class IX or X, (iii) checkboxes for the clubs Art and Music, and (iv) a combo box of the cities Delhi, Kochi and Patna, and a submit button. (4 marks)", """
~~~
<form>
  Name: <input type="text" name="sname"><br>
  Password: <input type="password" name="pw"><br>
  Class:
  <input type="radio" name="cls" value="IX"> IX
  <input type="radio" name="cls" value="X"> X<br>
  Clubs:
  <input type="checkbox" name="club" value="Art"> Art
  <input type="checkbox" name="club" value="Music"> Music<br>
  City:
  <select name="city">
    <option>Delhi</option>
    <option>Kochi</option>
    <option>Patna</option>
  </select><br>
  <input type="submit" value="Send">
</form>
~~~
<p class="ans">One mark for each part. Both radio buttons must have the same name, so that only one can be chosen. Text beside a control, such as Art, is typed separately because &lt;input&gt; is an empty tag.</p>
"""),
]],
"mistakes": [
("Mixing up src and href", '<a src="page2.html">Next</a>', '<a href="page2.html">Next</a>. Use src for images, audio and video.'),
("Giving a letter to start", '<ol type="A" start="C">', '<ol type="A" start="3">. The value of start is always a number.'),
("Swapping rowspan and colspan", "“rowspan joins cells across a row.”", "rowspan stretches a cell down over rows; colspan stretches it sideways over columns."),
("Keeping the extra cells", "A full set of <td> cells in a row that already has a spanned cell.", "Leave out one cell for every place the span already fills."),
("Wrong comment syntax", "<! Main heading >", "<!-- Main heading -\u200c-\u200c>"),
("Different names for radio buttons", 'name="a" for IX and name="b" for X', "Give every button of the group the same name, so that only one can be chosen."),
("Writing CSS like an attribute", 'p { color="red" }', "p { color: red; } — a colon between property and value, a semicolon at the end."),
],
"revision": [
"HTML = HyperText Markup Language; save the file as .html or .htm and open it in a browser.",
"Container tags have a closing tag; empty tags such as <br>, <hr>, <img> and <input> do not.",
"<title> goes inside <head> and appears on the browser tab; visible content goes inside <body>.",
"<body> attributes: bgcolor, background, text, link, vlink, alink.",
"link = unvisited, vlink = visited, alink = being clicked.",
"<h1> is the largest heading and <h6> the smallest.",
"<br> starts a new line; <p> starts a new paragraph with space around it.",
"Comment: <!-- text -\u200c-\u200c>. It is not displayed.",
"<font> attributes: face, size (1 to 7, default 3), color.",
"ol type: 1, A, a, I, i. ul type: disc, circle, square. start takes a number.",
"dl = definition list, dt = term, dd = description.",
"img attributes: src, width, height, alt. alt text appears if the image cannot load.",
"tr = row, th = heading cell, td = data cell; rowspan goes down, colspan goes across.",
'href gives the destination of a link; mailto: opens an email; target="_blank" opens a new tab or window.',
"Radio = one choice (same name); checkbox = any number; <select> = combo box or list.",
"CSS rule: selector { property: value; }. Margin is outside the border; text-align sets alignment.",
],
"practice": [
("cbse-class-10-computer-applications-mock-tests.html", "Class 10 Computer Applications mock tests"),
("virtual-labs/computer-science/lab-66.html", "WWW, URL and web hosting virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
