/* The typed interview (text-call.html): the scored call in writing instead of speech.

   Loaded BEFORE cd-cand.js, so it can seed the shared journey state ('cd-journey') that
   cd-cand.js reads when it draws the step bar. Everything else runs after, on the DOM.

   Three product rules this page is built to, and the places they show up:
   1. Same test. Same buyer (Jordan Ellis), same situation, same medium difficulty, same three
      skills, one attempt. JORDAN's turns are the voice call's turns (cd-cand.js SC) and SAM's
      scored moments are word for word the same, so a reader can lay the two side by side.
   2. No countdown. A seven-minute clock on a typed call would quietly make it a harder test,
      because typing is slower than speaking. The clock counts UP and the interview ends when
      Jordan's situation is done. The header says what a typical one takes.
   3. Typing speed and spelling are never scored. Said in the rail, where the candidate reads it
      before starting, in the same voice as consent.html's "What never gets scored" card.

   Prefix: cd- for shared classes, cdt- for this page's own. */
(function(){
  /* ---------- seed the shared journey state (runs before cd-cand.js) ---------- */
  var KEY='cd-journey';
  var S={};try{S=JSON.parse(localStorage.getItem(KEY))||{};}catch(e){S={};}
  /* Being on this page means the notice was agreed to and Dana approved a text version:
     consent.html only links here once both are true. A reader who arrives cold gets that story. */
  S.agreed=S.agreed||'Nov 3';
  S.open=true;S.held=false;S.declined=false;
  S.practices=S.practices||[];
  if(!S.req||!S.req.items.some(function(x){return /text version/i.test(x);}))
    S.req={items:['A text version of the call'],note:'',date:'Sent Nov 3'};
  function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
  save();

  /* ---------- the interview ----------
     [elapsed seconds, 'J'ordan or 'Y'ou, text, skill moment].
     Jordan opens with the situation, raises his doubt at 03:40, and at 14:15 leaves the next
     step to Sam. The elapsed times are what a typed exchange actually takes: the whole thing
     runs 15:40, which is why the page says 15 to 20 minutes rather than seven. */
  var L=[
    [12,'J','Jordan Ellis. I’ve got your message, go ahead.'],
    [48,'Y','Thanks, Jordan. I’m Sam with Northwind Routing. Is now a good time to go back and forth?'],
    [70,'J','Now’s fine. I’m between depots, so keep them short.'],
    [115,'Y','Fair. I saw you’re running about 120 vans out of two depots. How are you planning routes today?'],
    [140,'J','A spreadsheet and two dispatchers who’ve been here longer than me.'],
    [185,'Y','And when a route goes wrong, who hears about it first?'],
    [198,'J','Me. Usually from a customer.'],
    [220,'J','Before you go further — we tried a routing tool last year. It didn’t stick. So I’m skeptical.'],
    [265,'Y','That’s useful to know. How long did you run it?'],
    [280,'J','About four months. Then the drivers stopped using it.'],
    [335,'Y','I’d like to understand what you need before I say anything about what we do. Is that okay?'],
    [355,'J','Okay. You have my attention for a few minutes.'],
    [410,'Y','Before I tell you about us, what went wrong with the one you tried?','disc'],
    [430,'J','Honestly? It didn’t listen to the drivers. They know which roads flood.'],
    [485,'Y','So if a driver could flag a road and the routes changed that day, would they trust it?'],
    [500,'J','Maybe. If it actually listened to them.'],
    [545,'Y','How often does flooding change a route in a normal month?'],
    [565,'J','In spring, every week. We lose half a day each time.'],
    [590,'J','Every vendor says their system is smart. The last one said that too.'],
    [645,'Y','I hear that. What would you need to see to believe this one is different?'],
    [660,'J','Drivers using it after the first month. That’s it.'],
    [750,'Y','Then let’s start there. Your drivers flag the roads they know, and the routes update the same day. You told me that’s where the last tool lost them, so that’s what we’d prove first.','doubt'],
    [775,'J','That I could take to my team. I’m not signing anything this week, though.'],
    [820,'Y','Understood. Who else would need to see it work?'],
    [835,'J','Our ops manager, Kim. She runs the depots day to day.'],
    [855,'J','Send me something and I’ll pass it on.'],
    [920,'Y','I’d rather show Kim directly. Could we do 30 minutes with her on Tuesday at 10?','next'],
    [940,'J','Tuesday at 10 works. Put it on my calendar and copy her.']];
  var SKILL={disc:'Discovery',doubt:'Handling doubt',next:'Getting a next step'};
  var SPEED=6; /* the demo's clock runs 6x, so a 15:40 interview plays in about 2½ minutes */

  /* ---------- layout for the composer and the typed thread ----------
     Colors, sizes and radii all come from ds/tokens.css. Injected the way cd-cand.js
     injects its own, so the page itself stays markup. */
  var st=document.createElement('style');
  st.textContent=
    /* so a long thread scrolls inside the card instead of pushing the page past the viewport */
    '.cd-callb .cd-main{min-height:0}.cd-callb .cd-main .stage{flex:1;min-height:0}'+
    '.stage .ctrls{flex-wrap:wrap;gap:8px;align-items:flex-end}'+
    '.cd-tl{flex:1 0 100%;font-size:var(--fs-sm);line-height:16px;color:var(--mute);font-weight:var(--fw-medium)}'+
    '.stage .ctrls .cd-ta{flex:1;min-width:0;min-height:52px}'+
    '.stage .ctrls .btn,.stage .ctrls .endb{flex:none}'+
    '.cdt-w{display:flex;align-items:center;gap:8px;padding:8px 16px;color:var(--mute);font-size:var(--fs-sm);line-height:18px;border-top:1px solid var(--line)}'+
    '.cdt-w i{width:5px;height:5px;border-radius:50%;background:var(--info);animation:cdt-b 1.2s ease-in-out infinite}'+
    '.cdt-w i:nth-child(2){animation-delay:.2s}.cdt-w i:nth-child(3){animation-delay:.4s;margin-right:4px}'+
    '@keyframes cdt-b{0%,100%{opacity:.25}50%{opacity:1}}'+
    '.ln2 .cdt-m{margin-left:auto;color:var(--warn-text);font-weight:var(--fw-strong)}'+
    '.cdt-pre{padding:24px 16px;margin:auto}'+
    '.cdt-end{padding:16px}'+
    '.cd-callb .cd-rail{overflow:auto}'+
    '@media (prefers-reduced-motion: reduce){.cdt-w i{animation:none;opacity:.6}}';
  document.head.appendChild(st);

  /* ---------- page ---------- */
  var $=function(id){return document.getElementById(id);};
  var esc=UI.esc;
  var lines=$('lines'),tm=$('tm'),say=$('say'),send=$('send'),endB=$('endb'),ctrls=$('ctrls');
  var sec=0,k=0,live=false,ended=false,clock=null,waitEl=null,stamps={};
  function fmt(s){return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');}

  /* the prototype strip, same label-plus-buttons shape as the call pages and outcome-email.html */
  var mainCol=document.querySelector('.cd-main'),stage=mainCol.querySelector('.stage');
  var ban=document.createElement('div');ban.hidden=true;mainCol.insertBefore(ban,stage);
  var ps=document.createElement('div');ps.className='cd-protos';ps.style.marginTop='14px';ps.hidden=true;mainCol.appendChild(ps);
  function protos(items){
    ps.hidden=!items.length;ps.innerHTML='<span>Prototype</span>';
    items.forEach(function(it){
      var b=document.createElement('button');b.type='button';b.className='btn sm';b.setAttribute('data-js','');b.textContent=it[0];
      b.addEventListener('click',it[1]);ps.appendChild(b);
    });
  }
  var ALERT='<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.2"/><path d="M8 4.8v4.4M8 11.3h.01"/></svg>';
  function banner(title,body,acts){
    ban.className='cd-ban';ban.hidden=false;
    ban.innerHTML=ALERT+'<div><b>'+esc(title)+'</b><p>'+esc(body)+'</p><div class="cd-banr"></div></div>';
    var r=ban.querySelector('.cd-banr');
    acts.forEach(function(a){
      if(a.go){r.insertAdjacentHTML('beforeend','<a class="btn yellow" href="'+a.go+'">'+esc(a.label)+'</a>');return;}
      var b=document.createElement('button');b.type='button';b.className='btn';b.setAttribute('data-js','');b.textContent=a.label;b.addEventListener('click',a.fn);r.appendChild(b);
    });
  }

  /* ---------- before the interview starts ---------- */
  var pre=document.createElement('div');pre.className='cd-pre cdt-pre';
  pre.innerHTML='<p class="cd-pret">Ready for your typed interview?</p>'+
    '<p class="muted small">This counts. It’s the same interview as the spoken one — same buyer, same situation, same three skills, one attempt. Jordan writes, you write back. Nothing here is timed, so take as long as you need to think.</p>'+
    '<p class="muted small">How fast you type, your spelling and how long you take to reply are never scored.</p>'+
    '<div class="cd-prer"><button type="button" class="btn yellow" data-js id="cdt-start">Start typed interview</button></div>';
  lines.appendChild(pre);
  ctrls.hidden=true;

  /* ---------- the thread ---------- */
  function add(l){
    var them=l[1]==='J';
    var d=document.createElement('div');d.className='ln2 new'+(them?'':' you');d.setAttribute('data-t',l[0]);
    if(l[3])d.classList.add('cd-mom');
    d.innerHTML='<small><span>'+(them?'Jordan Ellis':'You')+'</span><span>'+fmt(l[0])+'</span>'+
      (l[3]?'<span class="cdt-m">'+SKILL[l[3]]+'</span>':'')+'</small>'+esc(l[2]);
    lines.appendChild(d);lines.scrollTop=1e5;
    if(l[3])stamps[l[3]]=fmt(l[0]);
  }
  function clock_to(t){if(t>sec){sec=t;tm.firstChild.textContent=fmt(sec)+' ';}}
  function run(){clearInterval(clock);clock=setInterval(function(){
    if(!live)return;var next=L[k]?L[k][0]:sec;
    if(sec<next){sec++;tm.firstChild.textContent=fmt(sec)+' ';}
  },1000/SPEED);}

  function waiting(on){
    if(waitEl){waitEl.remove();waitEl=null;}
    if(!on)return;
    waitEl=document.createElement('div');waitEl.className='cdt-w';
    waitEl.setAttribute('aria-live','polite');
    waitEl.innerHTML='<i></i><i></i><i></i>Jordan is writing. You can keep typing while you wait.';
    lines.appendChild(waitEl);lines.scrollTop=1e5;
  }

  /* Jordan's turns up to the candidate's next one, then the composer opens again. */
  function jordan(){
    if(!live)return;
    if(!L[k]||L[k][1]!=='J'){prompt_();return;}
    waiting(true);
    setTimeout(function(){
      if(!live)return;
      waiting(false);
      while(L[k]&&L[k][1]==='J'){clock_to(L[k][0]);add(L[k]);k++;}
      if(!L[k]){finish(true);return;}
      prompt_();
    },1300);
  }
  /* The reader is Sam, so Sam's next line is put in the box for them. They can send it as it
     is, edit it, or write their own: only what's in the box gets sent. */
  function prompt_(){
    if(!L[k])return;
    ctrls.hidden=false;
    say.value=L[k][2];say.disabled=false;send.disabled=false;
    say.focus();say.setSelectionRange(say.value.length,say.value.length);
    protos([['Send Sam’s answer',sendNow],['Skip to the end',skip]]);
  }
  function sendNow(){
    if(!live||!L[k]||L[k][1]!=='Y')return;
    var text=say.value.trim();if(!text)return;
    clock_to(L[k][0]);
    add([L[k][0],'Y',text,L[k][3]]);
    k++;say.value='';say.disabled=true;send.disabled=true;
    protos([['Skip to the end',skip]]);
    jordan();
  }
  function skip(){
    if(!live)return;
    waiting(false);
    while(L[k]){clock_to(L[k][0]);add(L[k]);k++;}
    finish(true);
  }
  function start(){
    live=true;pre.remove();ctrls.hidden=false;
    say.disabled=true;send.disabled=true;
    run();UI.toast('Your typed interview has started. There’s no clock.');
    jordan();
  }
  UI.wire($('cdt-start'),start);
  UI.wire(send,sendNow);
  say.addEventListener('keydown',function(e){
    if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();sendNow();}
  });

  /* ---------- the end ----------
     It ends because Jordan's situation is done, not because time ran out. */
  function finish(natural){
    if(ended)return;ended=true;live=false;clearInterval(clock);waiting(false);
    ctrls.hidden=true;protos([]);
    S.scoredDone=S.scoredDone||'9:12 am';
    S.scoredLen=fmt(sec)+' of typing';
    /* done.html reads these: S.typed says the attempt was the typed one, S.typedEarly says the
       candidate ended it before Jordan's situation was done. */
    S.typed=true;S.typedEarly=!natural;save();
    var box=document.createElement('div');box.className='cd-pre cdt-end';
    box.innerHTML='<p class="cd-pret">'+(natural?'That’s the end of the interview':'You ended the interview')+'</p>'+
      '<p class="muted small">'+(natural
        ? 'Jordan got to a next step, so there’s nothing left to answer. Your whole exchange goes to Northwind, '+fmt(sec)+' of typing.'
        : 'Northwind gets your exchange as it is, '+fmt(sec)+' of typing.')+'</p>'+
      '<div class="cd-prer"><a class="btn yellow" href="done.html">Finish and see what happens next</a></div>';
    lines.appendChild(box);lines.scrollTop=1e5;
    banner('Your typed interview is in','PM scores the same three skills from this exchange that it scores from a spoken call: discovery, handling doubt and getting a next step. Marcus Lee, the hiring manager, reads it before he decides.',
      [{label:'Finish',go:'done.html'}]);
    if(natural)UI.toast('Jordan is done. Your interview is complete.');
  }
  UI.wire(endB,function(){
    if(ended){location.href='done.html';return;}
    if(!live){location.href='done.html';return;}
    UI.modal({title:'End your typed interview?',
      body:'<p>You have one attempt. If you end now, Northwind gets the exchange as it is.</p>'+
           '<p class="muted">You’ve been writing for '+fmt(sec)+'. Jordan hasn’t finished his situation, so there’s more to answer.</p>',
      actions:[{label:'Keep writing'},{label:'End and submit',danger:true,onClick:function(){finish(false);}}]});
  });
})();
