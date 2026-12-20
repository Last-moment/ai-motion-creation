// ExtendScript host contract + asset + transform validation. No Adobe runtime required.
const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(process.argv[2]||'output/Control');
const read=x=>fs.readFileSync(path.join(root,x),'utf8'),doc=JSON.parse(read('tracks.json')),jsx=read('Control.jsx');
const all=[],loaded=[],masks=[];let open=0,groups=0,keys=0;
function File(file){this.parent={fsName:path.dirname(file)};this.fsName=file;this.exists=fs.existsSync(file)&&fs.statSync(file).size>32}
function prop(name){
 const map={};return {name,map,keys:[],property(k){return map[k]??=prop(k)},canAddProperty(){return true},
 addProperty(k){const a=prop(k);if(k==='ADBE Mask Atom')masks.push(a);return a},
 setValue(v){this.val=v},setValueAtTime(t,v){this.keys.push([t,v])},
 setValuesAtTimes(t,v){assert(t.length===v.length);v.forEach((a,j)=>{assert.equal(t[j],j/30);assert([a].flat().every(Number.isFinite));this.keys.push([t[j],a]);keys++})},
 setInterpolationTypeAtKey(k){assert(k>0&&k<=this.keys.length)},setSpatialAutoBezierAtKey(){},setSpatialContinuousAtKey(){},setSpatialTangentsAtKey(){}
 }}
function comp(name,w,h,par,duration,rate){
 const list=[];assert.equal(rate,30);assert.equal(par,1);
 function make(src){let l=prop('layer');l.src=src;list.unshift(l);return l}
 const c={name,w,h,duration,list,openInViewer(){open++},layers:{add:make,addNull:()=>make('null')}};
 all.push(c);return c
}
const app={project:{importFile(o){loaded.push(o.file);return {}},items:{addComp:comp,addFolder:n=>({name:n})}},
 beginUndoGroup(){groups++},endUndoGroup(){groups--}};
vm.runInNewContext(jsx,{app,File,$:{fileName:path.join(root,'Control.jsx')},ImportOptions:function(f){this.file=f.fsName},KeyframeInterpolationType:{LINEAR:'lin'},Shape:function(){}});
assert.equal(groups,0);assert.equal(open,1);assert.equal(all.length,14);assert.equal(loaded.length,18);
assert.equal(all[0].duration,874/30);assert.equal(all[0].list.length,5);
const tx=(l,k)=>l.property('ADBE Transform Group').property('ADBE '+k);
for(const g of doc.groups){
 const top=all.find(c=>c.name.startsWith('C'+g.id+'  |'));
 assert.equal(top.list[0].startTime,-g.start/30);
 const lane=all[0].list.find(l=>l.src===top);assert.equal(lane.inPoint,g.start/30);assert.equal(lane.outPoint,(g.start+g.count)/30);
 for(const b of g.bands){
  const sub=all.find(c=>c.name===g.id+'  /  '+b.name);assert.equal(sub.duration,g.count/30);
  for(const a of b.planes){
   const l=sub.list.find(v=>v.name===a.id),z=l.parent,xy=z.parent;
   for(let j=0;j<a.keys.length;j++){
    const p=tx(xy,'Position').keys[j][1],s=tx(z,'Scale').keys[j][1];
    assert.deepEqual([...p,...s],a.keys[j].slice(0,4));
    if(a.id==='blue'&&b.name==='Eye'){
     if(j===0)assert(Math.abs(p[0]-1491.0)<.0001)
     if(j===48)assert(Math.abs(p[0]-640.2)<.0001)
     if(j>0)assert(p[0]<tx(xy,'Position').keys[j-1][1][0])
     assert(p[1]>500&&p[1]<557)
     if(j>1)assert(tx(xy,'Position').keys[j-2][1][0]+p[0]>2*tx(xy,'Position').keys[j-1][1][0])
    }
   }
  }
 }
}
assert.equal(all.find(c=>c.name==='C05 • 12 pieces').list.length,12);
const c04=all.find(c=>c.name==='C04  |  BROKEN'),root4=c04.list.find(e=>e.name==='Type / master');
assert.equal(c04.list.length,6);assert.equal(doc.domes.length,67);
for(const [j,k] of ['Position','Scale','Rotate Z'].entries()) {
 const aa=tx(root4,k).keys;assert.equal(aa.length,67);
 aa.forEach((v,i)=>assert.equal(JSON.stringify(v[1]),JSON.stringify(doc.domes[i][j])));
}
let times=[];
for(const [j,k] of ['Resounding','O /','K /','domes'].entries()){
 const l=c04.list.find(e=>e.name.startsWith(k));assert.equal(l.parent,root4);
 const coords=tx(l,'Position').keys.map(([t,[x,y]],i)=>{
  const [[cx,cy],[z],bank]=doc.domes[i],r=bank*Math.PI/180;
  return [cx+z/100*(x*Math.cos(r)-y*Math.sin(r)),cy+z/100*(x*Math.sin(r)+y*Math.cos(r))]
 });
 for(let f=33;f<=47;f++){
  let [x,y]=coords[f], [xx,yy]=coords[f+1],[px,py]=coords[f-1];
  assert(Math.hypot(xx-x,yy-y)>1.25);assert(Math.hypot(xx+px-2*x,yy+py-2*y)<.61);
 }
}
const c03=all.find(c=>c.name==='C03  |  HOPES');assert.equal(c03.list.length,4);
const glass=c03.list.find(x=>x.name.startsWith('XY + R'));
assert.equal(tx(glass,'Position').keys.length,45);
assert(Math.abs(tx(glass,'Position').keys[32][1][0]-1379.40397)<1e-4);
assert.equal(masks.length,5);const gate=masks[0].property('ADBE Mask Shape');
assert.equal(gate.keys.length,0);assert.equal(JSON.stringify(gate.val.vertices),'[[0,347],[1920,347],[1920,721],[0,721]]');
console.log(JSON.stringify({host:'Node contract test, not AE',comps:all.length,assets:loaded.length,keys,gates:masks.length,staticGate:gate.val.vertices,cels:12,verified:true},null,2))
