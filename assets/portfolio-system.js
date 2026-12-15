(() => {
  const dialog = document.querySelector('.jump-dialog');
  if (!dialog?.showModal) return;
  const trigger = document.querySelector('.jump-open');
  const input = dialog.querySelector('input');
  const list = dialog.querySelector('ul');
  const status = dialog.querySelector('[role="status"]');
  const pages = [
    ['Home', './'],
    ...Array.from(document.querySelectorAll('.footer-links a'), link => [link.textContent, link.href]),
    ['Prostuti case study', 'case-prostuti.html'],
    ['UIU Compass case study', 'case-uiu-compass.html'],
    ['Focus on Target case study', 'case-focus-on-target.html'],
    ['ChargeBD station finder', 'projects.html#chargebd'],
  ];

  function render() {
    const normalize = text => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '');
    const query = normalize(input.value.trim());
    const matches = pages.filter(([name]) => normalize(name).includes(query));
    status.textContent = matches.length ? '' : 'No matching pages.';
    list.replaceChildren(...matches.map(([name, url]) => {
      const item = document.createElement('li');
      const link = document.createElement('a');
      link.href = url;
      link.textContent = name;
      item.append(link);
      return item;
    }));
  }

  let opener;
  function open() {
    if (dialog.open || document.querySelector('dialog[open]')) return;
    opener = document.activeElement;
    input.value = '';
    render();
    dialog.showModal();
    input.focus();
  }

  trigger.hidden = false;
  const shortcut = trigger.querySelector('kbd');
  if (/Mac|iPhone|iPad/.test(navigator.platform)) shortcut.textContent = '⌘ K';
  list.addEventListener('click', event => {
    if (event.target.closest('a')) dialog.close();
  });
  trigger.addEventListener('click', open);
  input.addEventListener('input', render);
  input.addEventListener('keydown', event => {
    const first = list.querySelector('a');
    if (event.key === 'ArrowDown' && first) {
      event.preventDefault();
      first.focus();
    }
    if (event.key === 'Enter' && list.children.length === 1) {
      event.preventDefault();
      first.click();
    }
  });
  list.addEventListener('keydown', event => {
    if (!['ArrowUp', 'ArrowDown'].includes(event.key)) return;
    const results = [...list.querySelectorAll('a')];
    const index = results.indexOf(document.activeElement);
    if (index < 0) return;
    event.preventDefault();
    const next = index + (event.key === 'ArrowDown' ? 1 : -1);
    (results[next] || (next < 0 ? input : results[0])).focus();
  });
  document.addEventListener('keydown', event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      open();
    }
  });
  dialog.addEventListener('close', () => opener?.focus());
})();

(() => {
  const canTilt = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
  document.querySelectorAll('.featured-work .project-story, .page-skills .cd, .page-about .cd').forEach(card => {
    card.classList.add('glass-depth');
    let bounds;
    const reset = () => {
      bounds = null;
      card.classList.remove('glass-active');
    };
    card.addEventListener('pointermove', event => {
      if (!canTilt.matches || event.pointerType !== 'mouse') return;
      bounds ??= card.getBoundingClientRect();
      const x = Math.max(0, Math.min(1, (event.clientX - bounds.left) / bounds.width));
      const y = Math.max(0, Math.min(1, (event.clientY - bounds.top) / bounds.height));
      card.style.setProperty('--glass-rx', `${(0.5 - y) * 9}deg`);
      card.style.setProperty('--glass-ry', `${(x - 0.5) * 11}deg`);
      card.style.setProperty('--glass-x', `${x * 100}%`);
      card.style.setProperty('--glass-y', `${y * 100}%`);
      card.classList.add('glass-active');
    });
    card.addEventListener('pointerleave', reset);
    card.addEventListener('pointercancel', reset);
    window.addEventListener('blur', reset);
    window.addEventListener('resize', reset);
    window.addEventListener('scroll', reset, { passive: true });
    canTilt.addEventListener('change', reset);
  });
})();
