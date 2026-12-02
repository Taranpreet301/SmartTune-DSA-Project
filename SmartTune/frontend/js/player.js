(() => {
 const audio=document.getElementById("audio"); if(!audio)return;
 let songs=[], index=-1, shuffle=false, repeat=0, order=[];
 const $=id=>document.getElementById(id);
 const fmt=n=>{if(!Number.isFinite(n))return "0:00";return `${Math.floor(n/60)}:${String(Math.floor(n%60)).padStart(2,"0")}`};
 function setSongs(list, startId=null){songs=list||[];order=songs.map((_,i)=>i);if(startId!==null)index=songs.findIndex(s=>s.id===Number(startId));if(index<0)index=-1;}
 function renderMeta(){const s=songs[index];if(!s)return;$("playerTitle").textContent=s.title;$("playerArtist").textContent=s.artist;const cover=$("playerCover");cover.innerHTML=s.cover_file?`<img src="/api/songs/${s.id}/cover" alt="">`:"♫";}
 async function playAt(i, autoplay=true){if(!songs.length)return showToast("Your library has no songs yet.");index=(i+songs.length)%songs.length;const s=songs[index];renderMeta();if(!s.audio_file){audio.removeAttribute("src");audio.load();$("playBtn").textContent="▶";showToast(`“${s.title}” has no audio. Upload an audio file to play it.`);return;}audio.src=`/api/songs/${s.id}/audio`;try{if(autoplay)await audio.play();$("playBtn").textContent=audio.paused?"▶":"Ⅱ";await API.post("/api/playback/history",{song_id:s.id}).catch(()=>{});}catch(e){showToast("Playback could not start. Check the audio format.");}$("totalTime").textContent=fmt(audio.duration||s.duration||0);}
 function next(){if(!songs.length)return;if(repeat===1){audio.currentTime=0;audio.play().catch(()=>{});return;}if(shuffle){const candidates=order.filter(i=>i!==index);playAt(candidates[Math.floor(Math.random()*candidates.length)]??index);return;}if(index<songs.length-1)playAt(index+1);else if(repeat===2)playAt(0);else{$("playBtn").textContent="▶";}}
 function previous(){if(audio.currentTime>3){audio.currentTime=0;return;}if(index>0)playAt(index-1);else if(repeat===2)playAt(songs.length-1);}
 $("playBtn").addEventListener("click",()=>{if(audio.paused){if(!audio.src){if(index<0&&songs.length)playAt(0);else if(index>=0)playAt(index);}else audio.play().then(()=>$("playBtn").textContent="Ⅱ").catch(()=>showToast("Unable to play this audio."));}else{audio.pause();$("playBtn").textContent="▶";}});
 $("nextBtn").addEventListener("click",next);$("prevBtn").addEventListener("click",previous);
 $("shuffleBtn").addEventListener("click",()=>{shuffle=!shuffle;$("shuffleBtn").classList.toggle("active",shuffle);showToast(shuffle?"Shuffle on":"Shuffle off")});
 $("repeatBtn").addEventListener("click",()=>{repeat=(repeat+1)%3;$("repeatBtn").classList.toggle("active",repeat!==0);$("repeatBtn").title=["Repeat off","Repeat one","Repeat all"][repeat];$("repeatBtn").textContent=repeat===1?"↻¹":"↻";showToast($("repeatBtn").title)});
 $("muteBtn").addEventListener("click",()=>{audio.muted=!audio.muted;$("muteBtn").textContent=audio.muted?"◖×":"◖))";});
 $("volume").addEventListener("input",e=>{audio.volume=Number(e.target.value);audio.muted=false;});
 $("progress").addEventListener("input",e=>{if(Number.isFinite(audio.duration))audio.currentTime=audio.duration*Number(e.target.value)/100});
 audio.addEventListener("timeupdate",()=>{if(Number.isFinite(audio.duration))$("progress").value=audio.currentTime/audio.duration*100;$("currentTime").textContent=fmt(audio.currentTime);});
 audio.addEventListener("loadedmetadata",()=>{$("totalTime").textContent=fmt(audio.duration)});
 audio.addEventListener("ended",next);audio.addEventListener("play",()=>$("playBtn").textContent="Ⅱ");audio.addEventListener("pause",()=>$("playBtn").textContent="▶");
 window.SmartPlayer={setSongs,playAt,playList(list,startId){setSongs(list,startId);const i=startId?list.findIndex(s=>s.id===Number(startId)):0;playAt(Math.max(0,i));},getSongs:()=>songs};
})();
