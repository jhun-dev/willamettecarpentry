// node svcjson.js <url> <out.json> : structured dump of each top-level page section
const puppeteer=require('puppeteer-core');const fs=require('fs');const [,,url,out,ROOT0]=process.argv;const ROOT=ROOT0||'[data-elementor-type=wp-page]';
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
const p=await b.newPage();await p.setViewport({width:1920,height:1080});await p.goto(url,{waitUntil:'networkidle2',timeout:120000});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,80));}scrollTo(0,0)});
await p.addStyleTag({content:'.elementor-invisible{visibility:visible!important;opacity:1!important;animation:none!important}'});await new Promise(r=>setTimeout(r,1200));
const data=await p.evaluate((process_root)=>{
 const root=document.querySelector(process_root);
 const bx=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top+scrollY),Math.round(r.width),Math.round(r.height)]};
 const clean=h=>h.replace(/\s+/g,' ').replace(/ (class|style|id|data-[a-z-]+|aria-[a-z]+|role|dir)="[^"]*"/g,'').replace(/<span>(.*?)<\/span>/g,'$1').trim();
 const bgOf=e=>{const cs=getComputedStyle(e);const m=cs.backgroundImage.match(/url\("([^"]+)"\)/);return m?{src:m[1],pos:cs.backgroundPosition,size:cs.backgroundSize}:null};
 const secs=[];
 for(const s of root.children){ if(getComputedStyle(s).display==='none')continue;
  const sec={id:s.dataset.id,box:bx(s),bg:bgOf(s),color:getComputedStyle(s).color,bgcolor:getComputedStyle(s).backgroundColor,cons:[],w:[]};
  s.querySelectorAll('.e-con').forEach(c=>{if(c.closest('.elementor-widget-loop-grid'))return;const cs=getComputedStyle(c);if(c.offsetParent===null&&cs.position!=='fixed')return;
    const inner=c.querySelector(':scope > .e-con-inner')||c;const ics=getComputedStyle(inner);
    sec.cons.push({id:c.dataset.id,parent:c.parentElement.closest('.e-con')?.dataset.id||null,box:bx(c),grid:ics.gridTemplateColumns,dir:ics.flexDirection,radius:cs.borderRadius,bg:bgOf(c),bgcolor:cs.backgroundColor,pad:cs.padding,ipad:ics.padding,shadow:cs.boxShadow,maxw:ics.maxWidth});});
  s.querySelectorAll('.elementor-widget').forEach(w=>{
    {const pw=w.parentElement.closest('.elementor-widget');if(pw&&root.contains(pw))return;} // nested (inside root)
    if(getComputedStyle(w).display==='none')return;
    const type=(w.dataset.widget_type||'').split('.')[0];const con=w.closest('.e-con')?.dataset.id;const item={type,con,box:bx(w),anim:(JSON.parse(w.dataset.settings||'{}'))._animation||''};
    const wc=w.querySelector('.elementor-widget-container')||w;
    if(type==='heading'){const h=wc.querySelector('h1,h2,h3,h4,h5,h6,p,div');item.tag=h.tagName.toLowerCase();item.html=clean(h.innerHTML);const cs=getComputedStyle(h);item.align=cs.textAlign;item.fs=cs.fontSize;}
    else if(type==='text-editor'){item.html=clean(wc.innerHTML);item.align=getComputedStyle(wc).textAlign;}
    else if(type==='image'){const i=wc.querySelector('img');item.src=i.currentSrc||i.src;item.full=i.src;item.alt=i.alt;item.nat=[i.naturalWidth,i.naturalHeight];const cs=getComputedStyle(i);item.pos=cs.objectPosition;item.ibox=bx(i);}
    else if(type==='nested-accordion'||type==='n-accordion'){item.items=[...wc.querySelectorAll('details')].map(d=>{const reg=d.querySelector('[role=region]')||d.querySelector(':scope > div');return {title:clean(d.querySelector('.e-n-accordion-item-title-text')?.innerHTML||d.querySelector('summary').textContent),html:clean([...reg.querySelectorAll('.elementor-widget-container')].map(x=>x.innerHTML).join('\n')),open:d.hasAttribute('open')}});}
    else if(type==='gallery'){item.items=[...wc.querySelectorAll('.e-gallery-item')].map(a=>({full:a.getAttribute('href'),thumb:a.querySelector('[data-thumbnail]')?.dataset.thumbnail,alt:a.querySelector('[aria-label]')?.getAttribute('aria-label')||''}));item.titles=[...wc.querySelectorAll('.elementor-gallery-title')].map(t=>t.textContent.trim());}
    else if(type==='loop-grid'){const g=wc.querySelectorAll('.e-gallery-item');item.title=(w.closest('.e-con-inner,.e-con').querySelector('h2')||{}).textContent;item.gallery=[...g].map(a=>({full:a.getAttribute('href'),thumb:a.querySelector('[data-thumbnail]')?.dataset.thumbnail}));item.cards=[...wc.querySelectorAll('.e-loop-item')].map(li=>({title:li.querySelector('h3,h2,h4')?.textContent.trim(),href:li.querySelector('a')?.getAttribute('href')})).filter(x=>x.title);}
    else if(type==='button'){const a=wc.querySelector('a');item.text=a?.textContent.trim();item.href=a?.getAttribute('href');}
    else if(type==='icon-box'){const sv=wc.querySelector('.elementor-icon-box-icon svg');const pth=sv&&sv.querySelector('path');item.icon=sv?((sv.getAttribute('class')||'').replace('e-font-icon-svg','').trim()||('path:'+(pth?pth.getAttribute('d').slice(0,12):''))):'';item.title=clean(wc.querySelector('.elementor-icon-box-title')?.innerHTML||'').replace(/^<a[^>]*>|<\/a>$/g,'');item.html=clean(wc.querySelector('.elementor-icon-box-description')?.innerHTML||'');item.align=getComputedStyle(wc).textAlign;}
    else if(type==='icon-list'){item.html=clean(wc.innerHTML);}
    else {item.html=clean(wc.innerHTML).slice(0,400);}
    sec.w.push(item);});
  secs.push(sec);}
 return {title:document.title,desc:document.querySelector('meta[name=description]')?.content||'',h:document.documentElement.scrollHeight,secs};},ROOT);
fs.writeFileSync(out,JSON.stringify(data,null,1));console.log(out,data.secs.length);await b.close();})();
