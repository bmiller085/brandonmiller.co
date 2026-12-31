/* brandonmiller.co: small enhancements. The site works without them. */
(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var bar=$('.top'),nav=$('#nav'),b=$('.burger');
var lift=function(){bar.classList.toggle('on',window.scrollY>4)};window.addEventListener('scroll',lift,{passive:true});lift();
window.shut=function(){nav.classList.remove('open');b.setAttribute('aria-expanded','false')};
b.addEventListener('click',function(){b.setAttribute('aria-expanded',String(nav.classList.toggle('open')))});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){window.shut();b.focus()}});
/* Sections settle in as they are reached. Anything already on screen is left alone. */
if('IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
 window.reveal=function(root){$$('section:not(:first-child) .two>*,section:not(:first-child) .cols>*,section:not(:first-child) .wrap>h2,.ticks,.paper',root).forEach(function(el){
  if(el.classList.contains('rv')||(!el.matches('.ticks,.paper')&&el.getBoundingClientRect().top<window.innerHeight))return;
  el.style.setProperty('--i',Array.prototype.indexOf.call(el.parentElement.children,el)%3);el.classList.add('rv');io.observe(el)})};
 document.documentElement.classList.add('js');window.reveal(document);
}

/* Footer year */
$$('[data-year]').forEach(function(el){el.textContent=String(new Date().getFullYear())});
/* Contact page: preselect the topic from links such as /contact?topic=speaking */
var topic=new URLSearchParams(location.search).get('topic'),select=$('#c-topic');
if(topic&&select&&Array.prototype.some.call(select.options,function(o){return o.value===topic}))select.value=topic;
/* Book page on phones: the bar takes its link from the main button, so the address lives in one place. */
var buyBar=$('[data-buy-bar]'),buy=$('a[data-preorder]');
if(buyBar&&buy&&'IntersectionObserver' in window){
 var link=$('[data-buy-bar-link]',buyBar);link.href=buy.href;link.target=buy.target;link.rel=buy.rel;buyBar.hidden=false;
 var seen=new Set(),bo=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});buyBar.classList.toggle('show',seen.size===0)});
 [buy.closest('.formats'),$('#notify'),$('footer')].filter(Boolean).forEach(function(el){bo.observe(el)});
}
/* Newsletter forms post straight to Kit, which sends people to /checklist-thanks.
   The contact form is sent in the background so visitors stay on the page. */
var contact=$('form[data-contact]');
if(contact)contact.addEventListener('submit',function(e){
 e.preventDefault();var btn=$('button[type="submit"]',contact),note=$('.note',contact);
 var say=function(msg,bad){note.hidden=false;note.textContent=msg;note.classList.toggle('error',bad)};
 btn.disabled=true;btn.textContent='Sending\u2026';
 fetch(contact.action,{method:'POST',body:new FormData(contact),headers:{Accept:'application/json'}}).then(function(r){
  if(!r.ok)throw new Error('failed');contact.reset();say('Thank you. Your message has been sent, and I\u2019ll reply personally.',false);
 }).catch(function(){say('Sorry, something went wrong. Please try again, or email hello@brandonmiller.co.',true)}).then(function(){btn.disabled=false;btn.textContent='Send message'});
});
})();
