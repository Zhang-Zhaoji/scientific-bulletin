(function () {
  'use strict';
  const root = document.querySelector('.atlas');
  if (!root) return;
  const data = JSON.parse(document.getElementById('issue-explorer-data').textContent).geography;
  const get = id => document.getElementById('atlas-' + id);
  const select = get('select'), map = get('map'), lines = get('lines');
  const plot = map.parentElement;
  const anchors = {
    'United States': [-99, 38], Canada: [-106, 57], China: [104, 35], Japan: [138, 36],
    'United Kingdom': [-3, 55], France: [2, 46], Switzerland: [8, 47], Germany: [10, 51],
    Australia: [134, -25], Israel: [35, 31], 'The Netherlands': [5, 52], Sweden: [16, 61],
    'Hong Kong': [114, 22.3], Taiwan: [121, 23.6], Macao: [113.5, 22.2],
    'Réunion': [55.5, -21], Martinique: [-61, 14.6], 'St Kitts and Nevis': [-62.7, 17.3]
  };
  const aliases = {'The Netherlands': 'Netherlands', 'Türkiye': 'Turkey'};
  const regions = Object.entries(data.regions);
  const peak = Math.max(1, ...Object.values(data.regions));
  const geoName = name => aliases[name] || name;
  const lookup = new Map(regions.map(([k]) => [geoName(k), k]));
  const colors = ['#d2e9e6', '#80c7bd', '#338f91', '#15536b'];
  regions.forEach(([k, n]) => select.add(new Option(k + ' · ' + n + ' 篇', k)));
  const chart = window.echarts && echarts.getMap('world') ? echarts.init(map, null, {renderer:'svg'}) : null;
  if (chart) {
    chart.setOption({
      animation: false,
      tooltip: {confine:true, formatter: p => {
        const k = lookup.get(p.name) || p.name;
        return echarts.format.encodeHTML(k) + ' · ' + (data.regions[k] || 0) + ' 篇';
      }},
      visualMap: {show:false, min:0, max:Math.log1p(peak), inRange:{color:colors}, seriesIndex:0},
      series: [{type:'map', map:'world', left:5, right:5, top:8, bottom:8, roam:false,
        itemStyle:{areaColor:'#e5ebee', borderColor:'#fff', borderWidth:0.55},
        emphasis:{label:{show:false}, itemStyle:{areaColor:'#d68a47'}},
        selectedMode:false, data:regions.map(([name,n]) => ({name:geoName(name),value:Math.log1p(n)}))}]
    });
    chart.on('click', p => { if (lookup.has(p.name)) choose(lookup.get(p.name)); });
  } else map.textContent = '地图未加载，仍可选择地区查看排名。';

  function point(name) {
    if (!chart) return null;
    const xy = chart.convertToPixel({seriesIndex:0}, anchors[name] || geoName(name));
    return xy && xy.every(Number.isFinite) ? xy : null;
  }
  function connect() {
    lines.replaceChildren();
    if (!chart || plot.offsetWidth < 760) return;
    const box = plot.getBoundingClientRect(), frame = map.getBoundingClientRect();
    for (const header of plot.querySelectorAll('.atlas-place')) {
      const pos = point(header.dataset.name);
      if (!pos) continue;
      const rect = header.getBoundingClientRect(), left = rect.left < frame.left;
      const x = frame.left - box.left + pos[0], y = frame.top - box.top + pos[1];
      const end = (left ? rect.right : rect.left) - box.left, h = rect.top - box.top + rect.height/2;
      const elbow = end + (left ? 12 : -12);
      const add = (tag, attrs) => {
        const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
        Object.entries(attrs).forEach(([key,value]) => node.setAttribute(key,value));
        lines.append(node);
      };
      add('path',{d:'M'+x+' '+y+' L'+elbow+' '+h+' H'+end, fill:'none', stroke:'#a44d21','stroke-width':1.25});
      add('circle',{cx:x,cy:y,r:4,fill:'#be5726',stroke:'white','stroke-width':1.4});
    }
  }
  function choose(region) {
    select.value = region;
    for (const row of root.querySelectorAll('[data-region]')) {
      row.setAttribute('aria-pressed', String(row.dataset.region === region));
    }
    const shown = data.units.filter(u => !region || u[2] === region).slice(0,10);
    const groups = new Map();
    shown.forEach(([name,n,country],i) => {
      if (!groups.has(country)) groups.set(country,[]);
      groups.get(country).push([i+1,name,n]);
    });
    get('west').replaceChildren();
    get('east').replaceChildren();
    if (!shown.length) get('east').textContent = '该地区暂无已识别的机构。';
    const sorted = [...groups].sort(([a],[b]) => (point(a)?.[1] || 0) - (point(b)?.[1] || 0));
    for (const [country, units] of sorted) {
      const side = point(country)?.[0] < map.clientWidth * 0.42 ? 'west' : 'east';
      const group = document.createElement('div');
      const header = document.createElement('button');
      header.type = 'button';
      header.className = 'atlas-place';
      header.dataset.name = country;
      header.textContent = country || '未定位';
      if (data.regions[country]) {
        const total = document.createElement('span');
        total.textContent = data.regions[country] + ' 篇';
        header.append(total);
      }
      header.title = region ? '返回全球前十' : '查看当地前十机构';
      header.onclick = () => choose(region ? '' : country);
      group.append(header);
      for (const [rank, name, count] of units) {
        const row = document.createElement('div');
        row.className = 'atlas-unit';
        row.style.setProperty('--share', (100*count/shown[0][1]) + '%');
        [rank, name, count + ' 篇'].forEach(text => {
          const part = document.createElement('span');
          part.textContent = text;
          row.append(part);
        });
        group.append(row);
      }
      get(side).append(group);
    }
    if (chart) {
      chart.dispatchAction({type:'downplay',seriesIndex:0});
      if (region) chart.dispatchAction({type:'highlight',seriesIndex:0,name:geoName(region)});
    }
    requestAnimationFrame(connect);
  }
  root.querySelector('.country-distribution')?.addEventListener('click', e => {
    const row = e.target.closest('[data-region]');
    if (!row) return;
    choose(row.dataset.region === select.value ? '' : row.dataset.region);
    root.scrollIntoView({block:'start'});
  });
  select.onchange = () => choose(select.value);
  choose('');
  new ResizeObserver(() => { if (chart) chart.resize(); connect(); }).observe(plot);
})();
