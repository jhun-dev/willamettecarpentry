// node blogmeta.js <out-dir> <slug>... : blog post hero + "Other Blog" carousel (single-post template 2253)
const puppeteer=require('puppeteer-core');const fs=require('fs');const [,,out,...slugs]=process.argv;
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
for(const slug of slugs){const p=await b.newPage();await p.setViewport({width:1920,height:1080});
await p.goto(`https://willamettecarpentry.com/${slug}/`,{waitUntil:'networkidle2',timeout:120000});
fs.writeFileSync(`${out}/${slug}.html`,await p.content());
const d=await p.evaluate(()=>{const root=document.querySelector('[data-elementor-type=single-post]');const [hero,,other]=root.children;
const bg=e=>{const c=getComputedStyle(e);const m=c.backgroundImage.match(/url\("([^"]+)"\)/);return m?{src:m[1],pos:c.backgroundPosition}:null};
const st=e=>{if(!e)return null;const c=getComputedStyle(e);const r=e.getBoundingClientRect();return {box:[r.left,r.top+scrollY,r.width,r.height].map(Math.round),font:c.fontFamily+' '+c.fontSize+'/'+c.lineHeight+' '+c.textTransform,color:c.color,bg:c.backgroundColor,pad:c.padding,border:c.borderTop+' | '+c.borderBottom}};
const car=other.querySelector('.elementor-widget-loop-carousel');const items=[...car.querySelectorAll('.swiper-slide:not(.swiper-slide-duplicate) .e-loop-item, .e-loop-item')];
const seen=new Set();const cards=[];for(const li of items){const a=li.querySelector('a');if(!a||seen.has(a.href))continue;seen.add(a.href);const im=li.querySelector('img');cards.push({href:a.href,title:li.querySelector('h2,h3,h4')?.textContent.trim(),img:im?.currentSrc||im?.src,texts:[...li.querySelectorAll('.elementor-widget-text-editor,.elementor-post-info')].map(t=>t.textContent.trim().replace(/\s+/g,' '))});}
const li=items[0];
return {title:document.title,desc:document.querySelector('meta[name=description]')?.content||'',h:document.documentElement.scrollHeight,
 hero:{bg:bg(hero),date:hero.querySelector('time')?.textContent.trim(),heading:hero.querySelector('h1,h2')?.textContent.trim(),tag:hero.querySelector('h1,h2')?.tagName,excerpt:hero.querySelectorAll('.elementor-widget-post-info')[1]?.textContent.trim().replace(/\s+/g,' '),st:{date:st(hero.querySelector('.elementor-widget-post-info')),h:st(hero.querySelector('h1,h2')),ex:st(hero.querySelectorAll('.elementor-widget-post-info')[1]),con:st(hero.querySelector('.e-con'))}},
 other:{title:other.querySelector('h2')?.textContent.trim(),button:other.querySelector('.elementor-widget-button a')?.textContent.trim(),cards,settings:JSON.parse(car.dataset.settings||'{}'),
  st:{sec:st(other),h2:st(other.querySelector('h2')),btn:st(other.querySelector('.elementor-widget-button a')),card:st(li),cardA:st(li.querySelector('a')),img:st(li.querySelector('img')),title:st(li.querySelector('h2,h3,h4')),texts:[...li.querySelectorAll('.elementor-widget')].map(w=>w.dataset.widget_type+' '+JSON.stringify(st(w.querySelector('.elementor-widget-container > *')||w)))},
  cardHtml:li.outerHTML.replace(/\s+/g,' ').replace(/ data-(id|element_type|e-type)="[^"]*"/g,'').slice(0,2500),arrows:!!car.querySelector('.elementor-swiper-button'),dots:!!car.querySelector('.swiper-pagination')}}});
fs.writeFileSync(`${out}/${slug}.meta.json`,JSON.stringify(d,null,1));console.log(slug,d.other.cards.length);await p.close();}
await b.close();})();
