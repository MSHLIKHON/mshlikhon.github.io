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
    ['Focus on Target project', 'projects.html#focus-on-target'],
  ];

  function render() {
    const query = input.value.trim().toLowerCase();
    const matches = pages.filter(([name]) => name.toLowerCase().includes(query));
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
  trigger.addEventListener('click', open);
  input.addEventListener('input', render);
  input.addEventListener('keydown', event => {
    if (event.key === 'ArrowDown' && list.querySelector('a')) {
      event.preventDefault();
      list.querySelector('a').focus();
    }
  });
  document.addEventListener('keydown', event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      open();
    }
  });
  dialog.addEventListener('close', () => opener?.focus());
})();
