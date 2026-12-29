# -*- coding: utf-8 -*-
from pathlib import Path
import json
p=Path(__file__).resolve().parent
load=lambda k:json.loads((p/k).read_text(encoding="utf-8-sig"))
cams=[v.split(',')[0] for v in (p/'Ref/Views.csv').read_text().strip().splitlines()]
loc=load('../DP/Regions.json')
title=loc['titles']
title.update({'09_ShoreNear':'南岸岩脚','04_ShoreFar':'沿岸仰望','DK_SeaFace':'海面看教堂','DJ_ChapelLedge':'教堂下岩肩','DJ_BridgeToe':'桥头坡脚','DL_CliffRoots':'岩缝近景','DO_Cleft':'上游岩缝'})
modes=[
 ['山面放大',[5,16,15,14,2],'按同一眼位比较。单独关闭两层线纹后，陡面还残留斜向拉丝。改成三向采样后，主要岩面和零散短裂隙仍然可见。'],
 ['六处光色',[5,4,6,1,2,3],'前三个机位检查农田、城门和水磨。后三个机位检查水潭、花谷和南岸的色调是否保留。可切换到上一阶段 DO 留档。'],
 ['诊断视图',[5,14,15],'引擎调试通道。基础颜色也出现条纹，世界法线与实际线框没有对应的等距横线。关阴影仍保留环境遮蔽、雾和间接光。'],
 ['城镇与教堂',[8,20,21,22,23,24,32,33,34,35],'教堂下另有两种独立岩石材质。沿用原有断面和苔色控制，改用分轴的岩面颜色。'],
 ['外山与海崖',[17,18,19,25,26,27,28,29,30,31,36,37,38],'远景、近景与反向。可观察几何折面、较大的岩台和自然明暗交界。'],
 ['田野与水系',[7,9,10,11,12,13],'水磨复核包含上方引水、轮下接地和周围岸坡。田渠和海面继续使用原有水位。']
]
data=dict(titles={k:title[k]for k in cams},modes=[[label,[cams[i-1]for i in ids],hint] for label,ids,hint in modes],prior=loc['prior'])
assert set(k for _,group,_ in data['modes']for k in group)==set(cams)
s=(p.parent/'DO/viewer.template').read_text(encoding='utf-8-sig')
s=s[:s.index('<div id="hint">')].replace('松岸与花谷','岩面与光色').replace('DISPATCH　/　DO','DISPATCH　/　DQ')
s=s.replace('</style>','#clip{position:absolute;inset:0;overflow:hidden}#split img{max-width:none}#versions{font-size:13px}#tools{margin:0 auto 10px;width:min(100%,129vh)}#hint{font-size:14px}#modes{gap:4px}#modes button{padding:7px 10px}#split{width:min(100%,121vh)}#controls{width:min(100%,121vh)}</style>')
s=s.replace('<div id="grid"></div>','<nav id="tools"></nav>').replace('<img id="orig" alt="左图">','<div id="clip"><img id="orig" alt="左图"></div>')
s+="""<div id="hint"></div><footer>Dispatch 原工程 · 1600 × 900 · 日光高度 58° · 手动曝光补偿 +0.17 EV。所有图片均为 UE 运行时截图，放大只改变页面显示范围，可点链接打开未裁切原图。<br><a href="Readme.md">制作与核验</a>　<a href="Diagnostic/Summary.json">几何诊断</a>　<a href="Diagnostic/ReportSignal.json">纹理复测</a>　<a href="Audit.json">关卡验证</a>　<a href="Delivered/12_World.png">全地图</a></footer></div></main>
<script>
const data=__DATA__, $=k=>document.getElementById(k),modes=data.modes
const passes=[['正常光照','Lit'],['无光照','Unlit'],['基础色','BaseColor'],['世界法线','WorldNormal'],['线框','Wireframe'],['关动态阴影','NoShadow']]
const original=['Ref','DP 原版'],final=['Delivered','DQ 新版'],only=['Only','仅去周期纹']
let mode=0,n=0,version=0,pass=0,zoom=true
function button(s,fn){const b=document.createElement('button');b.textContent=s;b.onclick=fn;return b}
function mark(e,idx){[...e.children].forEach((a,i)=>a.setAttribute('aria-pressed',String(i===idx)))}
function slide(x){$('range').value=x;$('divider').style.left=x+'%';$('clip').style.clipPath='inset(0 '+(100-x)+'% 0 0)';$('divider').hidden=x==0||x==100;$('left').hidden=x<20;$('right').hidden=x>80;mark($('toggle'),x==100?0:x==0?2:1)}
function versions(k){
 const list=[['修改前后',original,final]]
 if(mode===0||mode===2)list.push(['定位横线',original,only],['去周期纹与最终版',only,final])
 if(mode===1){const old=['../DP/'+data.prior[k],'DO 留档'];list.push(['DO 与 DP',old,original],['DO 与 DQ',old,final])}
 return list
}
function show(i){
 const [,list,hint]=modes[mode];n=(i+list.length)%list.length;const k=list[n],choices=versions(k)
 $('station').selectedIndex=n;$('counter').textContent=(n+1)+' / '+list.length;$('hint').textContent=hint
 $('versions').replaceChildren(...choices.map((v,j)=>button(v[0],()=>{version=j;show(n)})),button(zoom?'看完整图':'放大岩面',()=>{zoom=!zoom;show(n)}));mark($('versions'),version)
 $('tools').replaceChildren(...(mode==2?passes.map((a,j)=>button(a[0],()=>{pass=j;show(n)})):[]));mark($('tools'),pass)
 const options=choices[version].slice(1)
 const urls=options.map(([d])=>mode==2?({Ref:'InspectDP',Only:'InspectOnly',Delivered:'InspectCurrent'})[d]+'/'+k+'_'+passes[pass][1]+'.png':d+'/'+k+'.png')
 const hotspot={FarmBack:[30,13],NorthForest:[62,28],DI_HighCascade:[56,19],DL_Ridge:[12,58],'29_Meadow':[15,13],MillWheel:[61,57],'01_Gate':[52,23],WestShore:[28,41],DJ_ChapelLedge:[23,57]}
 const [x,y]=hotspot[k]||[50,50]
 const links=[]
 for(let j=0;j<2;j++){const im=$(j?'dest':'orig');im.src=urls[j];im.style.transform=zoom?'scale(2.12)':'none';im.style.transformOrigin=x+'% '+y+'%';$(j?'right':'left').textContent=options[j][1];const a=document.createElement('a');a.href=urls[j];a.textContent=options[j][1]+'原图 ↗';a.target='_blank';links.push(a)}
 $('links').replaceChildren(...links);slide(50)
}
function select(m){let last=modes[mode][1][n];mode=m;version=0;pass=0;zoom=m===0;mark($('modes'),m)
 let list=modes[m][1];$('station').replaceChildren(...list.map(k=>new Option(data.titles[k],k)))
 show(Math.max(list.indexOf(last),0))}
modes.forEach((v,i)=>$('modes').append(button(v[0],()=>select(i))))
$('next').onclick=()=>show(n+1);$('prev').onclick=()=>show(n-1);$('station').onchange=e=>show(e.target.selectedIndex)
$('range').oninput=e=>slide(Number(e.target.value));$('old').onclick=()=>slide(100);$('mid').onclick=()=>slide(50);$('new').onclick=()=>slide(0);select(0)
</script></html>"""
(p/'Compare.html').write_text(s.replace('__DATA__',json.dumps(data,ensure_ascii=False)),encoding='utf8')
print('Groups ready',len(cams))
