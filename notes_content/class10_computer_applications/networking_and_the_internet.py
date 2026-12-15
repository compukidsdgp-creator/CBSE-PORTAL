"""Class 10 Computer Applications (165) — Chapter 1: Networking and the Internet (CBSE 2026–27 syllabus, Unit 1: Networking, 15 marks)."""

CHAPTER = {
"slug": "networking-and-the-internet",
"class": "10", "subject": "Computer Applications", "subject_slug": "computer-applications", "number": 1,
"title": "Networking and the Internet",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-16",
"unit": "Unit 1 · Networking (15 marks)",
"description": "CBSE Class 10 Computer Applications (165) Networking notes: WWW, web servers and clients, URLs, email, TCP/IP, HTTP and HTTPS, SMTP, POP3, FTP, SFTP, SSH, SCP, TELNET, web services and 3G, 4G, 5G — with diagrams and model answers.",
"glance": """
<p>This unit carries 15 of the 50 theory marks. It explains what happens when you open a website, send an email or pay online: a client asks, a server answers, and both follow agreed rules called protocols. You need exact full forms, the one job each protocol does, clear differences between similar terms, and short reasons drawn from everyday situations. There is no calculation, so most marks are lost through vague wording.</p>
<ul>
  <li>Full forms and uses of TCP/IP, HTTP, HTTPS, SMTP, POP3, FTP, SFTP, SSH and SCP, and the use of TELNET.</li>
  <li>HTTP versus HTTPS, and why payments need HTTPS.</li>
  <li>Parts of a URL; web address versus email address.</li>
  <li>Work of a web server, a web client and a web browser.</li>
  <li>Web services such as e-learning, e-banking and e-governance, with advantages.</li>
</ul>
""",
"concepts": [
("Network, internet and World Wide Web", """
<p>A <b>computer network</b> is a set of computers and other devices connected together so that they can share data and resources. The <b>internet</b> is the worldwide network formed by joining many such networks. They can work together because they all follow the same rules, TCP/IP.</p>
<p>The <b>World Wide Web (WWW)</b>, or simply the web, is a huge collection of web pages linked to one another and reached <b>through</b> the internet. It was proposed by <b>Tim Berners-Lee</b> in 1989 while he worked at CERN.</p>
<p><b>The internet and the web are not the same.</b> The internet is the network that carries the data. The web is only one of the services that use it. Email and file transfer also use the internet, but they are separate services.</p>
"""),
("Web pages, websites, browsers and HTML", """
<ul>
  <li><b>Web page:</b> a single document on the web. It may hold text, images, audio, video and links.</li>
  <li><b>Website:</b> a collection of related web pages stored under one web address. The first page that normally opens is the <b>home page</b>.</li>
  <li><b>HTML (HyperText Markup Language):</b> the language used to write web pages. Its tags tell the browser how to structure and show the content.</li>
  <li><b>Hyperlink:</b> text or an image that opens another page or resource when it is clicked.</li>
  <li><b>Web browser:</b> software that requests web pages, reads their HTML and displays them. Examples are Google Chrome, Mozilla Firefox, Microsoft Edge and Safari.</li>
</ul>
<p>A browser is not a search engine. Chrome is a browser; Google Search is a search engine, which is itself a website opened inside a browser.</p>
"""),
("Web servers and web clients", """
<p>A <b>web server</b> is a computer, with its software, that stores websites and delivers their pages when asked. A <b>web client</b> is the program or device that asks for them; the usual client is a web browser. This arrangement is called the <b>client–server model</b> (Fig. 1):</p>
<ol>
  <li>The user types a web address or clicks a link.</li>
  <li>The browser finds the server and sends it an HTTP or HTTPS <b>request</b> for the page.</li>
  <li>The server locates the page and sends back a <b>response</b>.</li>
  <li>The browser reads the HTML and displays the page.</li>
</ol>
<p>A server must stay switched on and connected, because a request may arrive from anywhere at any time.</p>
"""),
("Web address (URL) and email address", """
<p>A web address is called a <b>URL (Uniform Resource Locator)</b>. It is the unique address of a resource on the web. Take this one (Fig. 2):</p>
<p class="eq">https://www.example.com/notes/ch1.html</p>
<ul>
  <li><b>https</b> is the <b>protocol</b>: the rules used to fetch the page.</li>
  <li><b>www.example.com</b> is the <b>domain name</b>: it identifies the website. The ending often gives a clue about the owner, e.g. .com (commercial), .org (organisation), .edu (education), .gov.in (Government of India).</li>
  <li><b>/notes/ch1.html</b> is the <b>path</b>: the folder and file wanted on that server.</li>
</ul>
<p>Computers find one another by numbers called <b>IP addresses</b>. The domain name is an easy-to-remember name for the server, and it is translated into an IP address before the page is fetched.</p>
<p>An <b>email address</b> identifies a person's mailbox. It has the form <b>username@domain</b>, as in student@example.com. The part before @ names the mailbox; the part after @ names the mail service that holds it. A web address locates a website, has no @ sign and is opened in a browser.</p>
"""),
("Blogs, newsgroups, downloading and uploading", """
<ul>
  <li><b>Blog</b> (short for weblog): a website or page where a person or group regularly publishes posts, usually with the <b>newest first</b>. Readers can often comment. The writer is a <b>blogger</b>.</li>
  <li><b>Newsgroup:</b> an online discussion area on one subject, where members post messages and others read and reply to them. Despite the name, it is for discussion, not only for news.</li>
  <li><b>Downloading:</b> copying a file <b>from</b> a remote computer or server <b>to</b> your own device, e.g. saving a sample paper from the CBSE website.</li>
  <li><b>Uploading:</b> copying a file <b>from</b> your device <b>to</b> a remote computer or server, e.g. submitting homework on a school portal.</li>
</ul>
<p>Download files only from sites you trust, because an unknown file may carry a virus.</p>
"""),
("Protocols and TCP/IP", """
<p>A <b>protocol</b> is a set of rules that devices follow when they exchange data. Computers of different makes can communicate only if they follow the same protocol, just as people need a common language.</p>
<p><b>TCP/IP (Transmission Control Protocol/Internet Protocol)</b> is the basic set of protocols of the internet. Its two parts share the work (Fig. 3):</p>
<ul>
  <li><b>TCP</b> breaks the data into small pieces, numbers them, checks that all have arrived, asks for lost ones again, and puts them back in order at the receiving end.</li>
  <li><b>IP</b> puts the sender's and receiver's IP addresses on each <b>packet</b> and routes it to the right destination. Packets of one message may travel by different routes.</li>
</ul>
"""),
("HTTP and HTTPS", """
<p><b>HTTP (HyperText Transfer Protocol)</b> is the set of rules by which a browser requests web pages and a web server sends them. It sends the data as plain, readable text, so anyone who intercepts it can read it.</p>
<p><b>HTTPS (HyperText Transfer Protocol Secure)</b> does the same job but <b>encrypts</b> the data: it is turned into a coded form that only the browser and the server can read (Fig. 4). It also checks the website's digital certificate, so the browser knows it has reached the domain shown in the address bar.</p>
<p>Passwords, card numbers and other private details should therefore be entered only on pages whose URL begins with <b>https://</b>. Remember its limit: HTTPS protects data <b>on the way</b>. It does not prove that the seller is honest, because a fraud site can also use HTTPS. Check the spelling of the domain name as well.</p>
"""),
("Email protocols: SMTP and POP3", """
<ul>
  <li><b>SMTP (Simple Mail Transfer Protocol)</b> is used to <b>send</b> email: from the sender's mail program to the sender's mail server, and from there to the receiver's mail server.</li>
  <li><b>POP3 (Post Office Protocol version 3)</b> is used to <b>receive</b> email: it downloads messages from the receiver's mail server to the receiver's device. Once downloaded, they can be read without an internet connection. POP3 programs usually remove the mail from the server after downloading it, unless told to keep a copy.</li>
</ul>
<p>The receiver does not have to be online when the mail is sent. The message waits in the mailbox on the mail server until it is collected (Fig. 5).</p>
"""),
("Remote login and file transfer protocols", """
<p><b>Remote login</b> means using a computer from another place through a network, as if you were sitting in front of it. <b>File transfer</b> means copying files between two computers on a network. Learn the five protocols as insecure and secure partners:</p>
<table>
<tr><th>Protocol</th><th>Use</th><th>Is the data encrypted?</th></tr>
<tr><td><b>TELNET</b></td><td>Remote login</td><td>No. Even the password travels as plain text.</td></tr>
<tr><td><b>SSH</b> (Secure Shell)</td><td>Secure remote login</td><td>Yes. It is the safe replacement for TELNET.</td></tr>
<tr><td><b>FTP</b> (File Transfer Protocol)</td><td>Uploading and downloading files</td><td>No</td></tr>
<tr><td><b>SFTP</b> (SSH, or Secure, File Transfer Protocol)</td><td>Secure file transfer; can also list, rename and delete remote files</td><td>Yes, it works over SSH</td></tr>
<tr><td><b>SCP</b> (Secure Copy Protocol)</td><td>Simple, secure copying of files</td><td>Yes, it works over SSH</td></tr>
</table>
<p>So a school that uploads marks to its server should choose SFTP or SCP, not FTP.</p>
"""),
("Services available on the internet", """
<ul>
  <li><b>Information retrieval:</b> finding and opening the information you need from the huge amount stored online.</li>
  <li><b>Locating sites using search engines:</b> a <b>search engine</b> is a website that lists pages matching the <b>keywords</b> you type. Examples are Google, Bing and DuckDuckGo. Specific keywords give better results: “CBSE class 10 computer applications sample paper” works better than “paper”.</li>
  <li><b>Finding people on the net:</b> people can be found through search engines, social networking sites and the directories of schools or offices. Respect privacy, and never assume that a profile is genuine.</li>
</ul>
"""),
("Web services", """
<p>In this syllabus, web services are the useful facilities offered to people through the internet:</p>
<ul>
  <li><b>Chat:</b> exchanging typed messages in real time.</li>
  <li><b>Email:</b> sending messages and attached files to a mailbox. <b>To</b> holds the main receivers; <b>Cc</b> (carbon copy) receivers are visible to everyone; <b>Bcc</b> (blind carbon copy) receivers are hidden from the others.</li>
  <li><b>Video conferencing:</b> a live meeting with sound and picture between people in different places, e.g. on Google Meet or Zoom. It needs a camera, a microphone, a speaker and a good connection. A voice call made over the internet uses <b>VoIP</b> (Voice over Internet Protocol).</li>
  <li><b>e-Learning:</b> studying through online classes, videos and digital books, e.g. DIKSHA and SWAYAM. Students learn at their own time and pace and can reach many resources.</li>
  <li><b>e-Banking:</b> checking balances, transferring money and paying bills online, at any hour, without visiting the branch.</li>
  <li><b>e-Shopping:</b> buying goods and services online, with a wide choice and easy price comparison.</li>
  <li><b>e-Reservation:</b> booking tickets or hotel rooms online, e.g. train tickets on the IRCTC website.</li>
  <li><b>e-Governance:</b> delivery of government services and information online, e.g. DigiLocker and UMANG. It saves time and makes services more transparent.</li>
  <li><b>e-Groups:</b> groups of people with a common interest who share messages and files through one group address, e.g. Google Groups.</li>
  <li><b>Social networking:</b> creating a profile, connecting with people and sharing posts, e.g. Facebook, Instagram and LinkedIn.</li>
</ul>
"""),
("Mobile technologies: SMS, MMS, 3G, 4G and 5G", """
<p><b>SMS (Short Message Service)</b> sends short text messages between mobile phones; a single message holds up to 160 English characters. <b>MMS (Multimedia Messaging Service)</b> can also carry pictures, audio and video clips. SMS does not need an internet connection, only the mobile network.</p>
<p>The <b>G</b> in 3G, 4G and 5G stands for <b>generation</b>. Each generation is faster than the one before it:</p>
<table>
<tr><th>Generation</th><th>What it made practical</th></tr>
<tr><td><b>3G</b></td><td>Mobile internet fast enough for browsing, video calls and basic streaming</td></tr>
<tr><td><b>4G</b></td><td>High-speed internet for HD video, online games and video conferencing; voice calls can also travel as data (VoLTE)</td></tr>
<tr><td><b>5G</b></td><td>Much higher speed, very low delay (<b>latency</b>) and many more devices at once, for smart cities, remote surgery and connected vehicles. Launched in India on 1 October 2022.</td></tr>
</table>
"""),
],
"diagrams": [
("client-server", "Client–server model: the browser (client) sends a request and the web server sends back the page.", """
<svg viewBox="0 0 520 290" role="img" aria-labelledby="t-cs" xmlns="http://www.w3.org/2000/svg">
<title id="t-cs">Client-server model showing request and response between a web client and a web server</title>
<defs><marker id="cs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#1d4ed8"/></marker><marker id="cs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#237d69"/></marker></defs>
<rect x="26" y="78" width="124" height="84" rx="6" fill="#334155"/><rect x="33" y="85" width="110" height="70" rx="2" fill="#eff6ff"/>
<rect x="33" y="85" width="110" height="14" fill="#bfdbfe"/><circle cx="40" cy="92" r="2.4" fill="#1a3a6b"/><circle cx="48" cy="92" r="2.4" fill="#1a3a6b"/><rect x="56" y="88" width="82" height="8" rx="4" fill="#fff"/>
<rect x="42" y="107" width="60" height="6" rx="2" fill="#1a3a6b"/><rect x="42" y="119" width="90" height="4" rx="2" fill="#94a3b8"/><rect x="42" y="128" width="90" height="4" rx="2" fill="#94a3b8"/><rect x="42" y="137" width="66" height="4" rx="2" fill="#94a3b8"/>
<path d="M14 170 L162 170 L154 162 L22 162Z" fill="#64748b"/>
<g stroke="#334155" stroke-width="2" fill="#e2e8f0"><rect x="386" y="62" width="104" height="34" rx="4"/><rect x="386" y="100" width="104" height="34" rx="4"/><rect x="386" y="138" width="104" height="34" rx="4"/></g>
<g fill="#22c55e"><circle cx="400" cy="79" r="4"/><circle cx="400" cy="117" r="4"/><circle cx="400" cy="155" r="4"/></g>
<g stroke="#64748b" stroke-width="3"><path d="M420 79 H478 M420 117 H478 M420 155 H478"/></g>
<path d="M172 96 H376" stroke="#1d4ed8" stroke-width="2.6" marker-end="url(#cs-a)"/>
<path d="M376 150 H172" stroke="#237d69" stroke-width="2.6" marker-end="url(#cs-b)"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="274" y="68" font-weight="700" fill="#1d4ed8">1. Request</text><text x="274" y="85">“Send me this page”</text>
<text x="274" y="122" font-size="12" fill="#5d5d5d">through the internet</text>
<text x="274" y="170" font-weight="700" fill="#237d69">2. Response</text><text x="274" y="187">web page (HTML, images)</text>
<text x="88" y="196" font-weight="700">Web client</text><text x="88" y="213">(web browser)</text>
<text x="438" y="196" font-weight="700">Web server</text><text x="438" y="213">(stores websites)</text>
<rect x="60" y="238" width="400" height="34" rx="8" fill="#fffaf0" stroke="#c9a227" stroke-width="1.5"/>
<text x="260" y="260">Rules used for both steps: <tspan font-weight="700">HTTP or HTTPS</tspan></text>
</g>
</svg>
"""),
("url", "Parts of a URL: protocol, domain name and path.", """
<svg viewBox="0 0 520 220" role="img" aria-labelledby="t-url" xmlns="http://www.w3.org/2000/svg">
<title id="t-url">A URL divided into protocol, domain name and path</title>
<rect x="10" y="72" width="72" height="42" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8"/>
<rect x="114" y="72" width="172" height="42" rx="6" fill="#d9f2ea" stroke="#237d69" stroke-width="1.8"/>
<rect x="294" y="72" width="216" height="42" rx="6" fill="#fdf1d2" stroke="#a67c00" stroke-width="1.8"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15.5" font-weight="700" text-anchor="middle">
<text x="46" y="99" fill="#1d4ed8">https</text><text x="98" y="99" fill="#1f2937">://</text><text x="200" y="99" fill="#1b5e50">www.example.com</text><text x="402" y="99" fill="#7a5b00">/notes/ch1.html</text></g>
<g stroke="#6b7280" stroke-width="1.4"><path d="M46 114 V142 M200 114 V142 M402 114 V142"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="260" y="34" font-size="15" font-weight="700">URL — Uniform Resource Locator</text>
<text x="46" y="159" font-weight="700">Protocol</text><text x="46" y="177">rules used</text><text x="46" y="194">(secure)</text>
<text x="200" y="159" font-weight="700">Domain name</text><text x="200" y="177">which website</text><text x="200" y="194">(server)</text>
<text x="402" y="159" font-weight="700">Path</text><text x="402" y="177">which folder and file</text><text x="402" y="194">on that server</text>
</g>
</svg>
"""),
("tcp-ip", "TCP/IP: a message is split into numbered packets, which may take different routes and are put back in order.", """
<svg viewBox="0 0 520 300" role="img" aria-labelledby="t-tcp" xmlns="http://www.w3.org/2000/svg">
<title id="t-tcp">A message split into three packets that travel by different routes and are reassembled</title>
<defs><marker id="tp-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#475569"/></marker></defs>
<rect x="14" y="92" width="92" height="96" rx="8" fill="#dbeafe" stroke="#1a3a6b" stroke-width="2"/>
<rect x="414" y="92" width="92" height="96" rx="8" fill="#d9f2ea" stroke="#237d69" stroke-width="2"/>
<g fill="none" stroke="#475569" stroke-width="2">
<path d="M106 110 L196 66 H324 L412 110" marker-end="url(#tp-a)"/><path d="M106 140 H412" marker-end="url(#tp-a)"/><path d="M106 170 L196 214 H324 L412 170" marker-end="url(#tp-a)"/></g>
<g fill="#fff" stroke="#475569" stroke-width="2"><circle cx="196" cy="66" r="8"/><circle cx="324" cy="66" r="8"/><circle cx="196" cy="140" r="8"/><circle cx="324" cy="140" r="8"/><circle cx="196" cy="214" r="8"/><circle cx="324" cy="214" r="8"/></g>
<g stroke-width="1.6"><rect x="242" y="53" width="36" height="26" rx="4" fill="#fde68a" stroke="#92400e"/><rect x="242" y="127" width="36" height="26" rx="4" fill="#fecaca" stroke="#991b1b"/><rect x="242" y="201" width="36" height="26" rx="4" fill="#ddd6fe" stroke="#5b21b6"/></g>
<g stroke-width="1.4"><rect x="26" y="146" width="20" height="24" fill="#fde68a" stroke="#92400e"/><rect x="50" y="146" width="20" height="24" fill="#fecaca" stroke="#991b1b"/><rect x="74" y="146" width="20" height="24" fill="#ddd6fe" stroke="#5b21b6"/>
<rect x="426" y="146" width="20" height="24" fill="#fde68a" stroke="#92400e"/><rect x="450" y="146" width="20" height="24" fill="#fecaca" stroke="#991b1b"/><rect x="474" y="146" width="20" height="24" fill="#ddd6fe" stroke="#5b21b6"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<g font-weight="700"><text x="260" y="71">1</text><text x="260" y="145">2</text><text x="260" y="219">3</text><text x="36" y="163">1</text><text x="60" y="163">2</text><text x="84" y="163">3</text><text x="436" y="163">1</text><text x="460" y="163">2</text><text x="484" y="163">3</text>
<text x="60" y="118">Sender</text><text x="460" y="118">Receiver</text></g>
<text x="60" y="136" font-size="12">message</text><text x="460" y="136" font-size="12">message</text>
<text x="260" y="38" font-weight="700">IP addresses and routes each packet</text>
<text x="60" y="212" font-weight="700">TCP splits</text><text x="60" y="229">and numbers</text>
<text x="460" y="212" font-weight="700">TCP checks</text><text x="460" y="229">and reorders</text>
<circle cx="150" cy="270" r="8" fill="#fff" stroke="#475569" stroke-width="2"/><text x="166" y="275" text-anchor="start">= router (device that forwards packets)</text>
</g>
</svg>
"""),
("http-https", "HTTP sends data as readable text; HTTPS encrypts it, so a person who intercepts it cannot read it.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-hs" xmlns="http://www.w3.org/2000/svg">
<title id="t-hs">Comparison of data sent by HTTP and by HTTPS</title>
<defs><marker id="hs-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#b42318"/></marker><marker id="hs-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#237d69"/></marker></defs>
<rect x="6" y="8" width="508" height="148" rx="10" fill="#fef4f2" stroke="#f0b8b0"/><rect x="6" y="172" width="508" height="150" rx="10" fill="#f0faf6" stroke="#a9d8c9"/>
<g fill="#fff" stroke="#334155" stroke-width="2"><rect x="22" y="48" width="82" height="44" rx="6"/><rect x="416" y="48" width="82" height="44" rx="6"/><rect x="22" y="212" width="82" height="44" rx="6"/><rect x="416" y="212" width="82" height="44" rx="6"/></g>
<path d="M106 70 H413" stroke="#b42318" stroke-width="2.6" marker-end="url(#hs-a)"/><path d="M106 234 H413" stroke="#237d69" stroke-width="2.6" marker-end="url(#hs-b)"/>
<rect x="182" y="56" width="156" height="28" rx="5" fill="#fff" stroke="#b42318" stroke-width="1.8"/><rect x="182" y="220" width="156" height="28" rx="5" fill="#fff" stroke="#237d69" stroke-width="1.8"/>
<path d="M260 86 V106 M260 250 V270" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="4 3"/>
<g transform="translate(130 226)" stroke="#237d69" stroke-width="2"><path d="M3 4 V-1 a5 5 0 0 1 10 0 V4" fill="none"/><rect x="0" y="4" width="16" height="12" rx="2" fill="#237d69"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="260" y="31" font-size="15" font-weight="700" fill="#b42318">HTTP — not encrypted</text><text x="260" y="195" font-size="15" font-weight="700" fill="#1b5e50">HTTPS — encrypted</text>
<text x="63" y="75" font-weight="700">Browser</text><text x="457" y="75" font-weight="700">Server</text><text x="63" y="239" font-weight="700">Browser</text><text x="457" y="239" font-weight="700">Server</text>
<text x="260" y="75">password: rose42</text><text x="260" y="239">x9#Lq7@vT2!m</text>
<text x="260" y="122">Person who intercepts it sees <tspan font-weight="700">password: rose42</tspan></text><text x="260" y="142" fill="#b42318" font-weight="700">The password is stolen</text>
<text x="260" y="286">Person who intercepts it sees <tspan font-weight="700">only coded data</tspan></text><text x="260" y="306" fill="#1b5e50" font-weight="700">The password stays private</text>
</g>
</svg>
"""),
("email-path", "Path of an email: SMTP carries it up to the receiver's mail server; POP3 brings it to the receiver's device.", """
<svg viewBox="0 0 520 310" role="img" aria-labelledby="t-em" xmlns="http://www.w3.org/2000/svg">
<title id="t-em">Email travels from sender to receiver using SMTP and POP3</title>
<defs><marker id="em-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#1d4ed8"/></marker><marker id="em-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#a15c00"/></marker></defs>
<rect x="16" y="30" width="150" height="76" rx="10" fill="#dbeafe" stroke="#1a3a6b" stroke-width="2"/><rect x="354" y="30" width="150" height="76" rx="10" fill="#e2e8f0" stroke="#334155" stroke-width="2"/>
<rect x="354" y="194" width="150" height="76" rx="10" fill="#e2e8f0" stroke="#334155" stroke-width="2"/><rect x="16" y="194" width="150" height="76" rx="10" fill="#d9f2ea" stroke="#237d69" stroke-width="2"/>
<path d="M168 68 H350" stroke="#1d4ed8" stroke-width="2.8" marker-end="url(#em-a)"/><path d="M429 108 V190" stroke="#1d4ed8" stroke-width="2.8" marker-end="url(#em-a)"/><path d="M352 232 H170" stroke="#a15c00" stroke-width="2.8" marker-end="url(#em-b)"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="91" y="63" font-weight="700">Sender's device</text><text x="91" y="82">writes and sends</text>
<text x="429" y="63" font-weight="700">Sender's</text><text x="429" y="82" font-weight="700">mail server</text>
<text x="429" y="220" font-weight="700">Receiver's</text><text x="429" y="237" font-weight="700">mail server</text><text x="429" y="256" font-size="12">(mailbox: mail waits)</text>
<text x="91" y="227" font-weight="700">Receiver's device</text><text x="91" y="246">reads the mail</text>
<text x="259" y="57" font-size="15" font-weight="700" fill="#1d4ed8">1. SMTP</text><text x="259" y="88">send</text>
<text x="414" y="146" font-size="15" font-weight="700" fill="#1d4ed8" text-anchor="end">2. SMTP</text><text x="414" y="165" text-anchor="end">server to server</text>
<text x="260" y="220" font-size="15" font-weight="700" fill="#8a4b00">3. POP3</text><text x="260" y="252">download</text>
<text x="260" y="298" font-size="12.5" fill="#444">SMTP pushes mail out · POP3 pulls mail in</text>
</g>
</svg>
"""),
],
"formulas": [
("WWW", "World Wide Web", "Linked web pages"),
("URL", "Uniform Resource Locator", "https://www.data.gov.in/"),
("HTML", "HyperText Markup Language", "Writing web pages"),
("TCP/IP", "Transmission Control Protocol/Internet Protocol", "All internet communication"),
("HTTP", "HyperText Transfer Protocol", "Fetching web pages"),
("HTTPS", "HyperText Transfer Protocol Secure", "Online payment pages"),
("SMTP", "Simple Mail Transfer Protocol", "Sending email"),
("POP3", "Post Office Protocol version 3", "Receiving email"),
("FTP", "File Transfer Protocol", "Transferring files"),
("SFTP", "SSH (Secure) File Transfer Protocol", "Secure file transfer"),
("SCP", "Secure Copy Protocol", "Secure file copying"),
("SSH", "Secure Shell", "Secure remote login"),
("TELNET", "Protocol for remote login", "Remote login, not secure"),
("VoIP", "Voice over Internet Protocol", "Voice calls over the internet"),
("SMS", "Short Message Service", "Text message"),
("MMS", "Multimedia Messaging Service", "Message with a picture"),
],
"worked": [
("Which protocol is used to send an email from the sender's mail program to the mail server? (a) POP3 (b) SMTP (c) FTP (d) TELNET (1 mark)", """
<p class="ans"><b>(b) SMTP.</b> Simple Mail Transfer Protocol sends mail. POP3 receives it, FTP transfers files and TELNET is for remote login.</p>
"""),
("Assertion (A): SSH is preferred to TELNET for logging in to a remote computer. Reason (R): SSH encrypts the data sent between the two computers. (a) Both A and R are true and R is the correct explanation of A. (b) Both A and R are true but R is not the correct explanation of A. (c) A is true but R is false. (d) A is false but R is true. (1 mark)", """
<p class="ans"><b>(a)</b> Both are true. TELNET sends even the password as plain text, while SSH encrypts everything. This is exactly why SSH is preferred, so R explains A.</p>
"""),
("What is a web address? How is it different from an email address? (2 marks)", """
<p class="ans">A <b>web address (URL)</b> is the unique address of a website or web page, e.g. https://www.data.gov.in/. <i>(1 mark)</i></p>
<p class="ans">A web address <b>locates a website</b> and is opened in a browser. An <b>email address</b>, such as student@example.com, identifies a person's <b>mailbox</b> and is used to send and receive messages; it always contains the @ sign. <i>(1 mark)</i></p>
"""),
("Meena is about to pay her tuition fee on a page whose URL begins with http://. Should she go ahead? Give a reason. (2 marks)", """
<p class="ans"><b>No</b>, she should not pay on that page. <i>(1 mark)</i></p>
<p class="ans">HTTP does not encrypt data, so her card details could be read by someone who intercepts them. A payment page should use <b>HTTPS</b>, which encrypts the data between the browser and the server. <i>(1 mark)</i></p>
"""),
("Look at the URL https://www.example.com/\u200bresults/\u200bclass10.html and answer: (i) Name the protocol. (ii) Write the domain name. (iii) What does /results/class10.html tell the server? (3 marks)", """
<ol type="i">
<li>The protocol is <b>https</b>, HyperText Transfer Protocol Secure.</li>
<li>The domain name is <b>www.example.com</b>.</li>
<li>It is the <b>path</b>: it asks for the file <b>class10.html</b> in the folder <b>results</b> on that server.</li>
</ol>
<p class="ans">One mark for each part. Copy the domain name exactly, without https:// and without the path.</p>
"""),
("Differentiate between FTP and SFTP. Which one should a school use to upload its students' records, and why? (3 marks)", """
<ul>
<li><b>FTP</b> (File Transfer Protocol) transfers files between computers <b>without encryption</b>. <i>(1 mark)</i></li>
<li><b>SFTP</b> (SSH or Secure File Transfer Protocol) transfers files over SSH, so the password and the files are <b>encrypted</b>. <i>(1 mark)</i></li>
</ul>
<p class="ans">The school should use <b>SFTP</b>. Student records are private, and encryption stops anyone who intercepts the transfer from reading them. <i>(1 mark)</i></p>
"""),
("(a) Explain the steps that take place from typing a URL in a browser to seeing the web page. (3) (b) State one function each of TCP and IP in this process. (1) (4 marks)", """
<p><b>(a)</b></p>
<ol>
<li>The browser (client) reads the URL, and the domain name is translated into the server's IP address.</li>
<li>The browser sends an HTTP or HTTPS <b>request</b> for the page to that <b>web server</b>.</li>
<li>The server finds the page and sends it back as a <b>response</b>; the browser reads the HTML and displays it.</li>
</ol>
<p><b>(b)</b> <b>TCP</b> breaks the data into pieces and reassembles them in order. <b>IP</b> addresses each packet and routes it to the correct computer.</p>
<p class="ans">A labelled client–server diagram like Fig. 1 makes part (a) clearer and quicker to mark.</p>
"""),
("Read the case. Riverdale School stays closed for a week because of heavy rain. Teachers hold live classes with audio and video, put worksheets on the school website, and parents pay fees through their bank's website. (i) Name the web service used for the live classes. (1) (ii) A teacher puts a worksheet on the website and a student saves it on her phone. Name the two actions in order. (1) (iii) Name the web service the parents used, and give one advantage and one safety step. (2) (4 marks, case-based)", """
<ol type="i">
<li><b>Video conferencing</b> (used here for e-learning).</li>
<li>The teacher <b>uploads</b> the worksheet; the student <b>downloads</b> it.</li>
<li>The service is <b>e-banking</b>. <i>Advantage:</i> fees can be paid at any time without visiting the bank. <i>Safety step:</i> check that the URL begins with https:// and that the bank's domain name is spelt correctly before logging in.</li>
</ol>
<p class="ans">In (iii), ½ mark may go to each of the service and the advantage and 1 mark to the safety step, so write all three.</p>
"""),
],
"mistakes": [
("Treating internet and WWW as one", "“WWW is another name for the internet.”", "The internet is the network; the WWW is a collection of linked pages reached through it."),
("Swapping SMTP and POP3", "“SMTP is used to receive mail.”", "SMTP sends mail; POP3 receives (downloads) it."),
("Confusing browser and search engine", "“Google Chrome is a search engine.”", "Chrome is a web browser; Google Search, Bing and DuckDuckGo are search engines."),
("Saying FTP is secure", "“FTP encrypts files during transfer.”", "FTP does not encrypt. SFTP and SCP do, because they work over SSH."),
("Vague reason for HTTPS", "“HTTPS is better because it is safe.”", "HTTPS encrypts the data between browser and server, so it cannot be read on the way."),
("Reversing upload and download", "“I uploaded the sample paper from the CBSE website.”", "From a server to your device is downloading; from your device to a server is uploading."),
("Wrong full form of URL or HTTP", "“Universal Resource Link”, “HyperText Transmission Protocol”", "Uniform Resource Locator; HyperText Transfer Protocol."),
],
"revision": [
"Internet = worldwide network of networks; WWW = linked web pages reached through it.",
"Tim Berners-Lee proposed the World Wide Web in 1989 at CERN.",
"Web server stores and delivers web pages; web client (browser) requests and displays them.",
"URL = protocol + domain name + path; URL means Uniform Resource Locator.",
"Email address = username@domain; a web address has no @ sign.",
"Download: server to your device. Upload: your device to server.",
"Blog: regular posts, newest first. Newsgroup: online discussion area on one subject.",
"Protocol = set of rules for exchanging data.",
"TCP splits, checks and reorders data; IP addresses and routes packets.",
"HTTP is not encrypted; HTTPS is encrypted, so use it for passwords and payments.",
"SMTP sends email; POP3 receives email.",
"Remote login: TELNET (not secure), SSH (secure).",
"File transfer: FTP (not secure), SFTP and SCP (secure, over SSH).",
"A search engine finds pages by keywords: Google, Bing, DuckDuckGo.",
"Web services: e-learning, e-banking, e-shopping, e-reservation, e-governance, chat, email, video conferencing.",
"SMS carries text; MMS also carries pictures, audio and video. G in 5G means generation.",
],
"practice": [
("cbse-class-10-computer-applications-mock-tests.html", "Class 10 Computer Applications mock tests"),
("virtual-labs/computer-science/lab-66.html", "WWW, URL and web hosting virtual lab"),
("virtual-labs/computer-science/lab-65.html", "Network protocol journey virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
