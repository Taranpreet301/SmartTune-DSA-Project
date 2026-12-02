const API = {
 async request(url, options={}) {
  const response = await fetch(url, options);
  const data = await response.json().catch(()=>({}));
  if (!response.ok) throw new Error(data.error || `Request failed (${response.status})`);
  return data;
 },
 get(url){return this.request(url)},
 post(url,data){return this.request(url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)})},
 patch(url,data){return this.request(url,{method:"PATCH",headers:{"Content-Type":"application/json"},body:JSON.stringify(data)})},
 delete(url){return this.request(url,{method:"DELETE"})}
};
function showToast(message){const el=document.getElementById("toast");if(!el)return;el.textContent=message;el.classList.add("show");clearTimeout(window.toastTimer);window.toastTimer=setTimeout(()=>el.classList.remove("show"),2800)}
function escapeHtml(value){return String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function coverMarkup(song, cls="cover-art"){return song.cover_file?`<div class="${cls}"><img src="/api/songs/${song.id}/cover" alt=""></div>`:`<div class="${cls}">♫</div>`}
