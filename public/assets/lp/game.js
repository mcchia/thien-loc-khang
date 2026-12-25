/* Đếm ngược, tự đổi sang trang Tết, và hai trò chơi: Nhặt sạn (trang chính), Hứng lộc (trang Tết) */
{
const $=i=>document.getElementById(i),all=s=>[...document.querySelectorAll(s)],S=(window.TLK_CONFIG||{}).season||{},q=new URLSearchParams(location.search);
const calm=matchMedia("(prefers-reduced-motion:reduce)").matches,store={get:k=>{try{return +localStorage[k]||0}catch(_){return 0}},set:(k,v)=>{try{localStorage[k]=v}catch(_){}}};
/* ---------- đếm ngược ---------- */
let skew=0,fired=false,dirty=false;const now=()=>Date.now()+skew;
document.addEventListener("input",e=>{if(e.target.closest("#p-home,#p-biz"))dirty=true});
const demo=q.has("dem")?Date.now()+Math.min(600,Math.max(3,+q.get("dem")||10))*1e3:0,goal={start:demo||Date.parse(S.start),eve:Date.parse(S.eve)};
/* đồng hồ máy khách có thể sai: chỉnh theo giờ máy chủ */
if(!demo)fetch(location.pathname,{method:"HEAD",cache:"no-store"}).then(r=>{const d=Date.parse(r.headers.get("date"));if(d&&Math.abs(d-Date.now())>5e3)skew=d-Date.now()}).catch(()=>{});
const two=n=>String(n).padStart(2,"0");
function tick(){const t=now();all("[data-cd]").forEach(c=>{const s=Math.max(0,Math.ceil((goal[c.dataset.cd]-t)/1e3)),v={d:Math.floor(s/86400),h:Math.floor(s/3600)%24,m:Math.floor(s/60)%60,s:s%60};c.querySelectorAll("[data-u]").forEach(b=>{const x=two(v[b.dataset.u]);if(b.textContent!==x)b.textContent=x});
    if(!s){const l=c.previousElementSibling;if(l?.dataset.after){l.textContent=l.dataset.after;c.hidden=true}}});
  if(!window.TLK_IS_TET&&!fired&&t>=goal.start&&t<Date.parse(S.end)&&(demo||q.get("trang")!=="chinh")){fired=true;arrive()}}
if(S.start){tick();setInterval(tick,250);document.addEventListener("visibilitychange",tick)}
/* đúng 0 giờ: pháo hoa rồi sang trang Tết. Khách đang điền đơn thì chỉ báo, không tự chuyển */
function arrive(){const url="tet/";
  if(dirty){const n=document.createElement("div");n.className="note";n.setAttribute("role","status");n.innerHTML='Trang quà Tết vừa mở. Bạn cứ gửi xong đơn, rồi ghé xem.<br><a class="btn" href="'+url+'">Sang trang Tết</a>';document.body.append(n);return}
  const o=document.createElement("div");o.id="show";o.setAttribute("role","status");o.innerHTML="<canvas></canvas><p>Chúc mừng<br>năm mới 2027</p>";document.body.append(o);if(!calm)fireworks(o.firstChild);setTimeout(()=>location.assign(url),calm?1800:5200)}
function fireworks(c){const x=c.getContext("2d"),W=c.width=innerWidth,H=c.height=innerHeight,P=[],col=["#f3d58a","#f8efdc","#e07a4f","#d8a24a","#c9d3a4"];let last=0;
  (function f(t){if(!c.isConnected)return;requestAnimationFrame(f);if(t-last>420){last=t;const X=W*(.12+.76*Math.random()),Y=H*(.1+.42*Math.random()),k=col[Math.random()*col.length|0],n=70,v=2+Math.random()*2.6;for(let i=0;i<n;i++){const a=i/n*6.283,s=v*(.55+.45*Math.random());P.push({x:X,y:Y,u:Math.cos(a)*s,w:Math.sin(a)*s,l:1,k})}}
    x.globalCompositeOperation="destination-out";x.fillStyle="rgba(0,0,0,.14)";x.fillRect(0,0,W,H);x.globalCompositeOperation="lighter";
    for(let i=P.length;i--;){const p=P[i];p.x+=p.u;p.y+=p.w;p.w+=.028;p.u*=.988;p.w*=.988;p.l-=.0115;if(p.l<=0){P.splice(i,1);continue}x.globalAlpha=p.l;x.fillStyle=p.k;x.beginPath();x.arc(p.x,p.y,1.7,0,7);x.fill()}x.globalAlpha=1})(0)}
/* ---------- chia sẻ ---------- */
async function share(text,hash,btn,file){const url=location.origin+location.pathname+hash,old=btn.textContent;
  try{if(file&&navigator.canShare?.({files:[file]})){await navigator.share({files:[file],text});return}if(navigator.share){await navigator.share({text,url});return}await navigator.clipboard.writeText(text+" "+url);btn.textContent="Đã sao chép đường dẫn"}catch(e){if(e.name==="AbortError")return;btn.textContent="Chưa chia sẻ được"}setTimeout(()=>btn.textContent=old,2200)}
all("[data-share]").forEach(b=>b.addEventListener("click",()=>share(b.dataset.share,"#nhat-san",b)));
/* ---------- Nhặt sạn ---------- */
if($("tray")){const T=$("tray"),hud=T.querySelector(".hud"),end=$("ns-end"),LEN=20;let n=0,t0=0,raf=0,left=0;
  const spawn=()=>{left=7;const spots=[];for(let i=0;i<7;i++){let x,y,k=0;do{x=8+84*Math.random();y=16+76*Math.random()}while(spots.some(s=>Math.hypot(s[0]-x,(s[1]-y)*.8)<15)&&++k<40);spots.push([x,y]);
      const b=document.createElement("button"),kind=Math.random()*4|0;b.type="button";b.className="bit";b.setAttribute("aria-label",kind<2?"Hạt thóc":"Viên sạn");b.style.cssText=`left:${x}%;top:${y}%;rotate:${Math.random()*360|0}deg;background-position:${kind*33.333}% 0`;
      const hit=e=>{e.preventDefault();if(b.classList.contains("ok"))return;b.classList.add("ok");$("ns-score").textContent=++n;const p=document.createElement("span");p.className="plus";p.textContent="+1";p.style.cssText=`left:${x}%;top:${y}%`;T.append(p);setTimeout(()=>{p.remove();b.remove()},600);if(!--left)spawn()};
      b.addEventListener("pointerdown",hit);b.addEventListener("click",hit);T.append(b)}};
  const loop=()=>{const r=1-(performance.now()-t0)/1e3/LEN;$("ns-time").style.transform=`scaleX(${Math.max(0,r)})`;if(r>0)raf=requestAnimationFrame(loop);else stop()};
  const start=()=>{n=0;$("ns-score").textContent=0;$("ns-start").hidden=true;end.hidden=true;hud.hidden=false;T.querySelectorAll(".bit").forEach(b=>b.remove());spawn();t0=performance.now();cancelAnimationFrame(raf);loop()};
  const stop=()=>{T.querySelectorAll(".bit").forEach(b=>b.remove());hud.hidden=true;const best=store.get("ns");if(n>best)store.set("ns",n);end.querySelector(".big b").textContent=n;
    $("ns-say").textContent=(n<14?"Nhặt gạo mới thấy ngày trước bà và mẹ đã kiên nhẫn biết bao.":n<26?"Đôi tay vẫn còn nhớ một công việc quen thuộc của những ngày thơ bé.":"Có lẽ ngày nhỏ, bạn từng là người phụ bếp rất được bà và mẹ tin tưởng.")+(best&&n<=best?` Kỷ lục của bạn là ${best} hạt.`:"");end.hidden=false;end.focus({preventScroll:true});window.gtag?.("event","game_end",{game:"nhat_san",score:n})};
  $("ns-start").firstChild.addEventListener("click",start);end.querySelector("[data-again]").addEventListener("click",start)}
/* ---------- Hứng lộc ---------- */
if($("loc")){const T=$("loc"),c=$("hl"),x=c.getContext("2d"),end=$("hl-end"),hud=T.querySelector(".hud"),LEN=25,base="../assets/lp/img/",img=n=>{const i=new Image();i.src=base+n+".webp";return i},bag=img("tui"),wall=img("tuong-b"),scene=img("canh"),ear=img("bong-lua");
  const idle=()=>[[150,150,.3,0],[330,260,-.25,1],[560,130,.18,0],[770,240,-.3,0]].map(a=>({x:a[0],y:a[1]*H/640,s:1,a:a[2],g:a[3]}));
  let W=900,H=640,px=450,E=[],n=0,t0=0,raf=0,on=false,prev=0,nextAt=0,keys=0,pop=[];
  const fit=()=>{const r=T.getBoundingClientRect();if(T.classList.contains("done")||!r.width)return;W=900;H=Math.round(900*r.height/r.width);c.width=W;c.height=H;px=Math.min(W-60,Math.max(60,px));if(!on){E=idle();draw()}};
  const env=(X,Y,s,a,gold)=>{x.save();x.translate(X,Y);x.rotate(a);x.scale(s,s);x.shadowColor="rgba(60,20,16,.3)";x.shadowBlur=12;x.shadowOffsetY=6;x.fillStyle=gold?"#d3a344":"#a3262a";x.beginPath();x.roundRect(-27,-42,54,84,5);x.fill();x.shadowColor="transparent";x.fillStyle=gold?"#e4bc66":"#b93436";x.beginPath();x.moveTo(-27,-42);x.lineTo(27,-42);x.lineTo(27,-24);x.quadraticCurveTo(0,-4,-27,-24);x.fill();x.strokeStyle=x.fillStyle=gold?"#7d2326":"#ecc978";x.lineWidth=2;x.beginPath();x.arc(0,12,13,0,7);x.stroke();for(let i=-1;i<2;i++){x.save();x.translate(0,19);x.rotate(i*.62);x.beginPath();x.ellipse(0,-9,2.3,6,0,0,7);x.fill();x.restore()}x.restore()};
  const floor=()=>H-H*.11,bh=()=>Math.min(250,H*.34);
  function draw(){x.clearRect(0,0,W,H);if(wall.complete&&wall.naturalWidth){const s=Math.max(W/wall.naturalWidth,H/wall.naturalHeight);x.drawImage(wall,0,0,wall.naturalWidth*s,wall.naturalHeight*s)}
    const F=floor();if(scene.complete&&scene.naturalWidth)x.drawImage(scene,200,985,280,165,-10,F-14,W/2+20,H-F+40),x.save(),x.translate(W,0),x.scale(-1,1),x.drawImage(scene,200,985,280,165,-10,F-14,W/2+20,H-F+40),x.restore();
    E.forEach(e=>env(e.x,e.y,e.s,e.a,e.g));const h=bh(),w=h*.56;x.fillStyle="rgba(50,24,16,.28)";x.beginPath();x.ellipse(px+8,F+2,w*.55,9,0,0,7);x.fill();if(bag.complete&&bag.naturalWidth)x.drawImage(bag,px-w/2,F-h+4,w,h);
    x.font="600 30px Manrope, sans-serif";x.textAlign="center";pop.forEach(p=>{x.globalAlpha=p.l;x.fillStyle="#5b1a1c";x.fillText("+"+p.v,p.x,p.y-(1-p.l)*50)});x.globalAlpha=1}
  const loop=t=>{if(!on)return;const dt=Math.min(.05,(t-prev)/1e3);prev=t;const el=(t-t0)/1e3,r=1-el/LEN;$("hl-time").style.transform=`scaleX(${Math.max(0,r)})`;if(r<=0)return finish(true);
    if(keys)px=Math.min(W-60,Math.max(60,px+keys*820*dt));
    if(t>nextAt){nextAt=t+Math.max(300,680-el*15);E.push({x:60+Math.random()*(W-120),y:-60,v:(H/640)*(210+el*9+Math.random()*90),s:.95+Math.random()*.2,a:Math.random()*.8-.4,r:Math.random()*1.6-.8,g:Math.random()<.16})}
    const top=floor()-bh(),w=bh()*.56;for(let i=E.length;i--;){const e=E[i];e.y+=e.v*dt;e.a+=e.r*dt;if(e.y>top-6&&e.y<top+70&&Math.abs(e.x-px)<w/2+26){const v=e.g?3:1;n+=v;$("hl-score").textContent=n;pop.push({x:e.x,y:top-26,l:1,v});E.splice(i,1)}else if(e.y>H+60)E.splice(i,1)}
    pop=pop.filter(p=>(p.l-=dt*1.6)>0);draw();raf=requestAnimationFrame(loop)};
  const start=()=>{T.classList.remove("done");T.classList.add("on");end.hidden=true;$("hl-start").hidden=true;hud.hidden=false;E=[];pop=[];n=0;$("hl-score").textContent=0;on=true;fit();t0=prev=performance.now();nextAt=0;raf=requestAnimationFrame(loop)};
  const finish=played=>{on=false;cancelAnimationFrame(raf);T.classList.remove("on");T.classList.add("done");hud.hidden=true;$("hl-start").hidden=true;$("hl-say").textContent=played?`Bạn hứng được ${n} lộc. Lời chúc đã sẵn sàng, gửi đến người bạn thương nhé.`:"Viết tên người nhận, rồi gửi thiệp đi nhé.";wish=Math.random()*L.length|0;end.hidden=false;end.focus({preventScroll:true});paint();if(played)window.gtag?.("event","game_end",{game:"hung_loc",score:n})};
  const move=e=>{if(!on)return;const r=c.getBoundingClientRect();px=Math.min(W-60,Math.max(60,(e.clientX-r.left)/r.width*W))};
  T.addEventListener("pointermove",move);T.addEventListener("pointerdown",move);
  addEventListener("keydown",e=>{if(on&&(e.key==="ArrowLeft"||e.key==="ArrowRight")){keys=e.key==="ArrowLeft"?-1:1;e.preventDefault()}});addEventListener("keyup",e=>{if(e.key.startsWith("Arrow"))keys=0});addEventListener("blur",()=>keys=0);
  $("loc").querySelector("[data-play]").addEventListener("click",start);$("loc").querySelector("[data-card]").addEventListener("click",()=>finish(false));end.querySelector("[data-again]").addEventListener("click",start);
  addEventListener("resize",fit);[bag,wall,scene].forEach(i=>i.addEventListener("load",()=>{if(!on)draw()}));fit();
  /* thiệp */
  const L=["Mong năm mới, căn bếp luôn ấm, nồi cơm luôn đầy và cả nhà có nhiều dịp quây quần.","Chúc những ngày đầu xuân có cơm ngon, có người thương và có những câu chuyện kể mãi không hết.","Mong dù đi xa đến đâu, năm nay vẫn có nhiều ngày trở về ăn cơm cùng gia đình.","Chúc một năm mới đủ đầy, với những bữa cơm giản dị bên những người thân yêu.","Mong gian bếp năm nay luôn thơm mùi cơm mới và rộn ràng tiếng nói cười của cả nhà.","Chúc năm mới có thêm nhiều buổi chiều thong thả trở về, khi cơm nhà vừa chín tới.","Mong những người thương yêu luôn có dịp ngồi chung một mâm cơm, kể nhau nghe chuyện thường ngày.","Chúc mỗi ngày trong năm mới đều có một bữa cơm ngon và một nơi để trở về.","Mong Tết này và những mùa Tết sau, mâm cơm nhà vẫn có đủ những chỗ ngồi thân quen.","Chúc một năm sung túc, đủ thời gian dành cho gia đình và đủ những phút giây sum họp.","Mong năm mới, câu hỏi “Con ăn cơm chưa?” vẫn là lời thương quen thuộc từ người ở nhà.","Chúc những người xa quê sớm có dịp trở về, thưởng thức bữa cơm do người thân chuẩn bị."];
  let wish=0;const k=$("thiep"),g=k.getContext("2d");
  async function paint(){try{await Promise.all([document.fonts.load("500 60px Cormorant","Tết ơ"),document.fonts.load("italic 400 60px Cormorant","Tết ơ"),document.fonts.load("500 30px Manrope","Tết ơ")]);await Promise.all([wall,scene,ear].map(i=>i.decode()))}catch(_){}
    g.drawImage(wall,0,0,wall.naturalWidth,wall.naturalHeight,-420,0,2621,1350);g.drawImage(ear,600,640,560,403);g.fillStyle="#5b1a1c";g.beginPath();g.arc(540,-210,1010,0,7);g.fill();g.drawImage(scene,-95,558,1240,792);
    g.textAlign="center";g.fillStyle="#f8efdc";let y=130;g.font="500 34px Manrope";const to=$("to").value.trim(),fr=$("from").value.trim();if(to){g.fillText("Gửi "+to,540,y)}y+=88;g.font="500 92px Cormorant";g.fillText("Chúc mừng năm mới",540,y);y+=92;
    g.font="italic 400 56px Cormorant";const wrap=m=>{const o=[];let l="";for(const w of L[wish].split(" ")){if(l&&g.measureText(l+" "+w).width>m){o.push(l);l=w}else l=l?l+" "+w:w}o.push(l);return o};let m=800,o=wrap(m);while(m>420){const k2=wrap(m-20);if(k2.length>o.length)break;o=k2;m-=20}o.forEach(l=>{g.fillText(l,540,y);y+=64});
    if(fr){g.font="500 32px Manrope";g.fillText(fr,540,y+20)}
    g.textAlign="left";g.fillStyle="#5b1a1c";g.font="500 38px Cormorant";g.fillText("Tết Đinh Mùi",54,890);g.font="500 25px Manrope";g.fillText("Gạo ST25 Lộc Khang",54,930)}
  $("to").addEventListener("input",paint);$("from").addEventListener("input",paint);$("other").addEventListener("click",()=>{wish=(wish+1)%L.length;paint()});
  $("save").addEventListener("click",()=>k.toBlob(async b=>{const f=new File([b],"thiep-tet-loc-khang.png",{type:"image/png"});if(matchMedia("(pointer:coarse)").matches&&navigator.canShare?.({files:[f]})){try{await navigator.share({files:[f]});return}catch(e){if(e.name==="AbortError")return}}const a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=f.name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),4e3);window.gtag?.("event","card_saved")}));
}
/* mảng cong của hero trên điện thoại ôm vừa phần chữ */
const cp=document.querySelector(".hero .copy"),arc=document.querySelector(".hero .arc"),bend=()=>arc.style.setProperty("--arc",cp.offsetHeight+cp.offsetTop+64+"px");bend();addEventListener("resize",bend);document.fonts?.ready.then(bend);
}
