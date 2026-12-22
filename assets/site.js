(()=>{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],R=document.documentElement;
$('#theme').onclick=()=>{const t=R.dataset.theme==='light'?'dark':'light';R.dataset.theme=t;try{localStorage.setItem('theme',t)}catch(e){}};
const progress = $('#bar');
function updateProgress() {
  const distance = Math.max(1, R.scrollHeight - innerHeight);
  progress.style.transform = 'scaleX(' + scrollY / distance + ')';
}
addEventListener('scroll', updateProgress, {passive: true});
addEventListener('resize', updateProgress);
updateProgress();

/* education ring */
$$('.ring').forEach(r=>new IntersectionObserver((e,o)=>e.forEach(i=>{if(i.isIntersecting){i.target.classList.add('in');o.unobserve(i.target)}}),{threshold:.4}).observe(r));
/* filters and mobile menu */
$$('[data-filter]').forEach(b=>b.onclick=()=>{$$('[data-filter]').forEach(x=>x.setAttribute('aria-pressed',x===b));const k=b.dataset.filter;$$('[data-k]').forEach(c=>c.hidden=k!=='all'&&!c.dataset.k.split(' ').includes(k))});
const menuToggle = $('#mt');
if (menuToggle) {
  const nav = menuToggle.closest('nav');
  const links = nav.querySelector('.ls');
  links.id = 'portfolio-navigation';
  menuToggle.setAttribute('aria-controls', links.id);

  const setMenuOpen = (open) => {
    nav.classList.toggle('open', open);
    menuToggle.setAttribute('aria-expanded', String(open));
  };
  menuToggle.addEventListener('click', () => setMenuOpen(!nav.classList.contains('open')));
  document.addEventListener('click', event => {
    if (!nav.contains(event.target) || event.target.closest('.jump-open')) setMenuOpen(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !nav.classList.contains('open')) return;
    setMenuOpen(false);
    menuToggle.focus();
  });
}
})();
for (const display of document.querySelectorAll('.skill-display')) {
  const buttons = display.querySelectorAll('[data-proof]');
  const panels = display.querySelectorAll('.proof');
  function showExample(button) {
    for (const item of buttons) item.setAttribute('aria-pressed', String(item === button));
    for (const panel of panels) panel.hidden = panel.id !== button.getAttribute('aria-controls');
  }
  buttons.forEach(button => {
    button.addEventListener('click', () => showExample(button));
  });
  showExample(buttons[0]);
}
