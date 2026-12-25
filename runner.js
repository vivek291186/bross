(()=>{
const W=window; W.__LOG=W.__LOG||[]; W.__Q=W.__Q||[];
const log=s=>{const m=new Date().toLocaleTimeString('en-GB')+' '+s; W.__LOG.push(m); console.log('[BBF] '+m)};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
W.__tok=()=>(document.cookie.match(/__session=([^;]+)/)||[])[1];
W.__api=async(p,opt={})=>{const r=await fetch('/a/api'+p,{...opt,headers:{Authorization:'Bearer '+W.__tok(),'Content-Type':'application/json'}});const t=await r.text();if(!r.ok)throw new Error(p+' '+r.status+' '+t.slice(0,120));try{return JSON.parse(t)}catch(e){return t}};
const setNative=(el,v)=>{const proto=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;Object.getOwnPropertyDescriptor(proto,'value').set.call(el,v);el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))};
W.__typeL=async(txt)=>{const ed=document.querySelector('.lyrics-editor-content');if(!ed)throw new Error('no lyrics editor');
  for(let k=0;k<5;k++){ed.focus();document.execCommand('selectAll');document.execCommand('delete');await sleep(150);if(ed.innerText.trim().length===0)break}
  if(ed.innerText.trim().length)throw new Error('could not clear lyrics');
  const L=txt.split('\n');ed.focus();
  L.forEach((ln,i)=>{if(ln)document.execCommand('insertText',false,ln);if(i<L.length-1){ed.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',code:'Enter',keyCode:13,bubbles:true,cancelable:true}))}});
  await sleep(300);const got=ed.innerText.replace(/\s+/g,'').length,want=txt.replace(/\s+/g,'').length;log('typed '+got+'/'+want);if(Math.abs(got-want)>2)throw new Error('lyric length mismatch '+got+'/'+want)};
W.__fill=(st,ex,ti)=>{setNative(document.querySelector('textarea[aria-label="Styles"]'),st);const e=document.querySelector('input[placeholder="Exclude styles"],textarea[placeholder="Exclude styles"]');if(e)setNative(e,ex);setNative(document.querySelector('input[placeholder="Song Title (Optional)"]'),ti)};
W.__lines=(words)=>{const out=[];let sect='Intro',cur=null;
  for(const w of words){let t=w.word;const m=t.match(/\[([^\]]+)\]/);if(m){sect=m[1];t=t.replace(/\[[^\]]+\]/g,'')}
    const parts=t.split('\n');parts.forEach((p,i)=>{if(i>0&&cur){out.push(cur);cur=null}
      if(p.trim()){if(!cur)cur={sect,t0:w.start_s,t1:w.end_s,text:''};cur.text+=p;cur.t1=w.end_s}});}
  if(cur)out.push(cur);out.forEach(l=>{l.text=l.text.trim().replace(/\s+/g,' ');l.t0=+l.t0.toFixed(2);l.t1=+l.t1.toFixed(2)});return out.filter(l=>l.text)};
W.__save=async(url,name)=>{const b=await (await fetch(url)).blob();const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=name;document.body.appendChild(a);a.click();a.remove();return b.size};
W.__saveJSON=(o,name)=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o)],{type:'application/json'}));a.download=name;document.body.appendChild(a);a.click();a.remove()};
async function make(job){
  const before=new Set(((await W.__api('/feed/v2?page=0')).clips||[]).map(c=>c.id));
  W.__fill(job.style,job.ex,job.title);await W.__typeL(job.ly);await sleep(500);
  const btn=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Create');if(!btn||btn.disabled)throw new Error('Create button not ready');btn.click();
  let ids=[];for(let k=0;k<40&&ids.length<2;k++){await sleep(3000);ids=((await W.__api('/feed/v2?page=0')).clips||[]).filter(c=>!before.has(c.id)&&c.title===job.title).map(c=>c.id)}
  if(ids.length<2)throw new Error('no new clips');log(job.n+' ids '+ids.join(','));
  let clips=[];for(let k=0;k<80;k++){await sleep(8000);clips=(await W.__api('/feed/v2?ids='+ids.join(','))).clips||[];if(clips.length===2&&clips.every(c=>c.status==='complete'||c.status==='error'))break}
  const cands=[];for(const c of clips){if(c.status!=='complete')continue;const dur=(c.metadata||{}).duration||999;let al;try{al=await W.__api('/gen/'+c.id+'/aligned_lyrics/v2/')}catch(e){continue}
    const words=al.aligned_words||[];const ok=words.filter(w=>w.success).length;const L=W.__lines(words);const ch=(L.find(l=>/chorus/i.test(l.sect))||{t0:99}).t0;cands.push({c,dur,ok,ch,words,L})}
  log(job.n+' cands '+cands.map(x=>x.c.id.slice(0,8)+' d'+Math.round(x.dur)+' ok'+x.ok+' ch'+x.ch.toFixed(1)).join(' | '));
  const good=cands.filter(x=>x.dur<=120&&x.ok>=0.85*Math.max(...cands.map(y=>y.ok)));if(!good.length)throw new Error('no clip under 2 min');
  good.sort((a,b)=>(b.ok-a.ok)||(a.ch-b.ch));const best=good[0];
  await W.__api('/gen/'+best.c.id+'/convert_wav/',{method:'POST'});let wu=null;
  for(let k=0;k<40&&!wu;k++){await sleep(4000);try{wu=(await W.__api('/gen/'+best.c.id+'/wav_file/')).wav_file_url}catch(e){}}
  if(!wu)throw new Error('no wav url');const sz=await W.__save(wu,'s'+job.n+'_song.wav');
  W.__saveJSON({lines:best.L,words:best.words,id:best.c.id,dur:best.dur},'s'+job.n+'_align.json');log(job.n+' DONE '+best.c.id+' wav '+sz)}
W.__runQ=async()=>{if(W.__running)return;W.__running=true;
  try{while(W.__Q.length){const job=W.__Q[0];let tries=0,ok=false;
    while(tries<2&&!ok){tries++;try{await make(job);ok=true}catch(e){log(job.n+' ERR '+e.message)}}
    if(!ok)log(job.n+' FAILED');W.__Q.shift();await sleep(4000)}}finally{W.__running=false;log('queue empty')}};
log('runner loaded');return 'ok'})()
