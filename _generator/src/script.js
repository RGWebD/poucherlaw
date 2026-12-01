(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* intro */
const intro=$('.intro');
if(intro){let seen=false;try{seen=sessionStorage.getItem('pl_gate')}catch(e){}
 if(RM||seen){intro.remove();goHero()}else{try{sessionStorage.setItem('pl_gate','1')}catch(e){}
  intro.hidden=false;document.documentElement.style.overflow='hidden';let done=false;
  const end=()=>{if(done)return;done=true;intro.classList.add('go');document.documentElement.style.overflow='';setTimeout(goHero,250);setTimeout(()=>intro.remove(),700)};
  intro.addEventListener('click',end);addEventListener('keydown',end,{once:true});setTimeout(end,2100)}}
else goHero();
function goHero(){const h=$('.hero');if(h)requestAnimationFrame(()=>h.classList.add('go'))}
/* text size */
const setTs=v=>{document.documentElement.dataset.ts=v;try{localStorage.setItem('pl_ts',v)}catch(e){}$$('.tsize button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.ts==v))};
const cur=document.documentElement.dataset.ts||'1';$$('.tsize button').forEach(b=>{b.setAttribute('aria-pressed',b.dataset.ts==cur);b.onclick=()=>setTs(b.dataset.ts)});
/* menu */
const bur=$('.burger'),mn=$('#mnav');if(bur)bur.onclick=()=>{const o=bur.getAttribute('aria-expanded')==='true';bur.setAttribute('aria-expanded',!o);mn.hidden=o;bur.setAttribute('aria-label',o?'Open menu':'Close menu')};
if(bur)addEventListener('keydown',e=>{if(e.key==='Escape'&&bur.getAttribute('aria-expanded')==='true'){bur.click();bur.focus()}});
/* live status (America/New_York) */
const H=window.PL_HOURS||{};const DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
function nowNY(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hourCycle:'h23'}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;return{d:['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),m:+g('hour')%24*60+ +g('minute')}}
const fmt=m=>{const h=Math.floor(m/60),mm=m%60;return (h%12||12)+(mm?':'+String(mm).padStart(2,'0'):'')+' '+(h<12?'AM':'PM')};
function status(){const n=nowNY(),t=H[n.d];let open=false,s;
 if(t&&n.m>=t[0]&&n.m<t[1]){open=true;s=`Open now · until ${fmt(t[1])}`}
 else{let k=0,d=n.d;if(t&&n.m<t[0]){s=`Closed now · opens today at ${fmt(t[0])}`}else{for(k=1;k<8;k++){d=(n.d+k)%7;if(H[d])break}s=`Closed now · opens ${k===1?'tomorrow':DN[d]} at ${fmt(H[d][0])}`}}
 $$('[data-status-long]').forEach(e=>e.textContent=s);$$('[data-status]').forEach(e=>e.textContent=s.replace(' now',''));$$('.status,.sh-status,.status-line').forEach(e=>e.classList.toggle('is-open',open));
 $$('.lan').forEach(l=>l.classList.toggle('today',+l.dataset.dow===n.d))}
status();setInterval(status,60000);
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(e=>RM?e.classList.add('in'):io.observe(e));
/* odometers */
function roll(o){$$('.dg',o).forEach((d,i)=>{d.style.setProperty('--k',i);d.firstElementChild.style.transform=`translateY(-${d.dataset.d}em)`})}
const oio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){roll(e.target);oio.unobserve(e.target)}}),{threshold:.4});
$$('.odo').forEach(o=>{if(RM){$$('.dg',o).forEach(d=>{d.firstElementChild.style.transition='none'});roll(o)}else oio.observe(o)});
/* gate frame carousel */
$$('.gf.multi').forEach(g=>{const imgs=$$('.gf-img',g),cap=$('.gf-cap',g),dots=$$('.gf-dots i',g);let i=0,timer=null,hover=false;
 const show=n=>{i=(n+imgs.length)%imgs.length;imgs.forEach((im,k)=>{if(k===i){im.loading='eager'}im.classList.toggle('on',k===i)});dots.forEach((d,k)=>d.classList.toggle('on',k===i));cap.textContent=imgs[i].dataset.cap};
 dots[0]&&dots[0].classList.add('on');
 $('.prev',g).onclick=()=>{show(i-1);restart()};$('.next',g).onclick=()=>{show(i+1);restart()};
 const tick=()=>{if(!hover&&!document.hidden&&vis)show(i+1)};let vis=true;
 new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(g);
 const restart=()=>{clearInterval(timer);if(!RM)timer=setInterval(tick,6000)};
 g.addEventListener('mouseenter',()=>hover=true);g.addEventListener('mouseleave',()=>hover=false);g.addEventListener('focusin',()=>hover=true);g.addEventListener('focusout',()=>hover=false);
 setTimeout(()=>imgs.forEach(im=>im.loading='eager'),1200);restart()});
/* dappled live-oak light */
$$('canvas.dapple').forEach(cv=>{const ctx=cv.getContext('2d');let W,Hh,leaves=[],run=false,t0=performance.now();const D=Math.min(devicePixelRatio||1,2);
 const size=()=>{const r=cv.getBoundingClientRect();W=r.width;Hh=r.height;cv.width=W*D;cv.height=Hh*D;ctx.setTransform(D,0,0,D,0,0);
  const n=Math.min(70,Math.round(W*Hh/9000)+10);leaves=[];for(let k=0;k<n;k++)leaves.push({x:Math.random()*W,y:Math.random()*Hh,r:18+Math.random()*46,a:Math.random()*6.28,s:.3+Math.random()*.7})};
 const draw=t=>{ctx.clearRect(0,0,W,Hh);ctx.fillStyle='rgba(40,52,40,.16)';ctx.filter='blur(10px)';
  for(const l of leaves){const sw=Math.sin(t/2400*l.s+l.a)*10;ctx.beginPath();ctx.ellipse(l.x+sw,l.y+sw*.4,l.r,l.r*.62,l.a,0,6.28);ctx.fill()}ctx.filter='none'};
 const loop=t=>{if(!run)return;draw(t-t0);requestAnimationFrame(loop)};
 size();draw(0);addEventListener('resize',()=>{size();draw(0)});
 if(!RM)new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(loop)}else if(!v)run=false}).observe(cv)});
/* fingerpost tabs */
const tl=$('.fp-boards');if(tl){const tabs=$$('[role=tab]',tl);
 const sel=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;$('#'+x.getAttribute('aria-controls')).hidden=!on});if(focus)t.focus()};
 tabs.forEach((t,k)=>{t.onclick=()=>sel(t);t.onkeydown=e=>{let n=null;if(e.key==='ArrowDown'||e.key==='ArrowRight')n=tabs[(k+1)%tabs.length];if(e.key==='ArrowUp'||e.key==='ArrowLeft')n=tabs[(k-1+tabs.length)%tabs.length];if(e.key==='Home')n=tabs[0];if(e.key==='End')n=tabs[tabs.length-1];if(n){e.preventDefault();sel(n,true)}}})}
/* stepping stones + path line */
$$('.path').forEach(path=>{const st=$$('.stone',path);
 const upd=()=>{const r=path.getBoundingClientRect(),vh=innerHeight;const q=Math.max(0,Math.min(1,(vh*.9-r.top)/(vh*.4)));path.style.setProperty('--q',RM?1:q);
  st.forEach((s,k)=>{if(RM||s.getBoundingClientRect().top<vh*.8)s.classList.add('on')})};
 addEventListener('scroll',upd,{passive:true});upd()});
/* scroll meter */
const meter=$('.meter');const sm=()=>{const h=document.documentElement.scrollHeight-innerHeight;meter&&meter.style.setProperty('--sp',h>0?Math.min(1,scrollY/h):0)};addEventListener('scroll',sm,{passive:true});sm();
/* CTA lantern lights when seen */
const cio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('lit');cio.unobserve(e.target)}}),{threshold:.3});$$('.cta').forEach(c=>RM?c.classList.add('lit'):cio.observe(c));
/* hotspots */
const fit=()=>$$('.hs').forEach(h=>{h.classList.remove('rev','fwd');const lab=$('.hs-lab',h);const r=h.getBoundingClientRect(),w=Math.min(220,lab.offsetWidth||200),fr=h.parentElement.getBoundingClientRect();if(r.left+r.width/2+w/2>fr.right)h.classList.add('rev');else if(r.left+r.width/2-w/2<fr.left)h.classList.add('fwd')});
$$('.hs').forEach(h=>h.addEventListener('click',()=>{const o=h.classList.contains('open');$$('.hs').forEach(x=>x.classList.remove('open'));if(!o)h.classList.add('open')}));fit();addEventListener('resize',fit);
/* checklists (one per .cklist, stored per page key) */
$$('.cklist').forEach(box=>{const key='pl_list_'+box.dataset.key,cks=$$('[data-ck]',box);let st={};try{st=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
 const cnt=()=>{const b=$('[data-ckn]',box);if(b)b.textContent=cks.filter(c=>c.checked).length};
 cks.forEach(c=>{c.checked=!!st[c.dataset.ck];c.onchange=()=>{st[c.dataset.ck]=c.checked;try{localStorage.setItem(key,JSON.stringify(st))}catch(e){}cnt()}});cnt();
 const pr=$('[data-print]',box);if(pr)pr.onclick=()=>print();const cl=$('[data-ckclear]',box);if(cl)cl.onclick=()=>{cks.forEach(c=>c.checked=false);st={};try{localStorage.removeItem(key)}catch(e){}cnt()}});
/* practice-areas dropdown */
$$('.dd').forEach(dd=>{const bt=$('.dd-btn',dd);let t,ts=0;const set=o=>{clearTimeout(t);if(o&&!dd.classList.contains('open'))ts=Date.now();dd.classList.toggle('open',o);bt.setAttribute('aria-expanded',o);bt.setAttribute('aria-label',o?'Hide practice area pages':'Show practice area pages')};
 const fine=matchMedia('(hover:hover)');
 dd.addEventListener('mouseenter',()=>{if(fine.matches)set(true)});dd.addEventListener('mouseleave',()=>{if(fine.matches){clearTimeout(t);t=setTimeout(()=>set(false),220)}});
 let sup=false;dd.addEventListener('focusin',()=>{if(!sup)set(true)});
 bt.onclick=e=>{e.stopPropagation();const o=dd.classList.contains('open');set(o&&(Date.now()-ts<450||(fine.matches&&e.detail>0&&dd.matches(':hover')))?true:!o)};
 dd.addEventListener('keydown',e=>{const items=$$('.dd-menu a',dd);const k=items.indexOf(document.activeElement);
  if(e.key==='Escape'){set(false);sup=true;bt.focus();sup=false}
  else if(e.key==='ArrowDown'){e.preventDefault();set(true);(items[k+1]||items[0]).focus()}
  else if(e.key==='ArrowUp'&&k>-1){e.preventDefault();(items[k-1]||items[items.length-1]).focus()}});
 dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))set(false)});
 document.addEventListener('click',e=>{if(!dd.contains(e.target))set(false)})});
$$('.msub-btn').forEach(b=>{const m=$('#'+b.getAttribute('aria-controls'));const set=o=>{b.setAttribute('aria-expanded',o);m.hidden=!o;b.setAttribute('aria-label',o?'Hide practice area pages':'Show practice area pages')};
 b.onclick=()=>set(b.getAttribute('aria-expanded')!=='true');
 b.parentElement.parentElement.addEventListener('keydown',e=>{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'&&(m.contains(document.activeElement)||document.activeElement===b)){e.stopPropagation();set(false);b.focus()}})});
/* demo pill */
const dm=$('.demo button');if(dm){dm.onclick=()=>dm.parentElement.remove();const dp=dm.parentElement;addEventListener('scroll',()=>dp.classList.toggle('away',scrollY>240),{passive:true})}
/* easter egg: type GATE -> porch light */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;buf=(buf+(e.key||'')).slice(-4).toUpperCase();if(buf==='GATE'){buf='';
 const b=document.createElement('div');b.className='egg';b.setAttribute('role','status');b.innerHTML='<b>The porch light’s on.</b>The gate is open Monday to Thursday, 9 to 5 · (904) 389-2200';document.body.appendChild(b);
 let pl=null;if(!RM){pl=document.createElement('div');pl.className='porchlight';document.body.appendChild(pl)}
 setTimeout(()=>{b.remove();pl&&pl.remove()},4200)}});
})();
