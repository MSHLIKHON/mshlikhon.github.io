const viewer = document.querySelector('#viewer');
document.querySelectorAll('.zoom,.expand').forEach(button => {
  button.onclick = () => {
    const source = button.querySelector('img');
    const image = viewer.querySelector('img');
    image.src = source.src;
    image.alt = source.alt;
    viewer.showModal();
  };
});
viewer.onclick = event => { if (event.target === viewer) viewer.close(); };
const copy = document.querySelector('#copy');
copy.onclick = async () => {
  const email = copy.previousElementSibling.href.slice(7);
  try {
    await navigator.clipboard.writeText(email);
    copy.textContent = '✓ Copied';
  } catch {
    copy.textContent = 'Select email';
    getSelection().selectAllChildren(copy.previousElementSibling);
  }
  setTimeout(() => { copy.textContent = 'Copy email'; }, 1800);
};
const links = [...document.querySelectorAll('.ls a')];
links.forEach(link => link.onclick = () => {
  if (link.closest('.open')) document.querySelector('#mt').click();
});
function currentSection() {
  const selected = innerHeight + scrollY >= document.documentElement.scrollHeight - 3
    ? links.at(-1) : links.filter(a => document.querySelector(a.hash).getBoundingClientRect().top < innerHeight * .33).pop();
  links.forEach(link => link.classList.toggle('active', link === selected));
}
window.addEventListener('scroll', currentSection, {passive:true});
currentSection();
const reveal = new IntersectionObserver(entries => {
  for (const entry of entries) if (entry.isIntersecting) {
    entry.target.classList.add('visible');
    reveal.unobserve(entry.target);
  }
});
document.querySelectorAll('article,section h2,.skillgrid,.job,.school,.degree,.fm,.heat').forEach(item => reveal.observe(item));
const clock = document.querySelector('#clock');
const localTime = new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Dhaka',hour:'2-digit',minute:'2-digit'});
function tick(){ clock.textContent = 'Dhaka • '+localTime.format(new Date()); }
tick();
setInterval(tick, 15000);
const categories = [...document.querySelectorAll('[data-category]')];
const projects = [...document.querySelectorAll('[data-kind]')];
function filterProjects(selected){
  categories.forEach(b=>b.setAttribute('aria-pressed',String(b===selected)));
  projects.forEach(p=>p.hidden=selected.dataset.category!=='All' && selected.dataset.category!==p.dataset.kind);
}
categories.forEach(b=>b.onclick=()=>filterProjects(b));
function exposeProject(){
  const project = projects.find(p=>'#'+p.id===location.hash);
  if(project?.hidden){filterProjects(categories[0]);project.scrollIntoView();}
}
window.addEventListener('hashchange',exposeProject);
document.querySelectorAll('.proof a').forEach(a=>a.onclick=()=>filterProjects(categories[0]));

const demo = document.querySelector('#demo');
const film = demo.querySelector('video');
const calculator = document.querySelector('#meal');
const fields = [...calculator.querySelectorAll('input')];
const balance = calculator.querySelector('output');
const money = new Intl.NumberFormat('en-BD',{style:'currency',currency:'BDT',currencyDisplay:'narrowSymbol'});
function calculate() {
  const [bill,total,meals,paid] = fields.map(field=>field.valueAsNumber);
  if (fields.some(field=>!field.validity.valid) || meals>total) {
    balance.textContent = 'Use valid amounts. Your meals cannot exceed the total.';
    return;
  }
  const cost = Math.round((bill / total) * meals * 100);
  const due = cost - Math.round(paid * 100);
  balance.textContent = money.format(bill/total)+' per meal · Your share '+money.format(cost/100);
  const result = document.createElement('strong');
  result.textContent = due === 0 ? 'Settled' : (due>0?'You owe ':'Credit ')+money.format(Math.abs(due)/100);
  balance.append(result);
}
calculator.addEventListener('input',calculate);
calculate();
const videos = {
  intro:['Meet MSH Likhon',matchMedia('(max-width:760px)').matches?'about-video-mobile.mp4':'about-video.mp4'],
  blood:['BloodBridge BD','bloodbridge.webm'],
  career:['Career Copilot Lab','copilot.webm']
};
for(const control of document.querySelectorAll('[data-demo]')){
  control.addEventListener('click',()=>{
    const key = control.dataset.demo;
    const clip = videos[key];
    demo.querySelector('h2').textContent = clip ? clip[0] : 'MessPoint';
    calculator.hidden = !!clip;
    film.hidden = !clip;
    demo.showModal();
    if (clip) {
      film.src = 'assets/'+clip[1];
      film.play().catch(()=>{ /* Playback remains available through native controls. */ });
    }
  });
}
demo.addEventListener('close',()=>{
  film.pause();
  film.removeAttribute('src');
  film.load();
});
demo.addEventListener('click',e=>{if(e.target===demo && !demo.matches(':hover'))demo.close()});
document.querySelectorAll('.heat div').forEach((week,i)=>week.style.setProperty('--week',i));

function setupCredentials() {
  const section = document.querySelector('#achievements');
  const strip = section.querySelector('.certs');
  const cards = [...strip.querySelectorAll('a')];
  const types = [...section.querySelectorAll('[data-group]')];
  const preview = section.querySelector('.showcase');
  const stage = preview.querySelector('.enlarge');
  const [prev,next] = preview.querySelectorAll('.cert-pager button');
  let visible = cards, selected;
  function select(card) {
    selected = card;
    cards.forEach(item=>item.setAttribute('aria-current',String(card===item)));
    const picture = card.querySelector('img').cloneNode();
    picture.loading = 'eager';
    stage.querySelector('img').replaceWith(picture);
    preview.querySelector('h3').textContent = picture.alt;
    preview.querySelector('small').textContent = card.dataset.issuer+' · '+card.dataset.date;
    preview.querySelector('output').textContent = (visible.indexOf(card)+1)+' / '+visible.length;
    preview.querySelector('.original').href = card.href;
    const shift = card.getBoundingClientRect().left-strip.getBoundingClientRect().left;
    strip.scrollLeft += shift-(strip.clientWidth-card.offsetWidth)/2;
  }
  function step(direction) {
    select(visible[(visible.indexOf(selected)+direction+visible.length)%visible.length]);
  }
  prev.onclick=()=>step(-1);
  next.onclick=()=>step(1);
  section.addEventListener('keydown',event=>{
    if(!['ArrowLeft','ArrowRight'].includes(event.key))return;
    event.preventDefault();
    step(event.key==='ArrowLeft'?-1:1);
    if(strip.contains(event.target))selected.focus({preventScroll:true});
  });
  types.forEach(type=>type.onclick=()=>{
    types.forEach(item=>item.setAttribute('aria-pressed',String(type===item)));
    cards.forEach(card=>card.hidden=type.dataset.group!=='all' && card.dataset.type!==type.dataset.group);
    visible=cards.filter(card=>!card.hidden);
    select(visible[0]);
  });
  cards.forEach(card=>card.onclick=e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey)return;
    e.preventDefault();
    select(card);
  });
  stage.onclick=()=>{
    const image=viewer.querySelector('img');
    image.src=selected.querySelector('img').src;
    image.alt=selected.title;
    viewer.showModal();
  };
  preview.hidden=false;
  select(cards[0]);
}
setupCredentials();

function setupIntro(){
  const scene=document.querySelector('.greeting');
  const canvas=scene.querySelector('canvas');
  const ctx=canvas.getContext('2d');
  const skyline=document.querySelector('.art svg').cloneNode(true);
  skyline.querySelectorAll('path').forEach(line=>line.setAttribute('pathLength','1'));
  scene.querySelector('.horizon').append(skyline);
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  let frame,finish,exit,prior;
  function close(){
    cancelAnimationFrame(frame);
    clearTimeout(finish);
    exit?.cancel();
    scene.hidden=true;
    document.querySelector('.spread').inert=false;
    if(prior?.isConnected)prior.focus({preventScroll:true});
  }
  function open(replay){
    if(reduce.matches||!scene.hidden)return;
    prior=replay?document.activeElement:null;
    scene.hidden=false;
    document.querySelector('.spread').inert=true;
    if(replay)scene.querySelector('button').focus({preventScroll:true});
    const start=performance.now();
    const stars=Array.from({length:240},()=>[Math.random()*2*Math.PI,Math.random(),Math.random()]);
    function draw(time){
      const w=scene.clientWidth,h=scene.clientHeight,d=Math.min(devicePixelRatio,2);
      if(canvas.width!==Math.round(w*d)||canvas.height!==Math.round(h*d)){
        canvas.width=Math.round(w*d);canvas.height=Math.round(h*d);
      }
      ctx.setTransform(d,0,0,d,0,0);
      ctx.clearRect(0,0,w,h);
      const t=(time-start)/1000;
      for(const [angle,depth,light] of stars){
        const r=.09+depth*.68+Math.pow(Math.max(0,t-1.48),2)*.32+t*.032;
        const x=Math.cos(angle)*w,y=Math.sin(angle)*h;
        ctx.beginPath();
        ctx.moveTo(w/2+x*r,h*.46+y*r);
        const tail=.001+Math.max(0,t-1.52)*.035;
        ctx.lineTo(w/2+x*(r+tail),h*.46+y*(r+tail));
        ctx.strokeStyle='rgba(162,221,255,'+(.08+light*.6)+')';
        ctx.lineWidth=.6+light;
        ctx.stroke();
      }
      frame=requestAnimationFrame(draw);
    }
    frame=requestAnimationFrame(draw);
    finish=setTimeout(()=>{
      exit=scene.animate([{opacity:1,transform:'scale(1)'},{opacity:0,transform:'scale(1.09)'}],{duration:430,easing:'ease-in',fill:'forwards'});
      exit.onfinish=close;
    },1900);
  }
  document.querySelector('.replay').onclick=()=>open(true);
  scene.querySelector('button').onclick=close;
  document.addEventListener('keydown',e=>{
    if(scene.hidden)return;
    if(e.key==='Escape'||e.key==='Tab'){close();}
  });
  window.addEventListener('hashchange',()=>{if(!scene.hidden)close()});
  reduce.addEventListener('change',()=>{if(!scene.hidden)close()});
  if(!document.documentElement.classList.contains('skip-welcome'))open(false);
}
setupIntro();
