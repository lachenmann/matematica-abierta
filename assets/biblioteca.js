// The published cards and fragment links also work without scripting.
(() => {
  'use strict';
  const root = document.getElementById('biblioteca');
  if (!root) return;

  const find = selector => root.querySelector(selector);
  const groups = [...root.querySelectorAll('#lib-groups a')];
  const section = find('#lib-section');
  const area = find('#lib-area');
  const query = find('#lib-query');
  const clear = find('#lib-clear');
  const summary = find('#lib-summary');
  const empty = find('#lib-empty');
  const normalize = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
  const books = [...root.querySelectorAll('article')].map(node => ({
    node,
    group: node.dataset.collection,
    areas: node.dataset.areas.split('|'),
    search: normalize([node.textContent, node.dataset.areas, node.dataset.keywords].join(' '))
  }));

  for (const link of groups) {
    const group = link.dataset.group;
    section.add(new Option(group ? link.textContent : 'Todas las colecciones', group));
    const count = document.createElement('small');
    count.textContent = books.filter(book => !group || book.group === group).length;
    link.append(count);
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      section.value = group;
      render();
    });
  }
  const areas = [...new Set(books.flatMap(book => book.areas))].sort((a,b) => a.localeCompare(b, 'es'));
  areas.forEach(label => area.add(new Option(label, normalize(label).replaceAll(' ', '-'))));

  function render(save = true) {
    const words = normalize(query.value).split(/\s+/);
    const group = section.value;
    const label = area.value && area.selectedOptions[0].text;
    let count = 0;
    for (const book of books) {
      const show = (!group || group === book.group) && (!label || book.areas.includes(label))
        && words.every(word => book.search.includes(word));
      book.node.hidden = !show;
      if (show) count++;
    }
    for (const link of groups) {
      if (link.dataset.group === group) {
        link.setAttribute('aria-current', 'true');
        summary.textContent = link.dataset.summary || '';
      } else link.removeAttribute('aria-current');
    }
    summary.hidden = !count || !group;
    empty.hidden = count > 0;
    clear.hidden = !group && !area.value && !query.value;
    find('#lib-count').textContent = clear.hidden
      ? books.length + ' obras en ' + (groups.length - 1) + ' colecciones'
      : count + ' de ' + books.length + ' obras';

    if (save && location.protocol !== 'file:') {
      const url = new URL(location.href);
      for (const [name, value] of [['area', area.value], ['buscar', query.value]]) {
        if (value) url.searchParams.set(name, value);
        else url.searchParams.delete(name);
      }
      url.hash = group;
      history.replaceState(null, '', url);
    }
  }

  function load() {
    const url = new URL(location.href);
    const group = url.hash.slice(1);
    section.value = groups.some(a => a.dataset.group === group) ? group : '';
    area.value = url.searchParams.get('area') || '';
    if (area.selectedIndex < 0) area.selectedIndex = 0;
    query.value = url.searchParams.get('buscar') || '';
    if (group === 'publicacion-progresiva') find('details').open = true;
    render(false);
  }

  function reset() {
    section.value = area.value = query.value = '';
    render();
    query.focus();
  }

  clear.addEventListener('click', reset);
  empty.querySelector('button').addEventListener('click', reset);
  area.addEventListener('change', () => render());
  section.addEventListener('change', () => render());
  query.addEventListener('input', () => render());
  window.addEventListener('hashchange', load);
  window.addEventListener('pageshow', load);
  root.classList.add('enhanced');
  find('.lib-filters').hidden = find('.lib-results').hidden = false;
  load();

  // Geometric miniatures for the index, independent of the editions in PDF.
  function svg(parent, tag, attrs, text) {
    const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (const [name, value] of Object.entries(attrs)) node.setAttribute(name, value);
    if (text) node.textContent = text;
    parent.append(node);
    return node;
  }

  books.forEach(({node, group}, index) => {
    const cover = node.querySelector('.lib-cover');
    const title = cover.textContent;
    const link = groups.find(a => a.dataset.group === group);
    cover.style.background = link.style.getPropertyValue('--accent');
    cover.replaceChildren();
    const art = svg(cover, 'svg', {viewBox: '0 0 118 168'});
    svg(art, 'rect', {width: 5, height: 168, opacity: .2});
    svg(art, 'path', {d: 'M6 0V168', stroke: 'white', opacity: .25});
    const type = svg(art, 'g', {'text-anchor': 'middle', fill: '#fff7e9', 'font-family': 'Georgia,serif'});
    svg(type, 'text', {x: 60, y: 22, 'font-style': 'italic', 'font-size': 14}, 'a²');
    svg(type, 'text', {x: 60, y: 47, 'font-size': title.length > 9 ? 13 : 16}, title);
    svg(art, 'path', {d: 'M20 57H100', stroke: '#ffcf78'});
    for (let i = 0; i < 16; i++) {
      const accent = i === 0 || i === 10;
      const layer = svg(art, 'g', {fill:'none', stroke:accent ? '#ffcf78' : '#e3f2ff',
        opacity:accent ? 1 : .68, 'stroke-width':accent ? 1.65 : .85});
      const a = i * 180 / 16;
      switch (index % 6) {
        case 0: svg(layer, 'ellipse', {cx:60, cy:112, rx:44, ry:18, transform:'rotate('+a+' 60 112)'}); break;
        case 1: svg(layer, 'path', {d:'M4 '+(79+i*4)+' Q30 '+(28+i*10)+' 60 110 T116 '+(141-i*4)}); break;
        case 2: svg(layer, 'rect', {x:28+i, y:80+i, width:64-2*i, height:64-2*i, transform:'rotate('+a/2+' 60 112)'}); break;
        case 3: svg(layer, 'circle', {cx:43+i*2.2, cy:112, r:26+i*1.05}); break;
        case 4: svg(layer, 'ellipse', {cx:60, cy:112, rx:45, ry:2+i*2.4, transform:'rotate(-30 60 112)'}); break;
        case 5: svg(layer, 'path', {d:'M15 '+(70+i*5)+' L'+(15+i*6)+' 145 L105 '+(145-i*5)+' L'+(105-i*6)+' 70 Z'}); break;
      }
    }
  });

  for (let i = 0; i < 30; i++) {
    const t = i/29;
    let d = '';
    for (let n = 0; n <= 110; n++) {
      const u = n/110;
      const y = 60 + Math.sin(Math.PI*u) * (38*Math.cos(2*Math.PI*u+3.5*t)
        + 30*(t-.5) + 12*Math.sin(4*Math.PI*u-1.2*t));
      d += (n ? 'L' : 'M') + (6+408*u).toFixed(1) + ' ' + y.toFixed(1);
    }
    svg(find('.lib-wave'), 'path', {d, fill:'none', stroke:i === 13 ? 'var(--gold)' : 'currentColor',
      'stroke-width':i === 13 ? 2 : 1, opacity:i === 13 ? 1 : .62});
  }
})();
