/* Prototype helpers: demo step bar and a note for things outside this prototype. */
(function(){
  /* Phones get the phone screens (m/). ?desktop=1 keeps the desktop prototype for this visit.
     Each desktop page goes to its own counterpart. Sending every page to m/ put a candidate who
     tapped their emailed link on the invite instead of the notice they were sent to, and a
     recruiter on the candidate's invite with nothing to say why. The recruiter app has no phone
     screens at all, so those go to a page that says so and offers a way through. */
  var PHONE={'email.html':'invite.html','consent.html':'notice.html','prep.html':'buyer.html',
    'practice.html':'practice.html','lookback.html':'notes.html','scored.html':'scored.html',
    'text-call.html':'text-call.html','done.html':'done.html','outcome-email.html':'outcome.html',
    'shortlist.html':'shortlist.html','compare.html':'compare.html','call-review.html':'review.html',
    /* Empty means "no phone screen, but stay here anyway". Withdrawing is a short form and it is
       the one thing a candidate should never be told to find a desktop for, so it renders at
       phone width instead of handing off. */
    'withdraw.html':''};
  /* Phone flow is hidden for now at the user's request; small viewports stay on the desktop
     prototype rather than being redirected into m/. Remove the `if(PHONE_FLOW_HIDDEN)` early-exit
     and the HIDDEN block below to bring it back. */
  var PHONE_FLOW_HIDDEN=true;
  if(!PHONE_FLOW_HIDDEN){try{
    var q=new URLSearchParams(location.search);
    if(q.get('desktop')==='1')sessionStorage.setItem('pm-desktop','1');
    if(Math.min(window.innerWidth,screen.width||9999)<810&&sessionStorage.getItem('pm-desktop')!=='1'){
      var f0=(location.pathname.split('/').pop()||'index.html');
      var dest=PHONE.hasOwnProperty(f0)?PHONE[f0]:('desktop.html?from='+encodeURIComponent(f0));
      if(dest)location.replace('m/'+dest);
      return;
    }
  }catch(e){}}
  var STEPS=[
    ['home.html','Recruiter','Dana opens PM','Tue, Nov 17'],
    ['new-role.html','Recruiter','Dana creates the role from the applicant tracker','Mon, Oct 26'],
    ['setup.html','Recruiter','Dana writes the rubric and sets up the interview','Mon, Oct 26'],
    ['calibration.html','Recruiter','Dana checks the rubric against PM before go-live','Mon, Oct 26'],
    ['automation.html','Recruiter','Dana checks the invite automation','Tue, Oct 27'],
    ['email.html','Candidate','Sam gets the invite','Mon, Nov 2'],
    ['consent.html','Candidate','Sam reads the notice and agrees','Tue, Nov 3'],
    ['prep.html','Candidate','Sam meets the buyer and checks his mic','Tue, Nov 3'],
    ['practice.html','Candidate','Sam takes a practice call','Tue, Nov 3'],
    ['lookback.html','Candidate','Sam reads his practice notes','Tue, Nov 3'],
    ['scored.html','Candidate','Sam takes the scored call','Tue, Nov 17'],
    ['done.html','Candidate','Sam is done and knows when he\'ll hear back','Tue, Nov 17'],
    ['candidates.html','Recruiter','Dana sees Sam finished and handles requests','Tue, Nov 17'],
    ['call-review.html','Hiring manager','Marcus rates Sam’s call before any score is shown','Tue, Nov 17'],
    ['compare.html','Hiring manager','Marcus compares Sam and Priya','Tue, Nov 17'],
    ['shortlist.html','Hiring manager','Marcus reviews and advances Sam','Tue, Nov 17'],
    ['outcome-email.html','Candidate','Sam hears back from Dana','Tue, Nov 17']
  ];
  var file=(location.pathname.split('/').pop()||'index.html');if(file==='index.html')file='home.html';
  var i=-1;for(var k=0;k<STEPS.length;k++){if(STEPS[k][0]===file)i=k;}
  /* The bar's geometry is fixed, not content-driven. It used to be a centred pill whose width
     came from the step caption, so a long caption ("Dana creates the role from the applicant
     tracker") made a wide bar and a short one ("Dana opens PM") a narrow one -- and because the
     pill was centred, BOTH arrows slid horizontally on every step. You had to hunt for Next each
     time. Now every cell has a declared width and only the caption flexes, so the arrows, the
     separator and "On a phone" sit at the same x on all 15 steps.

     The bar also owns a lane at the bottom of the viewport rather than floating over the page.
     It used to hover at bottom:58px above a full-height app shell, so it covered whatever a page
     put at its own bottom -- on new-role.html it sat on top of the "Selected: ..." line and the
     Cancel / Create role buttons. Shrinking the shell by the lane height means no page can ever
     render underneath it, on any screen, without per-page padding. */
  /* Every class in here is pb-prefixed. The first version used .cap, .st and .sep, which
     already exist elsewhere - cand.css's .cap is the candidate call caption, with
     text-align:center, min-height:44px, max-width:520px and a top margin. A descendant
     selector only outranks it for the properties it actually declares, so on the seven
     candidate steps the rest leaked in: the caption centred and the bar grew a line. */
  /* Reserve the scrollbar gutter on every page. The bar is centred on the layout viewport,
     and recruiter pages don't scroll the body while candidate and inbox pages do, so the
     scrollbar changed the viewport width by 15px between steps and walked both arrows 7px
     sideways on the way through the tour. With the gutter always reserved, every step
     measures the same width and the arrows land in one place. */
  var LANE=64;
  var css=document.createElement('style');
  css.textContent=
  'html{scrollbar-gutter:stable}'+
  '.protobar{position:fixed;left:50%;transform:translateX(-50%);bottom:12px;z-index:100;'+
    'display:grid;grid-template-columns:36px 100px 86px minmax(0,1fr) 88px 1px auto;align-items:center;gap:4px;'+
    'width:880px;max-width:calc(100% - 32px);height:40px;padding:0 4px;'+
    'border-radius:var(--r-lg);background:var(--primary-hover);color:var(--on-primary);'+
    'font-family:var(--font);font-size:var(--fs-sm);font-weight:var(--fw-medium);line-height:1;'+'text-align:left;'+
    'box-shadow:var(--shadow-menu)}'+
  /* Each control fills its own grid cell, so the hit area is the same on every step too. */
  '.protobar a{color:var(--on-primary);text-decoration:none;display:grid;place-items:center;'+
    'height:32px;padding:0 8px;border-radius:var(--r-md);white-space:nowrap}'+
  '.protobar a:hover{background:var(--on-dark-hover)}'+
  '.protobar .pb-dis{opacity:.35;pointer-events:none}'+
  /* Tabular figures: without them "Step 1 of 15" and "Step 10 of 15" are different widths and
     the caption after them twitches as you page through. */
  '.protobar .pb-pd{display:grid;place-items:center;height:24px;border-radius:var(--r-box);'+
    'background:var(--on-dark-hover);color:var(--on-primary);font-weight:var(--fw-strong);'+
    'font-variant-numeric:tabular-nums;white-space:nowrap}'+
  '.protobar .pb-st{color:var(--track);font-variant-numeric:tabular-nums;white-space:nowrap}'+
  '.protobar .pb-st b{color:var(--on-primary);font-weight:var(--fw-strong)}'+
  '.protobar .pb-cap{color:var(--track);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0;max-width:none;min-height:0;margin:0;text-align:left;line-height:inherit}'+
  '.protobar .pb-sep{width:1px;height:16px;background:var(--on-dark-active);justify-self:center}'+
  /* The lane. .app is a 100vh grid in all 28 recruiter pages' inline CSS; this rule is injected
     after those blocks, so it wins without editing 28 files. Everything else scrolls the body. */
  '.app{height:calc(100vh - ' + LANE + 'px)}'+
  'body.pb-lane{padding-bottom:' + LANE + 'px}'+
  '.ptoast{position:fixed;left:50%;bottom:' + (LANE + 12) + 'px;transform:translateX(-50%) translateY(6px);z-index:101;background:var(--surface);color:var(--ink);border:1px solid var(--line2);border-radius:var(--r-md);padding:8px 12px;font-family:var(--font);font-size:var(--fs-md);font-weight:var(--fw-regular);line-height:18px;box-shadow:0 6px 20px var(--line2);opacity:0;transition:opacity .2s,transform .2s;pointer-events:none}.ptoast.on{opacity:1;transform:translateX(-50%)}'+
  '.off{color:var(--disabled)!important;cursor:default}.off:hover{background:transparent!important}';
  document.head.appendChild(css);
  var bar=document.createElement('nav');bar.className='protobar';bar.setAttribute('aria-label','Prototype steps');
  var prev=i>0?STEPS[i-1]:null,next=i>=0&&i<STEPS.length-1?STEPS[i+1]:null;
  bar.innerHTML=
    '<a class="'+(prev?'':'pb-dis')+'" href="'+(prev?prev[0]:'#')+'" aria-label="Previous step">←</a>'+
    '<span class="pb-pd">'+(i>=0?STEPS[i][3]:'Prototype')+'</span>'+
    '<span class="pb-st">'+(i>=0?'Step <b>'+(i+1)+'</b> of '+STEPS.length:'')+'</span>'+
    '<span class="pb-cap">'+(i>=0?STEPS[i][1]+' · '+STEPS[i][2]:'')+'</span>'+
    '<a class="'+(next?'':'pb-dis')+'" href="'+(next?next[0]:'#')+'" aria-label="Next step">'+(next?'Next →':'End')+'</a>'+
    /* The 'On a phone' shortcut is hidden for now at the user's request. */
    (PHONE_FLOW_HIDDEN?'':'<span class="pb-sep"></span><a href="m/" title="The candidate and hiring manager screens on a phone">On a phone</a>');
  if(!document.querySelector('.app'))document.body.classList.add('pb-lane');
  document.body.appendChild(bar);
  var t=document.createElement('div');t.className='ptoast';t.setAttribute('role','status');document.body.appendChild(t);var tm;
  window.protoNote=function(msg){t.textContent=msg;t.classList.add('on');clearTimeout(tm);tm=setTimeout(function(){t.classList.remove('on')},2200);};
  document.addEventListener('click',function(e){
    var el=e.target.closest('a,button');if(!el||!document.contains(el)||el.closest('.protobar,.ui-pop,.ui-ov,.ui-dr-ov'))return;
    if(el.hasAttribute('data-go')){e.preventDefault();location.href=el.getAttribute('data-go');return;}
    if(el.hasAttribute('data-js'))return;
    var href=el.getAttribute('href');
    if(el.tagName==='A'&&href&&href!=='#'&&href.charAt(0)!=='#')return;
    if(el.tagName==='A'&&href&&href.length>1&&href.charAt(0)==='#')return;
    e.preventDefault();protoNote('Not part of this prototype yet.');
  });

})();
