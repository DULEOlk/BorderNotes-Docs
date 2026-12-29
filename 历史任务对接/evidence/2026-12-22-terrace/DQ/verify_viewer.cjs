const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
process.chdir(__dirname)
const html=fs.readFileSync('Compare.html','utf8')
const E={};class Item{constructor(){this.children=[];this.style={};this.parentNode={}} append(b){this.children.push(b)}setAttribute(a,b){this[a]=b}replaceChildren(...c){this.children=c}}
const document={getElementById:k=>E[k]??=new Item(),createElement:()=>new Item()}
const context={document,Option:class{constructor(name,key){this.name=name;this.key=key}}}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],context)

const paths=new Set(),stations=new Set();let n=0
for(const [i,t] of E.modes.children.entries()){
 t.onclick(); let list=E.station.children
 for(const [j,opt] of list.entries()){
  assert(opt.name);stations.add(opt.key)
  E.station.onchange({target:{selectedIndex:j}})
  for(let z=0;z<Math.max(E.tools.children.length,1);z++){
   if(E.tools.children[z]) E.tools.children[z].onclick()
   for(let b=0;b<E.versions.children.length;b++){
    E.versions.children[b].onclick()
    for(const link of E.links.children){assert(fs.existsSync(link.href),link.href); paths.add(link.href)}
    assert.equal(E.orig.src,E.links.children[0].href);assert.equal(E.dest.src,E.links.children[1].href)
    assert.notEqual(E.orig.src,E.dest.src);n++
   }
  }
 }
 E.next.onclick();assert.equal(E.station.selectedIndex,0)
 E.prev.onclick();assert.equal(E.station.selectedIndex,list.length-1)
}
E.range.oninput({target:{value:23}});assert.equal(E.divider.style.left,'23%');assert.equal(E.clip.style.clipPath,'inset(0 77% 0 0)')
E.old.onclick();assert.equal(E.divider.style.left,'100%')
E.new.onclick();assert.equal(E.divider.style.left,'0%')
assert.equal(stations.size,38);assert.equal(paths.size,141)
console.log(n,'controls checked,',stations.size,'angles,',paths.size,'images')
