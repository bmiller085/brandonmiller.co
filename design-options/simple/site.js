{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],bar=$('.top'),nav=$('#nav'),b=$('.burger');
const lift=()=>bar.classList.toggle('on',scrollY>4);addEventListener('scroll',lift,{passive:true});
const shut=()=>{nav.classList.remove('open');b.setAttribute('aria-expanded','false')};
b.onclick=()=>b.setAttribute('aria-expanded',nav.classList.toggle('open'));
addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){shut();b.focus()}});
/* Preview only: pages are views of one document, and forms do not send. */
document.addEventListener('submit',e=>{e.preventDefault();const s=$('.note',e.target)||$('.note',e.target.parentElement);s.hidden=false;s.textContent='Preview only: nothing was sent.'});
const views=$$('[data-view]');
const show=()=>{const id=location.hash.slice(1)||'home';let v=$(`[data-view="${id}"]`),t=null;
 if(!v){t=document.getElementById(id);v=t?.closest('[data-view]')||(id==='main'?views.find(x=>!x.hidden):$('[data-view="not-found"]'))}
 views.forEach(x=>x.hidden=x!==v);$$('#nav a').forEach(a=>a.getAttribute('href')==='#'+v.dataset.view?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));shut();
 t?t.scrollIntoView({behavior:'instant'}):scrollTo({top:0,behavior:'instant'})};
addEventListener('hashchange',show);show();
document.addEventListener('click',e=>{const a=e.target.closest('a[data-topic]');if(a)$('#c-topic').value=a.dataset.topic});
}
