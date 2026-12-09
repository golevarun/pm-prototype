/* Audit log events for Northwind Routing, Oct–Nov 2026. Used by fairness.html and by-audit-log.html. */
var BY_LOG=(function(){
  /* [iso time, type, event, role, candidate, by, detail] */
  var L=[
  ['2026-11-17T10:05','Call','Scored call started','Req 114','Kai Morgan','Kai Morgan','In progress · buyer Rosa Lin v2'],
  ['2026-11-17T10:04','Draw','Buyer drawn','Req 114','Kai Morgan','PM','Rosa Lin v2 · medium · draw 40 of 40'],
  ['2026-11-17T10:02','Score','Score generated','Req 117','Lena Ortiz','PM','Overall 6.5–7.5 · 3 skills'],
  ['2026-11-17T09:54','Draw','Buyer drawn','Req 117','Lena Ortiz','PM','Maya Chen v3 · easy · draw 21 of 21'],
  ['2026-11-17T09:13','Score','Score generated','Req 114','Sam Rivera','PM','Overall 7.0–8.0 · 3 skills'],
  ['2026-11-17T09:05','Call','Scored call started','Req 114','Sam Rivera','Sam Rivera','Ended 9:12 am · 7 min'],
  ['2026-11-17T09:04','Draw','Buyer drawn','Req 114','Sam Rivera','PM','Jordan Ellis v4 · medium · draw 39 of 39'],
  ['2026-11-17T08:56','Score','Score generated','Req 114','Ama Owusu','PM','Overall 6.0–7.5 · 3 skills'],
  ['2026-11-17T08:48','Call','Scored call started','Req 114','Ama Owusu','Ama Owusu','Ended 8:55 am · 7 min'],
  ['2026-11-17T08:40','Accommodation','Accommodation requested','Req 114','Dev Kapoor','Dev Kapoor','Extra time · due Nov 18'],
  ['2026-11-17T08:31','Settings','Buyer draft saved','All roles','','Dana Whitfield','Rosa Lin v3 draft · calls stay on v2'],
  ['2026-11-16T16:52','Accommodation','Accommodation requested','Req 114','Mia Brandt','Mia Brandt','Human interviewer · due Nov 17'],
  ['2026-11-16T15:27','Score','Score generated','Req 114','Priya Nair','PM','Overall 6.5–8.0 · 3 skills'],
  ['2026-11-16T15:20','Call','Scored call started','Req 114','Priya Nair','Priya Nair','Ended 3:27 pm · 7 min'],
  ['2026-11-16T14:10','Decision','Advanced to hiring manager interview','Req 117','Hana Sato','Alex Romero','Rank 3 of 5 on the shortlist'],
  ['2026-11-16T09:15','Check','Weekly fairness check passed','Req 114','','PM','5 checks · 1 needs review'],
  ['2026-11-16T09:15','Check','Weekly fairness check passed','Req 117','','PM','5 checks passed'],
  ['2026-11-16T09:15','Check','Weekly fairness check passed','Req 109','','PM','5 checks passed'],
  ['2026-11-13T16:40','Decision','Advanced to hiring manager interview','Req 117','Omar Haddad','Alex Romero','Outside the top 9 · reason: strong inbound references'],
  ['2026-11-13T11:02','Settings','Shortlist shared','Req 114','','Dana Whitfield','9 recommended · shared with Marcus Lee'],
  ['2026-11-12T15:30','Export','Audit export downloaded','Req 101','','Jess Park','Sep 8 – Oct 30 · CSV · 58 candidates'],
  ['2026-11-12T10:20','Decision','Advanced to final interview','Req 109','Marta Silva','Marcus Lee','Rank 1 of 3 on the shortlist'],
  ['2026-11-12T10:18','Decision','Advanced to final interview','Req 109','Ravi Menon','Marcus Lee','Rank 2 of 3 on the shortlist'],
  ['2026-11-12T10:15','Decision','Advanced to final interview','Req 109','Elena Cruz','Marcus Lee','Rank 3 of 3 on the shortlist'],
  ['2026-11-12T09:40','Settings','Shortlist shared','Req 109','','Dana Whitfield','3 recommended · shared with Marcus Lee'],
  ['2026-11-16T11:17','Score','Score generated','Req 114','Rhea Das','PM','Overall 6.0–7.0 · 3 skills'],
  ['2026-11-16T11:01','Draw','Buyer drawn','Req 114','Rhea Das','PM','Tom Becker v2 · medium · draw 21 of 39'],
  ['2026-11-13T16:30','Score','Score generated','Req 114','Nia Brooks','PM','Overall 5.5–7.0 · 3 skills'],
  ['2026-11-12T10:45','Score','Score generated','Req 114','Ben Carter','PM','Overall 5.5–7.0 · 3 skills'],
  ['2026-11-10T09:02','Call','First scored call in role','Req 114','','PM','Notice period ended Nov 9'],
  ['2026-11-09T09:15','Check','Weekly fairness check passed','Req 117','','PM','5 checks passed'],
  ['2026-11-09T09:15','Check','Weekly fairness check passed','Req 109','','PM','5 checks passed'],
  ['2026-11-06T14:22','Accommodation','Accommodation answered','Req 117','Jon Reyes','Dana Whitfield','Something else · answered in 3 hours'],
  ['2026-11-06T10:00','Decision','Advanced to hiring manager interview','Req 117','Grace Liu','Alex Romero','Rank 1 of 5 on the shortlist'],
  ['2026-11-06T09:58','Decision','Advanced to hiring manager interview','Req 117','Tara Quinn','Alex Romero','Rank 2 of 5 on the shortlist'],
  ['2026-11-05T15:45','Decision','Advanced to hiring manager interview','Req 117','Felix Moore','Alex Romero','Rank 4 of 5 on the shortlist'],
  ['2026-11-05T15:40','Decision','Advanced to hiring manager interview','Req 117','Jon Reyes','Alex Romero','Rank 5 of 5 on the shortlist'],
  ['2026-11-04T12:10','Settings','Shortlist shared','Req 117','','Dana Whitfield','5 recommended · shared with Alex Romero'],
  ['2026-11-03T10:16','Consent','Consent recorded','Req 114','Sam Rivera','Sam Rivera','Against notice v1'],
  ['2026-11-03T10:14','Notice','Notice v1 shown','Req 114','Sam Rivera','PM','Scored call opens Nov 17'],
  ['2026-11-02T17:05','Export','Audit export downloaded','Req 117','','Dana Whitfield','Oct 19 – Nov 2 · JSON · 61 candidates'],
  ['2026-11-02T13:30','Settings','Scenario updated','Req 117','','Marcus Lee','Support desk add-on v3 · added peak-season detail'],
  ['2026-11-02T09:15','Check','Weekly fairness check passed','Req 117','','PM','5 checks passed'],
  ['2026-10-30T17:20','Export','Audit export downloaded','Req 101','','Dana Whitfield','Sep 8 – Oct 30 · PDF summary'],
  ['2026-10-30T16:00','Settings','Role closed','Req 101','','Dana Whitfield','58 enrolled · 19 finished · 2 hired'],
  ['2026-10-29T11:15','Decision','Hired','Req 101','Nadia Brooks','Marcus Lee','Offer accepted Oct 29'],
  ['2026-10-28T15:40','Decision','Hired','Req 101','Paul Okafor','Marcus Lee','Offer accepted Oct 28'],
  ['2026-10-27T09:00','Notice','Notice v1 published','Req 114','','Dana Whitfield','Role published · 10 business days'],
  ['2026-10-27T08:55','Settings','Interview setup locked','Req 114','','Dana Whitfield','3 buyers · medium · Discovery 40, Handling doubt 35, Next step 25'],
  ['2026-10-26T16:30','Notice','Notice v1 approved','All roles','','Jess Park','Default text for new roles'],
  ['2026-10-26T14:05','Settings','Buyer published','All roles','','Dana Whitfield','Rosa Lin v2 · tested by Dana'],
  ['2026-10-22T10:00','Notice','Notice v1 published','Req 109','','Dana Whitfield','Role published · 10 business days'],
  ['2026-10-21T15:12','Decision','Declined after final interview','Req 101','Chris Vale','Marcus Lee','Reason recorded in the applicant tracker'],
  ['2026-10-19T09:00','Notice','Notice v1 published','Req 117','','Dana Whitfield','Role published · 10 business days'],
  ['2026-10-14T11:00','Decision','Advanced to final interview','Req 101','Nadia Brooks','Marcus Lee','Rank 1 on the shortlist'],
  ['2026-10-14T10:55','Decision','Advanced to final interview','Req 101','Paul Okafor','Marcus Lee','Rank 2 on the shortlist'],
  ['2026-10-14T10:50','Decision','Advanced to final interview','Req 101','Chris Vale','Marcus Lee','Rank 4 on the shortlist'],
  ['2026-10-14T10:45','Decision','Declined','Req 101','Wes Hall','Marcus Lee','Rank 6 · reason recorded in the applicant tracker'],
  ['2026-10-12T10:30','Settings','Retention changed','All roles','','Dana Whitfield','Recordings 12 months · transcripts and scores 24 months'],
  ['2026-10-05T09:15','Check','Weekly fairness check passed','Req 101','','PM','5 checks passed'],
  ['2026-10-01T14:00','Export','Audit export downloaded','Req 101','','Jess Park','Sep 8 – Sep 30 · CSV · 41 candidates']
  ];
  var extra=PMStore.get('by-exports',[])||[];
  /* decisions and accommodation answers made in this demo (shared PMStore) */
  var NM={sam:'Sam Rivera',priya:'Priya Nair',ama:'Ama Owusu',rhea:'Rhea Das',nia:'Nia Brooks',ben:'Ben Carter',theo:'Theo Grant',carmen:'Carmen Ruiz',ian:'Ian Walsh'};
  function iso(ms){var d=new Date(ms||Date.now());return '2026-11-17T'+('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);}
  var live=[],DM=PMStore.decisionMeta();
  Object.keys(DM).forEach(function(id){var m=DM[id],rk=PMStore.REC9.indexOf(id);live.push([iso(m.at),'Decision',m.d==='adv'?'Advanced to final interview':'Declined','Req 114',NM[id]||id,'Marcus Lee',(rk>=0?'Rank '+(rk+1)+' of 39 on the shortlist':'Outside the top 9')+(m.reason?' · reason: '+m.reason:'')]);});
  var AC=PMStore.acc();
  if(AC.dev)live.push([iso(),'Accommodation',AC.dev.state==='approved'?'Extra time approved':'Extra time declined','Req 114','Dev Kapoor','Dana Whitfield',AC.dev.state==='approved'?(AC.dev.min||'10 min 30 s')+' · time and a half · recruiters only':'Reason sent to the candidate · recruiters only']);
  if(AC.mia)live.push([iso(),'Accommodation','Human interviewer assigned','Req 114','Mia Brandt','Dana Whitfield',AC.mia.who+' · '+AC.mia.date+' '+AC.mia.time+' · recruiters only']);
  live.sort(function(a,b){return a[0]<b[0]?1:-1;});extra=live.concat(extra);
  return extra.concat(L).map(function(r,i){return {id:'EV-'+(10480-i),t:r[0],type:r[1],ev:r[2],role:r[3],cand:r[4],by:r[5],det:r[6]};});
})();
function byFmtTime(iso){var m=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];var d=iso.slice(0,10).split('-'),h=+iso.slice(11,13),mi=iso.slice(14,16);
  return m[+d[1]-1]+' '+(+d[2])+', '+((h%12)||12)+':'+mi+' '+(h<12?'am':'pm');}
