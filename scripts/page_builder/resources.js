(() => {
  const form = document.querySelector('#filters');
  const search = form.querySelector('input');
  const [topic, host, format] = form.querySelectorAll('select');
  const rows = Array.from(document.querySelectorAll('.recordings > li'));
  const count = document.querySelector('.resources .count');
  function filter() {
    const words = search.value.toLowerCase().trim().split(/\s+/);
    let total = 0;
    for (const row of rows) {
      const platform = row.dataset.host;
      const matches = host.value === 'other' ? platform !== 'YouTube' : !host.value || platform === host.value;
      const text = row.textContent.toLowerCase();
      row.hidden = !(matches && (!format.value || format.value === row.dataset.format) && (!topic.value || topic.value === row.dataset.topic)
        && words.every(word => text.includes(word)));
      if (!row.hidden) total++;
    }
    count.textContent = total ? '显示 ' + total + ' / ' + rows.length + ' 场' : '没有匹配的录像，请换个关键词或重置筛选。';
  }
  form.hidden = false;
  form.addEventListener('input', filter);
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('reset', () => requestAnimationFrame(filter));
  filter();
})();
