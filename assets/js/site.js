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
/* The buttons that follow you. Wording and links live here, once, for every page. */
var FOLLOW=[['Pre-order ebook','https://www.amazon.com/dp/B0HRQZYQR8'],['Pre-order paperback','https://www.amazon.com/dp/B0HQG6NXTF']];
if('IntersectionObserver' in window){
 var fo=document.createElement('aside'),row=document.createElement('div'),seen=new Set(),kind;
 fo.className='follow';fo.setAttribute('aria-label','Quick actions');row.className='wrap';fo.appendChild(row);$('.top').after(fo);
 var fill=function(){
  var get=$('#get'),k=get&&get.getClientRects().length?'list':'book';if(k===kind)return;kind=k;row.textContent='';
  (k==='list'?[['Get the free checklist','#get']]:FOLLOW).forEach(function(x,i){
   var a=document.createElement('a');a.className='btn'+(i?' quiet':'');a.textContent=x[0];a.href=x[1];
   if(x[1][0]!=='#'){a.target='_blank';a.rel='noopener'}row.appendChild(a)})};
 row.addEventListener('click',function(e){
  if(e.target.getAttribute('href')!=='#get')return;
  e.preventDefault();$('#get').scrollIntoView();$('#get input').focus({preventScroll:true})});
 var turn=function(){fill();fo.classList.toggle('show',!seen.size&&!nav.classList.contains('open'))};
 /* A page button hidden under the header doesn't count as visible, so the top edge is pulled in by its height. */
 var eye=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?seen.add(e.target):seen.delete(e.target)});turn()},{rootMargin:'-76px 0px 0px 0px'});
 var own=$$('main .btn,main form,main .card');own.forEach(function(el){eye.observe(el)});if(!own.length)turn();
 b.addEventListener('click',turn);window.addEventListener('hashchange',function(){setTimeout(turn)});
}

/* Footer year */
$$('[data-year]').forEach(function(el){el.textContent=String(new Date().getFullYear())});
/* Contact page: preselect the topic from links such as /contact?topic=speaking */
var topic=new URLSearchParams(location.search).get('topic'),select=$('#c-topic');
if(topic&&select&&Array.prototype.some.call(select.options,function(o){return o.value===topic}))select.value=topic;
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
