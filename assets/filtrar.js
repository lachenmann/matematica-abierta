/* El índice completo permanece disponible si JavaScript está desactivado. */
(() => {
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  for (const bar of document.querySelectorAll('.portal-filter')) {
    const items = Array.from(document.querySelectorAll(bar.dataset.items), node => ({
      node, text: normalize(node.textContent)
    }));
    if (!items.length) continue;
    const input = bar.querySelector('input');
    const output = bar.querySelector('output');
    const clear = bar.querySelector('button');
    function filter() {
      const words = normalize(input.value).split(/\s+/);
      let count = 0;
      for (const {node, text} of items) {
        node.hidden = !words.every(word => text.includes(word));
        if (!node.hidden) count++;
      }
      output.textContent = count ? count + ' de ' + items.length : 'Sin resultados';
      clear.hidden = !input.value;
    }
    clear.addEventListener('click', () => {
      input.value = '';
      filter();
      input.focus();
    });
    input.addEventListener('input', filter);
    bar.hidden = false;
    filter();
  }
})();
