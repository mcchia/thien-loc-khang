/* Thiên Lộc Khang: dùng chung cho trang chính và trang Tết. Liên hệ, giá, nơi nhận đơn lấy từ assets/js/config.js */
{
const C=window.TLK_CONFIG||{},S=C.shop||{},ct=C.contact||{},$=i=>document.getElementById(i),all=s=>[...document.querySelectorAll(s)];
const email=ct.email||"linhnhk514@gmail.com",zalo=(ct.zalo||"0862598768").replace(/\D/g,""),smooth=matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth";
if(C.allowIndexing)document.querySelector("meta[name=robots]")?.remove();
const qs=new URLSearchParams(location.search);
let ref="";try{ref=document.referrer&&new URL(document.referrer).host!==location.host?new URL(document.referrer).hostname:""}catch(_){}
const source=[qs.get("utm_source"),qs.get("utm_campaign")].filter(Boolean).join(" / ")||ref||"direct";
/* đầu trang */
const hd=document.querySelector(".hd"),onS=()=>hd.classList.toggle("on",scrollY>40);addEventListener("scroll",onS,{passive:true});onS();
/* hai thẻ Gia đình, Doanh nghiệp */
const P={home:$("p-home"),biz:$("p-biz")},sent=$("sent");let cur="home";
function tab(k){cur=k;sent.hidden=true;for(const n in P){P[n].hidden=n!==k;const t=$("t-"+n);t.setAttribute("aria-selected",n===k);t.tabIndex=n===k?0:-1}}
const need=v=>{if(v&&P.biz.need.querySelector(`[value="${v}"]`))P.biz.need.value=v};
all("[data-tab]").forEach(b=>b.addEventListener("click",e=>{tab(b.dataset.tab);need(b.dataset.need);
  if(b.tagName==="A"){e.preventDefault();const el=innerWidth>820?$("order"):$("card");el.scrollIntoView({behavior:smooth,block:"start"});history.replaceState(null,"",b.dataset.tab==="biz"?"#doanh-nghiep":"#gia-dinh")}}));
document.querySelector(".tabs").addEventListener("keydown",e=>{if(e.key==="ArrowLeft"||e.key==="ArrowRight"){tab(cur==="home"?"biz":"home");$("t-"+cur).focus()}});
const enq={quotation:"quotation",samples:"samples"}[qs.get("enquiry")];
const byHash=()=>{const h=location.hash,b=h==="#doanh-nghiep"||h==="#contact"||enq;if(b||h==="#gia-dinh"){tab(b?"biz":"home");need(enq);const go=()=>$("card").scrollIntoView({behavior:"instant",block:"start"});setTimeout(go,60);if(document.readyState!=="complete")addEventListener("load",()=>setTimeout(go,80),{once:true})}else tab(cur)};
byHash();addEventListener("hashchange",byHash);
/* chọn số túi */
const items=S.products||[{weightKg:1},{weightKg:5}],list=[...items].sort((a,b)=>b.weightKg-a.weightKg),qty={1:0,5:1};
const vn=n=>n.toLocaleString("vi-VN"),money=n=>vn(n)+"₫",priced=p=>p.price>0;
const sub=()=>{const c=list.filter(p=>qty[p.weightKg]);return c.length&&c.every(priced)?c.reduce((s,p)=>s+p.price*qty[p.weightKg],0):null};
const said=()=>list.filter(p=>qty[p.weightKg]).map(p=>`${qty[p.weightKg]} túi ${p.weightKg} kg`).join(", ");
const box=$("bags-home");
box.innerHTML=list.map(p=>`<div><span><b>Túi ${p.weightKg} kg</b><small>${priced(p)?money(p.price):"Giá báo khi gọi"}</small></span><span class="step" data-k="${p.weightKg}"><button type="button" data-d="-1" aria-label="Bớt một túi ${p.weightKg} kg">−</button><output aria-live="polite"></output><button type="button" data-d="1" aria-label="Thêm một túi ${p.weightKg} kg">+</button></span></div>`).join("");
function draw(){box.querySelectorAll(".step").forEach(s=>{const k=s.dataset.k,m=(list.find(p=>p.weightKg==k)||{}).maxQty||50;s.querySelector("output").textContent=qty[k];s.firstChild.disabled=!qty[k];s.lastChild.disabled=qty[k]>=m});
  const t=sub();$("sum").innerHTML=said()?`<b>${said()}</b>${t?"Tạm tính "+money(t)+". Phí giao":"Giá gạo và phí giao"} được báo khi gọi xác nhận, trước khi gửi hàng.`:"Bạn chưa chọn túi nào."}
box.addEventListener("click",e=>{const b=e.target.closest("[data-d]");if(!b)return;const k=b.parentNode.dataset.k;qty[k]=Math.max(0,qty[k]+ +b.dataset.d);draw()});draw();
/* gửi */
function check(f){const m=f.querySelector(".msg");let bad=null;
  f.querySelectorAll("[required]").forEach(x=>{const no=!x.value.trim();x.classList.toggle("bad",no);if(no&&!bad)bad=x});m.textContent=bad?"Vui lòng điền các ô được đánh dấu đỏ.":"";
  if(!bad&&!/^(\+?84|0)\d{9}$/.test(f.phone.value.replace(/[\s.\-()]/g,""))){bad=f.phone;bad.classList.add("bad");m.textContent="Số điện thoại chưa đúng, ví dụ 0912 345 678."}
  if(bad)bad.focus();return !bad}
function done(ok,title,text,okMsg){
  sent.querySelector("h3").textContent=ok?"Đã nhận thông tin":"Còn một bước nữa";
  $("sent-p").textContent=ok?okMsg:"Nội dung chưa được gửi đi. Bạn chọn Zalo hoặc email để gửi cho Lộc Khang.";
  $("sent-t").textContent=text;$("sent-b").hidden=ok;$("back").hidden=ok;$("copied").textContent="";$("sent-qr").hidden=true;
  $("to-mail").href="mailto:"+email+"?subject="+encodeURIComponent(title)+"&body="+encodeURIComponent(text);$("to-zalo").href="https://zalo.me/"+zalo;
  $("to-zalo").onclick=()=>{const c=$("copied");navigator.clipboard?.writeText(text).then(()=>{c.textContent="Đã sao chép nội dung. Bạn dán vào khung chat Zalo rồi bấm gửi."},()=>{c.textContent="Chưa sao chép được. Bạn giữ và chọn nội dung phía trên để chép."})};
  P[cur].hidden=true;sent.hidden=false;sent.focus({preventScroll:true});$("card").scrollIntoView({behavior:smooth,block:"start"})}
$("back").addEventListener("click",()=>tab(cur));
async function post(url,opt,f){const b=f.querySelector("[type=submit]"),m=f.querySelector(".msg");b.disabled=true;m.textContent="Đang gửi…";try{const r=await fetch(url,{method:"POST",...opt});return opt.headers?r.ok:(await r.json()).ok===true}catch(_){return false}finally{b.disabled=false;m.textContent=""}}
P.home.addEventListener("submit",async e=>{e.preventDefault();const f=P.home;if(f.website.value)return;
  if(!said()){f.querySelector(".msg").textContent="Bạn chưa chọn túi gạo nào.";box.scrollIntoView({behavior:smooth,block:"center"});return}
  if(!check(f))return;
  const d=new Date(),z=n=>String(n).padStart(2,"0"),code=`TLK${String(d.getFullYear()).slice(2)}${z(d.getMonth()+1)}${z(d.getDate())}-${Math.random().toString(36).slice(2,6).toUpperCase()}`,v=n=>f[n].value.trim(),t=sub(),bank=f.payment.value==="bank";
  const o={code,name:v("name"),phone:v("phone").replace(/[\s.\-()]/g,""),address:v("address"),note:v("note"),qty1:qty[1],qty5:qty[5],subtotal:t,payment:f.payment.value,source,lang:"vi",website:""};
  const text=[`${f.dataset.title} ${code}`,"Gạo: "+said(),t?"Tạm tính: "+money(t):"","Khách: "+o.name+", "+o.phone,"Địa chỉ: "+o.address,"Thanh toán: "+(bank?"Chuyển khoản":"Trả khi nhận hàng"),o.note?"Ghi chú: "+o.note:""].filter(Boolean).join("\n");
  /* text/plain để Google Apps Script không bị chặn CORS */
  const ok=S.orderEndpoint?await post(S.orderEndpoint,{body:JSON.stringify(o)},f):false;
  done(ok,"Đơn hàng "+code,text,"Lộc Khang sẽ gọi cho bạn để xác nhận đơn và phí giao trước khi gửi hàng.");
  const k=S.bank||{};if(ok&&bank&&S.showQr&&k.bankId&&k.accountNumber){const i=$("sent-qr");i.src=`https://img.vietqr.io/image/${encodeURIComponent(k.bankId)}-${encodeURIComponent(k.accountNumber)}-compact2.png?addInfo=${code}&accountName=${encodeURIComponent(k.accountName||"")}${t?"&amount="+t:""}`;i.hidden=false}
  if(ok)window.gtag?.("event","purchase",{transaction_id:code})});
P.biz.addEventListener("submit",async e=>{e.preventDefault();const f=P.biz;if(f.website.value||!check(f))return;
  const rows=[...f.elements].filter(x=>x.dataset.l&&x.value.trim()).map(x=>x.dataset.l+": "+(x.tagName==="SELECT"?x.selectedOptions[0].text:x.type==="date"?x.value.split("-").reverse().join("/"):x.value.trim())),text=[f.dataset.title,...rows].join("\n"),url=(C.form||{}).endpoint;
  const ok=url?await post(url,{headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({_subject:f.dataset.title,noi_dung:text,trang:location.pathname,nguon:source})},f):false;
  done(ok,f.dataset.title,text,"Lộc Khang sẽ liên hệ theo số bạn để lại.");if(ok)window.gtag?.("event","generate_lead")});
/* giấy tờ: data-doc có thể gồm nhiều trang, cách nhau bằng dấu cách */
const d=$("view");
all("[data-doc]").forEach(b=>b.addEventListener("click",()=>{d.querySelectorAll("img").forEach(x=>x.remove());b.dataset.doc.split(" ").forEach((u,i)=>{const im=new Image();im.src=u;im.alt=b.dataset.t+", trang "+(i+1);d.append(im)});d.querySelector("p").textContent=b.dataset.t;d.showModal();d.scrollTop=0}));
d.addEventListener("click",e=>{if(e.target===d||e.target.closest("button"))d.close()});
/* thanh nút trên điện thoại: hiện sau hero, ẩn trong khu đặt hàng */
const bar=document.querySelector(".bar"),see={hero:true,order:false};
const io=new IntersectionObserver(es=>{es.forEach(e=>{see[e.target.id==="order"?"order":"hero"]=e.isIntersecting});bar.classList.toggle("on",!see.hero&&!see.order)});io.observe(document.querySelector(".hero"));io.observe($("order"));
/* trang Tết */
if($("calc")){
  const day=x=>Date.parse(x+"T00:00:00+07:00"),now=Date.now();
  all("[data-from]").forEach(li=>{const a=day(li.dataset.from),z=day(li.dataset.to)+864e5;if(now>=a&&now<z)li.classList.add("now");else if(now>=z)li.classList.add("past")});
  const c=$("calc"),run=()=>{const p=Math.min(1e5,Math.max(0,Math.floor(+c.people.value||0))),b=+c.per.value,k=+c.size.value,n=p*b;
    $("bags").innerHTML=vn(n)+"<small>túi</small>";$("bags").style.fontSize=n>9999?"clamp(64px,8.5vw,124px)":n>999?"clamp(84px,11vw,160px)":"";$("kg").textContent=`${vn(p)} người, mỗi người ${b} túi ${k} kg. Tổng cộng ${vn(n*k)} kg gạo.`;return{p,b,k}};
  c.addEventListener("input",run);c.addEventListener("submit",e=>e.preventDefault());run();
  $("use").addEventListener("click",()=>{const r=run();P.biz.qty.value=`${vn(r.p*r.b)} túi ${r.k} kg (${vn(r.p)} người, mỗi người ${r.b} túi)`});
}
}
