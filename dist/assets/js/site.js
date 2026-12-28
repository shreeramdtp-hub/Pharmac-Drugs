'use strict';
const $=(selector,root=document)=>root.querySelector(selector);
const all=(selector,root=document)=>Array.from(root.querySelectorAll(selector));
$('[data-year]').textContent=new Date().getFullYear();
const nav=$('#nav'),menu=$('#hamburger');
function setMenu(isOpen){
 nav.classList.toggle('opened',isOpen);
 menu.setAttribute('aria-expanded',String(isOpen));
 menu.setAttribute('aria-label',isOpen?'Close menu':'Open menu');
}
menu.addEventListener('click',()=>setMenu(!nav.classList.contains('opened')));
document.addEventListener('click',e=>{if(!e.target.closest('header')||e.target.closest('nav a'))setMenu(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('opened')){setMenu(false);menu.focus()}});
const hero=$('.hero');
if(hero){
 const slides=all('.slide',hero),dots=all('[data-slide]',hero),toggle=$('.play',hero);
 const less=matchMedia('(prefers-reduced-motion: reduce)');
 let current=0,timer,paused=less.matches,first;
 function start(){
  clearTimeout(timer);
  toggle.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');
  toggle.classList.toggle('stopped',paused);
  if(!paused&&!document.hidden)timer=setTimeout(()=>show(current+1),8500);
 }
 function show(n){
  current=(n+slides.length)%slides.length;
  slides.forEach((s,i)=>{
   const active=i===current;
   s.classList.toggle('active',active);s.inert=!active;
   s.setAttribute('aria-hidden',String(!active));dots[i].setAttribute('aria-pressed',String(active));
  });
  start();
 }
 dots.forEach((d,i)=>d.addEventListener('click',()=>show(i)));
 toggle.addEventListener('click',()=>{paused=!paused;start()});
 hero.addEventListener('keydown',e=>{
  if(['ArrowLeft','ArrowRight'].includes(e.key)){
   e.preventDefault();show(current+(e.key==='ArrowLeft'?-1:1));dots[current].focus();
  }
 });
 hero.addEventListener('focusin',e=>{if(e.target.matches('a')){paused=true;start()}});
 hero.addEventListener('touchstart',e=>{first=e.changedTouches[0]},{passive:true});
 hero.addEventListener('touchend',e=>{
  if(!first)return;
  const p=e.changedTouches[0],dx=p.clientX-first.clientX;
  if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(p.clientY-first.clientY)*1.5)show(current+(dx<0?1:-1));
  first=null;
 },{passive:true});
 document.addEventListener('visibilitychange',start);
 start();
}
const listing=$('[data-list]');
if(listing){
 const cards=all('[data-key]',listing),input=$('#query'),type=$('#type'),counter=$('.count'),empty=$('.empty');
 const clean=s=>s.toLowerCase().replace(/[^a-z0-9]/g,'');
 function render(){
  let matches=0;
  const terms=input.value.trim().split(/\s+/).map(clean);
  cards.forEach(c=>{c.hidden=!(terms.every(t=>clean(c.dataset.key).includes(t))&&(!type.value||type.value===c.dataset.form));if(!c.hidden)matches++});
  counter.textContent=matches+' product'+(matches===1?'':'s');empty.hidden=!!matches;
 }
 input.oninput=type.onchange=render;
 $('.clear').onclick=()=>{input.value=type.value='';render();input.focus()};
 render();
 if(location.hash==='#search')input.focus({preventScroll:true});
 if($('#print'))$('#print').onclick=()=>window.print();
}
const dlg=$('dialog');
if(dlg){$('.zoom').onclick=()=>dlg.showModal();dlg.onclick=e=>{if(e.target===dlg||e.target.closest('button'))dlg.close()}}
const form=$('#enquiry-form');
if(form){
 const product=new URLSearchParams(location.search).get('product');
 if(product)$('#message').value='I would like current information about '+product.slice(0,140)+'.';
 if(location.protocol==='file:'||location.hostname.endsWith('.chatgpt.site')||!location.hostname.includes('.')||location.hostname.startsWith('127.')){
  const button=$('button[type=submit]',form);
  button.lastChild.textContent='Open email draft';
  $('.form-note',form).textContent='This form opens your email app. Check the draft and send it to info@pharmacdrugs.com.';
  form.addEventListener('submit',e=>{
   e.preventDefault();
   const values=new FormData(form);
   const body=['name','email','company','phone','city','interest','message'].filter(k=>values.get(k)).map(k=>k[0].toUpperCase()+k.slice(1)+': '+values.get(k)).join('\n');
   $('#form-status').hidden=false;
   $('#form-status').textContent='Send the draft in your email app. If it did not open, email info@pharmacdrugs.com directly.';
   location.href='mailto:info@pharmacdrugs.com?subject='+encodeURIComponent('Pharmac | '+values.get('interest'))+'&body='+encodeURIComponent(body);
  });
 }
}
