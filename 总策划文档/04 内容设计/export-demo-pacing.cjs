const fs=require('node:fs/promises');
const path=require('node:path');
const {createRequire}=require('node:module');
const req=createRequire('C:/Users/DULEOLK/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/package.json');
const {chromium}=req('playwright');
const C={bg:'#141c22',fg:'#eff4f5',muted:'#b5c6cf',line:'#647e8e',blue:'#7dc5ec',gold:'#efc27f',panel:'#20303a',green:'#98d5bd'};
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function text(s,x,y,size=24,color=C.fg,anchor='start'){return `<text x="${x}" y="${y}" fill="${color}" font-size="${size}" text-anchor="${anchor}">${esc(s)}</text>`;}
function lines(s,x,y,width,size=23,color=C.fg){let rows=[];for(const p of s.split('\n')){let row='',n=0;for(const c of p){const w=c.charCodeAt(0)>255?1:.56;if(n+w>width && !'，。；：！？、）'.includes(c)){rows.push(row);row='';n=0;}row+=c;n+=w;}rows.push(row);}return rows.map((r,i)=>text(r,x,y+i*size*1.6,size,color)).join('');}
function rect(x,y,w,h,stroke=C.line,fill=C.panel){return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" stroke="${stroke}" fill="${fill}"/>`;}
function edge(x,y,x2,y2,dash=false){return `<path d="M ${x} ${y} L ${x2} ${y2}" stroke="${C.line}" stroke-width="2" fill="none" ${dash?'stroke-dasharray="7 6"':''} marker-end="url(#arrow)"/>`;}
function svg(w,h,content){return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="background:${C.bg};font-family:'Microsoft YaHei',sans-serif"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="${C.line}"/></marker></defs><rect width="100%" height="100%" fill="${C.bg}"/>${content}</svg>`;}
const beats=[
['B01','无声摆钟 → 马车押送','留下声音意象；交代囚犯身份。'],
['B02','镇口交还操作','找到引导者，学习移动和看向。'],
['B03','猎人小屋与看海点','第一次交谈；看海，认识沿海空间。'],
['B04','农夫与田地','再次交谈，观察镇民的日常活动。'],
['B05','广场与委托所','认识镇中心，知道以后在哪里工作。'],
['B06','教堂钟声 → 花海','听见钟声并识别来源；上层景色显露。'],
['B07','观景台交谈','看海与小镇全景，收束参观。'],
['B08','镇民谈起钟声','日常闲谈：回来的路上没听见钟。'],
['B09','可选：边缘小径核对','亲自发现声音消失，退回参照路段。'],
['B10','皇室公函派遣','读要求、确认派遣，看见引导者离开。'],
['B11','整理桌 → 手记提交','先组织经过，再表达评价与疑问。'],
['B12','酒馆外夜间庆祝','气氛回暖；已经出发的引导者缺席。'],
['B13','休息 → 第二天','提交后衔接夜间，休息后换日。'],
['B14','镇民回镇报信','得知引导者死在边界；Demo 收束。']];
function flow(){let a=text('《边境手记》首版节拍流程图',60,68,37)+text('Beat Flowchart · 建议稿 · 2026-12-13',60,110,22,C.muted);let y=156;
function card(b){a+=rect(120,y,1060,116,b[0]==='B14'?C.gold:C.line);a+=text(b[0],150,y+40,25,C.blue)+text(b[1],250,y+40,27);a+=text(b[2],250,y+84,23,C.muted);y+=116;}
for(let i=0;i<7;i++){card(beats[i]);a+=edge(650,y+4,650,y+32);y+=40;}
a+=rect(70,y,1160,322,C.blue);a+=text('白天自由活动组 · B08—B10',100,y+42,27,C.blue);a+=text('可自行走访；派遣可在钟声调查前或后进行',100,y+78,23,C.muted);
a+=rect(100,y+102,550,84);a+=text('B08  镇民谈起钟声（转述）',125,y+151,23);a+=edge(375,y+187,375,y+213,true);
a+=rect(100,y+218,550,76);a+=text('B09  可选：边界对照（亲历）',125,y+264,23);
a+=rect(710,y+102,485,192);a+=text('B10  皇室公函派遣',735,y+145,25);a+=lines('读要求 → 确认 → 亲眼看见引导者离开。\n首件派遣能否跳过仍待定。',735,y+188,18,22,C.muted);
y+=322;a+=edge(650,y+4,650,y+35);y+=43;
for(let i=10;i<14;i++){card(beats[i]);if(i<13){a+=edge(650,y+4,650,y+32);y+=40;}}
a+=lines('情节沿用现有档案；教学提示和张弛安排为建议。\n离场—缺席—报信链按完成派遣的演示路径编排；未派遣衔接尚待设计。\n虚线表示可选调查关系。图中不规定分钟数，不包含第二天可玩调查。',80,y+54,51,21,C.muted);return svg(1300,y+190,a);}
function pacing(){const w=1600,h=1030;let a=text('首版 Demo 节奏：抵达到次日报信',70,70,38)+text('《边境手记》· 第一天至第二天报信 · 设计预期示意',70,112,23,C.muted);const left=110,right=1510,top=205,bottom=650;const dx=(right-left)/13;const sy=v=>bottom-(v-1)*(bottom-top)/4;
a+=`<rect x="${left+6.6*dx}" y="${top-40}" width="${3*dx}" height="${bottom-top+50}" fill="${C.blue}" fill-opacity="0.07" stroke="${C.line}" stroke-dasharray="7 6"/>`;
a+=text('虚线框：自由活动段（示例顺序）',left+8.1*dx,top-15,17,C.muted,'middle');
for(let v=1;v<=5;v++){a+=`<path d="M${left} ${sy(v)} H${right}" stroke="${C.line}" opacity=".35"/>`;a+=text(String(v),left-28,sy(v)+7,21,C.muted,'middle');}
a+=text('相对强度',70,top-25,21,C.muted);const series=[[[2,2,1,1,1,2,1,2,3,2,2,1,1,5],C.gold],[[1,2,2,2,2,1,1,2,2,4,4,1,1,2],C.blue]];
series.forEach(([values,color],j)=>{a+=`<polyline points="${values.map((v,i)=>`${left+i*dx},${sy(v)}`).join(' ')}" stroke="${color}" stroke-width="3" fill="none" ${j?'stroke-dasharray="10 6"':''}/>`;values.forEach((v,i)=>{a+=j?`<rect x="${left+i*dx-4}" y="${sy(v)-4}" width="8" height="8" fill="${color}"/>`:`<circle cx="${left+i*dx}" cy="${sy(v)}" r="5" fill="${color}"/>`;});});
beats.forEach((b,i)=>a+=text(b[0],left+i*dx,bottom+39,19,C.fg,'middle'));
a+=text('实线＋圆点：叙事张力（悬念与情节冲击）',110,151,23,C.gold);a+=text('虚线＋方点：操作与理解负担',700,151,23,C.blue);
const short=['无声开场','交还操作','猎人与海','农夫田地','广场认路','教堂花海','观景台','钟声闲谈','可选核对','公函派遣','整理撰写','夜间庆祝','休息换日','次日报信'];
short.forEach((s,i)=>a+=text(`${beats[i][0]} ${s}`,110+(i%7)*205,755+Math.floor(i/7)*45,21,C.muted));
a+=lines('1—5 是设计者的相对预期，不是玩家情绪实测，也不是难度评分。\n横轴按节拍等距排布，不代表分钟；自由段可变序，跳过调查时没有 B09 的亲证峰值。\n建议的张弛：熟悉小镇 → 异常抬升 → 整理思考 → 庆祝回暖 → 死讯冲击。',110,875,63,22,C.muted);return svg(w,h,a);}
function teaching(){let a=text('《边境手记》全游戏：教—试—扭',60,68,34)+text('Teach · Test · Twist',60,113,24,C.muted); const stages=[['Teach · 教','介绍观察、交谈、派遣与记录，让玩家学会基本操作和处理流程。'],['Test · 试','减少提示，让玩家按常规流程独立调查、派遣和记录，理解行动的反馈。'],['Twist · 扭','当事情不再能照常处理时，让玩家结合自己的观察与判断，按自己的想法选择处理方式，并记录自己的理解。']];let y=165;for(const [title,body] of stages){a+=text(title,70,y,29,C.blue);a+=lines(body,70,y+47,34,25);y+=180;}return svg(1080,745,a);}
(async()=>{const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'});try{const page=await browser.newPage({viewport:{width:1600,height:1200},deviceScaleFactor:2});for(const [name,source] of [['DEMO_PACING_CHART_V2',pacing()],['GAME_TEACH_TEST_TWIST',teaching()]]){await fs.writeFile(path.join(__dirname,name+'.svg'),source);await page.setContent(`<html><head><meta charset="utf-8"></head><body style="margin:0">${source}</body></html>`);await page.evaluate(()=>document.fonts.ready);await page.locator('svg').screenshot({path:path.join(__dirname,name+'.png')});console.log(name+' exported');}}finally{await browser.close();}})().catch(e=>{console.error(e);process.exit(1)});
