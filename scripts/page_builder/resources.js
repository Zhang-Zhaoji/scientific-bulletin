(() => {
  const form = document.querySelector('#filters');
  const search = form.querySelector('input');
  const [topic, host, format] = form.querySelectorAll('select');
  const rows = Array.from(document.querySelectorAll('.recordings > li'));
  const count = document.querySelector('.resources .count');
  const groups = Array.from(document.querySelectorAll('.resources .subject'));
  const links = document.querySelectorAll('.subject-links a');
  const texts = rows.map(row => (row.closest('.subject').id + ' ' + row.textContent).toLowerCase());
  function filter() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let total = 0;
    for (const [index, row] of rows.entries()) {
      const platform = row.dataset.host;
      const matches = host.value === 'other' ? platform !== 'YouTube' : !host.value || platform === host.value;
      const text = texts[index];
      row.hidden = !(matches && (!format.value || format.value === row.dataset.format) && (!topic.value || topic.value === row.dataset.topic)
        && words.every(word => text.includes(word)));
      if (!row.hidden) total++;
    }
    groups.forEach((group, i) => {
      const n = group.querySelectorAll('.recordings > li:not([hidden])').length;
      links[i].hidden = group.hidden = n === 0;
      const heading = group.querySelector('h2');
      const toc = document.querySelector('.floating-toc [data-target="' + CSS.escape(heading.id) + '"]');
      if (toc) toc.hidden = group.hidden;
      links[i].querySelector('span').textContent = n;
      group.querySelector('small').textContent = n + ' 场';
    });
    count.textContent = total ? '显示 ' + total + ' / ' + rows.length + ' 场' : '没有匹配的录像，请换个关键词或重置筛选。';
  }
  form.hidden = false;
  form.addEventListener('input', filter);
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('reset', () => requestAnimationFrame(filter));
  filter();
})();
