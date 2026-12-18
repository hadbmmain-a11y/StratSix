/* ===== READING GATE: a background reading with a 2-minute timer that must be read before an Academic Discussion ===== */
(function(){
  const MIN_SECS = 120;
  try{
    const READINGS = /*READINGS_JSON*/[];
    const w2 = BS.sections.writing2;
    if(w2){ READINGS.forEach(r=>{ const d = w2.days.find(x=>x.n===r.day); if(!d) return; let n = -1; d.stages.forEach(s=>s.blocks.forEach(b=>{ if(!(b.t==="write" && b.kind==="discussion")) return; n++; if(b.reading) return; const hit = (r.n!=null)? (r.n===n) : (String(b.question||"").indexOf(r.match)>=0); if(hit) b.reading = {id:r.id, title:r.title, text:r.text, vocab:r.vocab}; })); }); }
  }catch(e){}
  const css = document.createElement("style");
  css.textContent = `
  .rg-bar{border:1px solid var(--line-strong);border-radius:10px;padding:14px;display:grid;gap:8px;background:var(--accent-soft)}
  .rg-bar .rg-row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;justify-content:space-between}
  .rg-bar.done{background:var(--ground)}
  .rg-lock{border:1px dashed var(--line-strong);border-radius:10px;padding:18px;text-align:center;color:var(--muted)}
  .rg-back{position:fixed;inset:0;background:rgba(10,20,30,.55);z-index:900;display:grid;place-items:center;padding:16px}
  .rg-win{background:var(--paper,#fff);color:var(--ink,#16202a);width:min(720px,100%);max-height:min(88vh,760px);border-radius:14px;box-shadow:0 24px 60px rgba(0,0,0,.35);display:flex;flex-direction:column;overflow:hidden}
  .rg-head{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;padding:16px 18px;border-bottom:1px solid var(--line);background:var(--ground)}
  .rg-head h3{margin:2px 0 0;font-size:1.25rem}
  .rg-x{border:1px solid var(--line-strong);background:#fff;border-radius:8px;width:34px;height:34px;font-size:1.1rem;cursor:pointer}
  .rg-body{padding:18px;overflow:auto;display:grid;gap:14px;font-size:1.02rem;line-height:1.65}
  .rg-body p{margin:0}
  .rg-body mark{background:var(--gold-soft,#fbeab8);color:inherit;border-radius:4px;padding:0 3px;font-weight:600}
  .rg-vocab{display:flex;flex-wrap:wrap;gap:6px}
  .rg-vocab span{font-family:var(--f-mono);font-size:.78rem;background:var(--accent-soft);color:var(--accent);padding:3px 9px;border-radius:99px}
  .rg-foot{padding:12px 18px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center;background:var(--ground)}
  .rg-clock{font-family:var(--f-mono);font-size:1.4rem;font-weight:700;color:var(--accent);min-width:3.2ch}
  .rg-prog{height:6px;background:var(--line);border-radius:6px;overflow:hidden;width:160px}
  .rg-prog i{display:block;height:6px;width:0;background:var(--accent);transition:width .4s}
  `;
  document.head.append(css);
  const base = R.write;
  R.write = (b, ctx) => {
    const inner = base(b, ctx);
    if(!b.reading || b.kind!=="discussion") return inner;
    S.reading = S.reading || {};
    const rd = b.reading; const key = rd.id? "rd:"+rd.id : ctx.key; /* a topic that repeats on several days is read once */
    const esc = s => String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
    const hi = (txt)=>{ let out = esc(txt); rd.vocab.forEach(v=>{ const re = new RegExp("(^|[^A-Za-z-])("+v.replace(/[.*+?^${}()|[\]\\]/g,"\\$&").replace(/ /g,"\\s+")+")(?![A-Za-z-])","gi"); out = out.replace(re,(m,a,w)=>a+"<mark>"+w+"</mark>"); }); return out; };
    const bar = h("div",{class:"rg-bar"}); const lock = h("div",{class:"rg-lock"}, "Read the background first. The discussion opens when you finish.");
    const wrap = h("div",{class:"stack"});
    const isRead = ()=> !!S.reading[key] || !!S.teacher;
    const paint = ()=>{
      const ok = !!S.reading[key];
      bar.className = "rg-bar"+(ok?" done":""); bar.replaceChildren(
        h("div",{class:"rg-row"}, h("div",null, h("div",{class:"eyebrow"},"Step 1 · Background reading · 2-minute timer"), h("b",null, rd.title)),
          h("button",{class:"btn "+(ok?"sm":"primary"),type:"button",onclick:openWin}, ok? "Read it again" : "Open the reading")),
        h("div",{class:"small muted"}, ok? "✓ Read. You can open it again at any time while you write." : (S.teacher? "Teacher preview: students must read this before the discussion unlocks." : "Read this first. A 2-minute timer runs while the reading is open, then you can continue.")));
      inner.hidden = !isRead(); lock.hidden = isRead();
    };
    function openWin(){
      const done = !!S.reading[key]; let secs = done? 0 : MIN_SECS, iv = null;
      const body = h("div",{class:"rg-body"}, h("p",{html:hi(rd.text)}), h("div",null, h("div",{class:"eyebrow",style:"margin-bottom:6px"},"Key vocabulary (C1–C2)"), h("div",{class:"rg-vocab"}, ...rd.vocab.map(v=>h("span",null,v)))));
      const prog = h("i"); const msg = h("span",{class:"small muted"}); const clock = h("span",{class:"rg-clock"});
      const ok = h("button",{class:"btn primary",type:"button",disabled:!done}, done? "Close" : "I have read this");
      const close = ()=>{ clearInterval(iv); back.remove(); document.removeEventListener("keydown",onKey); };
      const onKey = e=>{ if(e.key==="Escape") close(); };
      const mmss = n => Math.floor(n/60)+":"+String(n%60).padStart(2,"0");
      const upd = ()=>{ const ready = secs<=0; ok.disabled = !ready && !done; prog.style.width = done? "100%" : Math.round(100*(1-Math.max(0,secs)/MIN_SECS))+"%";
        clock.textContent = done? "" : (ready? "0:00" : mmss(secs)); clock.hidden = done;
        msg.textContent = done? "" : (ready? "Time is up. Press “I have read this” to continue." : "Keep reading. The button opens when the timer ends."); };
      ok.addEventListener("click",()=>{ if(!done){ S.reading[key] = {at:new Date().toISOString()}; save(); toast("Reading complete. The discussion is open."); } close(); paint(); });
      const x = h("button",{class:"rg-x",type:"button","aria-label":"Close the reading",onclick:close},"×");
      const win = h("div",{class:"rg-win",role:"dialog","aria-modal":"true","aria-label":"Background reading"}, h("div",{class:"rg-head"}, h("div",null, h("div",{class:"eyebrow"},"Background reading"), h("h3",null,rd.title)), x), body, h("div",{class:"rg-foot"}, h("div",{class:"row"}, clock, h("div",{class:"rg-prog"},prog), msg), ok));
      const back = h("div",{class:"rg-back"}, win); back.addEventListener("click",e=>{ if(e.target===back) close(); });
      document.body.append(back); document.addEventListener("keydown",onKey);
      upd();
      if(!done) iv = setInterval(()=>{ secs--; upd(); if(secs<=0) clearInterval(iv); },1000);
    }
    wrap.append(bar, lock, inner); paint(); return wrap;
  };
})();
