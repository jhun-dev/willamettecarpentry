// node blogcap.js <out.json> : blog index cards + styles (live /blog/)
const puppeteer=require('puppeteer-core');const fs=require('fs');const [,,out]=process.argv;
(async()=>{const b=await puppeteer.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});const p=await b.newPage();await p.setViewport({width:1920,height:1080});
await p.goto('https://willamettecarpentry.com/blog/',{waitUntil:'networkidle2',timeout:120000});
await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=1500){scrollTo(0,y);await new Promise(r=>setTimeout(r,40));}scrollTo(0,0)});await new Promise(r=>setTimeout(r,1500));
const d=await p.evaluate(()=>{const bg=e=>{const m=getComputedStyle(e).backgroundImage.match(/url\("([^"]+)"\)/);return m?m[1]:null};
const st=e=>{if(!e)return null;const c=getComputedStyle(e);const r=e.getBoundingClientRect();return {box:[r.left,r.top+scrollY,r.width,r.height].map(Math.round),font:c.fontFamily+' '+c.fontSize+'/'+c.lineHeight+' w'+c.fontWeight+' '+c.textTransform+' ls'+c.letterSpacing,color:c.color,bg:c.backgroundColor,pad:c.padding,border:c.border,bb:c.borderBottom,radius:c.borderRadius,gap:c.gap,dir:c.flexDirection,w:c.width}};
const items=[...document.querySelectorAll('.e-loop-item')];
const cards=items.map(li=>{const a=li.querySelector('a');const cons=li.querySelectorAll('.e-con');return {href:a.href,title:li.querySelector('h2,h3').textContent.trim(),excerpt:li.querySelectorAll('.elementor-widget-text-editor')[1]?.textContent.trim(),label:li.querySelector('.elementor-widget-text-editor')?.textContent.trim(),
 info:[...li.querySelectorAll('.elementor-post-info li, .elementor-icon-list-item')].map(x=>x.textContent.trim().replace(/\s+/g,' ')),img:bg(cons[0])||bg(a)||[...li.querySelectorAll('*')].map(bg).find(Boolean),pos:getComputedStyle(cons[0]).backgroundPosition,cats:[...li.classList].filter(c=>c.startsWith('category-')).map(c=>c.slice(9))}});
const li=items[0];const cons=li.querySelectorAll('.e-con');
const styles={item:st(li),a:st(li.querySelector('a')),imgCon:st(cons[0]),textCon:st(cons[1]),label:st(li.querySelector('.elementor-widget-text-editor')),title:st(li.querySelector('h2,h3')),excerpt:st(li.querySelectorAll('.elementor-widget-text-editor')[1]),divider:st(li.querySelector('.elementor-divider-separator')),dividerW:st(li.querySelector('.elementor-widget-divider')),info:st(li.querySelector('.elementor-post-info')),infoItem:st(li.querySelector('.elementor-post-info li')),infoIcon:st(li.querySelector('.elementor-post-info svg, .elementor-post-info i')),
 grid:st(document.querySelector('.elementor-loop-container')),
 search:{form:st(document.querySelector('.elementor-search-form__container')),input:st(document.querySelector('.elementor-search-form__input')),btn:st(document.querySelector('.elementor-search-form__submit')),html:document.querySelector('.elementor-widget-search-form').innerHTML.replace(/\s+/g,' ').slice(0,1500)},
 infoHtml:li.querySelector('.elementor-widget-post-info').innerHTML.replace(/\s+/g,' ').slice(0,1500),
 hoverRules:[]};
for(const ss of document.styleSheets){let rs;try{rs=ss.cssRules}catch(e){continue}for(const r of rs){const t=r.cssText||'';if(t.includes('elementor-937')&&(t.includes(':hover')||r.media))styles.hoverRules.push((r.media?r.media.mediaText+' :: ':'')+t.slice(0,300))}}
const feat=document.querySelector('[data-elementor-type=wp-page]').children[2];
return {cards,styles,featured:{html:feat.innerHTML.replace(/\s+/g,' ').replace(/ data-(id|element_type|e-type|settings)="[^"]*"/g,'').slice(0,3000),imgs:[...feat.querySelectorAll('img')].map(i=>({src:i.currentSrc||i.src,alt:i.alt,box:st(i).box}))},intro:document.querySelector('[data-elementor-type=wp-page]').children[1].querySelector('.elementor-widget-text-editor').innerHTML.replace(/\s+/g,' ').trim()}});
fs.writeFileSync(out,JSON.stringify(d,null,1));console.log(d.cards.length);await b.close();})();
