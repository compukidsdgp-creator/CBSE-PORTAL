import pathlib, xml.dom.minidom
css = pathlib.Path('skin.css').read_text()
rel = pathlib.Path('related.js').read_text()
assert ']]>' not in rel
assert ']]>' not in css
P = 'https://cbsemock.org.in/'
chips = ['CBSE Class 10', 'CBSE Class 12', 'Maths', 'Physics', 'Chemistry', 'Biology', 'Board Exam Tips', 'NEET']
chip_html = '\n'.join(f"<a expr:href='data:blog.homepageUrl + &quot;search/label/{c.replace(' ', '%20')}&quot;'>{c}</a>" for c in chips)
js = r"""
(function(){
 var b=document.getElementById('menu-btn'),n=document.getElementById('nav');
 if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
 var body=document.getElementById('post-body');
 if(body){[].forEach.call(body.querySelectorAll('p'),function(p){var k=p.children;if(k.length===1&&k[0].tagName==='B'&&p.textContent.trim()===k[0].textContent.trim()&&/[=→]/.test(p.textContent)){p.className+=' formula';}});}
})();
"""
X = f"""<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE html>
<html b:css='false' b:defaultwidgetversion='2' b:layoutsVersion='3' b:responsive='true' b:templateVersion='1.0.0' expr:dir='data:blog.languageDirection' expr:lang='data:blog.localeUnderscoreDelimited' xmlns='http://www.w3.org/1999/xhtml' xmlns:b='http://www.google.com/2005/gml/b' xmlns:data='http://www.google.com/2005/gml/data' xmlns:expr='http://www.google.com/2005/gml/expr'>
<head>
<meta content='width=device-width, initial-scale=1' name='viewport'/>
<b:include data='blog' name='all-head-content'/>
<title><b:if cond='data:view.isHomepage'><data:blog.title.escaped/><b:else/><data:view.title.escaped/> | <data:blog.title.escaped/></b:if></title>
<meta content='#0f2347' name='theme-color'/>
<b:if cond='data:blog.analyticsAccountNumber'>
<script async='async' expr:src='&quot;https://www.googletagmanager.com/gtag/js?id=&quot; + data:blog.analyticsAccountNumber'/>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','<data:blog.analyticsAccountNumber/>');</script>
</b:if>
<link href='https://fonts.googleapis.com' rel='preconnect'/>
<link crossorigin='anonymous' href='https://fonts.gstatic.com' rel='preconnect'/>
<link href='https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@400;600;700&amp;family=Inter:wght@400;500;600;700;800&amp;display=swap' rel='stylesheet'/>
<b:skin><![CDATA[{css}]]></b:skin>
<b:template-skin><![CDATA[
body#layout .top,body#layout .mast,body#layout .foot{{display:none}}
body#layout .main{{display:flex;gap:16px}}
body#layout .side{{width:300px}}
]]></b:template-skin>
</head>
<body>
<a class='skip' href='#content'>Skip to content</a>
<header class='top'><div class='wrap'>
<a class='brand' expr:href='data:blog.homepageUrl'>CBSE<b>Mock</b><small>The exam notebook</small></a>
<button aria-controls='nav' aria-expanded='false' class='menu-btn' id='menu-btn' type='button'>Menu</button>
<nav aria-label='CBSEMock portal' class='nav' id='nav'>
<a href='{P}test-centre/'>Test Centre</a>
<a href='{P}'>Mock Papers</a>
<a href='{P}learn/'>Chapter Notes</a>
<a href='{P}formula-board/'>Formula Board</a>
<a href='{P}mistake-bank/'>Mistake Bank</a>
<a class='cta' href='{P}'>Free mock tests</a>
</nav>
</div></header>

<b:if cond='data:view.isHomepage'>
<section class='mast'><div class='wrap'>
<h1>Where marks are won and lost</h1>
<p>Worked examples, formula revision and the small mistakes that cost board marks, from a teacher with 20 years in the CBSE classroom. Free for Class 10 and 12.</p>
<div class='chips'>
{chip_html}
</div>
</div></section>
</b:if>

<div class='wrap main' id='content'>
<main>
<b:section class='adarea' id='ads-top' maxwidgets='1' showaddelement='yes'/>
<b:section class='blogmain' id='main' maxwidgets='1' showaddelement='no'>
<b:widget id='Blog1' locked='true' title='Blog Posts' type='Blog' version='2' visible='true'>
<b:includable id='main'>
<b:if cond='data:view.isSingleItem'>
 <b:loop values='data:posts' var='post'>
  <article class='post'>
   <div class='crumbs'><a expr:href='data:blog.homepageUrl'>Home</a><b:if cond='data:post.labels'> &#8250; <a expr:href='data:post.labels.first.url'><data:post.labels.first.name/></a></b:if></div>
   <h1><data:post.title/></h1>
   <div class='meta'><time expr:datetime='data:post.date.iso8601'><data:post.date/></time><b:loop values='data:post.labels' var='label'><a class='tag' expr:href='data:label.url'><data:label.name/></a></b:loop></div>
   <div class='body' id='post-body'><data:post.body/></div>
   <aside class='practice'>
    <div><h3>Now try it under exam conditions</h3><p>Free chapter-wise mock tests with instant scores, full solutions and timed papers.</p></div>
    <a href='{P}'>Start a free mock test</a>
   </aside>
   <div class='share'>Share:
    <a expr:href='&quot;https://wa.me/?text=&quot; + data:post.title.escaped + &quot;%20&quot; + data:post.url.canonical' rel='noopener' target='_blank'>WhatsApp</a>
    <a expr:href='&quot;https://t.me/share/url?url=&quot; + data:post.url.canonical' rel='noopener' target='_blank'>Telegram</a>
    <a expr:href='&quot;https://www.facebook.com/sharer/sharer.php?u=&quot; + data:post.url.canonical' rel='noopener' target='_blank'>Facebook</a>
   </div>
  </article>
  <b:if cond='data:post.allowComments'>
   <section class='comments-box' id='comments'><h2>Questions and comments</h2><b:include data='post' name='commentPicker'/></section>
  </b:if>
 </b:loop>
<b:else/>
 <b:if cond='data:view.isLabelSearch'><p class='status'>Posts on <b><data:view.search.label/></b></p></b:if>
 <b:if cond='data:view.isSearch and not data:view.isLabelSearch'><p class='status'>Search results for <b><data:view.search.query/></b></p></b:if>
 <b:if cond='data:posts.empty'><p class='status'>No posts found here yet. Try another topic.</p></b:if>
 <div class='grid'>
 <b:loop index='i' values='data:posts' var='post'>
  <article expr:class='(data:i == 0 and data:view.isHomepage) ? &quot;card lead&quot; : &quot;card&quot;'>
   <b:if cond='data:post.featuredImage'>
    <a class='thumb' expr:aria-label='data:post.title' expr:href='data:post.url' expr:style='&quot;background-image:url(&quot; + resizeImage(data:post.featuredImage, 900, &quot;16:9&quot;) + &quot;)&quot;'/>
   <b:else/>
    <a class='thumb blank' expr:href='data:post.url'><b:if cond='data:post.labels'><data:post.labels.first.name/><b:else/>CBSEMock</b:if></a>
   </b:if>
   <div class='in'>
    <h2><a expr:href='data:post.url'><data:post.title/></a></h2>
    <p><data:post.snippets.short/></p>
    <div class='meta'><time expr:datetime='data:post.date.iso8601'><data:post.date/></time><b:loop index='j' values='data:post.labels' var='label'><b:if cond='data:j lt 2'><a class='tag' expr:href='data:label.url'><data:label.name/></a></b:if></b:loop></div>
   </div>
  </article>
 </b:loop>
 </div>
 <nav class='pager'>
  <b:if cond='data:newerPageUrl'><a expr:href='data:newerPageUrl'>&#8592; Newer posts</a><b:else/><span/></b:if>
  <b:if cond='data:olderPageUrl'><a expr:href='data:olderPageUrl'>Older posts &#8594;</a></b:if>
 </nav>
</b:if>
</b:includable>
</b:widget>
</b:section>
<b:section class='adarea' id='ads-bottom' maxwidgets='1' showaddelement='yes'/>
</main>

<aside class='side'>
<b:section class='adarea' id='ads-side' maxwidgets='1' showaddelement='yes'/>
<div class='box promo'>
 <h3>Board exams are coming</h3>
 <p>Practise with free CBSE mock tests, chapter notes and the JEE / NEET Test Centre.</p>
 <a class='btn' href='{P}'>Visit CBSEMock</a>
</div>
<div class='box tg'>
 <h3>Follow on Telegram</h3>
 <p style='margin:0 0 10px;font-size:15px'>New articles, papers and formula cards every week.</p>
 <a class='btn' href='https://t.me/cbsemockportal' rel='noopener' target='_blank'>Join the channel</a>
</div>
<b:section class='sidebar' id='sidebar' showaddelement='yes'>
<b:widget id='BlogSearch1' locked='false' title='Search' type='BlogSearch' version='2' visible='true'>
<b:includable id='main'>
 <div class='box'><h3>Search the notebook</h3>
 <form class='search' expr:action='data:blog.searchUrl' method='get' role='search'><input aria-label='Search posts' name='q' placeholder='e.g. half-life' type='search'/><button type='submit'>Search</button></form></div>
</b:includable>
</b:widget>
<b:widget id='PopularPosts1' locked='false' title='Most read' type='PopularPosts' version='2' visible='true'>
<b:widget-settings>
<b:widget-setting name='numItemsToShow'>5</b:widget-setting>
<b:widget-setting name='showThumbnails'>false</b:widget-setting>
<b:widget-setting name='showSnippets'>false</b:widget-setting>
<b:widget-setting name='timeRange'>LAST_YEAR</b:widget-setting>
</b:widget-settings>
<b:includable id='main'>
 <b:if cond='data:posts'><div class='box'><h3>Most read</h3><ul><b:loop values='data:posts' var='post'><li><a expr:href='data:post.url'><data:post.title/></a></li></b:loop></ul></div></b:if>
</b:includable>
</b:widget>
<b:widget id='Label1' locked='false' title='Topics' type='Label' version='2' visible='true'>
<b:widget-settings>
<b:widget-setting name='sorting'>FREQUENCY</b:widget-setting>
<b:widget-setting name='display'>CLOUD</b:widget-setting>
<b:widget-setting name='selectedLabelsList'/>
<b:widget-setting name='showType'>ALL</b:widget-setting>
<b:widget-setting name='showFreqNumbers'>false</b:widget-setting>
</b:widget-settings>
<b:includable id='main'>
 <div class='box'><h3>Topics</h3><div class='cloud'><b:loop values='data:labels' var='label'><a class='tag' expr:href='data:label.url'><data:label.name/></a></b:loop></div></div>
</b:includable>
</b:widget>
</b:section>
</aside>
</div>

<footer class='foot'><div class='wrap'>
<div><a class='brand' href='{P}'>CBSE<b>Mock</b></a><br/>Free study portal for CBSE Class 10 and 12, JEE and NEET.</div>
<nav aria-label='Footer'>
<a href='{P}test-centre/'>Test Centre</a>
<a href='{P}learn/'>Chapter Notes</a>
<a href='{P}formula-board/'>Formula Board</a>
<a href='{P}why-reels/'>WHY? Reels</a>
<a href='{P}about.html'>About</a>
</nav>
</div></footer>
<script>//<![CDATA[{js}
{rel}//]]></script>
</body>
</html>
"""
pathlib.Path('cbsemock-exam-notebook-theme.xml').write_text(X, encoding='utf-8')
xml.dom.minidom.parseString(X.encode())
print('well-formed', len(X))
