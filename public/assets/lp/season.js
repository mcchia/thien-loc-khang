/* Đổi trang theo mùa, chạy trước khi trang hiện ra. Mốc giờ lấy từ TLK_CONFIG.season (giờ Việt Nam). */
(()=>{const s=(window.TLK_CONFIG||{}).season;if(!s)return;const q=new URLSearchParams(location.search),n=Date.now(),tet=/\/tet\//.test(location.pathname);
window.TLK_IS_TET=tet;if(q.get("trang")==="chinh"||q.has("dem"))return;
if(!tet&&n>=Date.parse(s.start)&&n<Date.parse(s.end))location.replace("tet/"+location.search+location.hash);
if(tet&&n>=Date.parse(s.end))location.replace("../"+location.search+location.hash)})();
