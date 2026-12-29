(function(){
 [].forEach.call(document.querySelectorAll('.side .widget'),function(w){
  if(w.querySelector('.readmore'))return;
  var a=w.querySelector('.post-title a, h3 a, h2 a');
  var sn=null;['.snippet-item','.post-snippet','[class*="snippet"]','.post-summary > p','.post-body'].some(function(q){sn=w.querySelector(q);return sn;});
  if(!a||!sn||sn.textContent.trim().length<120)return;
  sn.classList.add('clamp');
  var r=document.createElement('a');r.className='readmore';r.href=a.href;r.textContent='Read more \u2192';
  sn.parentNode.insertBefore(r,sn.nextSibling);
 });
})();
(function(){
 var body=document.getElementById('post-body');
 if(!body)return;
 var post=body.closest('.post');
 // reading progress
 var bar=document.createElement('div');bar.id='readbar';document.body.appendChild(bar);
 window.addEventListener('scroll',function(){var r=post.getBoundingClientRect(),h=post.offsetHeight-innerHeight;bar.style.width=Math.max(0,Math.min(100,(-r.top/(h>0?h:1))*100))+'%';},{passive:true});
 // contents
 var hs=body.querySelectorAll('h2');
 if(hs.length>=3){var t=document.createElement('nav');t.className='toc';t.setAttribute('aria-label','In this article');var ol='';
  [].forEach.call(hs,function(h,i){h.id=h.id||('s'+(i+1));ol+='<li><a href="#'+h.id+'">'+h.textContent+'</a></li>';});
  t.innerHTML='<b>In this article</b><ol>'+ol+'</ol>';var p=body.querySelector('p');(p&&p.nextSibling)?body.insertBefore(t,p.nextSibling):body.prepend(t);}
 // labels
 var tags=[].map.call(post.querySelectorAll('.meta .tag'),function(a){return a.textContent.trim();});
 var cls=tags.indexOf('CBSE Class 10')>=0?'10':(tags.indexOf('CBSE Class 12')>=0||tags.indexOf('NEET')>=0||tags.indexOf('JEE')>=0)?'12':'';
 function norm(s){return s.toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,' ').trim();}
 var STOP={and:1,of:1,the:1,in:1,to:1,a:1,an:1,its:1,with:1,class:1,cbse:1};
 function toks(s){return norm(s).split(' ').filter(function(w){return w.length>2&&!STOP[w];});}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
 fetch('https://cbsemock.org.in/blog-links/related.json',{cache:'default'}).then(function(r){return r.json();}).then(function(D){
  var ch=null;
  tags.forEach(function(tg){if(ch)return;var n=norm(tg),tk=toks(tg);if(tk.length<1)return;
   D.chapters.forEach(function(c){if(ch||(cls&&c.cls!==cls))return;var ct=toks(c.name);
    if(c.keys.indexOf(n)>=0||(tk.length>=1&&tk.every(function(w){return ct.indexOf(w)>=0;})&&tk.length>=Math.min(2,ct.length)))ch=c;});});
  if(!ch)return;
  var anyPaper=(ch.papers[0]||{}).url||D.test_centre;
  // quiz
  if(ch.quiz&&ch.quiz.length){var q=document.createElement('section');q.className='quiz';q.setAttribute('aria-label','Quick quiz');
   var h='<h3>Test yourself: '+esc(ch.name)+'</h3><p class="sub">'+ch.quiz.length+' quick questions from our board-style question bank. Tap an answer.</p>';
   ch.quiz.forEach(function(x,i){h+='<div class="qz" data-a="'+x.a+'"><p>'+(i+1)+'. '+esc(x.q)+'</p><div class="opts">'+x.o.map(function(o,j){return '<button type="button" data-j="'+j+'">'+esc(o)+'</button>';}).join('')+'</div></div>';});
   q.innerHTML=h+'<div class="score" aria-live="polite"></div>';var score=0,done=0;
   [].forEach.call(q.querySelectorAll('.qz'),function(z){z.addEventListener('click',function(e){var b=e.target.closest('button');if(!b||z.classList.contains('done'))return;
     var a=+z.dataset.a,j=+b.dataset.j;z.classList.add('done');z.querySelectorAll('button')[a].classList.add('ok');if(j!==a)b.classList.add('no');else score++;done++;
     if(done===ch.quiz.length)q.querySelector('.score').innerHTML='You scored '+score+' / '+done+'. <a href="'+esc(anyPaper)+'">Take a full mock test on CBSEMock →</a>';});});
   var h2=body.querySelectorAll('h2');(h2.length>=2)?body.insertBefore(q,h2[1]):body.appendChild(q);}
  // related section
  var s='<h2>Practise '+esc(ch.name)+' on CBSEMock</h2><p>Free, for Class '+esc(ch.cls)+' '+esc(ch.subject)+'.</p>';
  if(ch.videos&&ch.videos.length){s+='<div class="rel-sec"><h3>WATCH THE FULL LESSON</h3>'+ch.videos.map(function(v){return '<div class="vid" data-id="'+esc(v.id)+'" role="button" tabindex="0" aria-label="Play: '+esc(v.title)+'"><img loading="lazy" alt="" src="https://i.ytimg.com/vi/'+esc(v.id)+'/hqdefault.jpg"/><span>'+esc(v.title)+'</span></div>';}).join('')+'</div>';}
  if(ch.labs&&ch.labs.length){s+='<div class="rel-sec"><h3>VIRTUAL LABS</h3><div class="labs">'+ch.labs.map(function(l){return '<a class="lab" href="'+esc(l.url)+'">'+(l.img?'<div class="pic" style="background-image:url(\''+esc(l.img)+'\')"></div>':'<div class="pic art">⚗</div>')+'<div class="kind">VIRTUAL LAB</div><div class="t">'+esc(l.title)+'</div><div class="go">Try the lab →</div></a>';}).join('')+'</div></div>';}
  var L=[];L.push('<a class="lk" href="'+esc(ch.notes)+'"><i>📘</i><span><b>Chapter notes</b><small>'+esc(ch.name)+', explained simply</small></span></a>');
  if(ch.practice)L.push('<a class="lk" href="'+esc(ch.practice)+'"><i>✍</i><span><b>Chapter practice</b><small>Important questions and the weekly booster</small></span></a>');
  ch.papers.forEach(function(p){L.push('<a class="lk" href="'+esc(p.url)+'"><i>📝</i><span><b>'+esc(p.title)+'</b><small>Full papers, timed, with solutions</small></span></a>');});
  if(ch.cls==='12'&&/Physics|Chemistry|Biology|Maths/.test(ch.subject))L.push('<a class="lk" href="'+esc(D.test_centre)+'"><i>🎯</i><span><b>JEE / NEET Test Centre</b><small>Full-length mock tests</small></span></a>');
  s+='<div class="rel-sec"><h3>NOTES AND PRACTICE PAPERS</h3><div class="links">'+L.join('')+'</div></div>';
  if(ch.formula&&ch.formula.length&&!body.querySelector('a[href*="formula-board"],img[src*="formula"]')){var f=ch.formula[0];s+='<div class="rel-sec"><h3>FORMULA CARD</h3><a class="fcard" href="'+esc(f.url)+'"><img loading="lazy" alt="'+esc(f.title)+'" src="'+esc(f.img)+'"/></a></div>';}
  s+='<div class="tgbox">New posts, papers and formula cards every week on Telegram.<a href="'+esc(D.telegram)+'" rel="noopener" target="_blank">Join the channel</a></div>';
  var r=document.createElement('section');r.className='related';r.innerHTML=s;
  var pr=post.querySelector('.practice');post.insertBefore(r,pr||null);
  // compact copy in the sidebar, under the promo box
  var side=document.querySelector('.side');
  if(side){var m='<h3>FOR THIS CHAPTER</h3><div class="cn">'+esc(ch.name)+'</div>';
   if(ch.videos&&ch.videos.length)m+=ch.videos.map(function(v){return '<a class="mlab" href="https://www.youtube.com/watch?v='+esc(v.id)+'" target="_blank" rel="noopener"><span class="p" style="background-image:url(\'https://i.ytimg.com/vi/'+esc(v.id)+'/mqdefault.jpg\')"></span><b>▶ '+esc(v.title)+'</b></a>';}).join('');
   if(ch.labs&&ch.labs.length)m+='<div class="sub">VIRTUAL LABS</div>'+ch.labs.map(function(l){return '<a class="mlab" href="'+esc(l.url)+'"><span class="p"'+(l.img?' style="background-image:url(\''+esc(l.img)+'\')"':'')+'></span><b>'+esc(l.title)+'</b></a>';}).join('');
   var ml=['<a class="mlink" href="'+esc(ch.notes)+'"><i>📘</i>Chapter notes</a>'];
   if(ch.practice)ml.push('<a class="mlink" href="'+esc(ch.practice)+'"><i>✍</i>Chapter practice</a>');
   ch.papers.forEach(function(x){ml.push('<a class="mlink" href="'+esc(x.url)+'"><i>📝</i>'+esc(x.title)+'</a>');});
   if(ch.cls==='12'&&/Physics|Chemistry|Biology|Maths/.test(ch.subject))ml.push('<a class="mlink" href="'+esc(D.test_centre)+'"><i>🎯</i>JEE / NEET Test Centre</a>');
   m+='<div class="sub">NOTES AND PAPERS</div>'+ml.join('');
   var bx=document.createElement('div');bx.className='box chap';bx.innerHTML=m;
   var promo=side.querySelector('.promo');side.insertBefore(bx,promo?promo.nextSibling:side.firstChild);}
  [].forEach.call(r.querySelectorAll('.vid'),function(v){function play(){v.innerHTML='<iframe allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen="" src="https://www.youtube.com/embed/'+v.dataset.id+'?autoplay=1" title="YouTube video"></iframe>';}
   v.addEventListener('click',play);v.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();play();}});});
 }).catch(function(){});
})();
