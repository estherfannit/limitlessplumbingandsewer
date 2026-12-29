(function(){
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
// reveal on scroll (tees in concept 4 grow when their section arrives)
var els=[].slice.call(document.querySelectorAll('.rv,.tee'));
if(rm||!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')})}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});els.forEach(function(e){io.observe(e)})}
// header shrinks on scroll
var top=document.querySelector('.top');function onS(){if(top)top.classList.toggle('sm',scrollY>30)}addEventListener('scroll',onS,{passive:true});onS();
// count up
var cs=[].slice.call(document.querySelectorAll('[data-count]'));
if(!rm&&'IntersectionObserver' in window){var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);var el=e.target,n=+el.dataset.count,t0=null;el.textContent='0';
function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/900);el.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.6});cs.forEach(function(c){co.observe(c)})}
// symptom picker tabs
[].forEach.call(document.querySelectorAll('.picker'),function(p){var tabs=[].slice.call(p.querySelectorAll('[role=tab]'));
function sel(i,focus){tabs.forEach(function(t,j){var on=i===j;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=!on});if(focus)tabs[i].focus()}
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(i)});t.addEventListener('keydown',function(e){var k=e.key,n=tabs.length;
if(k==='ArrowDown'||k==='ArrowRight'){e.preventDefault();sel((i+1)%n,1)}else if(k==='ArrowUp'||k==='ArrowLeft'){e.preventDefault();sel((i-1+n)%n,1)}else if(k==='Home'){e.preventDefault();sel(0,1)}else if(k==='End'){e.preventDefault();sel(n-1,1)}})})});
// form
[].forEach.call(document.querySelectorAll('[data-form]'),function(f){f.addEventListener('submit',function(e){e.preventDefault();f.querySelector('.sent').textContent='Thanks, we got it. We’ll call you back soon. If it’s urgent, call (425) 870-2946.'})});
// flip bar page jump
var j=document.querySelector('[data-jump]');if(j)j.addEventListener('change',function(){location.href=j.value});
})();
// Concept 4: draw the logo's L-P-S pipe in the hero, then run it to the page pipe
(function(){var hero=document.querySelector('.c3 .hero');if(!hero)return;var NS='http://www.w3.org/2000/svg';
var probe=document.createElement('i');probe.style.cssText='position:absolute;top:0;left:var(--rail);width:var(--pipe);height:1px;visibility:hidden';hero.appendChild(probe);
var svg=document.createElementNS(NS,'svg');svg.setAttribute('class','lps');svg.setAttribute('aria-hidden','true');hero.insertBefore(svg,hero.querySelector('.wrap'));
function draw(){var W=hero.clientWidth,H=hero.clientHeight,hr=hero.getBoundingClientRect(),pr=probe.getBoundingClientRect(),p=pr.width,rx=pr.left-hr.left+p/2;
var h1=hero.querySelector('h1'),s,x0,y0,wide=W>900;
if(wide){s=Math.min(1.25,(H-110)/560);x0=Math.max(W*.58,Math.min(W-330*s-40,W*.66));y0=H-38-525*s}
else{var top=h1.getBoundingClientRect().top-hr.top;s=Math.max(.22,Math.min(.42,(top-60)/560));x0=W-300*s-24;y0=Math.max(18,top-40-525*s)}
var X=function(v){return(x0+v*s).toFixed(1)},Y=function(v){return(y0+v*s).toFixed(1)},R=function(v){return(v*s).toFixed(1)};
var ye=y0+525*s,r=Math.min(36,(H-ye)*.9,Math.max(10,ye/4));
// one continuous pipe: L stem, foot to the P, P bowl, stem down into the S, S tail, then left and down to the page pipe
var d='M'+X(40)+' '+Y(0)+'V'+Y(180)+'H'+X(210)+'A'+R(52)+' '+R(52)+' 0 0 1 '+X(210)+' '+Y(284)+'H'+X(150)+'V'+Y(375)
+'A'+R(50)+' '+R(50)+' 0 0 0 '+X(200)+' '+Y(425)+'A'+R(50)+' '+R(50)+' 0 0 1 '+X(200)+' '+Y(525)+'H'+(rx+r).toFixed(1)
+'A'+r.toFixed(1)+' '+r.toFixed(1)+' 0 0 0 '+rx.toFixed(1)+' '+(ye+r).toFixed(1)+'V'+(H+2);
var stub='M'+X(0)+' '+Y(180)+'H'+X(40)+'M'+X(150)+' '+Y(180)+'V'+Y(284)+'M'+X(150)+' '+Y(375)+'A'+R(50)+' '+R(50)+' 0 0 1 '+X(250)+' '+Y(375);
var layer=function(path,w,c,cls){return'<path class="'+cls+'" pathLength="1" d="'+path+'" stroke="'+c+'" stroke-width="'+w+'"/>'};
var out='';[[d],[stub]].forEach(function(a){out+=layer(a[0],p+3,'#1A8746','d')+layer(a[0],p*.62,'#4CA751','d')+layer(a[0],p*.2,'#9BDC9E','d')});
out+='<path class="fl" d="'+d+'" stroke-width="'+p+'"/>';
[[40,180],[150,180],[150,375],[210,180]].forEach(function(c){var k=Math.min(p*1.7,26*s+4);out+='<rect class="cp" x="'+(x0+c[0]*s-k/2)+'" y="'+(y0+c[1]*s-k/2)+'" width="'+k+'" height="'+k+'" rx="3"/>'});
svg.setAttribute('viewBox','0 0 '+W+' '+H);svg.innerHTML=out}
draw();var t;addEventListener('resize',function(){clearTimeout(t);t=setTimeout(draw,120)});
document.fonts&&document.fonts.ready.then(draw)})();
// project photo lightbox
(function(){var links=[].slice.call(document.querySelectorAll('[data-lb]'));if(!links.length)return;
var box=document.createElement('div');box.className='lb';box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label','Photo');
box.innerHTML='<button type="button" aria-label="Close">×</button><figure style="margin:0"><img alt=""><p></p></figure>';document.body.appendChild(box);
var img=box.querySelector('img'),cap=box.querySelector('p'),btn=box.querySelector('button'),last=null;
function close(){box.hidden=true;if(last)last.focus()}
links.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();last=a;var i=a.querySelector('img');img.src=a.getAttribute('href');img.alt=i?i.alt:'';cap.textContent=i?i.alt:'';box.hidden=false;btn.focus()})});
btn.addEventListener('click',close);box.addEventListener('click',function(e){if(e.target===box)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!box.hidden)close()});
})();
// close desktop dropdowns with Escape
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;var a=document.activeElement;if(a&&a.closest&&a.closest('.nv')){a.closest('.nv').querySelector('.nt').focus();a.blur()}});
// Old limitlessundergroundsolutions.com links carried a #section. After the 301 to underground.html,
// send each one on to its matching page (see redirect-map.md).
(function(){if(!/(^|\/)underground\.html$/.test(location.pathname))return;
var m={service1:'drain-clearing.html',service2:'underground-drainage.html',service3:'sewer-repair.html',service4:'water-line-repair.html',
service6:'underground-land-clearing.html',service7:'underground-excavation.html',gallery:'underground-projects.html',contactus:'contact.html'};
var h=location.hash.slice(1);if(m[h])location.replace(m[h]);})();
// Concept 2: timeline fills as you scroll, and the call bar shows once the hero is out of view
(function(){if(!document.body.classList.contains('c2'))return;
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
var lists=[].slice.call(document.querySelectorAll('.steps')),bar=document.querySelector('.scta'),tick=false;
function upd(){tick=false;var mid=innerHeight*.6;
lists.forEach(function(l){var r=l.getBoundingClientRect(),p=Math.max(0,Math.min(1,(mid-r.top)/r.height));if(rm)p=1;l.style.setProperty('--p',p.toFixed(3));
[].forEach.call(l.children,function(li){li.classList.toggle('on',rm||li.getBoundingClientRect().top+24<mid)})});
if(bar){var c=document.querySelector('.contact');var nearEnd=c&&c.getBoundingClientRect().top<innerHeight;bar.classList.toggle('show',scrollY>520&&!nearEnd)}}
function req(){if(!tick){tick=true;requestAnimationFrame(upd)}}
addEventListener('scroll',req,{passive:true});addEventListener('resize',req);upd();})();
