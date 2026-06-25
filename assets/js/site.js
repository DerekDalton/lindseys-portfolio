// Dalton Design & Photo — shared behavior
(function(){
  // header border on scroll
  var head=document.querySelector('.head');
  if(head){addEventListener('scroll',function(){head.classList.toggle('scrolled',scrollY>10)});}

  // mobile menu
  var mb=document.querySelector('.menu-btn'),nav=document.getElementById('nav');
  if(mb&&nav){
    mb.addEventListener('click',function(){nav.classList.toggle('open')});
    nav.addEventListener('click',function(e){if(e.target.tagName==='A')nav.classList.remove('open')});
  }

  // reveal on scroll
  var io=new IntersectionObserver(function(es){es.forEach(function(en){
    if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},
    {rootMargin:'0px 0px -8% 0px'});
  document.querySelectorAll('[data-reveal]').forEach(function(el){io.observe(el)});

  // footer year
  var yr=document.getElementById('yr');
  if(yr){yr.textContent=new Date().getFullYear();}

  // lightbox (only when a grid is present)
  var tiles=[].slice.call(document.querySelectorAll('.tile'));
  var lb=document.getElementById('lb');
  if(!tiles.length||!lb)return;
  var lbImg=lb.querySelector('img'),lbCap=lb.querySelector('figcaption'),idx=0;
  function show(i){idx=(i+tiles.length)%tiles.length;var t=tiles[idx];
    lbImg.src=t.dataset.full;lbImg.alt=t.dataset.alt;lbCap.textContent=t.dataset.alt;}
  function open(i){show(i);lb.classList.add('open');document.body.style.overflow='hidden';}
  function close(){lb.classList.remove('open');lbImg.src='';document.body.style.overflow='';}
  tiles.forEach(function(t,i){t.addEventListener('click',function(){open(i)});
    t.setAttribute('tabindex','0');t.setAttribute('role','button');
    t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();open(i)}});});
  lb.querySelector('.lb-close').addEventListener('click',close);
  lb.querySelector('.lb-prev').addEventListener('click',function(e){e.stopPropagation();show(idx-1)});
  lb.querySelector('.lb-next').addEventListener('click',function(e){e.stopPropagation();show(idx+1)});
  lb.addEventListener('click',function(e){if(e.target===lb)close()});
  addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;
    if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1)});
})();
