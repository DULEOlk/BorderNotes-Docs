const fs = require('node:fs/promises');
const path = require('node:path');
const {createRequire} = require('node:module');
const req = createRequire('C:/Users/DULEOLK/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/package.json');
const {chromium} = req('playwright');
(async () => {
  const browser = await chromium.launch({headless:true, executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'});
  try {
    const page = await browser.newPage({viewport:{width:1600,height:1000},deviceScaleFactor:2});
    await page.setContent('<html><head><meta charset="utf-8"></head><body style="margin:0;background:#171717"><div id="diagram" style="padding:32px;display:inline-block"></div></body></html>');
    await page.addScriptTag({url:'https://cdn.jsdelivr.net/npm/mermaid@11.12.2/dist/mermaid.min.js'});
    let source = await fs.readFile(path.join(__dirname,'CORE_GAMEPLAY_NOUN_VERB.mmd'),'utf8');
    source = source.replace('    PLAYER(("玩家<br/>记录员"))\n','').replace('flowchart TB','flowchart TB\n    PLAYER(("玩家<br/>记录员"))');
    const result = await page.evaluate(async (source) => {
      mermaid.initialize({startOnLoad:false,theme:'base',themeVariables:{background:'#171717',primaryColor:'#003653',primaryTextColor:'#e6f4ff',primaryBorderColor:'#164b68',lineColor:'#858585',edgeLabelBackground:'#003653',fontFamily:'Microsoft YaHei, sans-serif',fontSize:'18px'},flowchart:{useMaxWidth:false,htmlLabels:true,curve:'stepBefore',nodeSpacing:30,rankSpacing:145}});
      const {svg} = await mermaid.render('nounverb',source);
      document.getElementById('diagram').innerHTML=svg;
      const el=document.querySelector('svg');
      const box=el.viewBox.baseVal;
      el.style.maxWidth='none'; el.setAttribute('width',box.width);el.setAttribute('height',box.height);
      return {svg:new XMLSerializer().serializeToString(el),width:box.width,height:box.height};
    },source);
    await page.evaluate(()=>document.fonts.ready);
    await fs.writeFile(path.join(__dirname,'CORE_GAMEPLAY_NOUN_VERB_VERTICAL.svg'),result.svg);
    await page.locator('#diagram').screenshot({path:path.join(__dirname,'CORE_GAMEPLAY_NOUN_VERB_VERTICAL.png')});
    console.log(JSON.stringify({width:result.width,height:result.height,pngScale:2,nodes:11,edges:29}));
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exit(1)});
