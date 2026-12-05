#!/usr/bin/env python3
"""Apply Chris's pre-launch changes (his chat of Nov 22 - Dec 3, 2026, changes 1-52)
to v2/index.html. Every edit is an exact-match replacement that must hit the
expected number of times, so re-running on an already-patched file fails loudly.

Usage: python3 tools/apply_prelaunch.py v2/index.html
"""
import sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f"expected {count} match(es), found {n}: {old[:90]!r}")
    s = s.replace(old, new)


PH = lambda t: f'<span class="ph">[{t}]</span>'

# ---------------------------------------------------------------- head
# 36. Android auto-dark opt-out; 41. LocalBusiness schema (invisible)
SCHEMA = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"InsuranceAgency","name":"Apana Insurance, Inc.","url":"https://www.apanainsurance.com/","telephone":"+1-561-918-2999","email":"info@apanainsurance.com",
"address":{"@type":"PostalAddress","streetAddress":"20283 State Road 7, Suite 400","addressLocality":"Boca Raton","addressRegion":"FL","postalCode":"33498","addressCountry":"US"},
"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"}],
"areaServed":[{"@type":"AdministrativeArea","name":"Broward County, Florida"},{"@type":"AdministrativeArea","name":"Palm Beach County, Florida"}],
"founder":{"@type":"Person","name":"Christopher Apana"},"foundingDate":"2020",
"sameAs":["https://m.facebook.com/apanainsurance/","https://www.linkedin.com/company/apanainsurance","https://www.bbb.org/us/fl/boca-raton/profile/medicare-advantage/apana-insurance-inc-0633-92032430/customer-reviews"]}
</script>
"""
rep('<meta name="theme-color" content="#090c2b">',
    '<meta name="theme-color" content="#090c2b">\n<meta name="color-scheme" content="only light">\n' + SCHEMA.rstrip())
rep("  color-scheme:light;", "  color-scheme:only light;")

# ---------------------------------------------------------------- strip (4, "Last day", stranded dot)
rep('<div class="wrap"><span class="pulse" aria-hidden="true"></span><span id="strip-msg">Annual Enrollment runs October 15 to December 7.</span>',
    '<div class="wrap"><span id="strip-msg">Annual Enrollment runs October 15 to December 7.</span>')

# ---------------------------------------------------------------- Home step 1 (3)
rep('<li><h3>Tell us your situation</h3><p>Call <span class="nb">(561) 918-2999</span> or send the short form. A licensed agent in Boca Raton calls you back.</p></li>',
    '<li><h3>Tell us your situation</h3><p>Call <span class="nb">(561) 918-2999</span> or send the short form. A licensed agent in Boca Raton calls you back, at a time you pick.</p></li>')

# Office number tappable inside sentences (change 10-30 group)
rep('<span class="nb">(561) 918-2999</span>', '<a class="nb tel" href="tel:+15619182999">(561) 918-2999</a>', 5)

# ---------------------------------------------------------------- Guides: reviewed date
def rep_in_view(view, old, new):
    global s
    start = s.index(f'<main data-view="{view}"')
    end = s.index('</main>', start)
    seg = s[start:end]
    if seg.count(old) != 1:
        raise SystemExit(f"{view}: expected 1 match of {old[:60]!r}")
    s = s[:start] + seg.replace(old, new) + s[end:]


for v in ("turning-65", "veterans", "guide"):
    rep_in_view(v, '<p class="byline">By Christopher Apana, Florida license W197973, NPN 17317513.</p>',
                '<p class="byline">By Christopher Apana, Florida license W197973, NPN 17317513. Reviewed December 2026.</p>')

# Turning 65: official link for "Higher incomes pay more"
rep('$209.40 a month, with a $292 yearly deductible. Higher incomes pay more.</p>',
    '$209.40 a month, with a $292 yearly deductible. <a href="https://www.ssa.gov/benefits/medicare/medicare-premiums.html" target="_blank" rel="noopener">Higher incomes pay more.</a></p>')

# ---------------------------------------------------------------- About: second agent + towns (placeholders)
rep('<div class="member"><img data-photo="founder" alt="Christopher Apana" width="450" height="450"><b>Christopher Apana</b><span>Founder</span><span>FL license W197973 · NPN 17317513</span></div>\n    </div>',
    '<div class="member"><img data-photo="founder" alt="Christopher Apana" width="450" height="450"><b>Christopher Apana</b><span>Founder</span><span>FL license W197973 · NPN 17317513</span></div>\n'
    '      <div class="member" data-added><div class="member-ph" aria-hidden="true">' + PH("photo") + '</div><b>' + PH("Second agent's name") + '</b><span>' + PH("Role") + '</span><span>FL license ' + PH("number") + ' · NPN ' + PH("number") + '</span></div>\n    </div>')
rep('<tr><th scope="row">Also licensed in</th>',
    '<tr data-added><th scope="row">Towns we serve</th><td>' + PH("Towns in Broward and Palm Beach, from Chris") + '</td></tr>\n      <tr><th scope="row">Also licensed in</th>')

# ---------------------------------------------------------------- Seminars (1, 42-48)
for i, (d, title) in enumerate([("Thu, Jan 14, 2027", "Medicare 101: the parts, the windows and the costs"),
                                ("Thu, Jan 21, 2027", "Turning 65 this year: your first Medicare decisions"),
                                ("Thu, Jan 28, 2027", "Medicare for veterans: how it fits with VA care")]):
    rep(f'<div class="event"><span class="when">{d} · <span class="ph">[time]</span></span><div class="what"><h3>{title}</h3><span>The Nexus, Boca Raton · 9 seats</span></div><button class="btn btn-secondary btn-sm" type="button" data-scroll-form>RSVP</button></div>',
        f'<div class="event"><span class="when">{d} <span class="nb">· <span class="ph">[time]</span></span></span><div class="what"><h3>{title}</h3><span>The Nexus, Boca Raton · 9 seats</span></div><button class="btn btn-secondary btn-sm" type="button" data-scroll-form data-event="s{i+1}">RSVP</button></div>')

WEB_ROW = ('<div class="event"><span class="when">' + PH("date") + ' <span class="nb">· ' + PH("time") + ' Eastern</span></span>'
           '<div class="what"><h3>' + PH("Webinar title") + '</h3><span>Online, on Zoom</span></div>'
           '<button class="btn btn-secondary btn-sm" type="button" data-scroll-form data-event="w{n}">RSVP</button></div>')
rep('''        <div class="stack">
          <h2 class="sub-h">What we cover</h2>''',
    '''        <div class="stack" id="webinars" data-added>
          <h2 class="sub-h">Upcoming webinars</h2>
          <p class="notice dev-note"><b>Developer note:</b> on the live site this list and its form choices stay hidden until a webinar has a date. Dates, times and titles come from Chris.</p>
          <div class="events">
            ''' + WEB_ROW.format(n=1) + '''
            ''' + WEB_ROW.format(n=2) + '''
          </div>
        </div>
        <div class="stack">
          <h2 class="sub-h">What we cover</h2>''')

# ---------------------------------------------------------------- Contact: number tappable, towns, client center (49-52)
rep('<div class="cost"><span class="eyebrow">Call</span><b><a class="nb tel" href="tel:+15619182999">(561) 918-2999</a></b><p>Monday to Friday, 9AM to 5PM</p></div>',
    '<div class="cost"><span class="eyebrow">Call</span><b><a class="nb tel" href="tel:+15619182999">(561) 918-2999</a></b><p>Monday to Friday, 9AM to 5PM</p></div>')  # already converted above; asserts it exists
rep('''          <li><h3>You decide</h3><p>There's no cost for the review and no obligation to change anything.</p></li>
        </ol>
      </div>
    </div>
    <div data-form="contact"></div>
  </div></section>
</main>''',
    '''          <li><h3>You decide</h3><p>There's no cost for the review and no obligation to change anything.</p></li>
        </ol>
      </div>
      <p class="byline" data-added>We serve ''' + PH("towns in Broward and Palm Beach, from Chris") + '''.</p>
    </div>
    <div data-form="contact" id="callback"></div>
  </div></section>

  <section class="band mist" id="client-center" aria-labelledby="cc-h" data-added><div class="wrap cc-wrap">
    <div class="head">
      <p class="eyebrow">Client center</p>
      <h2 id="cc-h">Already a client? Start here.</h2>
      <p class="lede">Your profile, your yearly review, a bill that doesn't look right, or a few words about us.</p>
    </div>
    <div class="cc-grid">
      <div class="cc-card"><h3>Update my profile</h3><p>Your Medicare profile is private to you. Your licensed agent sends you your own link to it.</p><button class="link-cta cc-go" type="button" data-cc="profile"><b>Send me my link <span class="arrow">→</span></b></button><span class="cc-does">Opens the call-back form on this page</span></div>
      <div class="cc-card"><h3>Book my annual review</h3><p>We check your plan against your doctors and prescriptions. Phone, Zoom or in person, <span id="cc-when">by December 7</span>.</p><button class="link-cta cc-go" type="button" data-cc="review"><b>Book a time <span class="arrow">→</span></b></button><span class="cc-does">Opens the call-back form on this page</span></div>
      <div class="cc-card"><h3>A bill or a denial</h3><p>Call us before you pay a bill you don't understand or give up on a claim.</p><a class="link-cta" href="tel:+15619182999"><b>Call (561) 918-2999 <span class="arrow">→</span></b></a><span class="cc-does">Dials our office</span></div>
      <div class="cc-card"><h3>Leave us a review</h3><p>Tell others what working with us was like. It helps your neighbors find a local agent.</p><a class="link-cta" href="https://share.google/0rHGawqTmPoTBNiZ1" target="_blank" rel="noopener"><b>Write a Google review <span class="arrow">→</span></b></a><span class="cc-does">Opens Google in a new tab ''' + PH("swap in Google's own review link") + '''</span></div>
    </div>
  </div></section>
</main>''')

# ---------------------------------------------------------------- Footer (Client center link, 1-800-MEDICARE hours, layout)
rep('<li><a href="#about">About</a></li><li><a href="#seminars">Seminars</a></li><li><a href="#faq">FAQ</a></li><li><a href="#contact">Contact</a></li>',
    '<li><a href="#about">About</a></li><li><a href="#seminars">Seminars</a></li><li><a href="#faq">FAQ</a></li><li><a href="#contact">Contact</a></li><li><a href="#contact/client-center">Client center</a></li>')
rep('licensed in AZ, GA, IN, MD, NJ, NY, NC, OH, OR, PA, SC, TN, TX and VA. TTY users call 711.</p>',
    'licensed in AZ, GA, IN, MD, NJ, NY, NC, OH, OR, PA, SC, TN, TX and VA. TTY users call 711.</p>\n      <p><span class="nb">1-800-MEDICARE</span> is open 24 hours a day, 7 days a week. TTY users call <span class="nb">1-877-486-2048</span>.</p>')

# ---------------------------------------------------------------- JS: strip text (4, Last day)
rep('''  if(k>=1015&&k<=1207){var n=daysLeft(t,12,7);return {msg:"Annual Enrollment is open. "+n+(n===1?" day":" days")+" left to change your "+(t.y+1)+" plan.",cta:"Get a free plan review",href:"#plan-review",now:"<b>Annual Enrollment is open</b> until December 7."}}
  if(k>=1208){return {msg:"Annual Enrollment has closed. Medicare Advantage Open Enrollment starts January 1.",cta:"Get a free plan review",href:"#plan-review",now:"Annual Enrollment has closed. <b>Medicare Advantage Open Enrollment starts January 1.</b>"}}
  if(k<=331){var n2=daysLeft(t,3,31);return {msg:"Medicare Advantage Open Enrollment is open. "+n2+(n2===1?" day":" days")+" left to switch plans once.",cta:"Get a free plan review",href:"#plan-review",now:"<b>Medicare Advantage Open Enrollment is open</b> until March 31."}}
  return {msg:"Turning 65 this year? Your sign-up window opens three months before your birthday month.",''',
    '''  /* PRELAUNCH 4: the strip opens with "Already on Medicare?"; no countdown January to March; "Last day" on December 7 */
  if(k>=1015&&k<=1207){var n=daysLeft(t,12,7);return {lead:"Already on Medicare?",msg:n===1?"Last day of Annual Enrollment to change your "+(t.y+1)+" plan.":"Annual Enrollment is open. "+n+" days left to change your "+(t.y+1)+" plan.",cta:"Get a free plan review",href:"#plan-review",now:"<b>Annual Enrollment is open</b> until December 7."}}
  if(k>=1208){return {lead:"Already on Medicare?",msg:"Annual Enrollment has closed. Medicare Advantage Open Enrollment starts January 1.",cta:"Get a free plan review",href:"#plan-review",now:"Annual Enrollment has closed. <b>Medicare Advantage Open Enrollment starts January 1.</b>"}}
  if(k<=331){return {lead:"Already on Medicare?",msg:"Medicare Advantage Open Enrollment runs until March 31.",cta:"Get a free plan review",href:"#plan-review",now:"<b>Medicare Advantage Open Enrollment is open</b> until March 31."}}
  return {lead:"Turning 65 this year?",msg:"Your sign-up window opens three months before your birthday month.",''')
rep('$("#strip-msg").textContent=E.msg;',
    '/* The dot and the first words never wrap apart (the dot used to sit alone on its own row) */\n'
    '$("#strip-msg").innerHTML="<span class=\\"strip-lead\\"><span class=\\"pulse\\" aria-hidden=\\"true\\"></span>"+E.lead+"</span> "+E.msg;')

# ---------------------------------------------------------------- JS: form text (3) and seminar/webinar form (42-48)
rep('"<p class=\\"fine small\\">"+(c.note||"By sending this form you ask a licensed Apana agent to call you. Sending it does not enroll you in a plan. <a href=\\"#privacy\\">Privacy policy</a>")',
    '"<p class=\\"fine small\\">"+(c.note||"By sending this form you ask a licensed Apana agent to call you. We call within one business day and we do not sell your information. Sending it does not enroll you in a plan. <a href=\\"#privacy\\">Privacy policy</a>")')
rep('{n:"event",label:"Which seminar",type:"select",full:true,options:"<option>Medicare 101, Jan 14</option><option>Turning 65 this year, Jan 21</option><option>Medicare for veterans, Jan 28</option>"}',
    '{n:"event",label:"Which seminar",type:"select",full:true,options:"<optgroup label=\\"In person\\"><option value=\\"s1\\">Medicare 101, Jan 14</option><option value=\\"s2\\">Turning 65 this year, Jan 21</option><option value=\\"s3\\">Medicare for veterans, Jan 28</option></optgroup><optgroup label=\\"Online\\"><option value=\\"w1\\" data-web>[Webinar title], [date], online</option><option value=\\"w2\\" data-web>[Webinar title], [date], online</option></optgroup>"}')
rep('{n:"guests",label:"Seats needed",type:"select",full:true,options:"<option>1</option><option>2</option><option>3</option><option>4</option>"}],btn:"RSVP",',
    '{n:"guests",label:"Seats needed",type:"select",full:true,options:"<option>1</option><option>2</option><option>3</option><option>4</option>"},{n:"wemail",label:"Email for your webinar link",type:"email",ac:"email",full:true,opt:true}],btn:"RSVP",')

# FAQ "ask" form: phone or email required depending on the choice (10-30 group)
# ---------------------------------------------------------------- JS: time picker (2, Eastern, sentence repairs)
rep('function nextDays(n){var out=[],d=new Date(Date.UTC(T.y,T.m-1,T.d));while(out.length<n){d=new Date(d.getTime()+864e5);var w=d.getUTCDay();if(w>0&&w<6)out.push(',
    '''/* PRELAUNCH 2: skip the office's closed days (six federal holidays, moved to the weekday they are observed) */
function nthDow(y,m,dow,nth){var d=new Date(Date.UTC(y,m-1,1)),c=0;while(true){if(d.getUTCDay()===dow&&++c===nth)return d.getUTCDate();d=new Date(d.getTime()+864e5)}}
function lastDow(y,m,dow){var d=new Date(Date.UTC(y,m,0));while(d.getUTCDay()!==dow)d=new Date(d.getTime()-864e5);return d.getUTCDate()}
function observed(y,m,d){var x=new Date(Date.UTC(y,m-1,d)),w=x.getUTCDay();if(w===6)x=new Date(x.getTime()-864e5);if(w===0)x=new Date(x.getTime()+864e5);return x.toISOString().slice(0,10)}
function closedDays(y){return [observed(y,1,1),observed(y,7,4),observed(y,12,25),observed(y+1,1,1),new Date(Date.UTC(y,4,lastDow(y,5,1))).toISOString().slice(0,10),new Date(Date.UTC(y,8,nthDow(y,9,1,1))).toISOString().slice(0,10),new Date(Date.UTC(y,10,nthDow(y,11,4,4))).toISOString().slice(0,10)]}
var CLOSED=closedDays(T.y).concat(closedDays(T.y+1));
function nextDays(n){var out=[],d=new Date(Date.UTC(T.y,T.m-1,T.d));while(out.length<n){d=new Date(d.getTime()+864e5);var w=d.getUTCDay();if(w>0&&w<6&&CLOSED.indexOf(d.toISOString().slice(0,10))<0)out.push(''')
rep('"<fieldset><legend>Time</legend>"', '"<fieldset><legend>Time (Eastern)</legend>"')
rep('''msg.innerHTML="<b>You're booked: "+pick("day")+" at "+pick("time")+", by "+pick("how").replace("At our","at our")+".</b> We'll call the day before to confirm.";
    w.innerHTML="";w.appendChild(msg);''',
    '''var how={"Phone":"by phone","Zoom":"on Zoom","At our Boca Raton office":"at our Boca Raton office"}[pick("how")]||pick("how");
    msg.innerHTML="<b>You're booked: "+pick("day")+" at "+pick("time")+" Eastern, "+how+".</b> We'll call the day before to confirm.";
    w.innerHTML="";w.appendChild(msg);seeIt(msg);''')

# ---------------------------------------------------------------- JS: submit handler (after-send visible, FAQ form rule, webinar text)
rep('''  var form=el.firstChild;
  form.addEventListener("submit",function(ev){
    ev.preventDefault();
    var bad=''',
    '''  var form=el.firstChild;
  if(id==="ask")askRules(form);
  if(id==="seminar")webinarRules(form,c);
  if(id==="contact")requestTag(form);
  form.addEventListener("submit",function(ev){
    ev.preventDefault();
    var bad=''')
rep('''    if(bad.length){done.textContent="Please fill in "+bad.map(function(i){return i.previousElementSibling.textContent.toLowerCase()}).join(", ")+" so an agent can reach you.";bad[0].focus();return}''',
    '''    if(bad.length){done.className="form-done";done.textContent="Please fill in "+bad.map(function(i){return i.previousElementSibling.textContent.replace(/\\s*\\(optional\\)/,"").trim().toLowerCase()}).join(", ")+" so an agent can reach you.";bad[0].focus({preventScroll:true});seeIt(done);return}''')
rep('''    var h3=document.createElement("h3");h3.textContent=c.done?c.done[0]:''',
    '''    var web=form.dataset.web==="1",dn=web?["You're registered.","We'll email your link and remind you the day before."]:c.done;
    var h3=document.createElement("h3");h3.textContent=dn?dn[0]:''')
rep('''var p1=document.createElement("p");p1.textContent=c.done?c.done[1]:''', '''var p1=document.createElement("p");p1.textContent=dn?dn[1]:''')
rep('''    $$(".fields,.consent,button[type=submit]",form).forEach(function(x){x.hidden=true});
  });
});''',
    '''    $$(".fields,.consent,button[type=submit],.req-tag",form).forEach(function(x){x.hidden=true});
    typeset(done);seeIt(done);
  });
});''')

HELPERS = r'''/* PRELAUNCH: after pressing send, the message or thank-you is scrolled into view (it was off screen on phones) */
function seeIt(el){setTimeout(function(){var r=el.getBoundingClientRect(),top=$(".site-head").getBoundingClientRect().bottom+16,bot=window.innerHeight-(window.matchMedia("(max-width:1160px)").matches?96:24);if(r.top<top||r.top>bot-60)window.scrollBy({top:r.top-top,behavior:canAnim?"smooth":"auto"})},30)}
/* PRELAUNCH: the FAQ form needs a phone for "Call me" and an email for "Email me"; switching clears a stale message */
function askRules(form){
  var sel=form.elements["reply"],ph=form.elements["phone"],em=form.elements["email"],done=$(".form-done",form);
  function sync(){var call=sel.value==="Call me";ph.required=call;em.required=!call;
    $(".opt",ph.parentNode).hidden=call;$(".opt",em.parentNode).hidden=!call;if(!done.classList.contains("thanks"))done.hidden=true}
  sel.addEventListener("change",sync);sync();
}
/* PRELAUNCH 42-48: webinars in the seat form. A webinar hides "Seats needed" and asks for an email for the link */
function webinarRules(form,c){
  var sel=form.elements["event"],seats=form.elements["guests"].parentNode,em=form.elements["wemail"],emf=em.parentNode,sub=$(".sub",form),note=$(".fine.small",form);
  var subIn=c.sub,noteIn=c.note,subWeb="We'll email your link and remind you the day before.",noteWeb="We'll use your number and email only to send your link and remind you. Registering doesn't sign you up for calls about plans.";
  $(".opt",emf).remove();
  function sync(){var web=sel.value.charAt(0)==="w";form.dataset.web=web?"1":"";seats.hidden=web;emf.hidden=!web;em.required=web;sub.textContent=subIn;note.textContent=noteIn;if(web){sub.textContent=subWeb;note.textContent=noteWeb}typeset(form)}
  sel.addEventListener("change",sync);form._sync=sync;sync();
}
/* PRELAUNCH 49-52: Client center requests are marked for the office on the contact form */
function requestTag(form){
  var tag=document.createElement("p");tag.className="req-tag";tag.hidden=true;
  var inp=document.createElement("input");inp.type="hidden";inp.name="request";
  var fields=$(".fields",form);fields.parentNode.insertBefore(tag,fields);form.appendChild(inp);
  form._request=function(kind){inp.value=kind;tag.hidden=!kind;tag.textContent=kind==="profile link"?"Request: send me my profile link":kind==="annual review"?"Request: book my annual review":"";var s=form.elements["situation"];if(s&&kind){s.value="review";s.dispatchEvent(new Event("change"))}};
}
$$("[data-form]").forEach(function(el){'''
rep('$$("[data-form]").forEach(function(el){', HELPERS)

# ---------------------------------------------------------------- JS: FAQ links (7)
rep('you pay nothing more for covered Part D drugs for the rest of the year', 'you pay nothing more for <a href=\\"#prescription-costs\\">covered Part D drugs</a> for the rest of the year')
rep('Covered insulin costs no more than $35 a month.', '<a href=\\"#prescription-costs\\">Covered insulin</a> costs no more than $35 a month.')
rep('Higher incomes pay more for Part B."}', '<a href=\\"https://www.ssa.gov/benefits/medicare/medicare-premiums.html\\" target=\\"_blank\\" rel=\\"noopener\\">Higher incomes pay more for Part B.</a>"}')
rep('no plan can charge more than $9,850 a year for covered in-network care, and many set a lower limit."}',
    'no plan can charge more than $9,850 a year for <a href=\\"#medicare-advantage\\">covered in-network care</a>, and many set a lower limit."}')
rep('{q:"What if I want to change plans?",a:"Annual Enrollment runs', '{q:"What if I want to change plans?",a:"<a href=\\"#plan-review\\">Annual Enrollment</a> runs')
rep('{q:"Can I spread out my drug costs?",a:"Yes. The Medicare Prescription Payment Plan lets you',
    '{q:"Can I spread out my drug costs?",a:"Yes. The <a href=\\"https://www.medicare.gov/prescription-payment-plan\\" target=\\"_blank\\" rel=\\"noopener\\">Medicare Prescription Payment Plan</a> lets you')

# ---------------------------------------------------------------- Guides: links between guides and to official pages (7)
rep('"You can\'t use a Medicare Supplement (Medigap) policy with a Medicare Advantage plan."',
    '"You can\'t use a <a href=\\"#medicare-supplement\\">Medicare Supplement (Medigap) policy</a> with a Medicare Advantage plan."')
rep('"Most plans include Part D drug coverage. Many add dental, vision and hearing benefits."',
    '"Most plans include <a href=\\"#prescription-costs\\">Part D drug coverage</a>. Many add dental, vision and hearing benefits."')
rep('"It works only with Original Medicare (Part A and Part B), not with Medicare Advantage."',
    '"It works only with Original Medicare (Part A and Part B), not with <a href=\\"#medicare-advantage\\">Medicare Advantage</a>."')
rep("\"It doesn't include drug coverage, so most people add a separate Part D plan.\"",
    "\"It doesn't include drug coverage, so most people add a separate <a href=\\\"#prescription-costs\\\">Part D plan</a>.\"")
rep('After creditable coverage ends, you have 63 days to join a drug plan without a penalty.',
    'After creditable coverage ends, you have 63 days to join a <a href=\\"#prescription-costs\\">drug plan</a> without a penalty.')
rep('A move, losing other coverage, or qualifying for Medicaid or Extra Help can open a Special Enrollment Period.',
    'A move, losing other coverage, or qualifying for <a href=\\"#medicare-and-medicaid\\">Medicaid or Extra Help</a> can open a Special Enrollment Period.')
rep('is a type of Medicare Advantage plan for people who have both Medicare and Medicaid.',
    'is a type of <a href=\\"#medicare-advantage\\">Medicare Advantage plan</a> for people who have both Medicare and Medicaid.')
rep('This is the main thing we check in a plan review."', 'This is the main thing we check in a <a href=\\"#plan-review\\">plan review</a>."')
rep('"The Medicare Prescription Payment Plan lets you pay out-of-pocket drug costs in monthly amounts across the year, instead of all at once at the pharmacy. Ask your plan to enroll."',
    '"The <a href=\\"https://www.medicare.gov/prescription-payment-plan\\" target=\\"_blank\\" rel=\\"noopener\\">Medicare Prescription Payment Plan</a> lets you pay out-of-pocket drug costs in monthly amounts across the year, instead of all at once at the pharmacy. Ask your plan to enroll."')
rep('online at MyACCESS or by phone.', 'online at <a href=\\"https://www.myflfamilies.com/medicaid\\" target=\\"_blank\\" rel=\\"noopener\\">MyACCESS</a> or by phone.')
rep('Apply through Social Security at ssa.gov or 1-800-772-1213.', 'Apply through Social Security at <a href=\\"https://www.ssa.gov/medicare/part-d-extra-help\\" target=\\"_blank\\" rel=\\"noopener\\">ssa.gov</a> or <span class=\\"nb\\">1-800-772-1213</span>.')
rep('Chart from Medicare.gov, \\"Compare Medigap plan benefits.\\"', 'Chart from Medicare.gov, <a href=\\"https://www.medicare.gov/health-drug-plans/medigap/basics/compare-plan-benefits\\" target=\\"_blank\\" rel=\\"noopener\\">\\"Compare Medigap plan benefits.\\"</a>')

# ---------------------------------------------------------------- Medigap K and L, 2027 (8)
rep('Out-of-pocket limit (2026)</th><td class=\\"n\\" colspan=\\"6\\">None</td><td>$8,000</td><td>$4,000</td>',
    'Out-of-pocket limit (2027)</th><td class=\\"n\\" colspan=\\"6\\">None</td><td>$8,360</td><td>$4,180</td>')
rep('Plans K and L have yearly out-of-pocket limits: $8,000 and $4,000 in 2026. <span class=\\"ph\\">[Update to 2027 limits when Medicare.gov posts them]</span>',
    'Plans K and L have yearly out-of-pocket limits: $8,360 and $4,180 in 2027.')

# ---------------------------------------------------------------- Medicare Savings Program table (5)
MSP = ('<div class=\\"msp\\"><h3>Florida limits, April 2026 through March 2027</h3>'
       '<table class=\\"msp-t\\"><thead><tr><th scope=\\"col\\">Program</th><th scope=\\"col\\">Monthly income, one person</th><th scope=\\"col\\">Monthly income, couple</th></tr></thead>'
       '<tbody><tr><th scope=\\"row\\">QMB</th><td>$1,350</td><td>$1,824</td></tr><tr><th scope=\\"row\\">SLMB</th><td>$1,616</td><td>$2,184</td></tr><tr><th scope=\\"row\\">QI</th><td>$1,816</td><td>$2,455</td></tr></tbody></table>'
       '<p>Savings and other countable resources: $9,950 for one person, $14,910 for a couple, for all three programs.</p>'
       '<p>The income limits are higher when family members who depend on you live with you.</p>'
       '<p><b>A little over? You may still qualify.</b> Florida doesn\'t count all income, and wages count for less than Social Security.</p>'
       '<p>Florida\'s Department of Children and Families decides who qualifies. We do not. We\'ll help you with the application at no cost.</p>'
       '<p class=\\"byline\\">Sources: <a href=\\"https://www.medicare.gov/medicare-savings-programs\\" target=\\"_blank\\" rel=\\"noopener\\">Medicare.gov</a> and Florida DCF, checked December 2026. The figures include the $20 of income Florida disregards. New limits take effect each spring.</p></div>')
rep('''p:["Florida's income limits for each program in 2027 are "+PH("2027 limits")+"."]}''', '''after:"''' + MSP + '''"}''')
rep('''    (x.p||[]).forEach(function(p){h+="<p>"+p+"</p>"});
    h+="</section>";''',
    '''    (x.p||[]).forEach(function(p){h+="<p>"+p+"</p>"});
    if(x.after)h+=x.after;
    h+="</section>";''')
# Prescription costs: source line
rep('''["$35","Insulin, per month","The most you pay for a month's supply of each covered insulin."]]},''',
    '''["$35","Insulin, per month","The most you pay for a month's supply of each covered insulin."]],after:"<p class=\\"byline\\">Amounts from CMS and Medicare.gov for 2027, checked December 2026.</p>"},''')

# ---------------------------------------------------------------- Checklists print, email, keep ticks (6)
rep('''  $("#g-crumb").textContent=g.t;$("#g-h1").textContent=g.h;$("#g-main").innerHTML=h;''',
    '''  $("#g-crumb").textContent=g.t;$("#g-h1").textContent=g.h;$("#g-main").innerHTML=h;checkTools($("#g-main"));''')
CHECK = r'''/* PRELAUNCH 6: checklists keep their ticks, print on their own and can be emailed */
function checkTools(root){
  $$("ul.check",root).forEach(function(ul){
    if(ul.dataset.tools)return;ul.dataset.tools="1";
    $$("input",ul).forEach(function(i){var k="apana-check:"+i.id;try{i.checked=localStorage.getItem(k)==="1"}catch(e){}
      i.addEventListener("change",function(){try{localStorage.setItem(k,i.checked?"1":"0")}catch(e){}})});
    var sec=ul.closest("section"),bar=document.createElement("div");bar.className="check-tools";
    bar.innerHTML="<button class=\"btn btn-secondary btn-sm\" type=\"button\">Print this checklist</button><a class=\"btn btn-secondary btn-sm\" href=\"#\">Email it to myself</a>";
    ul.parentNode.insertBefore(bar,ul.nextSibling);
    $("button",bar).addEventListener("click",function(){document.documentElement.classList.add("print-one");sec.classList.add("print-me");window.print();setTimeout(function(){document.documentElement.classList.remove("print-one");sec.classList.remove("print-me")},400)});
    $("a",bar).addEventListener("click",function(e){
      var title=($("h1",ul.closest("main"))||{}).textContent||"My Medicare checklist";
      var body=$$("li",ul).map(function(li){return ($("input",li).checked?"[x] ":"[ ] ")+li.textContent.trim()}).join("\n")+"\n\n"+location.href+"\nApana Insurance, (561) 918-2999";
      this.href="mailto:?subject="+encodeURIComponent("My checklist: "+title)+"&body="+encodeURIComponent(body);
    });
  });
}
checkTools(document);
window.addEventListener("afterprint",function(){document.documentElement.classList.remove("print-one");$$(".print-me").forEach(function(s){s.classList.remove("print-me")})});
/* PRELAUNCH 31: printing opens every folded answer and table, and shows blocks not yet scrolled into view */
var printOpened=[];
window.addEventListener("beforeprint",function(){$$(".rv").forEach(function(el){el.classList.add("in")});$$("details:not([open])").forEach(function(d){d.open=true;printOpened.push(d)})});
window.addEventListener("afterprint",function(){printOpened.forEach(function(d){d.open=false});printOpened=[]});

/* ---- Guide cards: the spotlight follows the pointer ---- */'''
rep('/* ---- Guide cards: the spotlight follows the pointer ---- */', CHECK)

# ---------------------------------------------------------------- Folded table: rotation + opens visibly (32, 33)
rep('if(window.matchMedia("(max-width:760px)").matches)$$("details.fold").forEach(function(d){d.open=false});',
    '''(function(){var mq=window.matchMedia("(max-width:760px)");
  if(mq.matches)$$("details.fold").forEach(function(d){d.open=false});
  /* Turning a phone sideways past 760px hides the fold's button, so open the table there */
  var onMq=function(){if(!mq.matches)$$("details.fold").forEach(function(d){d.open=true})};
  if(mq.addEventListener)mq.addEventListener("change",onMq);else if(mq.addListener)mq.addListener(onMq);
  /* Opened low on the screen, the table appears at once instead of waiting for the scroll reveal */
  $$("details.fold").forEach(function(d){d.addEventListener("toggle",function(){if(d.open)$$(".rv",d).forEach(function(el){el.classList.add("in");el.classList.remove("rv")})})});
})();''')

# ---------------------------------------------------------------- Router: RSVP preselect, call-back buttons, client center, calendar line
rep('''  var b=e.target.closest("[data-scroll-form]"); if(!b)return;
  var v=views.filter(function(x){return !x.hidden})[0], f=v&&($(".aside form",v)||$("form:not(#f-remind):not(#f-ask):not(#f-host)",v)||$("form",v));
  if(!f){location.hash="contact";return}''',
    '''  var b=e.target.closest("[data-scroll-form]"); if(!b)return;
  var v=views.filter(function(x){return !x.hidden})[0], ev=b.getAttribute("data-event"), f;
  /* PRELAUNCH 1: each RSVP opens the seat form on its own seminar or webinar */
  if(ev){f=$("#f-seminar");f.elements["event"].value=ev;if(f._sync)f._sync()}
  /* Page-foot and call-bar buttons always open a call-back form, never the seat, host or question form */
  else f=v&&($(".aside form",v)||$("form:not(#f-remind):not(#f-ask):not(#f-host):not(#f-seminar)",v));
  if(!f){location.hash="contact/callback";return}''')
rep('''/* ---- Scroll to the nearest form ---- */''',
    '''/* ---- Client center (PRELAUNCH 49-52) ---- */
(function(){
  var k=T.m*100+T.d,w=$("#cc-when");if(w)w.textContent=(k>=1015&&k<=1207)?"by December 7":"any time of year";
  document.addEventListener("click",function(e){
    var b=e.target.closest("[data-cc]");if(!b)return;
    var f=$("#f-contact");f._request(b.getAttribute("data-cc")==="profile"?"profile link":"annual review");
    f.scrollIntoView({behavior:canAnim?"smooth":"auto",block:"start"});
    setTimeout(function(){f.elements["name"].focus({preventScroll:true})},450);
  });
})();

/* ---- Scroll to the nearest form ---- */''')

# ---------------------------------------------------------------- CSS
CSS = r'''/* =====================================================================
   Pre-launch changes (Chris's private preview, changes 1 to 52,
   22 November to 3 December 2026). Rebuilt from his chat; kept at
   the end so these rules win.
   ===================================================================== */
/* Strip: the dot and the first words stay together */
.strip-lead{white-space:nowrap;display:inline-flex;align-items:center;gap:.6em;font-weight:600}
@media (max-width:600px){.strip-lead{gap:0}}
/* Forms and in-page jumps land under the header, not behind it */
[data-form],form.form,.form-done,#client-center{scroll-margin-top:calc(var(--head-h) + 28px + env(safe-area-inset-top,0px));scroll-margin-bottom:110px}
.req-tag{margin:0;padding:10px 14px;border-radius:var(--r-sm);background:var(--sky-100);color:var(--ink);font-weight:600}
.req-tag[hidden]{display:none}
.field[hidden]{display:none}
/* Same form title size everywhere ("Send me my dates" was larger) */
.inline-form .card h2,.article-main .card h2{font-size:clamp(1.6rem,1.35rem + .9vw,1.875rem);line-height:1.12;letter-spacing:-.032em}
/* Guide forms on phones and tablets match the Home and Contact forms */
@media (max-width:1020px){.aside .card{gap:20px;padding:clamp(24px,3vw,36px)}}
/* Webinars */
.dev-note{font-size:1rem}
/* Medicare Savings Program table: stays a three-column table on phones */
.msp{display:flex;flex-direction:column;gap:14px;padding:clamp(20px,2.6vw,28px);border-radius:var(--r-md);background:var(--mist)}
.msp h3{font-size:1.25rem;letter-spacing:-.02em;color:var(--ink)}
.msp p{margin:0}
table.msp-t{border-collapse:collapse;width:100%;font-size:1.0625rem}
table.msp-t th,table.msp-t td{text-align:left;padding:12px 10px 12px 0;border-bottom:1px solid var(--line-2);vertical-align:top}
table.msp-t thead th{font-weight:650;color:var(--ink);font-size:1rem}
table.msp-t tbody th{font-weight:650;color:var(--ink)}
table.msp-t td{font-variant-numeric:tabular-nums;color:var(--ink)}
@media (max-width:420px){table.msp-t{font-size:1rem}table.msp-t thead th{font-size:.9375rem}}
/* Checklist tools */
.check-tools{display:flex;flex-wrap:wrap;gap:10px 12px}
@media (max-width:600px){.check-tools .btn{flex:1 1 auto}}
/* About: placeholder for the second agent's photo */
.member-ph{aspect-ratio:1;width:100%;display:grid;place-content:center;border-radius:var(--r-md);background:var(--mist)}
/* Client center */
.cc-wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:clamp(28px,4vw,56px);align-items:start}
@media (max-width:1020px){.cc-wrap{grid-template-columns:minmax(0,1fr)}}
.cc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
@media (max-width:600px){.cc-grid{grid-template-columns:minmax(0,1fr)}}
.cc-card{display:flex;flex-direction:column;gap:10px;padding:clamp(22px,2.6vw,30px);border-radius:var(--r-lg);background:#fff;box-shadow:var(--shadow-card)}
.cc-card h3{font-size:1.375rem;letter-spacing:-.026em;color:var(--ink)}
.cc-card p{flex:1;margin:0}
.cc-go{background:none;border:0;padding:0;font:inherit;text-align:left;cursor:pointer;color:inherit}
.cc-does{font-size:.9375rem;line-height:1.4;font-weight:500;color:var(--blue)}
/* Footer: disclaimers run the full width; copyright left, policy links right */
.foot .disclaimer p{max-width:none}
.foot .legal{justify-content:flex-end}
.foot .legal > span:first-child{margin-right:auto}
@media (max-width:1109px){.foot .legal > span:first-child{flex-basis:100%}}
/* Tap areas: 44px or more in Safari too */
.brand{min-height:44px}
@media (pointer:coarse){.foot li a,.foot .legal a,.foot p a,a.tel{display:inline-flex;align-items:center;min-height:44px}}
/* Phones zoomed to 150-200% (a 390px phone at 200% is 195px wide): logo shrinks so the menu button stays on screen; long headline words fit */
@media (max-width:300px){
  .site-head .wrap{gap:8px}
  .brand{min-width:0;flex:0 1 auto}
  .brand img{height:auto;width:100%;max-height:24px}
  .burger{margin-right:-4px}
  h2{font-size:min(2.25rem,10.5vw)!important}
  .callbar .btn{padding-inline:.5em;font-size:1rem;white-space:nowrap}
}
/* Old Safari (iOS 15) has no overflow:clip, which let every page slide sideways */
@supports not (overflow:clip){.band,.hero{overflow-x:hidden}}
/* Windows High Contrast: the menu button and ticked boxes stay visible */
@media (forced-colors:active){
  .burger span::before,.burger span::after{background:CanvasText;forced-color-adjust:none}
  .consent input:checked,.check input:checked{background:Highlight;border-color:Highlight;forced-color-adjust:none}
  .consent input:checked::after,.check input:checked::after{background:HighlightText}
}
/* Printing (31): everything prints, black on white, without the header, strip, call bar or forms */
@media print{
  @page{margin:16mm}
  .strip,.progress,.callbar,.burger,.nav,.head-cta,.fx,.aside,[data-form],.jump,.check-tools,.closing .row,.dev-note,details.fold > summary{display:none!important}
  .site-head{position:static!important;box-shadow:none!important;background:#fff!important}
  .rv,.w,.sw{opacity:1!important;transform:none!important;filter:none!important;animation:none!important}
  *{-webkit-text-fill-color:currentColor!important;text-shadow:none!important}
  .dark,.on-dark,.panel.night,.band.dark{background:#fff!important;color:#000!important}
  .on-dark *{color:#000!important}
  body{background:#fff!important;color:#000!important}
  .band{padding-block:18px!important}
  details > .a,details > div{display:block!important}
  a{color:#000!important}
  html.print-one body *{visibility:hidden}
  html.print-one .print-me,html.print-one .print-me *{visibility:visible}
  html.print-one .print-me{position:absolute;left:0;top:0;width:100%}
}
</style>'''
rep('</style>', CSS)

open(path, "w", encoding="utf-8").write(s)
print("ok")
