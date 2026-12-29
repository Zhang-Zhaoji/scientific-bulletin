// The same ordered paper tags drive both views. Coordinates describe a lateral silhouette.
(function () {
  'use strict';
  const NS='http://www.w3.org/2000/svg';
  const width=620, height=445, step=3;
  // Offscreen packing guide only. The visible SVG contains exclusively live type.
  const paths=[
    'M 13 205 C 14 112 99 39 207 21 C 365 -7 500 35 560 119 C 599 173 625 254 592 288 Q 576 311 532 306 Q 456 299 376 326 Q 332 341 277 348 Q 208 356 159 308 C 138 292 103 317 56 294 Q 0 273 13 205 Z',
    'M 379 334 Q 462 306 546 315 C 578 368 513 409 441 398 Q 395 394 379 334 Z'
  ];
  // Log scaling keeps mid-frequency topics distinct even with one dominant tag.
  // Each RGB channel decreases with frequency. The lightest shade is 4.70:1 on white.
  function shadeTopics(views) {
    const words=views.flatMap(view=>Array.from(view.querySelectorAll('text')));
    if(!words.length) return;
    const counts=words.map(word=>Number(word.dataset.count));
    const low=Math.min(...counts), high=Math.max(...counts);
    const teal=[38,128,125], indigo=[14,33,75];
    // Reserve a distinct green-channel step for every different count.
    const levels=[...new Set(counts)].sort((a,b)=>a-b);
    const shades=new Map();
    let previous=-1;
    levels.forEach((n,i)=>{
      const t=high===low ? 0.5 : Math.log(n/low)/Math.log(high/low);
      const last=teal[1]-indigo[1];
      const step=Math.max(previous+1,Math.min(Math.round(t*last),last-(levels.length-1-i)));
      const rgb=teal.map((v,j)=>Math.round(v+(indigo[j]-v)*step/last));
      shades.set(n,'rgb('+rgb.join(',')+')');
      previous=step;
    });
    words.forEach((word,i)=>word.setAttribute('fill',shades.get(counts[i])));
  }
  const cols=Math.ceil(width/step), rows=Math.ceil(height/step);
  const mask=document.createElement('canvas');
  mask.width=width; mask.height=height;
  const brush=mask.getContext('2d');
  paths.forEach(d=>brush.fill(new Path2D(d)));
  // Keep the two diagonal lines clear of adjacent horizontal words.
  brush.save();
  brush.globalCompositeOperation='destination-out';
  brush.translate(358.5,376);
  brush.rotate(50*Math.PI/180);
  brush.fillRect(-54,-24,108,48);
  brush.restore();
  const pixels=brush.getImageData(0,0,width,height).data;
  const base=new Uint8Array(cols*rows);
  for(let y=0;y<height;y++) for(let x=0;x<width;x++){
    if(pixels[(y*width+x)*4+3]<250) base[Math.floor(y/step)*cols+Math.floor(x/step)]=1;
  }
  function svg(type,attrs) {
    const el=document.createElementNS(NS,type);
    for(const [name,v] of Object.entries(attrs)) el.setAttribute(name,v);
    return el;
  }
  function layout(language) {
    const blocked=base.slice(), heights=new Uint16Array(cols), stack=new Uint16Array(cols+1);
    const family=language ? 'Arial, sans-serif' : '"Microsoft YaHei", sans-serif';
    let spaces;
    // Extract free rectangles from contiguous columns. A single scan handles
    // both orientations and all font sizes, including narrow edge spaces.
    function freeSpaces() {
      const result=[];
      heights.fill(0);
      for(let y=0;y<rows;y++){
        let depth=0;
        for(let x=0;x<cols;x++){
          const h=blocked[y*cols+x] ? 0 : heights[x]+1;
          heights[x]=h;
          while(depth && heights[stack[depth-1]]>h){
            const H=heights[stack[--depth]], left=depth?stack[depth-1]+1:0;
            if(H>=4 && x-left>=4) result.push([left,y+1-H,x-left,H]);
          }
          if(depth && heights[stack[depth-1]]===h) depth--;
          stack[depth++]=x;
        }
      }
      return result;
    }
    function find(tag,rank,strength) {
      const weight=rank<6 ? 700 : rank<40 ? 600 : 500;
      brush.font=weight+' 100px '+family;
      const m=brush.measureText(tag);
      const length=Math.max(m.width,m.actualBoundingBoxLeft+m.actualBoundingBoxRight)/100;
      const thickness=(m.actualBoundingBoxAscent+m.actualBoundingBoxDescent)/100;
      const offset=(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/200;
      const start=Math.round((language?11:15)+(language?28:45)*strength);
      const min=language?10:11;
      // Two medium-length words form the stem, without repeating tags.
      if(rank>=8 && stem<2 && length>=3.85 && length<=6.8){
        const size=Math.min(Math.floor(105/length),Math.floor(19/thickness));
        if(size>=min) return {stem:true,cx:stem?368:349,cy:stem?368:384,angle:50,size,weight,offset};
      }
      if(!spaces) spaces=freeSpaces();
      const cx=[290,144,439,268,416,176,88,515,460][rank%9]/step;
      const cy=[159,94,237,268,95,214,205,166,351][rank%9]/step;
      let best=-Infinity,pos;
      for(const [left,top,W,H] of spaces){
        for(let turn=0;turn<=(rank>=2?1:0);turn++){
          const size=Math.min(start,Math.floor(Math.min(((turn?H:W)*step-3)/length,((turn?W:H)*step-2)/thickness)));
          if(size<min) continue;
          const a=Math.ceil((size*length+3)/step),b=Math.ceil((size*thickness+2)/step);
          const w=turn?b:a,h=turn?a:b;
          const x=Math.max(left,Math.min(left+W-w,Math.round(cx-w/2)));
          const y=Math.max(top,Math.min(top+H-h,Math.round(cy-h/2)));
          const score=size*5-Math.hypot(x+w/2-cx,y+h/2-cy)*.35-(turn!==(rank%5===3?1:0)?10:0);
          if(score>best){
            best=score;
            pos={x,y,w,h,cx:(x+w/2)*step,cy:(y+h/2)*step,angle:turn?-90:0,size,weight,offset};
          }
        }
      }
      return pos;
    }
    let stem=0;
    function insert(word,entry,location) {
      const {x,y,w,h,size,weight,cx,cy,angle,offset}=location;
      if(location.stem) stem++;
      else {
        for(let j=y;j<y+h;j++) blocked.fill(1,j*cols+x,j*cols+x+w);
        spaces=null;
      }
      const node=svg('text',{transform:'translate('+cx+' '+cy+') rotate('+angle+')',x:0,y:offset*size,'text-anchor':'middle',
        'font-size':size,'font-family':family,'font-weight':weight,
        role:'button',tabindex:0,'data-tag':entry.tag,'data-count':entry.n,
        'aria-label':word+' · '+entry.n+' 篇','aria-pressed':'false'});
      node.textContent=word;
      const tip=svg('title',{});
      tip.textContent=entry.labels.join(' · ')+' · '+entry.n+' 篇';
      node.append(tip);
      return node;
    }
    return {find,insert};
  }
  window.renderBrainTopics=function(container,tally,onSelect) {
    const entries=Array.from(tally,([tag,n])=>({tag,n,labels:window.bulletinTerms.get(tag)}))
      .filter(e=>e.labels).sort((a,b)=>b.n-a.n||a.tag.localeCompare(b.tag,'zh'));
    container.replaceChildren();
    if(!entries.length){container.textContent='当前范围暂无可用双语主题词。';return;}

    const views=['中文','English'].map((lang,i)=>{
      const panel=document.createElement('div');
      panel.className='brain-panel';
      panel.lang=i?'en':'zh-CN';
      const title=document.createElement('h4');
      title.textContent=lang;
      const view=svg('svg',{viewBox:'0 0 '+width+' '+height,role:'group','aria-label':lang+' · 主题词'});
      panel.append(title,view);container.append(panel);
      return view;
    });
    const layouts=[layout(0),layout(1)];
    const used=[new Set(),new Set()];
    let rank=0;
    const top=entries[0].n, low=entries[Math.min(49,entries.length-1)].n;
    for(const entry of entries.slice(0,140)) {
      if(rank>=80) break;
      if(entry.labels.some((word,i)=>used[i].has(word))) continue;
      const strength=top===low ? .35 : Math.sqrt(Math.max(0,entry.n-low)/(top-low));
      const places=layouts.map((l,i)=>l.find(entry.labels[i],rank,strength));
      if(!places.every(Boolean)) continue;
      layouts.forEach((l,i)=>{
        const word=entry.labels[i];
        used[i].add(word);
        const node=l.insert(word,entry,places[i]);
        node.addEventListener('click',()=>onSelect(entry.tag));
        node.addEventListener('keydown',e=>{
          if(e.key==='Enter'||e.key===' '){e.preventDefault();onSelect(entry.tag);}
        });
        views[i].append(node);
      });
      rank++;
    }
    shadeTopics(views);

  };
})();
