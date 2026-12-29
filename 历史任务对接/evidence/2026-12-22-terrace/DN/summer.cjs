// A 360 degree game sky painted in angular coordinates; the sky material scales linear RGB by 2.6.
const {createCanvas}=require('C:/Users/DULEOLK/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@napi-rs/canvas')
const fs=require('fs'),path=require('path')
const W=8192,H=2048,canvas=createCanvas(W,H),ctx=canvas.getContext('2d'),im=ctx.createImageData(W,H)
const {sin,cos,exp,pow,abs,max,min,sqrt,PI}=Math,rad=PI/180,cl=x=>min(1,max(0,x)),sm=x=>(x=cl(x),x*x*(3-2*x)),blend=(a,b,t)=>a+(b-a)*t,diff=(x,y)=>(x-y+540)%360-180
// Azimuth, altitude, width, brush height, slope, curvature, opacity, swell, lean.
const strokes=[
 [309,11.6,49,6.6,-.087,.58,.85,.58,.39],[316,13.4,26,6.25,-.06,.45,.82,.35,.64],
 [315,10.6,32,1.08,-.028,.45,.81,.36,.53],[327,9.3,18,.84,-.023,.21,.76,.53,.42],
 [301,11.3,17,2.7,.06,.24,.70,.38,.72],[286,11.95,19,1.9,-.027,.1,.76,.57,.45],[277,11.2,12,.69,-.028,.05,.69,.33,.41],
 [333,24.7,51,2.3,.075,.05,.46,.54,.32],
 [17,20,45,5.3,-.069,.85,.82,.39,.61],[27,19.1,35,2.22,-.027,.36,.54,.6,.51],
 [55,12.6,29,4.7,.087,.58,.85,.28,.61],[72,14.1,14,1.1,.08,.28,.51,.5,.75],
 [111,12.5,35,6.45,.077,.58,.98,.69,.43],[118,13.2,19,4.2,.027,.58,.88,.36,.62],
 [170,17.2,38,7.3,.102,.5,.94,.49,.32],[181,17.3,36,6.7,.079,.35,.9,.42,.71],
 [157,16.33,27,2.15,.063,.17,.95,.6,.25],[164,17.4,37,1.13,.052,.11,.73,.63,.24],
 [196,17.7,19,1.29,.17,.45,.53,.3,.44],
 [244,18,37,7.3,-.053,1.5,.87,.49,.23],[249,17.75,35,3.83,-.065,.81,.78,.59,.79],
 [197,35,56,1.8,.14,.62,.32,.5,.43],
 [5,4.8,23,1,.04,.48,.42,.6,.31],[131,6.2,25,2.3,.041,.38,.51,.61,.41],[284,5.7,22,.86,.036,.34,.54,.51,.32]]
const stops=[[-6,2.09,1.56,1.21],[1,1.63,1.76,1.56],[6,.59,1.02,1.42],[15,.205,.651,1.37],[23,.108,.448,1.14],[40,.091,.384,.936],[65,.095,.258,.679],[90,.107,.232,.56]]
const paint=new Uint8Array(12289)
for(let i=0;i<paint.length;i++){let x=min(1,i/10000);paint[i]=Math.round(255*(x<=.0031308?12.92*x:1.055*pow(x,1/2.4)-.055))}
const rgb=x=>paint[min(12288,max(0,Math.round(x*10000/2.6)))]
for(let i=0;i<W;i++){
 const az=(i+.5)*360/W,a=az*rad
 const local=strokes.map(s=>[s,diff(az,s[0])]).filter(([s,x])=>abs(x)<s[2]*.51).map(([s,dx])=>{
  let [ang,y,w,h,m,c,opacity,pk,se]=s,t=dx/w+.5
  let body=pow(max(0,4*t*(1-t)),.8),ct=y+dx*m+c*body+sin(PI*2*t)*.14
  let h1=h*body*(.30+.61*exp(-((t-pk)**2)/.013)+.30*exp(-((t-se)**2)/.0063)+.22*exp(-((t-se-.07)**2)/.004))
  return [ct,h1,.205*h*body,opacity*sm(body*1.6),.045+h*.033]
 })
 for(let j=0;j<H;j++){
  let y=90-(j+.5)*96/H,e=y*rad,q=1
  while(q<stops.length-1&&stops[q][0]<y)q++
  let l=stops[q-1],r=stops[q],t=(y-l[0])/(r[0]-l[0])
  let x1=blend(l[1],r[1],t),x2=blend(l[2],r[2],t),x3=blend(l[3],r[3],t)
  let sun=cl(sin(58*rad)*sin(e)+cos(58*rad)*cos(e)*cos(a+30*rad))
  let glow=.11*sun**3+.28*sun**20+.8*sun**310
  let z=0
  for(let [cy,h1,h2,o,soft] of local){
   let dy=y-cy+.055*sin(18*a+6*y)+.034*sin(90*a+2*y)+.06*sin(75*a+2*y)+.072*sin(26*a+cy)+.027*sin(128*a-3*cy),k=sm((dy+h2+soft*2.3)/(soft*3.2))*sm((h1-dy+soft*1.7)/(soft*2.5))
   k=k*.86+.14*exp(-2.2*dy*dy/((h1+.46)*(h1+.46)))
   z=max(z,o*k*(.30+.70*cl((dy+h2)/(h2+h1+.0001))))
  }
  let amber=sm((17-y)/16)*(.04+.105*cos(a+30*rad))
  let p=4*(i+j*W)
  im.data[p]=rgb(blend(x1+glow+amber,2.53,z));im.data[p+1]=rgb(blend(x2+.80*glow,2.29,z));im.data[p+2]=rgb(blend(x3+.54*glow-amber*.43,2.06,z));im.data[p+3]=255
 }
}
ctx.putImageData(im,0,0);fs.writeFileSync(path.join(__dirname,'Summer.png'),canvas.toBuffer('image/png'))
