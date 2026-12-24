/* Thiên Lộc Khang: dùng chung cho trang chính và trang Tết. Thông tin liên hệ và form.endpoint lấy từ assets/js/config.js */
{
const C=window.TLK_CONFIG||{},ct=C.contact||{},$=i=>document.getElementById(i),all=s=>[...document.querySelectorAll(s)];
const email=ct.email||"linhnhk514@gmail.com",zalo=(ct.zalo||"0862598768").replace(/\D/g,""),endpoint=(C.form||{}).endpoint||"";
if(C.allowIndexing){const r=document.querySelector('meta[name=robots]');if(r)r.remove()}
/* nút chọn sẵn loại nhu cầu */
all("[data-need]").forEach(a=>a.addEventListener("click",()=>{$("need").value=a.dataset.need;if(a.dataset.pack)$("pack").value=a.dataset.pack}));
const q=new URLSearchParams(location.search).get("enquiry");
if(q&&{quotation:1,samples:1}[q]&&$("need").querySelector(`[value="${q}"]`))$("need").value=q;
/* giấy tờ: ưu tiên bản gốc nét hơn trên máy chủ, nếu không có thì dùng bản kèm trang */
const d=$("view");
all("[data-doc]").forEach(b=>b.addEventListener("click",()=>{const im=d.querySelector("img");im.onerror=()=>{im.onerror=null;im.src=b.querySelector("img").src};im.src=b.dataset.doc;im.alt=b.innerText;d.querySelector("p").textContent=b.innerText;d.showModal()}));
d.addEventListener("click",e=>{if(e.target===d||e.target.closest("button"))d.close()});
/* form */
const f=$("ask"),m=$("msg"),s=$("sent");
f.addEventListener("submit",async e=>{
  e.preventDefault();if(f.website.value)return;
  let bad=null;
  f.querySelectorAll("[required]").forEach(x=>{const no=x.type==="checkbox"?!x.checked:!x.value.trim();x.classList.toggle("bad",no);if(no&&!bad)bad=x});
  if(!bad&&!/^(\+?84|0)\d{9}$/.test(f.phone.value.replace(/[\s.\-()]/g,""))){f.phone.classList.add("bad");bad=f.phone;m.textContent="Số điện thoại chưa đúng, ví dụ 0912 345 678."}
  else m.textContent=bad?"Vui lòng điền các ô có dấu * và đánh dấu đồng ý.":"";
  if(bad){bad.focus();return}
  const rows=[...f.elements].filter(x=>x.dataset.l&&x.value.trim()).map(x=>x.dataset.l+": "+(x.tagName==="SELECT"?x.selectedOptions[0].text:x.value.trim()));
  const text=[f.dataset.title,...rows].join("\n");
  let ok=false;
  if(endpoint){m.textContent="Đang gửi…";try{const r=await fetch(endpoint,{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({_subject:f.dataset.title,noi_dung:text,trang:location.pathname})});ok=r.ok}catch(_){}m.textContent=""}
  s.querySelector("h3").textContent=ok?"Đã nhận yêu cầu":"Còn một bước nữa";
  $("sent-p").textContent=ok?"Thiên Lộc Khang sẽ gọi lại theo số bạn để lại.":"Trang chưa tự gửi yêu cầu này. Bạn chọn Zalo hoặc email để gửi nội dung dưới đây.";
  $("sent-t").textContent=text;$("sent-b").hidden=ok;
  $("to-mail").href="mailto:"+email+"?subject="+encodeURIComponent(f.dataset.title)+"&body="+encodeURIComponent(text);
  $("to-zalo").href="https://zalo.me/"+zalo;
  $("to-zalo").onclick=()=>{navigator.clipboard?.writeText(text).then(()=>{$("copied").textContent="Đã sao chép nội dung. Bạn dán vào khung chat Zalo rồi bấm gửi."},()=>{$("copied").textContent="Chưa sao chép được. Bạn giữ và chọn nội dung phía trên để chép."})};
  f.hidden=true;s.hidden=false;s.focus();
});
$("back").addEventListener("click",()=>{s.hidden=true;f.hidden=false});
/* thanh nút trên điện thoại: hiện sau hero, ẩn khi tới form */
const bar=document.querySelector(".bar"),see={hero:true,form:false};
new IntersectionObserver(es=>{es.forEach(e=>{see[e.target.id==="form"?"form":"hero"]=e.isIntersecting});bar.classList.toggle("on",!see.hero&&!see.form)}).observe(document.querySelector(".hero"));
const io=new IntersectionObserver(es=>{see.form=es[0].isIntersecting;bar.classList.toggle("on",!see.hero&&!see.form)});io.observe($("form"));
/* trang Tết */
if($("left")){
  const day=x=>Date.parse(x+"T00:00:00+07:00"),now=Date.now(),n=Math.ceil((day("2027-02-06")-now)/864e5);
  $("left").textContent=n>0?`Còn ${n} ngày nữa là Tết`:"Chúc mừng năm mới Đinh Mùi";
  all("[data-from]").forEach(li=>{const a=day(li.dataset.from),z=day(li.dataset.to)+864e5;if(now>=a&&now<z)li.classList.add("now");else if(now>=z)li.classList.add("past")});
  const c=$("calc"),fmt=x=>x.toLocaleString("vi-VN");
  const run=()=>{const p=Math.min(1e5,Math.max(0,Math.floor(+c.people.value||0))),b=+c.per.value,k=+c.size.value;$("bags").textContent=fmt(p*b)+" túi";$("kg").textContent=`${fmt(p)} người × ${b} túi ${k} kg = ${fmt(p*b*k)} kg gạo`;return{p,b,k}};
  c.addEventListener("input",run);c.addEventListener("submit",e=>e.preventDefault());run();
  $("use").addEventListener("click",()=>{const r=run();$("need").value="staff";$("pack").value=r.k+"kg";f.qty.value=`${fmt(r.p*r.b)} túi ${r.k} kg (${fmt(r.p)} người, mỗi người ${r.b} túi)`});
}
}
