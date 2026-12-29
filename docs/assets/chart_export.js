(function () {
  'use strict';
  const source = document.getElementById('issue-explorer-data');
  if (!source) return;
  const {date, rows, geography:geo} = JSON.parse(source.textContent);
  const scope = document.getElementById('issue-scope');
  const current = () => rows.filter(r => scope.value === 'all' || r.expanded);
  const region = () => document.getElementById('atlas-select').value;
  function download(blob, name) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = date + '_' + name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 30000);
  }
  function csv(name, records) {
    function cell(value) {
      let text = String(value ?? '');
      if (typeof value === 'string' && /^[\s\uFEFF]*[=+@-]/.test(text)) text = "'" + text;
      return '"' + text.replace(/"/g, '""') + '"';
    }
    const body = records.map((row,i) => [i ? date : '日期',...row].map(cell).join(',')).join('\r\n');
    download(new Blob(['\uFEFF',body],{type:'text/csv;charset=utf-8'}),name+'.csv');
  }
  function scoreRows() {
    const data = current(), fields = [...new Set(data.map(r=>r.field))].sort();
    const result = [['评分区间','文章数',...fields]];
    for (let i=0;i<=10;i++) {
      const group = data.filter(r => (r.score === null ? 10 : Math.min(9,Math.floor(r.score))) === i);
      result.push([i===10?'未评分':'['+i+','+(i+1)+(i===9?']':')'),group.length,
        ...fields.map(f=>group.filter(r=>r.field===f).length)]);
    }
    return result;
  }
  function fieldRows() {
    const data = current();
    return [['研究领域','文章数','≤7','(7,9]','>9','未评分'], ...[...new Set(data.map(r=>r.field))].map(f=>{
      const scores=data.filter(r=>r.field===f).map(r=>r.score);
      return [f,scores.length,...[x=>x!==null&&x<=7,x=>x>7&&x<=9,x=>x>9,x=>x===null].map(fn=>scores.filter(fn).length)];
    })];
  }
  function countryRows() {
    const sum=Object.values(geo.regions).reduce((a,b)=>a+b,0);
    return [['国家或地区','论文篇数','地区计次占比','总计次','可定位论文数','统计论文数'],
      ...Object.entries(geo.regions).map(([k,n])=>[k,n,(100*n/sum).toFixed(4)+'%',sum,geo.located,geo.total])];
  }
  function unitRows() {
    return [['排名','研究机构','论文篇数','国家或地区','排名范围'],
      ...geo.units.filter(u=>!region()||u[2]===region()).map(([name,n,k],i)=>[i+1,name,n,k,region()||'全球'])];
  }
  function papers() {
    return [['英文标题','中文标题','评分','研究领域','推荐等级','主题词','正文展开','原文链接'],
      ...current().map(r=>[r.title,r.titleZh,r.score,r.field,r.tier,r.tags.join('；'),r.expanded?'是':'否',r.url])];
  }

  // Inline computed styles so local files, SVG charts and grid layouts remain self-contained.
  function snapshot(node, overview=false) {
    const copy=node.cloneNode(false);
    if (node.localName==="title") return node.cloneNode(true);
    const computed=getComputedStyle(node);
    for (const prop of computed) {
      if (!prop.startsWith('--') && !prop.startsWith('animation') && !prop.startsWith('transition'))
        copy.style.setProperty(prop, computed.getPropertyValue(prop));
    }
    if (node.tagName==='SELECT') {
      const label=document.createElement('span');
      label.style.cssText=copy.style.cssText;
      label.textContent=node.selectedOptions[0].text;
      return label;
    }
    for (const child of node.childNodes) {
      if (child.nodeType===3) copy.append(child.cloneNode());
      if (child.nodeType!==1 || child.matches('.chart-actions,script,style,details:not([open])') ||
          getComputedStyle(child).display==='none') continue;
      if (overview && child.matches('.issue-heading a,.issue-toolbar,.issue-hint,details,noscript')) continue;
      if (child.matches('div') && child.style.position==='absolute' && child.style.pointerEvents==='none') continue;
      copy.append(snapshot(child,overview));
    }
    return copy;
  }
  function measuredSnapshot(panel,overview) {
    // Exclude controls, pagination and expanded index rows regardless of their current state.
    const copy=snapshot(panel,overview);
    copy.style.height='auto';
    copy.style.margin='0';
    copy.querySelectorAll('.issue-heading,.issue-chart-card,.issue-chart-grid,.issue-topics,#issue-topic-cloud')
      .forEach(el=>{ el.style.height='auto'; });
    if (copy.matches('.issue-topics,.country-distribution')) {
      copy.style.border='0';
      copy.style.paddingTop='0';
    }
    const atlasHead=copy.querySelector('.atlas-head');
    if (atlasHead) {
      atlasHead.querySelector('label')?.remove();
      atlasHead.style.height='auto';
      const foot=copy.querySelector('.atlas-foot');
      const scale=foot.querySelector('span');
      if (scale) atlasHead.append(scale);
      foot.remove();
      copy.querySelector('.atlas-plot').style.marginBottom='0';
    }
    const grid=copy.querySelector('.issue-chart-grid');
    if (grid) grid.style.gridTemplateRows='auto';
    const cloud=copy.querySelector('#issue-topic-cloud');
    if (cloud) cloud.style.gridTemplateRows='auto';
    copy.querySelectorAll('.issue-chart-card,.brain-panel').forEach(el=>{el.style.height='auto';});
    copy.style.minHeight='0';
    copy.style.paddingBottom=overview ? '16px' : '6px';
    const box=document.createElement('div');
    box.style.cssText='position:fixed;left:-100000px;top:0;visibility:hidden;pointer-events:none';
    box.append(copy);
    document.body.append(box);
    try { copy.style.height=Math.ceil(copy.getBoundingClientRect().height)+'px'; }
    finally { box.remove(); }
    return copy;
  }
  async function png(panel, subtitle) {
    await document.fonts.ready;
    const overview=panel.id==='issue-explorer';
    const copy=measuredSnapshot(panel,overview);
    const w=panel.offsetWidth+24, h=parseFloat(copy.style.height)+52;
    copy.style.margin='0';
    const xml=new XMLSerializer().serializeToString(copy);
    const svg='<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'">'+
      '<foreignObject x="12" y="40" width="'+(w-24)+'" height="'+(h-40)+'">'+xml+'</foreignObject></svg>';
    const img=new Image();
    img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
    await img.decode();
    const canvas=document.createElement('canvas');
    canvas.width=w*2; canvas.height=h*2;
    const ctx=canvas.getContext('2d');
    ctx.scale(2,2); ctx.fillStyle='white'; ctx.fillRect(0,0,w,h);
    ctx.font='13px Microsoft YaHei, sans-serif'; ctx.fillStyle='#466379';
    ctx.fillText('神经科学快讯 · '+date+'   '+subtitle,12,24,w-24);
    ctx.drawImage(img,0,0);
    return new Promise((resolve,reject)=>canvas.toBlob(b=>b?resolve(b):reject(new Error('PNG')),'image/png'));
  }
  function actions(panel, title, records, subtitle) {
    if (!panel) return;
    const isCloud=panel.classList.contains('issue-topics');
    const group=document.createElement('div');
    group.className='chart-actions';
    const status=document.createElement('span');
    status.setAttribute('role','status');
    function button(text,fn) {
      const b=document.createElement('button');
      b.type='button'; b.textContent=text; b.onclick=fn; b.setAttribute('aria-label',title+' · '+text);
      group.append(b);
    }
    if(subtitle) button(isCloud ? '复制词云' : records ? '复制图片' : '复制整图',async()=>{
      status.textContent='生成中…';
      const blob=png(panel,subtitle());
      try {
        await navigator.clipboard.write([new ClipboardItem({'image/png':blob})]);
        status.textContent='已复制图片';
      } catch {
        try { download(await blob,title+'.png'); status.textContent='无法写入剪贴板，已下载 PNG'; }
        catch { status.textContent='图片生成失败，请使用浏览器截图'; }
      }
    });
    if (records) button('下载 CSV',()=>{csv(title,records());status.textContent='已生成 CSV';});
    else button(isCloud ? '保存词云 PNG' : '保存整图 PNG',async()=>{
      status.textContent='生成中…';
      try {
        download(await png(panel,subtitle()),title+'.png');
        status.textContent='已生成整图';
      } catch { status.textContent='图片生成失败，请重试'; }
    });
    group.append(status);
    if (records || isCloud) panel.append(group);
    else panel.querySelector('.issue-heading').append(group);
  }
  const scopeLabel=()=>scope.selectedOptions[0].text;
  actions(document.querySelector('.issue-topics'),'双语脑形词云',null,scopeLabel);
  actions(document.getElementById('issue-explorer'),'本期阅读导航',null,scopeLabel);
  actions(document.querySelector('#issue-score-chart')?.parentElement,'评分分布',scoreRows,scopeLabel);
  actions(document.querySelector('#issue-field-chart')?.parentElement,'领域分布',fieldRows,scopeLabel);
  actions(document.querySelector('.atlas-map-panel'),'研究机构',unitRows,()=>region()||'全球前十');
  actions(document.querySelector('.country-distribution'),'国家与地区分布',countryRows,()=> '地区计次占比');
  actions(document.querySelector('.issue-toolbar'),'文章明细',papers,null);
  const detail=document.querySelector('.issue-toolbar .chart-actions button');
  if(detail) detail.textContent='下载文章明细 CSV';
})();
