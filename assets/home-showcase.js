(() => {
  const preview = document.querySelector('.work-preview');
  if (!preview?.showModal) return;

  const title = preview.querySelector('h3');
  const image = preview.querySelector('img');
  const description = preview.querySelector('.work-preview-copy p');
  const links = preview.querySelector('.btns');
  let trigger;

  document.querySelectorAll('.project-shot').forEach(link => {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const project = link.closest('.project-story');
      event.preventDefault();
      trigger = link;
      title.textContent = project.querySelector('h3').textContent;
      image.alt = link.querySelector('img').alt;
      image.src = link.href;
      description.textContent = project.querySelector('.project-story-copy > p:not(.project-category)').textContent;
      links.replaceChildren(...Array.from(project.querySelectorAll('.project-story-copy a.btn'), item => item.cloneNode(true)));
      preview.showModal();
    });
  });
  preview.addEventListener('click', event => {
    if (event.target === preview) preview.close();
  });
  preview.addEventListener('close', () => trigger?.focus({ preventScroll: true }));
})();
