// Real form sending (WordPress). Loaded by build.js after the other patches.
module.exports=function(rep){
rep('"<div class=\\"form-done\\" role=\\"status\\" hidden></div>"+',
 '"<div class=\\"hp\\" aria-hidden=\\"true\\" style=\\"position:absolute;left:-9999px\\"><label>Leave empty<input type=\\"text\\" name=\\"website\\" tabindex=\\"-1\\" autocomplete=\\"off\\"></label></div><div class=\\"form-done\\" role=\\"status\\" hidden></div>"+');
rep('    var first=(form.elements["name"].value.trim().split(/\\s+/)[0]||"").slice(0,30);\n    done.className="thanks";done.textContent="";',
 '    if(form.dataset.sending)return;form.dataset.sending="1";var sbtn=$("button[type=submit]",form);if(sbtn)sbtn.disabled=true;\n'+
 '    sendLead(form,id,c).then(function(){form.dataset.sending="";if(sbtn)sbtn.disabled=false;showThanks()},function(){form.dataset.sending="";if(sbtn)sbtn.disabled=false;done.className="form-done";done.innerHTML="Sorry, that didn\'t go through. Please try again or call us at <a href=\\"tel:+15619182999\\">(561) 918-2999</a>.";seeIt(done)});\n'+
 '  });\n  function showThanks(){var done=$(".form-done",form);\n'+
 '    var first=(form.elements["name"].value.trim().split(/\\s+/)[0]||"").slice(0,30);\n    done.className="thanks";done.textContent="";');
rep('    var p2=document.createElement("p");p2.textContent="This is a design preview, so nothing was sent.";\n','');
rep('    done.appendChild(p2);\n','');
rep('    typeset(done);seeIt(done);\n  });\n});','    typeset(done);seeIt(done);\n  }\n});');
rep('function bookStep(fid,first){','function bookStep(fid,first){var formEl=document.getElementById(fid);');
rep('    w.innerHTML="";w.appendChild(msg);seeIt(msg);',
 '    var em=$("#"+fid+"-bemail",w);sendLead(formEl,"booking",{},{booking_day:pick("day"),booking_time:pick("time")+" Eastern",booking_how:pick("how"),booking_email:em?em.value:""}).catch(function(){});\n    w.innerHTML="";w.appendChild(msg);seeIt(msg);');
rep('function seeIt(el){', `/* Sends a form to WordPress: saved as a Lead, emailed to the office, and passed to Salesforce once set up */
var UTM=(function(){var k="apana_utm",o={};try{o=JSON.parse(sessionStorage.getItem(k)||"{}")}catch(e){}var q=new URLSearchParams(location.search);["utm_source","utm_medium","utm_campaign","utm_term","utm_content","gclid","fbclid"].forEach(function(n){if(q.get(n))o[n]=q.get(n)});if(!o.landing)o.landing=location.pathname;if(!o.referrer)o.referrer=document.referrer||"";try{sessionStorage.setItem(k,JSON.stringify(o))}catch(e){}return o})();
function sendLead(form,id,c,extra){
  var cfg=window.APANA_FORMS||{};if(!cfg.url)return Promise.reject(new Error("no endpoint"));
  var fd=new FormData();fd.append("action","apana_lead");fd.append("form",id);fd.append("page",location.pathname);
  $$("input,select,textarea",form).forEach(function(i){if(!i.name||(i.type==="radio"&&!i.checked))return;if(i.type==="checkbox"){if(i.name==="consent"){fd.append("consent",i.checked?"yes":"no");if(i.checked){var t=i.nextElementSibling;fd.append("consent_text",t?t.textContent:"")}}return}fd.append(i.name,i.value)});
  $$("select",form).forEach(function(s){var o=s.options[s.selectedIndex];if(o)fd.append(s.name+"_label",o.textContent)});
  Object.keys(UTM).forEach(function(k){fd.append(k,UTM[k])});
  if(extra)Object.keys(extra).forEach(function(k){fd.append(k,extra[k])});
  return fetch(cfg.url,{method:"POST",body:fd,credentials:"same-origin"}).then(function(r){return r.json()}).then(function(j){if(!j||!j.success)throw new Error("failed");return j});
}
function seeIt(el){`);
};
