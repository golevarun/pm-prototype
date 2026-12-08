/* cd-exit.js — the two ways a candidate leaves the interview without finishing it:
   withdraw.html (withdraw from the role and have the recording deleted) and
   invalid.html (a link that can't identify anybody).

   Kept out of cd-cand.js on purpose. That file owns the journey itself and keys its state off
   `cd-journey`; these two pages are dead ends with no journey state to read, and invalid.html
   deliberately loads nothing else at all — it runs for a visitor we can't identify, so it has
   no candidate, no role and no store to touch.

   Like the mobile pages, a state is pickable from the URL so every screen can be linked and
   captured: withdraw.html?s=done and invalid.html?r=used|expired. */
(function () {
  var Q = new URLSearchParams(location.search);

  /* ---------- withdraw.html ---------- */
  var form = document.getElementById('cd-wd-form');
  if (form) {
    /* Both ways back out of this page used to go to consent.html — step 1 — whatever the
       candidate had already done, so someone who had taken their scored call was sent to
       re-read the notice. withdraw.html does have an identified candidate (invalid.html is
       the page that doesn't), so it can read the journey and return them where they were. */
    function resume() {
      var S = {};
      try { S = JSON.parse(localStorage.getItem('cd-journey') || '{}') || {}; } catch (e) {}
      if (S.declined) return 'consent.html';
      if (S.scoredDone) return 'done.html';
      if (S.practices && S.practices.length) return 'lookback.html';
      if (S.agreed) return 'prep.html';
      return 'consent.html';
    }
    var backTo = resume();
    ['cd-wd-back', 'cd-wd-resume'].forEach(function (id) {
      var a = document.getElementById(id);
      if (a) a.setAttribute('href', backTo);
    });

    var done = document.getElementById('cd-wd-done'),
        ok = document.getElementById('cd-wd-ok'),
        go = document.getElementById('cd-wd-go'),
        why = document.getElementById('cd-wd-why');

    function show(s) {
      var fin = s === 'done';
      form.hidden = fin;
      done.hidden = !fin;
      /* Once it is done there is no interview to go back to, so the header stops offering one. */
      var back = document.getElementById('cd-wd-back');
      if (back) back.hidden = fin;
      window.scrollTo(0, 0);
    }
    /* The checkbox is the guard: the button does something that can't be undone. */
    ok.addEventListener('change', function () { go.disabled = !ok.checked; });
    go.addEventListener('click', function () {
      if (!ok.checked) return;
      /* Nothing is sent anywhere in a prototype. Say what would happen, once, and show the
         confirmed screen rather than pretending to wait on a server. */
      if (window.UI) {
        UI.toast(why.value.trim()
          ? 'Withdrawn. Dana gets your note and your recording is queued for deletion.'
          : 'Withdrawn. Dana is told and your recording is queued for deletion.');
      }
      show('done');
      history.replaceState(null, '', 'withdraw.html?s=done');
    });
    show(Q.get('s') === 'done' ? 'done' : 'form');
  }

  /* ---------- invalid.html ---------- */
  var slot = document.getElementById('cd-why');
  if (slot) {
    /* Three reasons a link fails. We only ever tell the visitor what we can actually know
       from the link itself — never a guess about who they are. */
    var R = {
      used: 'This one has already been used. An invite link opens the interview once per browser, so if you started on another device, carry on there instead.',
      expired: 'This one has run out. Invite links stop working after 30 days; the recruiter who invited you can send a new one.'
    };
    var r = R[Q.get('r')];
    if (r) slot.textContent = r;
  }
})();
