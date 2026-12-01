(() => {
  const motion = matchMedia('(prefers-reduced-motion: no-preference)');
  const clamp = value => Math.max(0, Math.min(1, value));

  document.querySelectorAll('.project-deck > .cd').forEach(card => {
    let bounds;
    const reset = () => {
      bounds = null;
      card.classList.remove('is-tilting');
    };

    card.addEventListener('pointermove', event => {
      if (event.pointerType !== 'mouse' || !motion.matches) return;
      bounds ??= card.getBoundingClientRect();
      const x = clamp((event.clientX - bounds.left) / bounds.width);
      const y = clamp((event.clientY - bounds.top) / bounds.height);
      card.style.setProperty('--project-rx', `${(0.5 - y) * 12}deg`);
      card.style.setProperty('--project-ry', `${(x - 0.5) * 14}deg`);
      card.style.setProperty('--project-x', `${x * 100}%`);
      card.style.setProperty('--project-y', `${y * 100}%`);
      card.classList.add('is-tilting');
    });

    card.addEventListener('pointerleave', reset);
    card.addEventListener('pointercancel', reset);
    window.addEventListener('resize', reset);
    window.addEventListener('scroll', reset, { passive: true });
    motion.addEventListener('change', reset);
  });
})();
