{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const top_=$('.top'),nav=$('#nav'),menu=$('.menu');
addEventListener('scroll',()=>top_.classList.toggle('scrolled',scrollY>8),{passive:true});
const close=()=>{nav.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.textContent='Menu'};
menu.onclick=()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o);menu.textContent=o?'Close':'Menu'};
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){close();menu.focus()}});

/* The self-audit. Every answer fills its stop on the maze, and the figure walks to the next one. */
const STOPS=[[350,429],[450,450],[450,250],[250,150],[150,150],[150,50],[350,50]],walker=$('#walker'),tally=$('#tally'),first=tally.innerHTML;
const place=(x,y)=>walker.style.transform=`translate(${x-39.5*.916}px,${y-106.5*.916}px)`;
const update=()=>{
 const a=STOPS.map((_,i)=>$(`input[name=a${i}]:checked`)?.value);
 a.forEach((v,i)=>{const g=$(`[data-stop="${i}"]`);v?g.dataset.a=v:delete g.dataset.a});
 const next=a.findIndex(v=>!v),done=a.filter(Boolean).length,f=a.filter(v=>v==='partly'||v==='no').length;
 if(!done){place(250,435);tally.innerHTML=first;return}
 next<0?place(590,45):place(STOPS[next][0]-4,STOPS[next][1]-8);
 const w=f===1?'1 finding':f+' findings';
 tally.innerHTML=done<7?`<strong>${w}</strong> so far, ${7-done} to go. Every No and Partly is a finding.`:f?`<strong>${w}.</strong> Every No and Partly is a finding. Sort each one by urgency so the most serious items do not get buried under the rest. The full checklist shows you how.`:`<strong>No findings</strong> in these seven. The full checklist has fifteen items.`;
};
$$('.q input').forEach(i=>i.addEventListener('change',update));update();

/* Preview only: forms do not send, and pages are views of one document. */
document.addEventListener('submit',e=>{e.preventDefault();const s=$('.note',e.target)||$('.note',e.target.parentElement);s.hidden=false;s.textContent='Preview only: nothing was sent.'});
const views=$$('[data-view]');
const show=()=>{const id=location.hash.slice(1)||'home';let v=$(`[data-view="${id}"]`),t=null;
 if(!v){t=document.getElementById(id);v=t?.closest('[data-view]')||(id==='main'?views.find(x=>!x.hidden):$('[data-view="not-found"]'))}
 views.forEach(x=>x.hidden=x!==v);$('#out').style.visibility=v.dataset.view==='not-found'?'hidden':'';$$('#nav a').forEach(a=>a.getAttribute('href')==='#'+v.dataset.view?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));close();
 t?t.scrollIntoView({behavior:'instant'}):scrollTo({top:0,behavior:'instant'})};
addEventListener('hashchange',show);show();
document.addEventListener('click',e=>{const a=e.target.closest('a[data-topic]');if(a)$('#c-topic').value=a.dataset.topic});
}
