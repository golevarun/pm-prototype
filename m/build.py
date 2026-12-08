#!/usr/bin/env python3
"""Writes the phone screens in m/ (everything except index.html, m.css, m.js and ios.css).
Edit the copy and markup here, then run `python3 m/build.py` and `node ds/check.mjs`."""
import hashlib
import io
import json
import os
import re
OUT = os.path.dirname(os.path.abspath(__file__))

# Cache-buster for the three hand-written assets. Derived from their CONTENT rather than
# typed, because a stamp nobody remembers to bump leaves returning visitors on the old m.js.
# It was the max mtime until Dec 8 2026, which changed on any touch - a checkout, a commit,
# a rebuild - so every m/*.html churned and anything holding the value (the Framer page
# hardcodes these three) went stale for no real change. Hashing the bytes, with line endings
# normalised the way ds/stamp.py does for git autocrlf, means the stamp moves only when the
# assets actually move.
def _ver():
    h = hashlib.md5()
    for f in ('m.css', 'm.js', 'ios.css'):
        with open(os.path.join(OUT, f), 'rb') as fh:
            h.update(fh.read().replace(bytes([13, 10]), bytes([10])))
    return h.hexdigest()[:8]


VER = _ver()

def _tver():
    with open(os.path.join(OUT, '..', 'ds', 'tokens.css'), 'rb') as fh:
        return hashlib.md5(fh.read().replace(bytes([13, 10]), bytes([10]))).hexdigest()[:8]


# Stamp for the shared token sheet: it changed for the first time on Dec 8 and
# browsers kept the cached copy, so the new display token silently resolved to
# nothing. Same treatment as m.css.
TVER = _tver()

def head(title, ios=False, extra=''):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            '<meta name="theme-color" content="#FFFFFF">'
            f'<title>{title} · PM on a phone</title>'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">'
            '<!-- Design tokens: shared with the PM app. Local copy first, live copy from the app second. -->'
            '<link rel="stylesheet" href="../ds/tokens.css?v=' + TVER + '"><link rel="stylesheet" href="https://pm-app-one-kappa.vercel.app/ds/tokens.css">'
            f'<link rel="stylesheet" href="m.css?v={VER}">' + (f'<link rel="stylesheet" href="ios.css?v={VER}">' if ios else '') + extra +
            '</head>')

def page(name, title, body, script='', ios=False, cls='', extra_head=''):
    html = head(title, ios, extra_head) + f'<body class="{cls}">' + body + f'<script src="m.js?v={VER}"></script>' + (f'<script>{script}</script>' if script else '') + '</body></html>\n'
    # Explicit UTF-8: the pages declare it, and Python would otherwise use the platform's
    # default encoding, which on Windows is cp1252 and mangles “ ” ’ · → in the copy.
    open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(html)

# ---------- icons ----------
def ic(path, cls='i', vb='0 0 20 20'):
    return f'<svg class="{cls}" viewBox="{vb}" aria-hidden="true">{path}</svg>'
I = {
 'back': ic('<path d="m12.5 4-6 6 6 6"/>'),
 'chev': ic('<path d="m7.5 4.5 5.5 5.5-5.5 5.5"/>', 'i sm chev'),
 'x': ic('<path d="m5 5 10 10M15 5 5 15"/>'),
 'mic': ic('<rect x="7" y="2.5" width="6" height="10" rx="3"/><path d="M4.5 9.5a5.5 5.5 0 0 0 11 0M10 15v2.5"/>'),
 'micoff': ic('<path d="M7 7v2.5a3 3 0 0 0 5.2 2M13 9V5.5a3 3 0 0 0-5.6-1.5M4.5 9.5a5.5 5.5 0 0 0 9 4.2M15.5 9.5c0 .6-.1 1.2-.3 1.8M10 15v2.5M3 3l14 14"/>'),
 'phone': ic('<path d="M3.5 11.5c3.8-3.4 9.2-3.4 13 0l-1.6 2.3a1 1 0 0 1-1.3.3l-1.9-1a1 1 0 0 1-.5-.8l-.1-1.3a8.5 8.5 0 0 0-2.2 0l-.1 1.3a1 1 0 0 1-.5.8l-1.9 1a1 1 0 0 1-1.3-.3z"/>'),
 'call': ic('<path d="M5 3.5h2.5l1.5 3.5-1.8 1.2a9 9 0 0 0 4.6 4.6L13 11l3.5 1.5V15a1.5 1.5 0 0 1-1.5 1.5A12.5 12.5 0 0 1 3.5 5 1.5 1.5 0 0 1 5 3.5z"/>'),
 'cc': ic('<rect x="2.5" y="4.5" width="15" height="11" rx="2"/><path d="M8.5 8.4a2 2 0 1 0 0 3.2M14 8.4a2 2 0 1 0 0 3.2"/>'),
 'check': '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="m2.5 6.3 2.2 2.2L9.5 3.7"/></svg>',
 'info': ic('<circle cx="10" cy="10" r="7.5"/><path d="M10 9v4.5M10 6.5v.1"/>', 'i sm'),
 'alert': ic('<path d="M10 3 2.5 16.5h15z"/><path d="M10 8.5v3.5M10 14.2v.1"/>', 'i sm'),
 'lock': ic('<rect x="4.5" y="9" width="11" height="8" rx="2"/><path d="M7 9V6.5a3 3 0 0 1 6 0V9"/>', 'i sm'),
 'head': ic('<path d="M3.5 13v-2a6.5 6.5 0 0 1 13 0v2"/><rect x="3" y="12" width="3.5" height="5" rx="1.5"/><rect x="13.5" y="12" width="3.5" height="5" rx="1.5"/>', 'i sm'),
 'bat': ic('<rect x="2.5" y="6" width="13" height="8" rx="2"/><path d="M17.5 9v2M6 9.5h3"/>', 'i sm'),
 'moon': ic('<path d="M15.5 12.5A6.5 6.5 0 0 1 7.5 4.5a6.5 6.5 0 1 0 8 8z"/>', 'i sm'),
 'quiet': ic('<path d="M3.5 8v4h3l4 3.5v-11l-4 3.5zM14 7.5l4 5M18 7.5l-4 5"/>', 'i sm'),
 'play': '<svg viewBox="0 0 20 20" class="i" aria-hidden="true"><path d="M7 4.5v11l9-5.5z" fill="currentColor" stroke="none"/></svg>',
 'pause': '<svg viewBox="0 0 20 20" class="i" aria-hidden="true"><path d="M6 4.5h2.8v11H6zM11.2 4.5H14v11h-2.8z" fill="currentColor" stroke="none"/></svg>',
 'bell': ic('<path d="M5 14.5V9a5 5 0 0 1 10 0v5.5l1.5 1.5h-13z"/><path d="M8.5 17.5a1.6 1.6 0 0 0 3 0"/>'),
 'mail': ic('<rect x="2.5" y="4.5" width="15" height="11" rx="2"/><path d="m3 5.5 7 5.5 7-5.5"/>', 'i sm'),
 'laptop': ic('<rect x="4" y="4.5" width="12" height="8.5" rx="1.2"/><path d="M2 15.5h16"/>', 'i sm'),
 'clock': ic('<circle cx="10" cy="10" r="7.5"/><path d="M10 6v4l2.5 2"/>', 'i sm'),
 'note': ic('<path d="M5 3.5h7l3 3v10H5z"/><path d="M12 3.5v3h3M7.5 10h5M7.5 13h5"/>', 'i sm'),
}
OK = '<span class="ok">' + I['check'] + '</span>'

# The "Prototype" label-plus-buttons strip, the same affordance the desktop call pages and
# outcome-email.html use, sized for a phone. Pass it to page(extra_head=...) on any screen
# that uses `protos(...)`.
PROTO_CSS = ('<style>.protos{display:flex;align-items:center;flex-wrap:wrap;gap:8px;padding:4px 2px;'
             'font-size:var(--fs-sm);line-height:18px;color:var(--mute)}'
             '.protos>span{font-weight:var(--fw-medium)}</style>')
def protos(*items):
    """items are (id, label) pairs; the page's own script wires each button by id."""
    return ('<div class="protos"><span>Prototype</span>'
            + ''.join(f'<button class="btn sm" id="{i}" type="button">{l}</button>' for i, l in items)
            + '</div>')

def cbar(step, label):
    segs = ''.join('<i class="%s"></i>' % ('d' if k < step else ('n' if k == step else '')) for k in range(4))
    return f'<div class="prog"><div class="segs" aria-hidden="true">{segs}</div><span>{label}</span></div>'

CTOP = ('<header class="abar"><span class="lg">N</span><div class="who"><b>Northwind Routing</b><small>Account Executive, Mid-Market · first interview</small></div>'
        '<div class="end"><a class="ibtn" href="#" data-note="Opens a reply to Dana Whitfield." aria-label="Write to Dana">' + I['mail'] + '</a></div></header>')

def ios_nav(back='Inbox'):
    return ('<div class="im-nav"><a class="im-back" href="#" data-note="Sam’s other mail isn’t part of the phone screens. The desktop prototype has the full inbox.">'
            '<svg viewBox="0 0 12 21" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2 2.5 10.5 10 19"/></svg>' + back + '</a>'
            '<div class="im-arw"><span class="off"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 15 7-7 7 7"/></svg></span>'
            '<span><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 9 7 7 7-7"/></svg></span></div></div>')
IOS_TB = ('<div class="im-tb" aria-hidden="true">'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 21V4M5.5 4.5h12l-2.5 4.5 2.5 4.5h-12"/></svg>'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M3 7.5A1.5 1.5 0 0 1 4.5 6h4.3l2 2h8.7A1.5 1.5 0 0 1 21 9.5v8a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5z"/></svg>'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="5" rx="1.2"/><path d="M4.5 9v9.5A1.5 1.5 0 0 0 6 20h12a1.5 1.5 0 0 0 1.5-1.5V9M10 13h4"/></svg>'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 6 4 11.5 9.5 17"/><path d="M4.5 11.5H14a6 6 0 0 1 6 6v1"/></svg>'
          '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4.5H6.5a2.5 2.5 0 0 0-2.5 2.5v10.5a2.5 2.5 0 0 0 2.5 2.5H17a2.5 2.5 0 0 0 2.5-2.5V13"/><path d="M17.8 3.7a1.9 1.9 0 0 1 2.7 2.7L12.3 14.6 9 15.5l.9-3.3z"/></svg></div>')

# ======================================================================
# Candidate
# ======================================================================

page('invite.html', 'Sam gets the invite', ios=True, cls='ios', body=(
 '<div class="im">' + ios_nav() +
 '<div class="im-body">'
 '<div class="im-from"><span class="im-av">DW</span><div class="im-fm"><b>Dana Whitfield <span>10:14 am</span></b><small>To: Sam Rivera</small></div></div>'
 '<div class="im-subj">Your first interview for Account Executive at Northwind</div>'
 '<div class="im-txt"><p>Hi Sam,</p><p>Thanks for applying. The next step is a short practice call, then a 7-minute call with an AI buyer. You can do both on your own time, on a laptop or a phone.</p>'
 '<p>Practice opens today and is never scored. The scored call opens on Mon, Nov 16. Before it starts, you’ll read how it works and agree to it.</p>'
 '<p>If you’d like extra time, captions, a text version or a person to interview you, reply to this email.</p><p>Dana</p></div>'
 '<div class="im-cta"><dl><div><dt>Practice</dt><dd>Open now, as often as you like</dd></div><div><dt>Scored call</dt><dd>Opens Mon, Nov 16 · 7 min</dd></div><div><dt>No account needed</dt><dd>The link is just for you</dd></div></dl>'
 '<a class="im-btn" href="notice.html">Open your interview</a></div>'
 '<button class="im-att" type="button" data-note="The notice PDF has the same text as the next screen."><span class="pdf">PDF</span><span><b>Candidate notice.pdf</b><small>1 page</small></span></button>'
 '<div class="im-sig">Dana Whitfield · Recruiter, Northwind Routing · Sent with PM</div>'
 '</div>' + IOS_TB + '</div>'))

page('notice.html', 'How this interview works', body=(
 CTOP + cbar(0, 'Step 1 of 4 · Notice') +
 '<main class="pg has-bar">'
 '<div class="ph"><h1>How this interview works</h1><p>What happens, what’s scored, and who decides.</p></div>'
 '<section class="card"><div class="ch"><h2>What happens</h2></div><div class="cb ink2">'
 '<p>About 7 minutes with an AI buyer. Practice as often as you like; one call is scored.</p>'
 '<p>A person on our hiring team reviews every result and makes the decision.</p></div></section>'
 '<section class="card"><div class="ch"><h2>What gets scored</h2><span class="meta">Same for everyone</span></div>'
 '<div class="row"><span class="num">1</span><div class="tx"><b>Discovery</b><small>Finds the real problem before pitching anything</small></div></div>'
 '<div class="row"><span class="num">2</span><div class="tx"><b>Handling doubt</b><small>Stays with a concern until the buyer says it’s answered</small></div></div>'
 '<div class="row"><span class="num">3</span><div class="tx"><b>Getting a next step</b><small>Asks for a specific, dated next step</small></div></div></section>'
 '<section class="card"><div class="ch"><h2>Never scored</h2></div><div class="cb"><div class="tags"><span class="tag">Your voice</span><span class="tag">Your accent</span><span class="tag">Pauses and “um”</span><span class="tag">Your face (there’s no video)</span><span class="tag">Practice calls</span></div></div></section>'
 '<section class="card"><div class="ch"><h2>What to know</h2></div>'
 '<div class="kv"><span>Practice</span><b>Unlimited. Never scored, never shared.</b></div>'
 '<div class="kv"><span>Scored call</span><b>One call, 7 minutes. Opens Mon, Nov 16.</b></div>'
 '<div class="kv"><span>Who decides</span><b>Marcus Lee, the hiring manager, with Dana Whitfield</b></div>'
 '<div class="kv"><span>Your recording</span><b>Kept 12 months, then deleted. Ask Dana to delete it sooner.</b></div></section>'
 '<a class="card row" href="ask.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Request an accommodation</b><small>Extra time, captions, a text version or a person</small></div>' + I['chev'] + '</a>'
 '<p class="foot">Interview run with PM for Northwind Routing.</p>'
 '</main>'
 '<div class="bbar"><label class="ck" id="okl"><input type="checkbox" id="ok"><span>I’ve read this and I agree to take the scored call.</span></label>'
 '<a class="btn pri block" id="go" href="buyer.html" aria-disabled="true">Continue to practice</a></div>'),
 script="""var ok=document.getElementById('ok'),go=document.getElementById('go'),l=document.getElementById('okl');
function u(){M.gate(go,ok.checked);l.classList.toggle('on',ok.checked);if(ok.checked)M.set('agreed',1);}
ok.checked=!!M.get('agreed');ok.onchange=u;u();""")

page('ask.html', 'Request an accommodation', body=(
 CTOP + cbar(0, 'Step 1 of 4 · Notice') +
 '<main class="pg has-bar">'
 '<div class="ph"><h1>Request an accommodation</h1><p>It doesn’t affect your score. Marcus never sees it.</p></div>'
 '<div data-when="form" class="cks" role="group" aria-label="What you need">'
 '<label class="ck"><input type="checkbox" name="a" value="Extra time"><span>Extra time on the scored call<small>Up to 5 more minutes</small></span></label>'
 '<label class="ck on"><input type="checkbox" name="a" value="Live captions" checked><span>Live captions<small>On every call, practice and scored</small></span></label>'
 '<label class="ck"><input type="checkbox" name="a" value="A text version"><span>A text version of the call<small>You type, the buyer types back</small></span></label>'
 '<label class="ck"><input type="checkbox" name="a" value="A person"><span>A person to interview me instead<small>Dana sets up a call with someone on the team</small></span></label>'
 '<div class="field" style="margin-top:8px"><label class="lbl" for="why">Anything Dana should know? <span class="muted">Optional</span></label><textarea class="ta" id="why" placeholder="For example: I’m hard of hearing on calls."></textarea></div>'
 '</div>'
 '<div data-when="sent" style="display:flex;flex-direction:column;gap:12px">'
 '<div class="ban good">' + OK + '<div><b>Sent to Dana</b><span id="what">Live captions</span></div></div>'
 '<section class="card"><div class="ch"><h2>What happens now</h2></div>'
 '<div class="kv"><span>Who answers</span><b>Dana Whitfield, recruiter</b></div>'
 '<div class="kv"><span>By when</span><b>Wed, Nov 4. You’ll get an email.</b></div>'
 '<div class="kv"><span>Meanwhile</span><b>Practice is open. Your scored call waits until Dana answers.</b></div></section>'
 # Only a candidate who actually asked for a text version is offered one, and only after Dana
 # has answered. The prototype button below stands in for her reply.
 + protos(('txgo', 'Dana approves the text version')).replace('<div class="protos"', '<div class="protos" id="txp" hidden') +
 '<section class="card" id="txcard" hidden><div class="ch"><h2>Your typed interview</h2><span class="meta">Dana approved it</span></div>'
 '<div class="cb ink2"><p>You’ll do the same interview by typing instead of speaking. Same buyer, same situation, same three skills, one attempt.</p></div>'
 '<a class="row" href="text-call.html"><div class="tx"><b>Open your typed interview</b><small>No clock. Most take 15 to 20 minutes.</small></div>' + I['chev'] + '</a></section>'
 '</div>'
 '</main>'
 '<div class="bbar" data-when="form"><button class="btn pri block" id="send">Send to Dana</button><a class="btn ghost block" href="notice.html">Back to the notice</a></div>'
 '<div class="bbar" data-when="sent"><a class="btn pri block" href="notice.html">Back to the notice</a></div>'),
 extra_head=PROTO_CSS,
 script="""var bx=[].slice.call(document.querySelectorAll('input[name=a]')),send=document.getElementById('send');
function u(){var n=bx.filter(function(b){return b.checked});bx.forEach(function(b){b.closest('.ck').classList.toggle('on',b.checked)});send.disabled=!n.length;return n;}
bx.forEach(function(b){b.onchange=u});u();
send.onclick=function(){var n=u().map(function(b){return b.value});M.set('ask',n);document.getElementById('what').textContent=n.join(', ');M.state('sent');};
var txp=document.getElementById('txp'),txcard=document.getElementById('txcard');
function tx(){var n=M.get('ask',['Live captions']),asked=n.indexOf('A text version')>=0,ok=asked&&M.get('text-ok');
 txcard.hidden=!ok;txp.hidden=!asked||!!ok;}
document.getElementById('txgo').onclick=function(){M.set('text-ok',1);tx();M.toast('Dana approved it. Your typed interview is open.');};
M.onState(function(s){if(s==='sent'){var n=M.get('ask',['Live captions']);document.getElementById('what').textContent=n.join(', ');tx();}});""")

# ---------- the typed interview ----------
# Offered to a candidate who asked for "a text version of the call" and had it approved.
# It is the SAME test as the voice call: same buyer, same situation, same medium difficulty,
# same three skills, one attempt. Jordan's turns are the voice call's turns (see TR below) and
# Sam's three scored moments are word for word the same, so the two can be read side by side.
# There is no countdown: typing is slower than speaking, so a seven-minute clock would quietly
# make this a harder test. The clock counts UP and the interview ends when Jordan is done.
# The elapsed times below are what a typed exchange actually takes — 15:40 in all.
TEXT_LINES = json.dumps([
 [12,'Jordan','Jordan Ellis. I’ve got your message, go ahead.'],
 [48,'You','Thanks, Jordan. I’m Sam with Northwind Routing. Is now a good time to go back and forth?'],
 [70,'Jordan','Now’s fine. I’m between depots, so keep them short.'],
 [115,'You','Fair. I saw you’re running about 120 vans out of two depots. How are you planning routes today?'],
 [140,'Jordan','A spreadsheet and two dispatchers who’ve been here longer than me.'],
 [185,'You','And when a route goes wrong, who hears about it first?'],
 [198,'Jordan','Me. Usually from a customer.'],
 [220,'Jordan','Before you go further — we tried a routing tool last year. It didn’t stick. So I’m skeptical.'],
 [265,'You','That’s useful to know. How long did you run it?'],
 [280,'Jordan','About four months. Then the drivers stopped using it.'],
 [335,'You','I’d like to understand what you need before I say anything about what we do. Is that okay?'],
 [355,'Jordan','Okay. You have my attention for a few minutes.'],
 [410,'You','Before I tell you about us, what went wrong with the one you tried?','Discovery'],
 [430,'Jordan','Honestly? It didn’t listen to the drivers. They know which roads flood.'],
 [485,'You','So if a driver could flag a road and the routes changed that day, would they trust it?'],
 [500,'Jordan','Maybe. If it actually listened to them.'],
 [545,'You','How often does flooding change a route in a normal month?'],
 [565,'Jordan','In spring, every week. We lose half a day each time.'],
 [590,'Jordan','Every vendor says their system is smart. The last one said that too.'],
 [645,'You','I hear that. What would you need to see to believe this one is different?'],
 [660,'Jordan','Drivers using it after the first month. That’s it.'],
 [750,'You','Then let’s start there. Your drivers flag the roads they know, and the routes update the same day. You told me that’s where the last tool lost them, so that’s what we’d prove first.','Handling doubt'],
 [775,'Jordan','That I could take to my team. I’m not signing anything this week, though.'],
 [820,'You','Understood. Who else would need to see it work?'],
 [835,'Jordan','Our ops manager, Kim. She runs the depots day to day.'],
 [855,'Jordan','Send me something and I’ll pass it on.'],
 [920,'You','I’d rather show Kim directly. Could we do 30 minutes with her on Tuesday at 10?','Getting a next step'],
 [940,'Jordan','Tuesday at 10 works. Put it on my calendar and copy her.'],
])
TEXT_CSS = ('<style>'
 '.tth{display:flex;flex-direction:column;gap:10px}'
 '.tm{max-width:88%;align-self:flex-start;border-radius:var(--r-lg);padding:10px 12px;background:var(--surface);line-height:20px}'
 '.tm.you{align-self:flex-end;background:var(--primary);color:var(--on-primary)}'
 '.tm small{display:flex;gap:8px;font-size:var(--fs-sm);line-height:16px;color:var(--mute);margin-bottom:2px}'
 '.tm.you small{color:var(--track)}'
 '.tm .mo{margin-left:auto;font-weight:var(--fw-strong);color:var(--warn-text)}'
 '.tm.you .mo{color:var(--warn-bg)}'
 '.twr{display:flex;align-items:center;gap:6px;padding:0 4px;color:var(--mute);font-size:var(--fs-sm);line-height:18px}'
 '.twr i{width:5px;height:5px;border-radius:50%;background:var(--info);animation:t-b 1.2s ease-in-out infinite}'
 '.twr i:nth-child(2){animation-delay:.2s}.twr i:nth-child(3){animation-delay:.4s;margin-right:4px}'
 '@keyframes t-b{0%,100%{opacity:.25}50%{opacity:1}}'
 '.tbx{display:flex;gap:8px;align-items:flex-end}'
 '.tbx .ta{flex:1;min-height:52px;min-width:0}'
 '.tel{display:flex;align-items:baseline;gap:8px;padding:0 2px}'
 '.tel b{font-family:var(--mono);font-variant-numeric:tabular-nums;font-size:var(--fs-xl);line-height:26px}'
 '</style>')

page('text-call.html', 'Typed interview', body=(
 CTOP + cbar(2, 'Step 3 of 4 · Scored call') +
 '<main class="pg has-bar">'
 # ----- before -----
 '<div data-when="before"><div class="ph"><div class="tags"><span class="tag dark">Scored</span><span class="tag">One attempt</span><span class="tag beige">By typing</span></div>'
 '<h1>Your typed interview</h1><p>Jordan writes, you write back. Dana approved this instead of the spoken call.</p></div></div>'
 '<section class="card" data-when="before"><div class="ch"><h2>Same test, in typing</h2><span class="meta">Why it’s the same</span></div><div class="cb ink2">'
 '<p>Jordan Ellis runs the same situation at the same difficulty, and PM scores the same three skills: discovery, handling doubt and getting a next step. One attempt, like everyone else in this role.</p>'
 '<p>There’s no countdown. Typing is slower than speaking, so a seven-minute clock would make this a harder test. It ends when Jordan’s situation is done.</p></div></section>'
 '<section class="card" data-when="before"><div class="ch"><h2>Never scored</h2></div><div class="cb">'
 '<div class="tags"><span class="tag">How fast you type</span><span class="tag">Spelling and typos</span><span class="tag">Your grammar</span><span class="tag">How long you take to reply</span><span class="tag">Practice calls</span></div>'
 '<p class="small ink2" style="margin-top:10px">Write the way you’d talk. You can edit a message before you send it, and only what you send counts.</p></div></section>'
 '<section class="card" data-when="before"><div class="ch"><h2>What to know</h2></div>'
 '<div class="kv"><span>Time</span><b>No limit. Most take 15 to 20 minutes.</b></div>'
 '<div class="kv"><span>Attempts</span><b>One, the same as the spoken call</b></div>'
 '<div class="kv"><span>If you lose signal</span><b>Every message is saved. Open your link again and pick up where you left off.</b></div>'
 '<div class="kv"><span>Your transcript</span><b>Kept 12 months, then deleted</b></div></section>'
 # ----- live and done -----
 '<div class="tel" data-when="live done"><span class="av blue">JE</span><div style="flex:1;min-width:0"><b class="small" style="display:block;font-weight:var(--fw-strong)">Jordan Ellis</b>'
 '<span class="small muted">Head of operations · 120 vans · medium</span></div><b id="el">00:00</b><span class="small muted">elapsed</span></div>'
 '<div data-when="done" class="ban good">' + OK + '<div><b>Your typed interview is in</b>'
 '<span id="endw">Jordan got to a next step, so there’s nothing left to answer.</span></div></div>'
 '<div class="tth" id="th" data-when="live done" aria-live="polite"></div>'
 '</main>'
 '<div class="bbar" data-when="before"><button class="btn pri block" id="go">Start typed interview</button>'
 '<p class="hint">Nothing is timed. Take as long as you need to think.</p></div>'
 '<div class="bbar" data-when="live">'
 '<div class="tbx"><textarea class="ta" id="say" rows="2" placeholder="Write to Jordan"></textarea>'
 '<button class="btn pri" id="send">Send</button></div>'
 + protos(('psend', 'Send Sam’s answer'), ('pskip', 'Skip to the end')) +
 '<button class="btn ghost block" data-sheet="endsh">End interview</button></div>'
 '<div class="bbar" data-when="done"><a class="btn pri block" href="done.html">Finish and see what happens next</a></div>'
 '<div class="sheet" id="endsh" role="dialog" aria-label="End the typed interview"><div class="grab"></div><div class="sh"><h2>End your typed interview?</h2></div>'
 '<div class="sb"><p class="ink2">You have one attempt. If you end now, Northwind gets the exchange as it is. Jordan hasn’t finished his situation, so there’s more to answer.</p></div>'
 '<div class="sf"><button class="btn danger block" id="endnow">End and submit</button><button class="btn block" data-sheet="endsh">Keep writing</button></div></div><div class="scrim"></div>'),
 extra_head=PROTO_CSS + TEXT_CSS,
 script="""var L=%s,k=0,t=0,tick=null,live=false,wait=null;
var th=document.getElementById('th'),el=document.getElementById('el'),say=document.getElementById('say'),send=document.getElementById('send');
function mm(n){n=Math.max(0,Math.round(n));return (n<600?'0':'')+Math.floor(n/60)+':'+(n%%60<10?'0':'')+n%%60}
function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
function add(l){var d=document.createElement('div');d.className='tm'+(l[1]==='You'?' you':'');
 d.innerHTML='<small><span>'+l[1]+'</span><span>'+mm(l[0])+'</span>'+(l[3]?'<span class="mo">'+l[3]+'</span>':'')+'</small>'+esc(l[2]);
 th.appendChild(d);M.view.scrollTop=M.view.scrollHeight;}
function at(n){if(n>t){t=n;el.textContent=mm(t);}}
function run(){clearInterval(tick);tick=setInterval(function(){if(!live)return;var n=L[k]?L[k][0]:t;if(t<n){t+=1;el.textContent=mm(t);}},1000/6);}
function waiting(on){if(wait){wait.remove();wait=null;}if(!on)return;
 wait=document.createElement('div');wait.className='twr';wait.innerHTML='<i></i><i></i><i></i>Jordan is writing. You can keep typing while you wait.';
 th.appendChild(wait);M.view.scrollTop=M.view.scrollHeight;}
function jordan(){if(!live)return;if(!L[k]||L[k][1]!=='Jordan'){ask();return;}
 waiting(true);setTimeout(function(){if(!live)return;waiting(false);
  while(L[k]&&L[k][1]==='Jordan'){at(L[k][0]);add(L[k]);k++;}
  if(!L[k]){finish(true);return;}ask();},1300);}
/* The reader is Sam, so Sam's next line is put in the box. Send it, edit it or write your own. */
function ask(){if(!L[k])return;say.value=L[k][2];say.disabled=false;send.disabled=false;}
function fire(){if(!live||!L[k]||L[k][1]!=='You')return;var v=say.value.trim();if(!v)return;
 at(L[k][0]);add([L[k][0],'You',v,L[k][3]]);k++;say.value='';say.disabled=true;send.disabled=true;jordan();}
send.onclick=fire;document.getElementById('psend').onclick=fire;
say.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();fire();}});
document.getElementById('pskip').onclick=function(){if(!live)return;waiting(false);while(L[k]){at(L[k][0]);add(L[k]);k++;}finish(true);};
document.getElementById('go').onclick=function(){M.state('live')};
document.getElementById('endnow').onclick=function(){M.sheet('endsh',false);finish(false);};
function finish(natural){live=false;clearInterval(tick);waiting(false);
 M.set('typed',mm(t));M.set('typed-early',natural?0:1);
 document.getElementById('endw').textContent=natural
  ?'Jordan got to a next step, so there’s nothing left to answer. Northwind gets the whole exchange, '+mm(t)+' of typing.'
  :'You ended it before Jordan was done. Northwind gets the exchange as it is, '+mm(t)+' of typing.';
 M.state('done');M.toast(natural?'Jordan is done. Your interview is complete.':'Your interview was submitted at '+mm(t)+'.');}
M.onState(function(s){
 if(s==='before'){live=false;clearInterval(tick);k=0;t=0;th.innerHTML='';el.textContent='00:00';}
 if(s==='live'){if(!th.children.length){live=true;say.disabled=true;send.disabled=true;run();M.toast('Your typed interview has started. There’s no clock.');jordan();}}
 if(s==='done'){if(!th.children.length){while(L[k]){at(L[k][0]);add(L[k]);k++;}}}
});""" % TEXT_LINES)

page('buyer.html', 'Meet your buyer', body=(
 CTOP + cbar(1, 'Step 2 of 4 · Practice') +
 '<main class="pg has-bar">'
 '<div class="ph"><h1>Meet your buyer</h1><p>You’ll sell to Jordan in practice and in your scored call.</p></div>'
 '<section class="card"><div class="row" style="min-height:72px"><span class="av blue" style="width:48px;height:48px">JE</span><div class="tx"><b>Jordan Ellis</b><small>Head of operations · regional delivery company · 120 vans</small></div></div>'
 '<div class="cb"><div class="tags"><span class="tag">Skeptical</span><span class="tag">Tried a tool before</span><span class="tag">Medium</span></div></div>'
 '<div class="kv"><span>You’re selling</span><b>Route-planning software for regional delivery fleets</b></div>'
 '<div class="kv"><span>Your goal</span><b>Find out what Jordan needs and agree on a next step, if there is one</b></div>'
 '<div class="kv"><span>How Jordan talks</span><b>Short answers. Waits for you to ask. Warms up if you listen.</b></div></section>'
 '<section class="card" id="mic"><div class="ch"><h2>Check your mic</h2>'
 '<span class="meta" data-when="ok"><span class="tag green">Working</span></span></div>'
 '<div class="cb">'
 '<div data-when="idle asking"><p class="ink2">Say a sentence out loud. Headphones work best.</p><button class="btn block" id="chk" style="margin-top:12px">' + I['mic'] + 'Check my mic</button></div>'
 '<div data-when="ok"><div style="display:flex;align-items:center;gap:12px"><div class="meter live" id="meter" aria-label="Mic level">' + '<i></i>'*14 + '</div><span class="small ink2">iPhone microphone</span></div><p class="small muted" style="margin-top:8px">We can hear you.</p></div>'
 '<div data-when="blocked" class="ban danger">' + I['alert'] + '<div><b>Your mic is blocked for this site</b>'
 '<span>On iPhone Safari: tap <b>aA</b> in the address bar, then Website Settings, then Microphone, then Allow.</span><br><span>On Android Chrome: tap the lock icon by the address, then Permissions, then Microphone.</span>'
 '<button class="btn sm" id="again">I changed it, check again</button></div></div>'
 '<div data-when="silent" class="ban warn">' + I['alert'] + '<div><b>We can’t hear anything</b>'
 '<span>Check that your headphones are connected and their mic isn’t muted. If you’re on a call in another app, end it first.</span>'
 '<button class="btn sm" id="again2">Check again</button></div></div>'
 '</div></section>'
 '<section class="card"><div class="ch"><h2>Good to know</h2></div><div class="cb ink2">'
 '<p>Jordan waits through pauses and “um”. Take your time.</p><p>Keep this screen open; switching apps ends the call.</p></div></section>'
 '</main>'
 # fake permission prompt
 '<div data-when="asking" style="position:fixed;inset:0;z-index:45;background:var(--overlay);display:grid;place-items:center;padding:24px">'
 '<div role="dialog" aria-label="Browser permission" style="background:var(--surface);border-radius:var(--r-lg);width:270px;text-align:center;overflow:hidden;box-shadow:var(--shadow-pop)">'
 '<div style="padding:18px 16px 14px"><b style="display:block">“pm-app-one-kappa.vercel.app” would like to use your microphone</b><p class="small muted" style="margin-top:4px">Your browser asks this, not PM.</p></div>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line2)"><button style="min-height:44px;color:var(--info)" id="deny">Don’t Allow</button><button style="min-height:44px;color:var(--info);font-weight:var(--fw-strong);border-left:1px solid var(--line2)" id="allow">Allow</button></div></div></div>'
 '<div class="bbar"><a class="btn pri block" id="start" href="practice.html" aria-disabled="true">Start a practice call</a><p class="hint" id="hint">Check your mic first.</p></div>'),
 script="""var start=document.getElementById('start'),hint=document.getElementById('hint'),mt;
document.getElementById('chk').onclick=function(){M.state('asking')};
document.getElementById('allow').onclick=function(){M.state('ok')};
document.getElementById('deny').onclick=function(){M.state('blocked')};
document.getElementById('again').onclick=function(){M.state('asking')};
document.getElementById('again2').onclick=function(){M.state('ok')};
M.onState(function(s){if(s!=='idle'&&s!=='asking')document.getElementById('mic').scrollIntoView({block:'center'});var ok=s==='ok';M.gate(start,ok);hint.hidden=ok;if(ok)M.set('mic',1);
 clearInterval(mt);if(ok){var bars=document.querySelectorAll('#meter i'),t=0;mt=setInterval(function(){t++;bars.forEach(function(b,k){var v=Math.abs(Math.sin(t/3+k*.7))*(.35+.65*Math.abs(Math.sin(t/7)));b.style.height=Math.round(15+v*85)+'%';});},90);}});""")

# transcript (Sam's scored call) used for captions and the manager's review
TR = [
 ('00:04','Jordan',"Jordan Ellis. You've got the call, go ahead."),
 ('00:09','Sam',"Thanks, Jordan. I'm Sam with Northwind Routing. I'll keep this short. Is now still a good time?"),
 ('00:16','Jordan',"I have ten minutes. Maybe less."),
 ('00:21','Sam',"Fair. I saw you're running about 120 vans out of two depots. How are you planning routes today?"),
 ('00:31','Jordan',"A spreadsheet and two dispatchers who've been here longer than me."),
 ('00:47','Sam',"And when a route goes wrong, who hears about it first?"),
 ('00:53','Jordan',"Me. Usually from a customer."),
 ('01:20','Jordan',"Look, we tried a routing tool last year. It didn't stick. So I'm skeptical."),
 ('01:34','Sam',"That's useful to know. How long did you run it?"),
 ('01:40','Jordan',"About four months. Then the drivers stopped using it."),
 ('02:15','Sam',"I'd like to understand what you need before I say anything about what we do. Is that okay?"),
 ('02:41','Jordan',"Okay. You have my attention for a few minutes."),
 ('03:12','Sam',"Before I tell you about us, what went wrong with the one you tried?",'Discovery'),
 ('03:20','Jordan',"Honestly? It didn't listen to the drivers. They know which roads flood."),
 ('03:31','Sam',"So if a driver could flag a road and the routes changed that day, would they trust it?"),
 ('03:39','Jordan',"Maybe. If it actually listened to them."),
 ('04:02','Sam',"How often does flooding change a route in a normal month?"),
 ('04:09','Jordan',"In spring, every week. We lose half a day each time."),
 ('04:48','Jordan',"Every vendor says their system is smart. The last one said that too."),
 ('05:02','Sam',"I hear that. What would you need to see to believe this one is different?"),
 ('05:11','Jordan',"Drivers using it after the first month. That's it."),
 ('05:40','Sam',"Then let's start there. Your drivers flag the roads they know, and the routes update the same day. You told me that's where the last tool lost them, so that's what we'd prove first.",'Handling doubt'),
 ('05:58','Jordan',"That I could take to my team. I'm not signing anything this week, though."),
 ('06:06','Sam',"Understood. Who else would need to see it work?"),
 ('06:12','Jordan',"Our ops manager, Kim. She runs the depots day to day."),
 ('06:40','Jordan',"Send me something and I'll pass it on."),
 ('06:55','Sam',"I'd rather show Kim directly. Could we do 30 minutes with her on Tuesday at 10?",'Getting a next step'),
 ('07:00','Jordan',"Tuesday at 10 works. Put it on my calendar and copy her."),
]
TRJS = json.dumps([[a, b, c.replace("'", '’')] + list(rest) for (a, b, c, *rest) in TR])

PRACTICE_LINES = json.dumps([
 ['Jordan','Jordan Ellis. You’ve got the call, go ahead.'],
 ['Sam','Hi Jordan, I’m Sam with Northwind Routing. Thanks for taking the call.'],
 ['Jordan','Sure. What’s this about?'],
 ['Sam','We help delivery fleets plan routes. How do you plan yours today?'],
 ['Jordan','Spreadsheets, mostly. We had a tool. It didn’t work out.'],
 ['Sam','Had? What happened with it?'],
 ['Jordan','The drivers stopped using it after a few months.'],
 ['Sam','So the tool didn’t know what the drivers know.'],
 ['Jordan','Pretty much. They know which roads flood.'],
])

def call_ui(kind):
    scored = kind == 'scored'
    tag = '<span class="tag dark">Scored</span>' if scored else '<span class="tag">Practice · not scored</span>'
    return (
 '<div class="call">' + tag +
 '<div class="bigav" id="av">JE</div>'
 '<div class="who"><b>Jordan Ellis</b><small>AI buyer · Head of operations · medium</small></div>'
 '<span class="cstat" id="cst"><span class="dot"></span><span id="cstt">Not started</span></span>'
 '<div class="timer" id="tmr">00:00 <small>/ 07:00</small></div><div class="tbar"><i id="tbar"></i></div>'
 '<div class="caps" id="caps" aria-live="polite"><div class="cl"><span>Live captions</span><span>Only you see these</span></div><p id="cap" class="muted">Captions show here once the call starts.</p></div>'
 '</div>')

CALL_JS = """
var TOTAL=420,t=0,tick=null,li=0,LINES=%s,av=document.getElementById('av'),cst=document.getElementById('cst'),cstt=document.getElementById('cstt'),tmr=document.getElementById('tmr'),tb=document.getElementById('tbar'),cap=document.getElementById('cap');
function mm(n){n=Math.max(0,Math.round(n));return (n<600?'0':'')+Math.floor(n/60)+':'+(n%%60<10?'0':'')+n%%60}
function draw(){tmr.firstChild.nodeValue=mm(t)+' ';tb.style.width=(t/TOTAL*100)+'%%';}
function setLine(){var l=LINES[li%%LINES.length];cap.className='';cap.innerHTML='<b>'+l[0]+'</b>'+l[1];av.classList.toggle('talk',l[0]==='Jordan');}
function stop(){clearInterval(tick);tick=null;av.classList.remove('talk');}
function run(){stop();tick=setInterval(function(){t+=1;if(t%%4===0){li++;setLine();}draw();if(t>=TOTAL){stop();onEnd();}},1000/%s);}
function status(cls,txt){cst.className='cstat '+(cls||'');cstt.textContent=txt;}
"""

page('practice.html', 'Practice call', body=(
 CTOP + cbar(1, 'Step 2 of 4 · Practice') +
 '<main class="pg has-bar">' +
 '<div data-when="before" class="ban info">' + I['info'] + '<div><b>Keep this screen open</b>Locking your phone or switching apps ends the call.</div></div>'
 '<div data-when="away" class="ban warn">' + I['alert'] + '<div><b>The call ended when you left this screen</b>It stopped at 02:41. Practice doesn’t count, so you can start a new one any time.<button class="btn sm" id="newc">Start a new practice call</button></div></div>'
 '<div data-when="dropped" class="ban warn">' + I['alert'] + '<div><b>The call dropped at 03:05</b>That’s usually a weak connection. Move closer to Wi-Fi and start again. Practice doesn’t count.<button class="btn sm" id="newd">Start again</button></div></div>' + call_ui('practice') +
 '</main>'
 '<div class="cctl">'
 '<div class="cb2" data-when="before away dropped"><button class="rb go" id="go" aria-label="Start practice call">' + I['call'] + '</button>Start</div>'
 '<div class="cb2" data-when="connecting live"><button class="rb" id="mute" aria-label="Mute" aria-pressed="false">' + I['mic'] + '</button><span id="mutel">Mute</span></div>'
 '<div class="cb2" data-when="connecting live"><button class="rb end" id="end" aria-label="End call">' + I['phone'] + '</button>End</div>'
 '<div class="cb2" data-when="live"><button class="rb on" id="cc" aria-label="Captions" aria-pressed="true">' + I['cc'] + '</button>Captions</div>'
 '</div>'),
 script=CALL_JS % (PRACTICE_LINES, 4) + """
function onEnd(){location.href='notes.html';}
document.getElementById('go').onclick=function(){M.state('connecting')};
document.getElementById('newc').onclick=document.getElementById('newd').onclick=function(){M.state('connecting')};
document.getElementById('end').onclick=function(){stop();location.href='notes.html'};
var muted=false,mb=document.getElementById('mute');mb.onclick=function(){muted=!muted;mb.classList.toggle('on',muted);mb.setAttribute('aria-pressed',muted);mb.innerHTML=muted?%s:%s;document.getElementById('mutel').textContent=muted?'Unmute':'Mute';};
var ccb=document.getElementById('cc'),cc=true;ccb.onclick=function(){cc=!cc;ccb.classList.toggle('on',cc);ccb.setAttribute('aria-pressed',cc);document.getElementById('caps').style.visibility=cc?'':'hidden';};
M.onState(function(s){stop();
 if(s==='before'){t=0;li=0;draw();status('','Not started');cap.className='muted';cap.textContent='Captions show here once the call starts.';}
 if(s==='connecting'){t=0;li=0;draw();status('','Connecting to Jordan…');cap.className='muted';cap.textContent='Connecting…';setTimeout(function(){if(M.state()==='connecting')M.state('live');},1400);}
 if(s==='live'){status('live','On the call');setLine();run();}
 if(s==='away'){t=161;draw();status('bad','Call ended');cap.className='muted';cap.textContent='The call ended at 02:41.';}
 if(s==='dropped'){t=185;draw();status('bad','Call dropped');cap.className='muted';cap.textContent='The call dropped at 03:05.';}
});""" % (json.dumps(I['micoff']), json.dumps(I['mic'])))

page('notes.html', 'Your practice notes', body=(
 CTOP + cbar(1, 'Step 2 of 4 · Practice') +
 '<main class="pg has-bar">'
 '<div class="ph"><span class="eyebrow">Practice 1 · Nov 3 · 6 min</span><h1 style="margin-top:4px">How your practice went</h1><p>Not scores. Northwind never sees them.</p></div>'
 '<section class="card"><div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>You asked about the last tool before pitching</b><small>02:19 · Discovery</small><p class="small ink2" style="margin-top:6px">“Had? What happened with it?” got Jordan talking about the real problem. Keep doing this.</p></div></div></section>'
 '<section class="card"><div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>You named what Jordan meant</b><small>02:33 · Handling doubt</small><p class="small ink2" style="margin-top:6px">Saying the tool didn’t know what the drivers know showed you were listening.</p></div></div></section>'
 '<section class="card" style="border-color:var(--info-line-soft)"><div class="row" style="align-items:flex-start;background:var(--info-bg-soft)"><span class="num" style="width:20px;height:20px;background:var(--info);color:var(--on-primary)">→</span><div class="tx"><b>Try asking for a next step with a date</b><small>06:10 · Getting a next step</small><p class="small ink2" style="margin-top:6px">You ended with “I’ll send some info.” Jordan would have said yes to something specific. Next time, try: “Could we look at this with your ops manager on Tuesday?”</p></div></div></section>'
 '<section class="card"><div class="row"><div class="tx"><b>Practice 1</b><small>Nov 3 · 6 min</small></div><span class="end">Notes</span></div>'
 '<div class="row"><div class="tx"><b>Scored call</b><small>Opens Mon, Nov 16. We’ll email you.</small></div><span class="end">' + I['lock'] + '</span></div></section>'
 '</main>'
 '<div class="bbar"><a class="btn pri block" href="practice.html">Practice again</a><a class="btn ghost block" href="ready.html">See the scored call (opens Nov 16)</a></div>'))

page('ready.html', 'Before your scored call', body=(
 CTOP + cbar(2, 'Step 3 of 4 · Scored call') +
 '<main class="pg has-bar">'
 '<div class="ph"><div class="tags"><span class="tag dark">Scored</span><span class="tag">One attempt</span></div><h1>Before your scored call</h1><p>Up to 7 minutes with Jordan.</p></div>'
 '<section class="card"><div class="ch"><h2>Quick checks</h2><span class="meta">Check each one</span></div><div class="cb cks">'
 '<label class="ck"><input type="checkbox" class="rq"><span>I’m somewhere quiet</span></label>'
 '<label class="ck"><input type="checkbox" class="rq"><span>My phone has enough battery</span></label>'
 '<label class="ck"><input type="checkbox" class="rq"><span>Do Not Disturb is on<small>An incoming call ends this one</small></span></label>'
 '<label class="ck"><input type="checkbox" class="rq"><span>I’ll keep this screen open<small>Locking the phone or switching apps ends the call</small></span></label>'
 '</div></section>'
 '<section class="card"><div class="ch"><h2>What counts</h2></div>'
 '<div class="kv"><span>Scored</span><b>Discovery, handling doubt and getting a next step</b></div>'
 '<div class="kv"><span>Not scored</span><b>Your voice, accent, pauses and “um”</b></div>'
 '<div class="kv"><span>If the call drops</span><b>Reconnect once and pick up where you left off</b></div>'
 '<div class="kv"><span>Captions</span><b>On. Dana approved them Nov 4.</b></div></section>'
 '</main>'
 '<div class="bbar"><button class="btn pri block" id="hold" style="position:relative;overflow:hidden" disabled><span id="fill" style="position:absolute;left:0;top:0;bottom:0;width:0;background:var(--success)"></span><span style="position:relative" id="holdt">Hold to start your scored call</span></button>'
 '<p class="hint" id="hint">Check all four first.</p></div>'),
 script="""var rq=[].slice.call(document.querySelectorAll('.rq')),hold=document.getElementById('hold'),fill=document.getElementById('fill'),hint=document.getElementById('hint'),ht=document.getElementById('holdt');
rq.forEach(function(r){r.onchange=u});
function u(){var n=rq.filter(function(r){r.closest('.ck').classList.toggle('on',r.checked);return r.checked}).length;hold.disabled=n<4;hint.textContent=n<4?'Check all four first.':'Press and hold for a second. Letting go cancels.';}
u();var st=null,raf;
function down(e){if(hold.disabled)return;e.preventDefault();st=performance.now();ht.textContent='Keep holding…';(function f(){var p=Math.min(1,(performance.now()-st)/1200);fill.style.width=(p*100)+'%';if(p>=1){location.href='scored.html';return;}raf=requestAnimationFrame(f);})();}
function up(){if(st==null)return;cancelAnimationFrame(raf);st=null;fill.style.width='0';ht.textContent='Hold to start your scored call';}
hold.addEventListener('pointerdown',down);['pointerup','pointerleave','pointercancel'].forEach(function(ev){hold.addEventListener(ev,up)});
hold.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){if(st==null)down(e)}});hold.addEventListener('keyup',up);""")

page('scored.html', 'Scored call', body=(
 CTOP + cbar(2, 'Step 3 of 4 · Scored call') +
 '<main class="pg has-bar">' +
 '<div data-when="dropped" class="ban warn">' + I['alert'] + '<div><b>The call dropped at 04:12</b>You have one reconnect. Jordan picks up where you left off, and the time you lost doesn’t count.<button class="btn sm pri" id="rec">Reconnect</button></div></div>'
 '<div data-when="last" class="ban danger">' + I['alert'] + '<div><b>The call dropped again at 05:50</b>You’ve used your reconnect, so your call is saved up to here. If the problem was on our side or your connection, write to Dana. She can open another call.<button class="btn sm" id="wd" data-note="Opens a reply to Dana with the time of both drops filled in.">Write to Dana</button></div></div>' + call_ui('scored') +
 '</main>'
 '<div class="cctl" data-when="live">'
 '<div class="cb2"><button class="rb" id="mute" aria-label="Mute" aria-pressed="false">' + I['mic'] + '</button><span id="mutel">Mute</span></div>'
 '<div class="cb2"><button class="rb end" data-sheet="endsh" aria-label="End call">' + I['phone'] + '</button>End</div>'
 '<div class="cb2"><button class="rb on" id="cc" aria-label="Captions" aria-pressed="true">' + I['cc'] + '</button>Captions</div></div>'
 '<div class="bbar" data-when="dropped"><a class="btn ghost block" href="done.html">End the call and see what happens next</a></div>'
 '<div class="bbar" data-when="last"><a class="btn pri block" href="done.html">Finish</a></div>'
 '<div class="sheet" id="endsh" role="dialog" aria-label="End the scored call"><div class="grab"></div><div class="sh"><h2>End the scored call?</h2></div>'
 '<div class="sb"><p class="ink2">You can’t call again. Jordan has time for about <b id="left">3 minutes</b> more.</p></div>'
 '<div class="sf"><a class="btn danger block" href="done.html">End the call</a><button class="btn block" data-sheet="endsh">Keep talking</button></div></div><div class="scrim"></div>'),
 script=(CALL_JS % (TRJS, 3)).replace("var l=LINES[li%LINES.length];", "var l=LINES[li%LINES.length];l=[l[1],l[2]];") + """
function onEnd(){location.href='done.html';}
var muted=false,mb=document.getElementById('mute');mb.onclick=function(){muted=!muted;mb.classList.toggle('on',muted);mb.setAttribute('aria-pressed',muted);document.getElementById('mutel').textContent=muted?'Unmute':'Mute';};
var ccb=document.getElementById('cc'),cc=true;ccb.onclick=function(){cc=!cc;ccb.classList.toggle('on',cc);ccb.setAttribute('aria-pressed',cc);document.getElementById('caps').style.visibility=cc?'':'hidden';};
document.getElementById('rec').onclick=function(){M.set('recon',1);M.state('live');};
document.querySelector('[data-sheet=endsh]').addEventListener('click',function(){document.getElementById('left').textContent=Math.max(1,Math.round((TOTAL-t)/60))+' minute'+(Math.round((TOTAL-t)/60)===1?'':'s');});
function seek(sec){t=sec;li=0;while(li<LINES.length-1){var p=LINES[li+1][0].split(':');if(+p[0]*60+ +p[1]>t)break;li++;}draw();}
M.onState(function(s){stop();
 if(s==='live'){seek(M.get('recon')?252:200);status('live','On the call · scored');setLine();run();}
 if(s==='dropped'){seek(252);status('bad','Call dropped');cap.className='muted';cap.textContent='Reconnect to pick up where you left off.';}
 if(s==='last'){seek(350);status('bad','Call ended');cap.className='muted';cap.textContent='Your call is saved up to 05:50.';}
});""")

page('done.html', 'Your scored call is complete', body=(
 CTOP + cbar(4, 'Done') +
 '<main class="pg">'
 '<div class="ph"><span class="ok" style="width:40px;height:40px;margin-bottom:12px"><svg viewBox="0 0 12 12" style="width:20px;height:20px"><path d="m2.5 6.3 2.2 2.2L9.5 3.7"/></svg></span><h1>Your scored call is complete</h1><p>Recorded and sent to Northwind’s hiring team. Dana writes to you by Tue, Nov 24.</p></div>'
 '<section class="card"><div class="ch"><h2>What happens next</h2></div>'
 '<div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>Scored call finished</b><small>Today, 9:12 am · 7 minutes with Jordan Ellis</small></div></div>'
 '<div class="row" style="align-items:flex-start"><span class="ring"></span><div class="tx"><b>A person reviews your call</b><small>Marcus Lee listens and decides. This week.</small></div></div>'
 '<div class="row" style="align-items:flex-start"><span class="ring"></span><div class="tx"><b>Dana writes to you</b><small>The decision and your call notes. By Tue, Nov 24.</small></div></div></section>'
 '<a class="card row" href="notes.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Your practice notes</b><small>Yours to keep. Northwind never sees them.</small></div>' + I['chev'] + '</a>'
 # outcome.html is the candidate's last screen and no page linked to it: it could only be reached
 # with the tour arrow or index.html?all. In the story it is six days away, so it is offered as
 # what it is - skipping ahead.
 '<a class="card row" href="outcome.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Prototype: skip ahead to Dana’s reply</b><small>What Sam gets on Mon, Nov 23.</small></div>' + I['chev'] + '</a>'
 '<section class="card"><div class="ch"><h2>One question</h2><span class="meta">Goes to PM, never to Northwind</span></div><div class="cb">'
 '<p class="ink2">How fair did this interview feel?</p>'
 '<div class="seg" style="grid-template-columns:repeat(5,1fr);margin-top:10px" id="fair">' + ''.join(f'<button type="button" aria-pressed="false">{n}</button>' for n in range(1, 6)) + '</div>'
 '<div style="display:flex;justify-content:space-between;margin-top:6px" class="small muted"><span>Not fair</span><span>Very fair</span></div>'
 '<p class="small" id="fairok" hidden style="margin-top:10px;color:var(--success-text)">Thanks. That goes to PM only.</p></div></section>'
 '<p class="foot">Your recording is kept 12 months, then deleted. Only the hiring team at Northwind hears it.</p>'
 '</main>'),
 script="""document.querySelectorAll('#fair button').forEach(function(b){b.onclick=function(){document.querySelectorAll('#fair button').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});document.getElementById('fairok').hidden=false;};});""")

page('outcome.html', 'Sam hears back', ios=True, cls='ios', body=(
 '<div class="im">' + ios_nav() +
 '<div class="im-body">'
 '<div class="im-from"><span class="im-av">DW</span><div class="im-fm"><b>Dana Whitfield <span>4:40 pm</span></b><small>To: Sam Rivera</small></div></div>'
 '<div class="im-subj" data-when="adv">Next step: final round at Northwind</div>'
 '<div class="im-subj" data-when="dec">Your interview for Account Executive at Northwind</div>'
 '<div class="im-txt" data-when="adv"><p>Hi Sam,</p><p>Thanks for taking the call with Jordan. Marcus Lee, our hiring manager, listened to it and would like to meet you for the final round.</p>'
 '<p>It’s 45 minutes with Marcus and one of our account executives, in person at our Chicago office or on video. Reply with two times that work for you next week.</p>'
 '<p>Your call notes are attached. They’re the same moments Marcus listened to.</p><p>Dana</p></div>'
 '<div class="im-txt" data-when="dec"><p>Hi Sam,</p><p>Thanks for taking the call with Jordan. Marcus Lee, our hiring manager, listened to it, and we’ve decided not to move forward for this role.</p>'
 '<p>Your call notes are attached. They show the moments Marcus listened to, so you can use them in other interviews.</p>'
 '<p>If you have questions about the decision, reply to this email and I’ll answer.</p><p>Dana</p></div>'
 '<button class="im-att" type="button" data-note="The call notes PDF isn’t built yet."><span class="pdf">PDF</span><span><b>Call notes, Sam Rivera.pdf</b><small>2 pages</small></span></button>'
 '<div class="im-sig">Dana Whitfield · Recruiter, Northwind Routing · Sent with PM</div>'
 '</div>' + IOS_TB + '</div>'),
 script="""var d=M.get('dec');if(d&&!new URLSearchParams(location.search).has('s'))M.state(d);""")

# ======================================================================
# Hiring manager
# ======================================================================
MTOP = lambda back=None, title='Account Executive, Mid-Market', sub='Northwind Routing · Req 114', bell=True: (
 '<header class="abar">' + (f'<a class="back" href="{back}" aria-label="Back">' + I['back'] + '</a>' if back else '<span class="pm"><i></i>PM</span>') +
 f'<div class="who"><b>{title}</b><small>{sub}</small></div>' +
 ('<div class="end"><a class="ibtn" href="#" data-note="2 new: Sam Rivera and Ama Owusu finished their calls." aria-label="Notifications">' + I['bell'] + '<span class="badge"></span></a><span class="av dark" aria-label="Marcus Lee">ML</span></div>' if bell else '') +
 '</header>')

page('join-email.html', 'Marcus is added to the role', ios=True, cls='ios', body=(
 '<div class="im">' + ios_nav() +
 '<div class="im-body">'
 '<div class="im-from"><span class="im-av">DW</span><div class="im-fm"><b>Dana Whitfield <span>7:48 am</span></b><small>To: Marcus Lee</small></div></div>'
 '<div class="im-subj">You’re on the Account Executive interviews</div>'
 '<div class="im-txt"><p>Hi Marcus,</p><p>I’ve added you to the first-round interviews for Account Executive, Mid-Market. Calls start finishing tomorrow.</p>'
 '<p>You can listen to each call and rate it before you see PM’s score. Then you advance or decline, and I write to the candidate.</p>'
 '<p>The link works once, for 7 days.</p><p>Dana</p></div>'
 '<div class="im-cta"><dl><div><dt>Role</dt><dd>Account Executive, Mid-Market</dd></div><div><dt>Your access</dt><dd>Reviewer</dd></div><div><dt>Link works until</dt><dd>Mon, Nov 23</dd></div></dl>'
 '<a class="im-btn" href="join.html">Join the role</a></div>'
 '<div class="im-sig">Sent from PM for Northwind Routing. Reply goes to Dana.</div>'
 '</div>' + IOS_TB + '</div>'))

page('join.html', 'Join the role', body=(
 # The only screen that used to hand-roll its header. Without a .who block the bar came out 52px
 # against everyone else's 57px, so stepping into the tour shifted every screen below it by 5px.
 MTOP(title='Join this role', sub='Dana Whitfield invited you', bell=False) +
 '<main class="pg has-bar">'
 '<div class="ph"><h1>Dana Whitfield added you to a role</h1><p>Join to listen to calls, rate them and decide.</p></div>'
 '<section class="card"><div class="kv"><span>Role</span><b>Account Executive, Mid-Market · Northwind Routing</b></div>'
 '<div class="kv"><span>Your access</span><b>Reviewer</b></div>'
 '<div class="kv"><span>You can</span><b>Listen to scored calls, rate each one, see PM’s score after you rate, and advance or decline</b></div>'
 '<div class="kv"><span>You won’t see</span><b>Practice calls, practice notes, candidates’ emails or what they asked Dana for</b></div></section>'
 '<section class="card" data-when="new"><div class="ch"><h2>Make your account</h2></div><div class="cb">'
 '<div class="field"><label class="lbl" for="em">Email</label><input class="in" id="em" value="marcus.lee@northwindrouting.com" readonly style="background:var(--bg);color:var(--ink2)"></div>'
 '<div class="field"><label class="lbl" for="nm">Your name</label><input class="in" id="nm" value="Marcus Lee" autocomplete="name"></div>'
 '<div class="field"><label class="lbl" for="pw">Password</label><input class="in" id="pw" type="password" autocomplete="new-password" placeholder="At least 10 characters"></div>'
 '</div></section>'
 '<section class="card" data-when="has"><div class="ch"><h2>Sign in to add this role</h2></div><div class="cb">'
 '<p class="small ink2" style="margin-bottom:12px">You already have a PM account with this email.</p>'
 '<div class="field"><label class="lbl" for="em2">Email</label><input class="in" id="em2" value="marcus.lee@northwindrouting.com" readonly style="background:var(--bg);color:var(--ink2)"></div>'
 '<div class="field"><label class="lbl" for="pw2">Password</label><input class="in" id="pw2" type="password" autocomplete="current-password"></div>'
 '</div></section>'
 '</main>'
 '<div class="bbar"><a class="btn pri block" href="home.html" data-when="new">Join and open the role</a><a class="btn pri block" href="home.html" data-when="has">Sign in and add this role</a><p class="hint">Only Dana and the role’s owner can change your access.</p></div>'))

page('home.html', 'Home', body=(
 MTOP() +
 '<main class="pg">'
 '<div class="ph"><h1>Good afternoon, Marcus</h1><p id="sum">3 calls to rate and 2 decisions to make.</p></div>'
 '<section class="card"><div class="ch"><h2>Calls to rate</h2><span class="meta" id="nr">3</span></div><div id="torate"></div></section>'
 '<section class="card"><div class="ch"><h2>Decisions to make</h2><span class="meta" id="nd">2</span></div><div id="todec"></div></section>'
 # A call PM couldn't score. There is nothing to rate, so it sits outside "Calls to rate".
 '<a class="card row" href="review.html?s=failed" style="border-top:1px solid var(--line)"><div class="tx"><b>Tomas Vrba’s call couldn’t be scored</b><small>Nothing to rate. His link is open again.</small></div>' + I['chev'] + '</a>'
 '<a class="card row" href="shortlist.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Shortlist</b><small>9 recommended of 39 who finished</small></div>' + I['chev'] + '</a>'
 '<div class="ban info">' + I['laptop'] + '<div>Interview setup, invites and the candidates table are on a laptop. On your phone you can rate and decide.</div></div>'
 '</main>'),
 script="""var R=M.get('rate-sam'),D=M.get('dec');
var torate=[['sam','Sam Rivera','Finished today, 9:12 am'],['ama','Ama Owusu','Finished today, 8:55 am'],['priya','Priya Nair','Finished yesterday, 3:27 pm']].filter(function(x){return !(x[0]==='sam'&&R)});
var todec=[['ben','Ben Carter','You said Lean yes · Nov 12'],['theo','Theo Grant','You said Lean no · Nov 12']];if(R&&!D)todec.unshift(['sam','Sam Rivera','You said '+({no:'No',lno:'Lean no',lyes:'Lean yes',yes:'Yes'})[R]+' · today']);
function row(x,href){return '<a class="row" href="'+href+'"'+(x[0]==='sam'?'':' data-note="In this prototype, Sam Rivera’s call is the one you can open."')+'><span class="av">'+x[1].split(' ').map(function(w){return w[0]}).join('')+'</span><div class="tx"><b>'+x[1]+'</b><small>'+x[2]+'</small></div>"""+I['chev'].replace('"','\\"')+"""</a>';}
document.getElementById('torate').innerHTML=torate.length?torate.map(function(x){return row(x,x[0]==='sam'?'review.html':'#')}).join(''):'<div class="cb muted">Nothing to rate.</div>';
document.getElementById('todec').innerHTML=todec.map(function(x){return row(x,x[0]==='sam'?'review.html?s=rated':'#')}).join('');
document.getElementById('nr').textContent=torate.length;document.getElementById('nd').textContent=todec.length;
document.getElementById('sum').textContent=torate.length+' call'+(torate.length===1?'':'s')+' to rate and '+todec.length+' decision'+(todec.length===1?'':'s')+' to make.';""")

SL = [
 ('sam','Sam Rivera','Strongest at discovery',(7.0,8.0),'Nov 17'),
 ('priya','Priya Nair','Strongest at next steps',(6.5,8.0),'Nov 16'),
 ('ama','Ama Owusu','Strongest at handling doubt',(6.0,7.5),'Nov 17'),
 ('rhea','Rhea Das','Even across skills',(6.0,7.0),'Nov 16'),
 ('nia','Nia Brooks','Strongest at discovery',(5.5,7.0),'Nov 13'),
 ('ben','Ben Carter','Strongest at next steps',(5.5,7.0),'Nov 12'),
 ('theo','Theo Grant','Strongest at handling doubt',(5.5,6.5),'Nov 12'),
 ('carmen','Carmen Ruiz','Strongest at discovery',(5.0,6.5),'Nov 11'),
 ('ian','Ian Walsh','Even across skills',(5.0,6.0),'Nov 10'),
]
page('shortlist.html', 'Shortlist', body=(
 MTOP('home.html', 'Shortlist', 'Account Executive, Mid-Market', bell=False) +
 '<main class="pg">'
 '<div class="ph"><h1>Shortlist</h1><p>9 recommended of 39 who finished. Rate a call to see PM’s score for it.</p></div>'
 '<div class="eyebrow" id="h1">Rate first · 3</div><section class="card" id="a"></section>'
 '<div class="eyebrow" id="h2" style="margin-top:8px">Rated · 6</div><section class="card" id="b"></section>'
 '<a class="card row" href="compare.html" style="margin-top:8px"><div class="tx"><b>Compare two calls</b><small id="cmps">Needs two calls you’ve rated</small></div>' + I['chev'] + '</a>'
 '<p class="foot">Ranked by the weighted midpoint of each skill range. Unrated calls are listed by name, so their order doesn’t hint at the score.</p>'
 '</main>'),
 script="""var SL=%s,R=M.get('rate-sam'),D=M.get('dec');
var unr=['ama','priya','sam'].filter(function(id){return !(id==='sam'&&R)});
function pos(r){return 'left:'+((r[0]-4)/6*100).toFixed(1)+'%%;width:'+((r[1]-r[0])/6*100).toFixed(1)+'%%'}
function f(n){return n.toFixed(1)}
function ini(n){return n.split(' ').map(function(w){return w[0]}).join('')}
var a=SL.filter(function(c){return unr.indexOf(c[0])>=0}).sort(function(x,y){return x[1]<y[1]?-1:1});
var b=SL.map(function(c,k){return c.concat([k+1])}).filter(function(c){return unr.indexOf(c[0])<0});
document.getElementById('a').innerHTML=a.map(function(c){return '<a class="row" href="'+(c[0]==='sam'?'review.html':'#')+'"'+(c[0]==='sam'?'':' data-note="In this prototype, Sam Rivera’s call is the one you can open."')+'><span class="av">'+ini(c[1])+'</span><div class="tx"><b>'+c[1]+'</b><small>Finished '+c[4]+'</small></div><span class="blind">Not rated</span></a>'}).join('')||'<div class="cb muted" style="padding-top:14px">You’ve rated every call.</div>';
document.getElementById('b').innerHTML=b.map(function(c){var tag=c[0]==='sam'&&D?'<span class="tag '+(D==='adv'?'green':'')+'" style="margin-left:6px;height:20px;font-size:var(--fs-sm)">'+(D==='adv'?'Final round':'Declined')+'</span>':'';
 return '<a class="row" href="'+(c[0]==='sam'?'review.html?s=rated':'#')+'"'+(c[0]==='sam'?'':' data-note="In this prototype, Sam Rivera’s call is the one you can open."')+'><span class="num">'+c[5]+'</span><div class="tx"><b>'+c[1]+tag+'</b><small>'+c[2]+'</small></div><div style="width:96px;flex:none;text-align:right"><span class="rg">'+f(c[3][0])+'–'+f(c[3][1])+'</span><span class="rbar" style="display:block;margin-top:6px"><i style="'+pos(c[3])+'"></i></span></div></a>'}).join('');
document.getElementById('h1').textContent='Rate first · '+a.length;document.getElementById('h2').textContent='Rated · '+b.length;
document.getElementById('cmps').textContent=(R&&M.get('rate-priya'))?'Sam Rivera and Priya Nair, side by side':'Needs two calls you’ve rated';""" % json.dumps([[a, b, c, list(d), e] for (a, b, c, d, e) in SL]))

# ---------- compare two rated calls ----------
# The phone version of the desktop compare.html. Gated: comparing is only honest between two
# calls Marcus has already rated himself, otherwise PM's ranges would colour a rating he hasn't
# made yet. Weights and Sam's ranges match review.html; Priya's rank 2 holds against them.
CMP = json.dumps([
 {'id':'sam','name':'Sam Rivera','ini':'SR','rank':1,'date':'Nov 17','rated':'Yes','ov':[7.0,8.0],
  'sk':[[7.5,8.5],[6.5,7.5],[7.0,8.0]],
  'mo':{'Discovery':['03:12','Asked what went wrong with the last tool before saying anything about the product.'],
        'Getting a next step':['06:55','Asked for 30 minutes with the ops manager on Tuesday at 10, and got it.']}},
 {'id':'priya','name':'Priya Nair','ini':'PN','rank':2,'date':'Nov 16','rated':'Lean yes','ov':[6.5,8.0],
  'sk':[[6.0,7.5],[6.5,7.5],[7.5,8.5]],
  'mo':{'Discovery':['02:48','Asked about volumes, then moved to what the product does before the problem was clear.'],
        'Getting a next step':['06:20','Named the day, the time and who else should be in the room, unprompted.']}},
])
page('compare.html', 'Compare', body=(
 MTOP('shortlist.html', 'Compare', 'Account Executive, Mid-Market', bell=False) +
 # has-bar: there is a fixed .bbar below, and without the gutter the closing banner sat behind it.
 '<main class="pg has-bar">'
 # ----- gated: fewer than two rated -----
 '<div data-when="gated"><div class="ph"><h1>Compare two calls</h1><p>Side by side, with the moments behind each range.</p></div></div>'
 '<div data-when="gated" class="ban info">' + I['lock'] + '<div><b>Rate two calls first</b>'
 'Comparing shows PM’s ranges for both. Seeing them before you’ve rated a call would colour your own read of it, so compare opens once you’ve rated two.</div></div>'
 '<section class="card" data-when="gated"><div class="ch"><h2>Where you are</h2><span class="meta" id="gn">1 of 2</span></div><div id="grows"></div></section>'
 '<div data-when="gated">' + protos(('prate', 'Rate the calls you haven’t')) + '</div>'
 # ----- ready -----
 '<div data-when="ready"><div class="ph"><div class="tags"><span class="tag beige" id="ovt">Ranges overlap</span></div>'
 '<h1 id="h1">Sam and Priya</h1><p>Both talked to Jordan Ellis at medium difficulty. You rated both before seeing these.</p></div></div>'
 '<section class="card" data-when="ready" id="heads"></section>'
 '<section class="card" data-when="ready"><div class="ch"><h2>Skill ranges</h2><span class="meta" id="leg"></span></div><div id="sks"></div>'
 '<div class="cb"><div class="small muted" style="display:flex;justify-content:space-between"><span>4</span><span>6</span><span>8</span><span>10</span></div></div></section>'
 '<section class="card" data-when="ready"><div class="ch"><h2>Where they differ most</h2><span class="meta">Play both before you decide</span></div><div id="moms"></div></section>'
 '<div data-when="ready" class="ban info">' + I['info'] + '<div id="tie"></div></div>'
 '</main>'
 '<div class="bbar" data-when="gated"><a class="btn pri block" href="shortlist.html">Back to shortlist</a></div>'
 '<div class="bbar" data-when="ready"><div class="btns"><a class="btn" href="shortlist.html">Shortlist</a><a class="btn pri" href="review.html?s=rated">Open Sam’s call</a></div>'
 '<p class="hint">A person decides. PM never advances or declines anyone.</p></div>'),
 extra_head=PROTO_CSS + ('<style>'
  '.cmp-h{display:flex;align-items:center;gap:10px;padding:10px 16px;border-top:1px solid var(--line)}'
  '.cmp-h:first-child{border-top:0}'
  '.cmp-k{width:10px;height:10px;border-radius:var(--r-pill);flex:none}'
  '.cmp-h .tx{flex:1;min-width:0}'
  '.cmp-h .tx b{display:block;font-weight:var(--fw-medium);line-height:20px}'
  '.cmp-h .tx small{display:block;font-size:var(--fs-md);color:var(--mute);line-height:18px}'
  '.cmp-sk{padding:10px 16px;border-top:1px solid var(--line)}'
  '.cmp-sk>b{display:block;font-weight:var(--fw-medium)}'
  '.cmp-sk>small{display:block;font-size:var(--fs-md);color:var(--mute);line-height:18px}'
  '.cmp-r{display:flex;align-items:center;gap:8px;margin-top:8px}'
  '.cmp-r .cmp-k{margin-right:2px}'
  '.cmp-pt{display:block;height:3px;border-radius:var(--r-xs);background:var(--chip);margin-top:8px;overflow:hidden}'
  '.cmp-pt i{display:block;height:100%;width:0;background:var(--ink)}'
  '</style>'),
 script="""var C=%s,W=[40,35,25],SK=['Discovery','Handling doubt','Getting a next step'],KEY=['var(--ink)','var(--info)'];
function f(n){return n.toFixed(1)}
function rg(r){return f(r[0])+'–'+f(r[1])}
function pos(r){return 'left:'+((r[0]-4)/6*100).toFixed(1)+'%%;width:'+((r[1]-r[0])/6*100).toFixed(1)+'%%'}
function sec(s){var p=s.split(':');return +p[0]*60+ +p[1]}
function mm(n){n=Math.round(n);return (n<600?'0':'')+Math.floor(n/60)+':'+(n%%60<10?'0':'')+n%%60}
function ov(a,b){return a[0]<=b[1]&&b[0]<=a[1]}
function fn(c){return c.name.split(' ')[0]}
var RL={no:'No',lno:'Lean no',lyes:'Lean yes',yes:'Yes'};
/* gated: which of the two Marcus has rated */
function gate(){var r=[M.get('rate-sam'),M.get('rate-priya')],n=r.filter(Boolean).length;
 document.getElementById('gn').textContent=n+' of 2';
 document.getElementById('grows').innerHTML=C.map(function(c,j){var v=r[j];
  return '<a class="row" href="'+(c.id==='sam'?'review.html':'#')+'"'+(c.id==='sam'?'':' data-note="In this prototype, Sam Rivera’s call is the one you can open."')+'><span class="av">'+c.ini+'</span><div class="tx"><b>'+c.name+'</b><small>Finished '+c.date+'</small></div>'+
   (v?'<span class="end">You said '+RL[v]+'</span>':'<span class="blind">Not rated</span>')+'</a>';}).join('');
 return n>=2;}
document.getElementById('prate').onclick=function(){if(!M.get('rate-sam'))M.set('rate-sam','yes');if(!M.get('rate-priya'))M.set('rate-priya','lyes');
 M.toast('Both calls rated. Compare is open.');M.state('ready');};
function ready(){
 var a=C[0],b=C[1],o=ov(a.ov,b.ov);
 if(M.get('rate-sam'))a.rated=RL[M.get('rate-sam')];if(M.get('rate-priya'))b.rated=RL[M.get('rate-priya')];
 document.getElementById('h1').textContent=fn(a)+' and '+fn(b);
 var t=document.getElementById('ovt');t.textContent=o?'Ranges overlap':'Ranges don’t overlap';t.className='tag '+(o?'beige':'');
 document.getElementById('leg').innerHTML=C.map(function(c,j){return '<span style="display:inline-flex;align-items:center;gap:4px;margin-left:8px"><i class="cmp-k" style="background:'+KEY[j]+'"></i>'+fn(c)+'</span>';}).join('');
 document.getElementById('heads').innerHTML=C.map(function(c,j){
  return '<div class="cmp-h"><i class="cmp-k" style="background:'+KEY[j]+'"></i><span class="av'+(j===0?' blue':'')+'">'+c.ini+'</span>'+
   '<div class="tx"><b>'+c.name+'</b><small>Rank '+c.rank+' · '+c.date+' · you said '+c.rated+'</small></div>'+
   '<div style="text-align:right;flex:none"><span class="rg">'+rg(c.ov)+'</span><span class="rbar" style="display:block;width:84px;margin-top:6px"><i style="'+pos(c.ov)+';background:'+KEY[j]+'"></i></span></div></div>';}).join('');
 document.getElementById('sks').innerHTML=[['Overall','Weighted',[a.ov,b.ov]]].concat(SK.map(function(s,k){return [s,'Weight '+W[k]+'%%',[a.sk[k],b.sk[k]]];})).map(function(x){
  return '<div class="cmp-sk"><b>'+x[0]+'</b><small>'+x[1]+'</small>'+
   x[2].map(function(r,j){return '<div class="cmp-r"><i class="cmp-k" style="background:'+KEY[j]+'"></i><span class="rbar"><i style="'+pos(r)+';background:'+KEY[j]+'"></i></span><span class="rg">'+rg(r)+'</span></div>';}).join('')+'</div>';}).join('');
 /* the two skills where the midpoints are furthest apart */
 var diff=[0,1,2].map(function(k){return [k,Math.abs((a.sk[k][0]+a.sk[k][1])-(b.sk[k][0]+b.sk[k][1]))];})
  .sort(function(x,y){return y[1]-x[1];}).slice(0,2).map(function(x){return x[0];}).sort();
 var rows=[];diff.forEach(function(k){C.forEach(function(c,j){var m=c.mo[SK[k]];if(m)rows.push([j,c,SK[k],m]);});});
 document.getElementById('moms').innerHTML=rows.map(function(x,i){
  return '<button class="row" data-i="'+i+'" data-t="'+sec(x[3][0])+'" style="align-items:flex-start"><i class="cmp-k" style="background:'+KEY[x[0]]+';margin-top:6px"></i>'+
   '<span class="tx"><b>'+fn(x[1])+' · '+x[2]+'</b><small>'+x[3][1]+'</small><span class="cmp-pt"><i></i></span><small class="lab">'+x[3][0]+' to '+mm(sec(x[3][0])+20)+'</small></span></button>';}).join('');
 document.querySelectorAll('#moms .row').forEach(function(bt){bt.onclick=function(){play(bt);};});
 document.getElementById('tie').innerHTML='<b>Same buyer, same difficulty</b>Every candidate in this role gets the same buyer mix, and each draw is logged. '+
  (o?'When the overall ranges overlap this much, the order between them is close to a tie.':'Their overall ranges don’t overlap, so the order is clearer. A person still decides.');}
var pl=null,pt=null;
function play(bt){
 if(pl){clearInterval(pt);pl.querySelector('.cmp-pt i').style.width='0';if(pl===bt){pl=null;return;}}
 pl=bt;var t0=+bt.getAttribute('data-t'),bar=bt.querySelector('.cmp-pt i'),lab=bt.querySelector('.lab'),n=0;
 pt=setInterval(function(){n++;bar.style.width=(n/20*100)+'%%';lab.textContent='Playing '+mm(t0+n)+' · '+mm(t0)+' to '+mm(t0+20);
  if(n>=20){clearInterval(pt);pl=null;lab.textContent='Played '+mm(t0)+' to '+mm(t0+20);}},1000);}
M.onState(function(s){if(s==='ready')ready();else gate();});
if(gate()&&!new URLSearchParams(location.search).has('s'))setTimeout(function(){M.state('ready')},0);""" % CMP)

WAVE = [55,63,38,75,86,44,36,33,27,76,95,62,32,53,91,93,71,60,47,38,58,52,28,58,59,49,46,64,62,72,36,68,74,89,56,47,56,85,60,36,95,63,25,62,98,64,90,49,77,79]
page('review.html', 'Sam Rivera’s call', body=(
 MTOP('shortlist.html', 'Sam Rivera', 'Nov 17, 9:05 am · 7 min with Jordan Ellis', bell=False) +
 '<div data-when="blind rated" style="position:sticky;top:var(--stick,56px);z-index:15;background:var(--surface);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;align-items:center;gap:12px" id="player">'
 '<button class="rb" id="pb" style="width:44px;height:44px;flex:none" aria-label="Play">' + I['play'] + '</button>'
 '<div style="flex:1;min-width:0"><div id="wave" role="slider" tabindex="0" aria-label="Seek the recording" aria-valuemin="0" style="display:flex;align-items:center;gap:2px;height:28px;position:relative;cursor:pointer"></div></div>'
 '<span class="mono small" id="pt" style="flex:none;width:44px;text-align:right">00:00</span>'
 '<button class="btn sm" id="sp" style="flex:none;min-width:48px" aria-label="Playback speed">1×</button></div>'
 '<main class="pg has-bar" id="pgm">'
 '<div data-when="blind" class="ban warn">' + I['info'] + '<div><b>Rate before you see PM’s score</b>So your rating is your own. PM’s ranges and moments show after you save.</div></div>'
 '<section class="card" data-when="rated" id="reveal"></section>'
 '<section class="card" data-when="rated"><div class="ch"><h2>Moments behind the scores</h2></div><div id="moms"></div></section>'
 '<section class="card" data-when="blind rated"><div class="ch"><h2>Transcript</h2><span class="meta">Tap a line to play from there</span></div><div id="tr"></div></section>'
 # ----- failed: PM couldn't score the call. There is nothing to rate, so the screen doesn't
 # pretend otherwise: no player, no rating bar, no ranges. Matches call-review.html's nosc state.
 '<div data-when="failed" class="ban warn">' + I['alert'] + '<div><b>PM couldn’t score this call</b>'
 'The buyer’s audio cut out after three minutes. The call ended at 03:28 of seven, so there isn’t enough of it to score. Nothing Tomas did caused this.</div></div>'
 '<section class="card" data-when="failed"><div class="ch"><h2>Why it couldn’t be scored</h2><span class="meta">2 of 3 apply</span></div>'
 '<div class="row" style="align-items:flex-start"><span class="num" style="background:var(--warn-bg);color:var(--warn-text)">!</span><div class="tx"><b>No audio from one side</b><small>Applies. The buyer’s audio stopped at 03:02 and didn’t come back.</small></div></div>'
 '<div class="row" style="align-items:flex-start"><span class="num" style="background:var(--warn-bg);color:var(--warn-text)">!</span><div class="tx"><b>Shorter than four minutes</b><small>Applies. It ran 3 min 28 s of seven. A skill needs a few minutes of back and forth.</small></div></div>'
 '<div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>Dropped more than once</b><small>Doesn’t apply. Tomas’s connection held. The problem was on the buyer’s side.</small></div></div>'
 '<div class="cb"><p class="small muted">These three are the only reasons PM stops a call without a score. Any one of them reopens the candidate’s link.</p></div></section>'
 '<section class="card" data-when="failed"><div class="ch"><h2>What happens next</h2><span class="meta">Nothing for you to do</span></div>'
 '<div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>His link is open again</b><small>One more call, 7 minutes, the same buyer and the same three skills. This one isn’t kept as his attempt.</small></div></div>'
 '<div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>Nothing came to you</b><small>No score, no range, no shortlist entry. There’s nothing here to rate.</small></div></div>'
 '<div class="row" style="align-items:flex-start"><span class="ring"></span><div class="tx"><b>Dana writes to Tomas</b><small>She tells him the fault was on our side and gives him the new window.</small></div></div></section>'
 '<section class="card" data-when="failed"><div class="ch"><h2>The three minutes that recorded</h2><span class="meta">No buyer after 03:02</span></div><div id="ftr"></div></section>'
 '</main>'
 '<div class="bbar" data-when="failed"><a class="btn pri block" href="home.html">Back to home</a>'
 '<p class="hint">His link is open again. There’s no rating to give.</p></div>'
 '<div class="bbar" data-when="blind"><div style="display:flex;justify-content:space-between;align-items:baseline"><b class="small">Your rating</b><button class="link small" data-sheet="notesh" style="font-weight:var(--fw-regular);min-height:44px;display:inline-flex;align-items:center" id="notel">Add a note</button></div>'
 '<div class="seg" id="rate">' + ''.join(f'<button type="button" data-r="{k}" aria-pressed="false">{v}</button>' for k, v in [('no','No'),('lno','Lean no'),('lyes','Lean yes'),('yes','Yes')]) + '</div>'
 '<button class="btn pri block" id="save" disabled>Save rating and see PM’s score</button></div>'
 '<div class="bbar" data-when="rated"><div class="btns"><a class="btn" href="decide.html?s=dec">Decline</a><a class="btn pri" href="decide.html">Advance to final round</a></div><p class="hint" id="dline"></p></div>'
 '<div class="sheet" id="notesh" role="dialog" aria-label="Your note"><div class="grab"></div><div class="sh"><h2>Your note</h2><button class="ibtn" data-sheet="notesh" aria-label="Close">' + I['x'] + '</button></div>'
 '<div class="sb"><p class="small muted">For the debrief. The hiring team sees it, Sam never does.</p><textarea class="ta" id="note" placeholder="What would you ask Sam in the final round?"></textarea></div>'
 '<div class="sf"><button class="btn pri block" data-sheet="notesh">Done</button></div></div><div class="scrim"></div>'),
 script=("""var TR=%s,WAVE=%s,D=420,t=0,on=false,tm=null,sp=1;
var MO=[['03:12','Discovery','Asked what happened to the last tool before pitching anything.'],['05:40','Handling doubt','Offered to let drivers flag roads, tied to Jordan’s own story.'],['06:55','Getting a next step','Booked a follow-up with the ops manager for Tuesday.']];
var SK=[['Discovery',40,[7.5,8.5]],['Handling doubt',35,[6.5,7.5]],['Getting a next step',25,[7.0,8.0]]];
var RL={no:'No',lno:'Lean no',lyes:'Lean yes',yes:'Yes'};
/* Measure the bar rather than guess: this was (m-stripped?52:52), and the bar is 57px, so the
   player's top edge slid 5px under it. */
(function(){function stick(){var b=document.querySelector('.abar');
 document.documentElement.style.setProperty('--stick',(b?Math.round(b.getBoundingClientRect().height):57)+'px');}
 stick();addEventListener('resize',stick);})();
function sec(s){var p=s.split(':');return +p[0]*60+ +p[1]}
function mm(n){n=Math.round(n);return (n<600?'0':'')+Math.floor(n/60)+':'+(n%%60<10?'0':'')+n%%60}
var wave=document.getElementById('wave');wave.innerHTML=WAVE.map(function(h){return '<i style="flex:1;height:'+h+'%%;border-radius:var(--r-xs);background:var(--track)"></i>'}).join('');
function rated(){return M.state()==='rated'}
function drawTr(){var r=rated();document.getElementById('tr').innerHTML=TR.map(function(l,k){var mo=r&&l[3];return '<button class="row" data-k="'+k+'" style="align-items:flex-start;min-height:0;padding:10px 16px'+(mo?';background:var(--warn-bg-soft)':'')+'"><span class="mono small muted" style="width:40px;flex:none;padding-top:1px">'+l[0]+'</span><span class="tx"><b class="small" style="font-weight:var(--fw-strong)">'+(l[1]==='Jordan'?'Jordan (AI buyer)':'Sam')+(mo?' <span class="tag warn" style="height:18px;font-size:var(--fs-xs);padding:0 6px">'+l[3]+'</span>':'')+'</b><span class="small ink2" style="display:block;margin-top:2px">'+l[2]+'</span></span></button>'}).join('');
 document.querySelectorAll('#tr .row').forEach(function(b){b.onclick=function(){t=sec(TR[+b.getAttribute('data-k')][0]);play(true)}});upd();}
function upd(){var p=Math.floor(t/D*WAVE.length);[].forEach.call(wave.children,function(x,k){x.style.background=k<p?'var(--ink)':'var(--track)'});document.getElementById('pt').textContent=mm(t);
 var cur=-1;TR.forEach(function(l,k){if(sec(l[0])<=t)cur=k});document.querySelectorAll('#tr .row').forEach(function(r,k){r.style.boxShadow=on&&k===cur?'inset 3px 0 0 var(--ink)':''});
 var pb=document.getElementById('pb');pb.innerHTML=on?%s:%s;pb.setAttribute('aria-label',on?'Pause':'Play');}
function play(force){if(on&&!force){on=false;clearInterval(tm);upd();return;}on=true;clearInterval(tm);tm=setInterval(function(){t+=1;if(t>=D){t=D;on=false;clearInterval(tm);}upd();},1000/sp);upd();}
document.getElementById('pb').onclick=function(){play()};
wave.onclick=function(e){var r=wave.getBoundingClientRect();t=Math.max(0,Math.min(D,(e.clientX-r.left)/r.width*D));upd();};
/* role="slider" has to answer the arrow keys, or the recording is mouse-only. */
wave.setAttribute('aria-valuemax',String(D));
wave.onkeydown=function(e){var step=e.key==='PageUp'||e.key==='PageDown'?30:5,d=0;
 if(e.key==='ArrowRight'||e.key==='ArrowUp'||e.key==='PageUp')d=step;
 else if(e.key==='ArrowLeft'||e.key==='ArrowDown'||e.key==='PageDown')d=-step;
 else if(e.key==='Home')d=-D;else if(e.key==='End')d=D;else return;
 e.preventDefault();t=Math.max(0,Math.min(D,t+d));upd();};
document.getElementById('sp').onclick=function(){sp=sp===1?1.5:sp===1.5?2:1;this.textContent=sp+'×';if(on)play(true);};
var pick=null,rb=[].slice.call(document.querySelectorAll('#rate button')),save=document.getElementById('save');
rb.forEach(function(b){b.onclick=function(){pick=b.getAttribute('data-r');rb.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});save.disabled=false;}});
save.onclick=function(){M.set('rate-sam',pick);M.state('rated');window.scrollTo(0,0);M.view.scrollTop=0;M.toast('Rating saved. Here’s PM’s score.');};
var note=document.getElementById('note');note.value=M.get('note-sam','');note.oninput=function(){M.set('note-sam',note.value);document.getElementById('notel').textContent=note.value?'Edit note':'Add a note';};if(note.value)document.getElementById('notel').textContent='Edit note';
function pos(r){return 'left:'+((r[0]-4)/6*100).toFixed(1)+'%%;width:'+((r[1]-r[0])/6*100).toFixed(1)+'%%'}
function reveal(){var r=M.get('rate-sam')||'yes',agree=r==='yes'||r==='lyes';
 document.getElementById('reveal').innerHTML='<div class="cb" style="padding-top:16px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="eyebrow">PM’s overall range</span><span class="small muted">Rank 1 of 39</span></div>'+
  '<div style="display:flex;align-items:baseline;gap:8px;margin-top:4px"><b class="mono" style="font-size:var(--fs-2xl);line-height:var(--lh-2xl);font-weight:var(--fw-regular)">7.0–8.0</b><span class="muted small">out of 10</span></div>'+
  '<div style="display:flex;gap:10px;align-items:center;margin-top:10px"><span class="rbar"><i style="'+pos([7,8])+'"></i></span></div>'+
  '<div class="ban '+(agree?'good':'warn')+'" style="margin-top:12px"><div>'+(agree?'You said <b style="display:inline">'+RL[r]+'</b>. PM agrees: Sam is in its top group.':'You said <b style="display:inline">'+RL[r]+'</b>. PM ranks Sam first. Worth a second listen before you decide.')+'</div></div></div>'+
  SK.map(function(s){return '<div class="row" style="align-items:flex-start"><div class="tx"><b>'+s[0]+'</b><small>Weight '+s[1]+'%%</small><div style="display:flex;gap:10px;align-items:center;margin-top:8px"><span class="rbar"><i style="'+pos(s[2])+'"></i></span><span class="rg">'+s[2][0].toFixed(1)+'–'+s[2][1].toFixed(1)+'</span></div></div></div>'}).join('');
 document.getElementById('moms').innerHTML=MO.map(function(m){return '<button class="row" data-t="'+sec(m[0])+'" style="align-items:flex-start"><span class="mono small" style="width:40px;flex:none;padding-top:1px">'+m[0]+'</span><span class="tx"><b>'+m[1]+'</b><small>'+m[2]+'</small></span>"""+I['play'].replace('"','\\"')+"""</button>'}).join('');
 document.querySelectorAll('#moms .row').forEach(function(b){b.onclick=function(){t=+b.getAttribute('data-t');play(true)}});
 var dec=M.get('dec');document.getElementById('dline').textContent=dec?'You '+(dec==='adv'?'advanced':'declined')+' Sam. Change it from the decision screen.':'Dana writes to Sam after you decide.';}
/* The call PM couldn't score. Tomas Vrba's, not Sam's, so it can't disturb Sam's rating. */
/* The same lines and timings as the desktop review of this call (call-review.html, nosc). */
var FTR=[['00:05','Jordan','Jordan Ellis. Go ahead.'],
 ['00:09','Tomas','Thanks for making the time, Jordan. I’m Tomas with Northwind Routing. Have I got seven minutes?'],
 ['00:17','Jordan','Seven. Not eight.'],
 ['00:22','Tomas','Fair enough. You run about 120 vans out of two depots. Who plans the routes each morning?'],
 ['00:33','Jordan','Two dispatchers and a spreadsheet.'],
 ['00:41','Tomas','And when a route goes wrong, how do you hear about it?'],
 ['00:47','Jordan','A customer calls me. Usually before the driver does.'],
 ['01:02','Tomas','That’s the part I’d want to understand. What does one of those days cost you?'],
 ['01:14','Jordan','Half a day of a van, sometimes more. In spring it’s every week.'],
 ['01:30','Tomas','Every week. Is that the flooding?'],
 ['01:38','Jordan','Flooding, mostly. The drivers know which roads go first.'],
 ['01:52','Tomas','So the drivers have the information and the plan doesn’t. Who would have to trust a new tool for it to stick?'],
 ['02:06','Jordan','The drivers. We tried a tool last year and they stopped using it.'],
 ['02:20','Tomas','What did it get wrong for them?'],
 ['02:28','Jordan','It never asked them anything. It just sent routes.'],
 ['02:44','Tomas','Thanks, that’s useful. Before I say anything about us — if a driver could flag a road and the plan changed that day, would that'],
 ['gap','The buyer’s audio stops here at 03:02. PM waited, then ended the call at 03:28.'],
 ['03:16','Tomas','Jordan? I can’t hear you. I’ll hold on.']];
var HEAD=(function(){var h=document.querySelector('.abar .who');
 return {b:h.querySelector('b').textContent,s:h.querySelector('small').textContent,t:document.title};})();
function restoreHead(){var h=document.querySelector('.abar .who');
 h.querySelector('b').textContent=HEAD.b;h.querySelector('small').textContent=HEAD.s;document.title=HEAD.t;}
function drawF(){var h=document.querySelector('.abar .who');h.querySelector('b').textContent='Tomas Vrba';
 h.querySelector('small').textContent='Nov 16 · 3 min of 7 with Jordan Ellis';
 document.title='Tomas Vrba’s call · PM on a phone';
 document.getElementById('ftr').innerHTML=FTR.map(function(l){
  if(l[0]==='gap')return '<div class="row" style="align-items:flex-start;background:var(--warn-bg-soft)"><span class="mono small muted" style="width:40px;flex:none;padding-top:1px">03:02</span><span class="tx"><b class="small" style="font-weight:var(--fw-strong)">No buyer audio</b><span class="small ink2" style="display:block;margin-top:2px">'+l[1]+'</span></span></div>';
  return '<div class="row" style="align-items:flex-start;min-height:0;padding:10px 16px"><span class="mono small muted" style="width:40px;flex:none;padding-top:1px">'+l[0]+'</span><span class="tx"><b class="small" style="font-weight:var(--fw-strong)">'+(l[1]==='Jordan'?'Jordan (AI buyer)':'Tomas')+'</b><span class="small ink2" style="display:block;margin-top:2px">'+l[2]+'</span></span></div>';}).join('');}
M.onState(function(s){
 if(s==='failed'){on=false;clearInterval(tm);drawF();return;}
 restoreHead();
 if(s==='rated'){if(!M.get('rate-sam'))M.set('rate-sam','yes');reveal();}else{pick=null;rb.forEach(function(x){x.classList.remove('on')});save.disabled=true;}drawTr();});
if(M.get('rate-sam')&&!new URLSearchParams(location.search).has('s'))setTimeout(function(){M.state('rated')},0);""") % (TRJS.replace('"Discovery"', '"Discovery"'), json.dumps(WAVE), json.dumps(I['pause']), json.dumps(I['play'])))

page('decide.html', 'Decide', body=(
 MTOP('review.html?s=rated', 'Sam Rivera', 'Rated Yes · PM 7.0–8.0 · rank 1', bell=False) +
 '<main class="pg has-bar">'
 '<div class="ph"><h1 data-when="adv">Advance Sam to the final round</h1><h1 data-when="dec">Decline Sam</h1>'
 '<p>Decided by Marcus Lee · Reviewer on this role</p></div>'
 '<section class="card" data-when="dec"><div class="ch"><h2>Reason</h2><span class="meta">Only the hiring team sees this</span></div><div class="cb cks" id="why">'
 + ''.join(f'<label class="ck"><input type="radio" name="why" value="{v}"><span>{v}</span></label>' for v in ['Discovery was too thin','Didn’t handle the buyer’s doubt','No clear next step','Stronger candidates for the same slot','Something else']) +
 '<textarea class="ta" id="whyo" placeholder="Say what you heard in the call" hidden></textarea></div></section>'
 '<section class="card"><div class="ch"><h2>Message to Sam</h2><span class="meta">Dana sends it</span></div><div class="cb">'
 '<textarea class="ta" id="msg" style="min-height:168px"></textarea>'
 '<p class="small muted" style="margin-top:8px">It never includes a score or your reason. Dana can edit it before it goes out.</p></div></section>'
 '<section class="card"><div class="kv"><span>Sam’s applicant tracker stage</span><b id="ats">Moves to Final round</b></div><div class="kv"><span>Sam hears back by</span><b>Tue, Nov 24, as promised</b></div></section>'
 '</main>'
 '<div class="bbar"><button class="btn pri block" id="ok" disabled>Advance Sam</button><a class="btn ghost block" href="review.html?s=rated">Back to the call</a><p class="hint" id="hint" hidden>Pick a reason first.</p></div>'),
 script="""var msg=document.getElementById('msg'),ok=document.getElementById('ok'),hint=document.getElementById('hint'),whyo=document.getElementById('whyo');
var MSG={adv:'Hi Sam,\\n\\nThanks for taking the call with Jordan. Marcus Lee, our hiring manager, listened to it and would like to meet you for the final round.\\n\\nReply with two times that work for you next week.\\n\\nDana',
 dec:'Hi Sam,\\n\\nThanks for taking the call with Jordan. Marcus Lee, our hiring manager, listened to it, and we’ve decided not to move forward for this role.\\n\\nYour call notes are attached. If you have questions, reply to this email.\\n\\nDana'};
var rs=[].slice.call(document.querySelectorAll('input[name=why]'));
function u(){var s=M.state();if(s==='adv'){ok.disabled=false;hint.hidden=true;return;}var p=rs.filter(function(r){r.closest('.ck').classList.toggle('on',r.checked);return r.checked})[0];
 whyo.hidden=!(p&&p.value==='Something else');var good=p&&(p.value!=='Something else'||whyo.value.trim().length>3);ok.disabled=!good;hint.hidden=!!good;}
rs.forEach(function(r){r.onchange=u});whyo.oninput=u;
M.onState(function(s){msg.value=MSG[s];ok.textContent=s==='adv'?'Advance Sam':'Decline Sam';ok.className='btn block '+(s==='adv'?'pri':'danger');document.getElementById('ats').textContent=s==='adv'?'Moves to Final round':'Moves to Not moving forward';
 var h=document.querySelector('.abar .who small');var r=M.get('rate-sam')||'yes';h.textContent='Rated '+({no:'No',lno:'Lean no',lyes:'Lean yes',yes:'Yes'})[r]+' · PM 7.0–8.0 · rank 1';u();});
ok.onclick=function(){var s=M.state();M.set('dec',s);if(!M.get('rate-sam'))M.set('rate-sam','yes');M.toast(s==='adv'?'Sam advanced. Dana will send the message.':'Sam declined. Dana will send the message.');setTimeout(function(){location.href='shortlist.html'},1100);};""")

# ======================================================================
# Handoff: a desktop screen that has no phone equivalent
# Not in m.js SCREENS on purpose - it is not a step of the story, it is where
# proto.js sends a page the phone surface does not cover (the whole recruiter app).
# ======================================================================

page('desktop.html', 'This one is on the desktop', body=(
 '<header class="abar"><span class="pm"><i></i>PM</span>'
 '<div class="who"><b>Desktop screen</b><small>Northwind Routing · Req 114</small></div></header>'
 '<main class="pg">'
 '<div class="ph"><h1>There is no phone version of this screen</h1>'
 '<p>PM on a phone is for the two people who need it there: a candidate taking their interview, '
 'and a hiring manager rating calls between meetings.</p></div>'
 '<section class="card"><div class="ch"><h2>What is on the phone</h2></div>'
 '<a class="row" href="invite.html"><div class="tx"><b>The candidate’s interview</b>'
 '<small>Invite, notice, mic check, practice, the scored call and the outcome</small></div>' + I['chev'] + '</a>'
 '<a class="row" href="home.html"><div class="tx"><b>The hiring manager’s calls</b>'
 '<small>Shortlist, rating a call, comparing two and making the decision</small></div>' + I['chev'] + '</a>'
 '</section>'
 '<section class="card"><div class="ch"><h2>What stays on the desktop</h2></div>'
 '<div class="cb"><p>Setting a role up, configuring the AI buyers, the automations and the fairness '
 'checks are desk work, so the recruiter app has no phone screens.</p></div>'
 '<div class="cb" style="border-top:1px solid var(--line)">'
 '<a class="btn block" id="anyway" href="#">Open it anyway on this phone</a></div></section>'
 '<p class="foot">Prototype. Nothing here is sent to anyone.</p>'
 '</main>'),
 script=r"""/* ?from= names the desktop page we turned away. Only a plain file name is honoured, so the
   link can't be pointed somewhere else by editing the address. */
var from=new URLSearchParams(location.search).get('from')||'';
var a=document.getElementById('anyway');
if(/^[a-z0-9-]+\.html$/.test(from)){a.setAttribute('href','../'+from+'?desktop=1');}
else{a.setAttribute('href','../home.html?desktop=1');a.textContent='Open the desktop prototype anyway';}""")

# ----------------------------------------------------------------------
# Editorial-direction drafts (compare against home.html and done.html).
# Not in m.js SCREENS, so they carry no tour strip. Delete once decided.
page('draft-home.html', 'Home (editorial draft)', body=(
 MTOP() +
 '<main class="pg">'
 '<div class="ph"><h1>Good afternoon, Marcus</h1></div>'
 '<div class="duo">'
 '<a class="stat blue" href="review.html"><span class="lb">Calls to rate</span><span class="n">3</span><span class="sub">Newest 9:12 am</span></a>'
 '<a class="stat beige" href="review.html?s=rated"><span class="lb">Decisions</span><span class="n">2</span><span class="sub">Oldest Nov 12</span></a>'
 '</div>'
 '<section class="card"><div class="ch"><h2>Calls to rate</h2></div>'
 '<a class="row" href="review.html"><span class="av">SR</span><div class="tx"><b>Sam Rivera</b><small>Finished today, 9:12 am</small></div>' + I['chev'] + '</a>'
 '<a class="row" href="#" data-note="In this prototype, Sam Rivera\u2019s call is the one you can open."><span class="av">AO</span><div class="tx"><b>Ama Owusu</b><small>Finished today, 8:55 am</small></div>' + I['chev'] + '</a>'
 '<a class="row" href="#" data-note="In this prototype, Sam Rivera\u2019s call is the one you can open."><span class="av">PN</span><div class="tx"><b>Priya Nair</b><small>Finished yesterday, 3:27 pm</small></div>' + I['chev'] + '</a></section>'
 '<section class="card"><div class="ch"><h2>Decisions to make</h2></div>'
 '<a class="row" href="#" data-note="In this prototype, Sam Rivera\u2019s call is the one you can open."><span class="av">BC</span><div class="tx"><b>Ben Carter</b><small>You said Lean yes \u00b7 Nov 12</small></div>' + I['chev'] + '</a>'
 '<a class="row" href="#" data-note="In this prototype, Sam Rivera\u2019s call is the one you can open."><span class="av">TG</span><div class="tx"><b>Theo Grant</b><small>You said Lean no \u00b7 Nov 12</small></div>' + I['chev'] + '</a></section>'
 '<a class="card row" href="review.html?s=failed" style="border-top:1px solid var(--line)"><div class="tx"><b>Tomas Vrba\u2019s call couldn\u2019t be scored</b><small>Nothing to rate. His link is open again.</small></div>' + I['chev'] + '</a>'
 '<a class="card row" href="shortlist.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Shortlist</b><small>9 recommended of 39 who finished</small></div>' + I['chev'] + '</a>'
 '<p class="foot">Interview setup, invites and the candidates table are on a laptop.</p>'
 '</main>'))

page('draft-done.html', 'Your scored call is complete (editorial draft)', body=(
 CTOP + cbar(4, 'Done') +
 '<main class="pg">'
 '<div class="ph"><h1>That\u2019s everything, Sam</h1><p>Recorded and sent to Northwind\u2019s hiring team.</p></div>'
 '<div class="stat green"><span class="lb">Dana writes to you by</span><span class="n">Nov 24</span><span class="sub">With the decision and your call notes</span></div>'
 '<section class="card"><div class="ch"><h2>What happens next</h2></div>'
 '<div class="row" style="align-items:flex-start">' + OK + '<div class="tx"><b>Scored call finished</b><small>Today, 9:12 am \u00b7 7 minutes with Jordan Ellis</small></div></div>'
 '<div class="row" style="align-items:flex-start"><span class="ring"></span><div class="tx"><b>A person reviews your call</b><small>Marcus Lee listens and decides. This week.</small></div></div>'
 '</section>'
 '<a class="card row" href="notes.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Your practice notes</b><small>Yours to keep. Northwind never sees them.</small></div>' + I['chev'] + '</a>'
 '<a class="card row" href="outcome.html" style="border-top:1px solid var(--line)"><div class="tx"><b>Prototype: skip ahead to Dana\u2019s reply</b><small>What Sam gets on Mon, Nov 23.</small></div>' + I['chev'] + '</a>'
 '<section class="card"><div class="ch"><h2>One question</h2><span class="meta">Goes to PM, never to Northwind</span></div><div class="cb">'
 '<p class="ink2">How fair did this interview feel?</p>'
 '<div class="seg" style="grid-template-columns:repeat(5,1fr);margin-top:10px" id="fair">' + ''.join('<button type="button" aria-pressed="false">%d</button>' % n for n in range(1, 6)) + '</div>'
 '<div style="display:flex;justify-content:space-between;margin-top:6px" class="small muted"><span>Not fair</span><span>Very fair</span></div>'
 '<p class="small" id="fairok" hidden style="margin-top:10px;color:var(--success-text)">Thanks. That goes to PM only.</p></div></section>'
 '<p class="foot">Your recording is kept 12 months, then deleted. Only the hiring team at Northwind hears it.</p>'
 '</main>'),
 script="""document.querySelectorAll('#fair button').forEach(function(b){b.onclick=function(){document.querySelectorAll('#fair button').forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});document.getElementById('fairok').hidden=false;};});""")

# index.html is hand-written, not generated here, but it loads m.css too. It was left on a
# stamp from months earlier, so the phone tour's front door served stale CSS while every
# generated screen beside it was current. Restamp it from the same VER.
ix = os.path.join(OUT, 'index.html')
with io.open(ix, encoding='utf-8') as fh:
    ixs = fh.read()
new_ixs = re.sub(r'(m\.css|m\.js|ios\.css)\?v=[0-9a-f]+', lambda mo: mo.group(1) + '?v=' + str(VER), ixs)
new_ixs = re.sub(r'\.\./ds/tokens\.css(?:\?v=[0-9a-f]+)?', '../ds/tokens.css?v=' + TVER, new_ixs)
if new_ixs != ixs:
    with io.open(ix, 'w', encoding='utf-8', newline=chr(10)) as fh:
        fh.write(new_ixs)
    print('restamped index.html ->', VER)

print('ok')
