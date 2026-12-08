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
  try{
    var q=new URLSearchParams(location.search);
    if(q.get('desktop')==='1')sessionStorage.setItem('pm-desktop','1');
    if(Math.min(window.innerWidth,screen.width||9999)<810&&sessionStorage.getItem('pm-desktop')!=='1'){
      var f0=(location.pathname.split('/').pop()||'index.html');
      var dest=PHONE.hasOwnProperty(f0)?PHONE[f0]:('desktop.html?from='+encodeURIComponent(f0));
      if(dest)location.replace('m/'+dest);
      /* Either way the desktop tour bar stops here: it is sized for a 1280px app shell. */
      return;
    }
  }catch(e){}
  var STEPS=[
    ['home.html','Recruiter','Dana opens PM','Tue, Nov 17'],
    ['new-role.html','Recruiter','Dana creates the role from the applicant tracker','Mon, Oct 26'],
    ['setup.html','Recruiter','Dana sets up the interview','Mon, Oct 26'],
    ['automation.html','Recruiter','Dana checks the invite automation','Tue, Oct 27'],
    ['email.html','Candidate','Sam gets the invite','Mon, Nov 2'],
    ['consent.html','Candidate','Sam reads the notice and agrees','Tue, Nov 3'],
    ['prep.html','Candidate','Sam meets the buyer and checks his mic','Tue, Nov 3'],
    ['practice.html','Candidate','Sam takes a practice call','Tue, Nov 3'],
    ['lookback.html','Candidate','Sam reads his practice notes','Tue, Nov 3'],
    ['scored.html','Candidate','Sam takes the scored call','Tue, Nov 17'],
    ['done.html','Candidate','Sam is done and knows when he\'ll hear back','Tue, Nov 17'],
    ['candidates.html','Recruiter','Dana sees Sam finished and handles requests','Tue, Nov 17'],
    ['compare.html','Hiring manager','Marcus compares Sam and Priya','Tue, Nov 17'],
    ['shortlist.html','Hiring manager','Marcus reviews and advances Sam','Tue, Nov 17'],
    ['outcome-email.html','Candidate','Sam hears back from Dana','Tue, Nov 17']
  ];
  var file=(location.pathname.split('/').pop()||'index.html');if(file==='index.html')file='home.html';
  var i=-1;for(var k=0;k<STEPS.length;k++){if(STEPS[k][0]===file)i=k;}
  var css=document.createElement('style');
  css.textContent='.protobar{position:fixed;left:50%;transform:translateX(-50%);bottom:58px;z-index:100;display:flex;align-items:center;gap:4px;padding:4px;border-radius:var(--r-lg);background:var(--primary-hover);color:var(--on-primary);font-family:var(--font);font-size:var(--fs-sm);font-weight:var(--fw-medium);line-height:1;box-shadow:var(--shadow-menu)}'+
  '.protobar a{color:var(--on-primary);text-decoration:none;display:inline-flex;align-items:center;gap:6px;height:28px;padding:0 10px;border-radius:var(--r-md)}.protobar a:hover{background:var(--on-dark-hover)}'+
  '.protobar .t{padding:0 10px;color:var(--track);white-space:nowrap}.protobar .t b{color:var(--on-primary);font-weight:var(--fw-strong)}.protobar .pd{display:inline-block;margin-right:10px;padding:3px 7px;border-radius:var(--r-box);background:var(--on-dark-hover);color:var(--on-primary);font-weight:var(--fw-strong)}.protobar .sep{width:1px;height:16px;background:var(--on-dark-active)}'+
  '.protobar .dis{opacity:.35;pointer-events:none}'+
  '.ptoast{position:fixed;left:50%;bottom:106px;transform:translateX(-50%) translateY(6px);z-index:101;background:var(--surface);color:var(--ink);border:1px solid var(--line2);border-radius:var(--r-md);padding:8px 12px;font-family:var(--font);font-size:var(--fs-md);font-weight:var(--fw-regular);line-height:18px;box-shadow:0 6px 20px var(--line2);opacity:0;transition:opacity .2s,transform .2s;pointer-events:none}.ptoast.on{opacity:1;transform:translateX(-50%)}'+
  '.off{color:var(--disabled)!important;cursor:default}.off:hover{background:transparent!important}';
  document.head.appendChild(css);
  var bar=document.createElement('nav');bar.className='protobar';bar.setAttribute('aria-label','Prototype steps');
  var prev=i>0?STEPS[i-1]:null,next=i>=0&&i<STEPS.length-1?STEPS[i+1]:null;
  bar.innerHTML=
    '<a class="'+(prev?'':'dis')+'" href="'+(prev?prev[0]:'#')+'" aria-label="Previous step">←</a>'+
    '<span class="t">'+(i>=0?'<span class="pd">'+STEPS[i][3]+'</span>Step <b>'+(i+1)+'</b> of '+STEPS.length+' · '+STEPS[i][1]+' · '+STEPS[i][2]:'Prototype')+'</span>'+
    '<a class="'+(next?'':'dis')+'" href="'+(next?next[0]:'#')+'">'+(next?'Next →':'End')+'</a>'+
    '<span class="sep"></span><a href="m/" title="The candidate and hiring manager screens on a phone">On a phone</a>';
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

  /* Keep the step bar from covering the end of scrolling content. The bar is pinned to the viewport,
     so the gutter has to be real padding on whatever scrolls. The earlier version only padded inner
     panels that already overflowed, and most screens scroll the page itself, so the last line of
     compare.html sat under the bar. Measure what the bar actually covers instead of guessing, and
     re-measure on resize because the bar wraps at narrow widths. */
  function clearBar(){
    var need=Math.ceil(window.innerHeight-bar.getBoundingClientRect().top+12);
    var els=[document.body].concat([].slice.call(document.querySelectorAll('.main *, body > *')));
    els.forEach(function(el){
      if(el===bar||el===t)return;
      var cs=getComputedStyle(el);
      if(el!==document.body&&cs.overflowY!=='auto'&&cs.overflowY!=='scroll')return;
      if(el.dataset.pbBase==null)el.dataset.pbBase=parseFloat(cs.paddingBottom)||0;
      el.style.paddingBottom=(parseFloat(el.dataset.pbBase)+need)+'px';
    });
  }
  clearBar();setTimeout(clearBar,300);window.addEventListener('resize',clearBar);
})();
