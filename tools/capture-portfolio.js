// node pfcap.js <out-dir> <slug>... : portfolio-page data (hero, gallery, related cards)
const puppeteer=require('puppeteer-core');const fs=require('fs');const [,,out,...slugs]=process.argv;
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
await Promise.all(slugs.map(async slug=>{const p=await b.newPage();await p.setViewport({width:1920,height:1080});
await p.goto(`https://willamettecarpentry.com/portfolio-page/${slug}/`,{waitUntil:'networkidle2',timeout:120000});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}scrollTo(0,0)});
await new Promise(r=>setTimeout(r,1000));
const d=await p.evaluate(()=>{const root=document.querySelector('[data-elementor-type=single-post]');const secs=[...root.children];
const bg=e=>{const cs=getComputedStyle(e);const m=cs.backgroundImage.match(/url\("([^"]+)"\)/);return m?{src:m[1],pos:cs.backgroundPosition}:null};
const g=root.querySelector('.elementor-widget-gallery');const gs=JSON.parse(g?.dataset.settings||'{}');
const items=[...(g?.querySelectorAll('.e-gallery-item')||[])].map(a=>({full:a.getAttribute('href'),thumb:a.querySelector('[data-thumbnail]')?.dataset.thumbnail,w:+(a.querySelector('[data-width]')?.dataset.width||0),h:+(a.querySelector('[data-height]')?.dataset.height||0),alt:a.querySelector('[aria-label]')?.getAttribute('aria-label')||'',hidden:getComputedStyle(a).display==='none'}));
const loop=root.querySelector('.elementor-widget-loop-grid');
const cards=[...(loop?.querySelectorAll('.e-loop-item')||[])].map(li=>{const im=li.querySelector('img');const bgs=[...li.querySelectorAll('*')].map(bg).find(Boolean);return {title:li.querySelector('h1,h2,h3,h4')?.textContent.trim(),href:li.querySelector('a')?.getAttribute('href'),img:im?.currentSrc||im?.src||bgs?.src,pos:bgs?.pos,text:[...li.querySelectorAll('.elementor-widget-text-editor')].map(t=>t.textContent.trim()),html:li.innerHTML.replace(/\s+/g,' ').length}});
const gal=g?.getBoundingClientRect();
return {title:document.title,desc:document.querySelector('meta[name=description]')?.content||'',h:document.documentElement.scrollHeight,
 heading:secs[0].querySelector('h1,h2')?.textContent.trim(),tag:secs[0].querySelector('h1,h2')?.tagName,
 date:secs[0].querySelector('time')?.textContent.trim(),cat:[...secs[0].querySelectorAll('[itemprop=about]')].map(x=>x.textContent.trim()),
 hero:bg(secs[0]),secH:secs.map(s=>Math.round(s.getBoundingClientRect().height)),galH:gal&&Math.round(gal.height),
 gallery:{settings:gs,items,classes:g?.className,more:!!root.querySelector('.e-gallery-load-more, .elementor-button-wrapper a')},
 related:{title:secs[2]?.querySelector('h2')?.textContent.trim(),text:secs[2]?.querySelector('.elementor-widget-text-editor')?.innerHTML.replace(/\s+/g,' ').trim(),button:secs[2]?.querySelector('.elementor-widget-button a')?.textContent.trim(),cards},
 postContentExtra:[...root.querySelectorAll('.elementor-widget-theme-post-content .elementor-widget')].map(w=>w.dataset.widget_type)}});
fs.writeFileSync(`${out}/${slug}.json`,JSON.stringify(d,null,1));console.log(slug,d.gallery.items.length,d.related.cards.length);await p.close();}));await b.close();})();
