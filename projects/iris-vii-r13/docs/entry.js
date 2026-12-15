"use strict";
const $ = id => document.getElementById(id);
const video = $("proof"), range = $("scrub"), chart = $("charts");
const data = window.IRIS, first = 1035, last = 1106, fps = 30;
let f = 1064, en = location.hash === "#en", active = false, timer = 0, opening = true;
const copy = {
  scrub:["按工程帧移动","Seek by edit frame"],
  time:["2.4 秒 · 无声","2.4 s · Silent"],
  study:["动作复核  /  只改入场","MOTION STUDY  /  ENTRANCE"],
  headline:["折角先行，花心接住","The fold leads, the iris follows"],
  intro:["上栏是定剪，下栏是快入试样。先按原速看一遍，再点帧号或曲线。左右方向键逐帧，空格播放或暂停。","Final print above, faster trial below. Play once at 1×, then select a mark or a curve. Arrow keys step one frame. Space toggles playback."],
  final:["定剪","Final"],trial:["快入试样","Trial"],
  unit:["投影位移 · px/帧","Projected · px/frame"],
  warning:["浅色区间用来取入场峰值，百分数表示该峰值的变化。三条曲线各用自己的纵轴。数据来自工程，不代表文字已可读。红心是两次完整成片的局部取样，对照短片另行压缩。","Tinted ranges define the entrance peaks. Percentages compare those peaks. Each plot has its own scale. The paths are projections, not readability scores. Red samples come from the two full prints. The comparison clip was encoded separately."],
  csvA:["快入数据","Trial CSV"],csvB:["定剪数据","Final CSV"],method:["复算方法","Method"],
  error:["请将 entry-silent.mp4 放回本页旁边，使用可播放 H.264 的浏览器。","Keep entry-silent.mp4 beside this page. Use a browser with H.264 support."],
  start:["从头播放","Play from start"],next:["下一帧","Next frame"],prev:["上一帧","Previous frame"],play:["播放","Play"],pause:["暂停","Pause"],song:["原曲","Song"],
  caption:["上栏为定剪，下栏为快入试样","Final above, fast trial below"],
  names:[["折角","花心","题签 · X"],["Fold","Iris","Label · X"]]
};
const t = name => copy[name][Number(en)];
const clock = sec => String(Math.floor(sec/60)).padStart(2,"0")+"∶"+(sec%60).toFixed(3).padStart(6,"0");
const fmt = n => n===undefined ? "—" : n.toFixed(1);
const L = a => a[Number(en)];
function note() {
  if(f<1047 || f>1100) return [
    L(["观察完整的交接","See the whole transfer"]),
    L(["本格在测量窗口外。影片保留入场前和交接后的动作。","This frame is outside the measured span. The clip includes both lead-in and follow-through."])
  ];
  if(f===1064) return [
    L(["红心横向相差 68 px","Red centres are 68 px apart"]),
    L(["定剪的红心在 x≈697，试样在 x≈765。位置差和当帧的速度差要分开看。","The final red centre is near x=697, the trial near x=765. Position and the speed on this frame are separate readings."])
  ];
  if(f>=1093) return [
    L(["金环接走红心","The gold iris takes over"]),
    L(["F1093 局部红点归零，花心投影仍走了 164.6 px。遮住时的剩余速度保留了方向。","At F1093 red samples vanish while the projected centre still moves 164.6 px. Motion continues behind the iris."])
  ];
  if(f===1092) return [
    L(["退场前的最后一格","Last red sample before the cut"]),
    L(["定剪仍有 3523 个红色像素，下一格由金环遮住。","The final still has 3,523 red samples. The gold ring covers them one frame later."])
  ];
  if(f>=1077) return [
    L(["交接前重新同位","Both paths meet again"]),
    L(["F1077 起两版的五列位置一致。下一步开始，相邻位移也相同。反射和编码可能仍有差异。","All five tracked positions agree from F1077. Step lengths match from the next frame. Reflections and encoding may still differ."])
  ];
  if(f===1059 || f===1060) return [
    L(["一闪不足以判定可读","A flash cannot prove readability"]),
    L(["定剪里 F1059 检到 58 个红点，下一格归零。连续的大块红心从 F1061 才开始。","58 red pixels appear in the final at F1059, then none at F1060. Sustained red starts at F1061."])
  ];
  if(f>=1061) return [
    L(["形状逐渐成立","The centre resolves"]),
    L(["本帧在定剪中检到 "+data.final[f][3]+" 个红点。两版的开口在相同帧号使用相同的工程值。","The final has "+data.final[f][3]+" red samples here. Aperture controls match frame by frame."])
  ];
  return [
    L(["把三次峰值拆开","Stagger the three peaks"]),
    L(["定剪中折角、花心和题签的入场峰值依次落在 F1057、F1058、F1059。画面外也有投影值。","In the final, the fold, iris and label peak at F1057, F1058 and F1059. Projections can extend beyond the image."])
  ];
}
const u = n => 8+(n-1047)*584/53;
const graphs = [];
function drawCharts(){
  chart.replaceChildren(); graphs.length=0;
  for(const [i,name] of t("names").entries()){
    const row=document.createElement("section"); row.className="track";
    const [lo,hi,,,delta] = data.peaks[i];
    const m=Math.ceil(Math.max(...[data.final,data.trial].flatMap(d=>Object.values(d).map(a=>a[i])))/50)*50;
    const y = v => 75-69*v/m;
    function series(rows){
      return Object.entries(rows).map(([k,v])=>u(+k).toFixed(1)+","+y(v[i]).toFixed(1)).join(" ");
    }
    row.innerHTML='<div class="meta"><strong>'+name+'</strong><div class="rate">'+delta.toFixed(2)+'%</div></div>'+
      '<div class="lines"><svg viewBox="0 0 600 82" preserveAspectRatio="none" role="img" aria-label="'+name+' · F'+lo+'–'+hi+' · 0–'+m+' px/frame">'+
      '<rect x="'+u(lo)+'" y="3" width="'+(u(hi)-u(lo))+'" height="74" fill="#ebdfcd"/>'+
      '<path d="M8 75H592 M8 40H592" stroke="#ccc4b7" stroke-width=".6" fill="none"/>'+
      '<polyline points="'+series(data.trial)+'" stroke="#924f65" stroke-width="1.4" stroke-dasharray="5 3" fill="none"/>'+
      '<polyline points="'+series(data.final)+'" stroke="#006a67" stroke-width="2" stroke-linejoin="round" fill="none"/>'+
      '<g><path d="M0 2V78" stroke="#b32c44"/><circle fill="#b32c44" stroke="white" r="4.7"/></g></svg></div>'+
      '<div class="metric"><span></span><span></span></div>';
    chart.append(row);
    const svg=row.querySelector("svg");
    const select=e=>{
      const bounds=svg.getBoundingClientRect();
      seek(Math.max(1047,Math.min(1100,1047+Math.round(((e.clientX-bounds.left)/bounds.width*600-8)*53/584))));
    };
    svg.addEventListener("pointerdown",e=>{svg.setPointerCapture(e.pointerId);select(e);});
    svg.addEventListener("pointermove",e=>{if(svg.hasPointerCapture(e.pointerId)&&e.buttons)select(e);});
    graphs.push({line:svg.querySelector("g"),dot:svg.querySelector("circle"),values:row.querySelectorAll(".metric span"),y});
  }
}
function update(){
  range.value=f;
  $("F").textContent="F"+f;
  $("P").textContent="P"+(f-9)+"  /  "+((f-9)/fps).toFixed(3)+"s";
  $("song").textContent=t("song")+" "+clock(162+f/fps);
  $("play").textContent=t(active?"pause":(opening||f===last)?"start":"play");
  document.querySelectorAll("[data-frame]").forEach(b=>b.setAttribute("aria-current",String(+b.dataset.frame===f)));
  for(const [i,g] of graphs.entries()){
    const curr=data.final[f]?.[i], prev=data.trial[f]?.[i];
    g.line.style.display=curr===undefined?"none":"";
    if(curr!==undefined){
      g.line.setAttribute("transform","translate("+u(f)+",0)");
      g.dot.setAttribute("cy",g.y(curr));
    }
    g.values[0].textContent=fmt(curr);g.values[1].textContent=fmt(prev);
  }
  [$("focus").textContent,$("remark").textContent]=note();
}
function pause(){active=false;video.pause();cancelAnimationFrame(timer);}
function seek(frame, poster=false){
  opening=poster;
  pause();
  f=Math.max(first,Math.min(last,frame));
  if(video.readyState>=1)video.currentTime=(f-first+.18)/fps;
  update();
}
function sync(){
  if(!active)return;
  const frame=Math.min(last,first+Math.floor(video.currentTime*fps+.001));
  if(frame!==f){f=frame;update();}
  timer=requestAnimationFrame(sync);
}
async function toggle(){
  if(active){pause();update();return;}
  if(opening||f===last)seek(first);
  active=true;update();sync();
  try{await video.play();}catch(e){if(e.name!=="AbortError"){pause();$("error").hidden=false;update();}}
}
function changeLanguage(){
  document.documentElement.lang=en?"en":"zh-Hans";
  $("lang").textContent=en?"中文":"English";
  for(const el of document.querySelectorAll("[data-i18n]"))el.textContent=t(el.dataset.i18n);
  for(const id of ["prev","next"])$(id).setAttribute("aria-label",t(id));
  video.setAttribute("aria-label",t("caption"));
  drawCharts();update();
}
$("prev").onclick=()=>seek(f-1);
$("next").onclick=()=>seek(f+1);
$("play").onclick=video.onclick=toggle;
$("speed").onclick=()=>{
  video.playbackRate=video.playbackRate===1 ? .5 : video.playbackRate===.5 ? .25 : 1;
  $("speed").textContent=video.playbackRate+"×";
};
$("lang").onclick=()=>{en=!en;changeLanguage();};
range.oninput=()=>seek(+range.value);
document.querySelectorAll("[data-frame]").forEach(b=>b.onclick=()=>seek(+b.dataset.frame));
window.addEventListener("keydown",e=>{
  if(e.ctrlKey||e.altKey||e.metaKey)return;
  if(["ArrowLeft","ArrowRight"].includes(e.code)){e.preventDefault();seek(f+(e.code==="ArrowRight"?1:-1));}
  if(e.code==="Space"&&e.target.tagName!=="BUTTON"){e.preventDefault();toggle();}
});
video.addEventListener("ended",()=>{pause();f=last;update();});
video.addEventListener("error",()=>{$("error").hidden=false;});
changeLanguage();
if(video.readyState>=1)seek(f,true);else video.addEventListener("loadedmetadata",()=>seek(f,true),{once:true});
