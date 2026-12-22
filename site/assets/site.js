(function(){
  var WA='https://wa.me/971585414999?text=';
  var d=document,b=d.body;
  function $(s,c){return (c||d).querySelector(s)}
  function $$(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))}
  function aed(n){return 'AED '+Math.round(n).toLocaleString('en-US')}
  /* lead tracking: sends a generate_lead event when Google Analytics is switched on (GA4_ID in gen.py) */
  function lead(m){try{if(window.gtag)gtag('event','generate_lead',{method:m,page_path:location.pathname})}catch(e){}}
  /* every form enquiry is also emailed to Mark, so a lead is kept even if the visitor never presses Send in WhatsApp */
  var LEAD_URL='https://formsubmit.co/ajax/715e5c60acd46c05a631cf518901d219';
  function sendLead(fm,msg){
    var fd=new FormData(),hp=fm.querySelector('input[name="_honey"]');if(hp&&hp.value)return;
    var nm=fm.querySelector('[name="name"]'),ph=fm.querySelector('[name="phone"]');
    fd.append('_subject','New website enquiry: '+((nm&&nm.value)||'visitor')+' ('+(document.title.split('|')[0].trim())+')');
    fd.append('_template','table');fd.append('_captcha','false');
    fd.append('Name',(nm&&nm.value)||'');fd.append('Phone',(ph&&ph.value)||'');
    fd.append('Enquiry',msg);fd.append('Page',location.href);
    try{fetch(LEAD_URL,{method:'POST',body:fd,headers:{'Accept':'application/json'},keepalive:true}).catch(function(){})}catch(e){}
    lead('form_email');
    var ok=fm.querySelector('.sent');if(!ok){ok=document.createElement('p');ok.className='small sent full';ok.setAttribute('role','status');ok.style.marginTop='12px';fm.appendChild(ok)}
    ok.textContent='Thank you. Mark has your details and will contact you shortly. If WhatsApp opened, press Send there for the fastest reply.';
  }
  function openWA(t){lead('whatsapp_form');window.open(WA+encodeURIComponent(t),'_blank','noopener')}
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');
    if(h.indexOf('wa.me/')>-1)lead('whatsapp');else if(h.indexOf('tel:')===0)lead('phone');else if(h.indexOf('mailto:')===0)lead('email')});

  /* menu */
  var burger=$('.burger');
  if(burger){burger.addEventListener('click',function(){var o=b.classList.toggle('menu-open');burger.setAttribute('aria-expanded',o)});
    $$('.nav a').forEach(function(a){a.addEventListener('click',function(){b.classList.remove('menu-open');burger.setAttribute('aria-expanded','false')})});}

  /* transparent header on home */
  var hdr=$('.hdr.home');
  if(hdr){var f=function(){hdr.classList.toggle('solid',window.scrollY>window.innerHeight*0.55)};f();window.addEventListener('scroll',f,{passive:true});}

  /* hero video */
  var v=$('.hero video');
  if(v){v.muted=true;var r=function(){try{v.playbackRate=1.5}catch(e){}};r();v.addEventListener('loadedmetadata',r);v.addEventListener('play',r);
    var p=v.play();if(p&&p.catch)p.catch(function(){});}

  /* in-view videos: play only while visible */
  var iv=$$('video[data-inview]');
  if(iv.length){iv.forEach(function(x){x.muted=true});
    if('IntersectionObserver' in window&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)){
      var vo=new IntersectionObserver(function(es){es.forEach(function(e){var x=e.target;if(e.isIntersecting){var q=x.play();if(q&&q.catch)q.catch(function(){})}else x.pause()})},{threshold:0.25});
      iv.forEach(function(x){vo.observe(x)});}else{iv.forEach(function(x){if(!/\b(loop|bgv)\b/.test(x.className))x.controls=true})}}

  /* reveal */
  if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    $$('.reveal').forEach(function(el){io.observe(el)});}else{$$('.reveal').forEach(function(el){el.classList.add('in')})}

  /* enquiry forms -> WhatsApp */
  $$('form[data-wa]').forEach(function(fm){
    fm.addEventListener('submit',function(e){e.preventDefault();
      var lines=[fm.getAttribute('data-wa')];
      $$('.field',fm).forEach(function(fl){var l=$('label',fl),i=$('input,select,textarea',fl);if(!l||!i)return;var val=(i.value||'').trim();if(val)lines.push(l.textContent.replace(/\s*\*$/,'')+': '+val)});
      var msg=lines.join('\n');
      openWA(msg);
      sendLead(fm,msg);
    });
  });

  /* short lead form: emails Mark the request, no WhatsApp needed (Mark 22 Dec) */
  $$('form[data-lead]').forEach(function(fm){
    fm.addEventListener('submit',function(e){e.preventDefault();
      var lines=[fm.getAttribute('data-lead')];
      $$('.field',fm).forEach(function(fl){var l=$('label',fl),i=$('input,select',fl);if(!l||!i)return;var val=(i.value||'').trim();if(val)lines.push(l.textContent+': '+val)});
      var msg=lines.join('\n');
      sendLead(fm,msg);lead('lead_form');
      try{if(window.gtag)gtag('event','resale_list_request',{page_path:location.pathname})}catch(err){}
      var ok=fm.querySelector('.sent');
      if(ok){ok.innerHTML='Thank you. Mark will send you the list on WhatsApp shortly. <a href="'+WA+encodeURIComponent('Hello Mark, I just asked for the Palm Jebel Ali resale list on your website.\n'+msg)+'" target="_blank" rel="noopener">Message him now</a>'}
      var btn=fm.querySelector('button[type=submit]');if(btn){btn.disabled=true;btn.textContent='Request sent'}
    });
  });

  /* frond map: start scrolled to the centre on narrow screens */
  $$('.mp-scroll').forEach(function(m){if(m.scrollWidth>m.clientWidth)m.scrollLeft=(m.scrollWidth-m.clientWidth)/2});
  /* listings */
  var grid=$('#listings-grid');
  if(grid){
    var cards=$$('.lst',grid),fb=$('#f-beds'),ff=$('#f-frond'),fs=$('#f-sort'),cnt=$('#f-count');
    var sel=[],bar=$('.shortbar'),barN=$('#bar-n'),barSend=$('#bar-send');
    function apply(){var n=0,list=cards.slice();
      list.sort(function(a,c){var x=+a.dataset.price,y=+c.dataset.price;return fs.value==='desc'?y-x:x-y});
      list.forEach(function(c){grid.appendChild(c);var ok=(fb.value==='all'||c.dataset.beds===fb.value)&&(ff.value==='all'||c.dataset.frond===ff.value);c.hidden=!ok;if(ok)n++});
      cnt.textContent=n+(n===1?' villa':' villas');}
    try{var q=new URLSearchParams(location.search);if(q.get('frond')&&$('option[value="'+q.get('frond')+'"]',ff))ff.value=q.get('frond');if(q.get('beds')&&$('option[value="'+q.get('beds')+'"]',fb))fb.value=q.get('beds');}catch(e){}
    [fb,ff,fs].forEach(function(x){x.addEventListener('change',apply)});apply();
    $$('.mp a.pin[data-f]').forEach(function(p){p.addEventListener('click',function(e){if(!$('option[value="'+p.dataset.f+'"]',ff))return;e.preventDefault();ff.value=p.dataset.f;apply();$('#listings').scrollIntoView({behavior:'smooth'})})});
    function upd(){barN.textContent=sel.length+(sel.length===1?' villa selected':' villas selected');bar.classList.toggle('show',sel.length>0);b.classList.toggle('has-bar',sel.length>0)}
    cards.forEach(function(c){
      $('.add',c).addEventListener('click',function(){var id=c.dataset.id,i=sel.indexOf(id),btn=this;
        if(i<0){sel.push(id);btn.setAttribute('aria-pressed','true');btn.textContent='Shortlisted ✓'}else{sel.splice(i,1);btn.setAttribute('aria-pressed','false');btn.textContent='Add to shortlist'}upd()});
      $('.ask',c).addEventListener('click',function(e){e.preventDefault();openWA('Hello Mark, please confirm availability, price and remaining developer payments for this Palm Jebel Ali villa:\n'+c.dataset.summary)});
    });
    barSend.addEventListener('click',function(){var t=['Hello Mark, please confirm availability, price and remaining developer payments for my Palm Jebel Ali shortlist:'];
      sel.forEach(function(id,k){var c=$('.lst[data-id="'+id+'"]',grid);t.push((k+1)+'. '+c.dataset.summary)});openWA(t.join('\n'))});
  }

  /* sortable tables */
  $$('table.sortable').forEach(function(t){
    $$('th',t).forEach(function(th,i){th.addEventListener('click',function(){
      var tb=t.tBodies[0],rows=$$('tr',tb),asc=th.dataset.dir!=='asc';
      $$('th',t).forEach(function(h){delete h.dataset.dir});th.dataset.dir=asc?'asc':'desc';
      rows.sort(function(a,b){var x=a.cells[i].dataset.v||a.cells[i].textContent,y=b.cells[i].dataset.v||b.cells[i].textContent;
        var nx=parseFloat(x),ny=parseFloat(y);var r=(!isNaN(nx)&&!isNaN(ny))?nx-ny:String(x).localeCompare(String(y));return asc?r:-r});
      rows.forEach(function(r){tb.appendChild(r)});
    })});
  });

  /* cost estimator */
  var calc=$('#calc');
  if(calc){var g=function(id){return parseFloat(($('#'+id).value||'').replace(/,/g,''))||0};
    function run(){var price=g('c-price'),dld=price*(+$('#c-dld').value)/100,brk=price*g('c-brk')/100,vat=brk*0.05,title=price?520:0,oth=g('c-oth'),tot=price+dld+brk+vat+title+oth;
      $('#o-price').textContent=aed(price);$('#o-dld').textContent=aed(dld);$('#o-brk').textContent=aed(brk);$('#o-vat').textContent=aed(vat);$('#o-title').textContent=aed(title);$('#o-oth').textContent=aed(oth);$('#o-tot').textContent=price?aed(tot):'Enter a price';
      var oc=g('b-price'),pc=+$('#b-paid').value;$('#o-paid').textContent=aed(oc*pc/100);$('#o-bal').textContent=oc?aed(oc*(100-pc)/100):'Enter contract price';}
    $$('input,select',calc).forEach(function(x){x.addEventListener('input',run);x.addEventListener('change',run)});run();}

  /* position compare */
  var cmp=$('#cmp');
  if(cmp){var keys=[['frond','Frond'],['ori','Orientation'],['pos','Position along frond'],['out','Outlook'],['nb','Neighbour relationship'],['paid','Developer amount paid']];
    var body=$('#cmp-body'),todo=$('#cmp-todo'),send=$('#cmp-send');
    function val(o,k){return $('[name="'+o+'-'+k+'"]',cmp).value}
    function run(){var h='',miss=[];keys.forEach(function(k){var a=val('o1',k[0]),c=val('o2',k[0]);h+='<tr><td>'+k[1]+'</td><td class="'+(a==='Not verified'?'tbv':'')+'">'+a+'</td><td class="'+(c==='Not verified'?'tbv':'')+'">'+c+'</td></tr>';if(a==='Not verified'||c==='Not verified')miss.push(k[1])});
      body.innerHTML=h;todo.textContent=miss.length?'Still to verify: '+miss.join(', ')+'.':'All position fields entered. Asking price, exact plot, outstanding balance and instalment dates still need an individual review.';}
    $$('select,input',cmp).forEach(function(x){x.addEventListener('change',run);x.addEventListener('input',run)});run();
    send.addEventListener('click',function(){var t=['Hello Mark, please help me compare these Palm Jebel Ali villa positions.','My priority: '+$('#cmp-pri').value,'These are my inputs, to be checked against the villa documents.'];
      ['o1','o2'].forEach(function(o,i){t.push('','Option '+(i+1)+': '+($('[name="'+o+'-ref"]',cmp).value||'Reference to discuss'));keys.forEach(function(k){t.push(k[1]+': '+val(o,k[0]))})});
      t.push('','Please also compare layout, asking price, outstanding developer balance, instalment dates and transfer requirements.');openWA(t.join('\n'))});
  }
})();

/* Google Ads click id: keep gclid for 90 days, add it to WhatsApp messages as a reference
   so a qualified buyer can be uploaded back to Google Ads as an offline conversion. */
(function(){
  var K='md_gclid',now=Date.now(),id=null;
  try{
    var q=new URLSearchParams(location.search),g=q.get('gclid')||q.get('gbraid')||q.get('wbraid');
    if(g){localStorage.setItem(K,JSON.stringify({id:g,t:now}))}
    var s=JSON.parse(localStorage.getItem(K)||'null');
    if(s&&now-s.t<90*864e5)id=s.id;
  }catch(e){}
  document.addEventListener('click',function(ev){
    var a=ev.target.closest&&ev.target.closest('a[href*="wa.me/"]');if(!a)return;
    if(typeof gtag==='function')gtag('event','whatsapp_click',{link_url:a.href,page_path:location.pathname,gclid:id||''});
    if(!id)return;
    var h=a.href,i=h.indexOf('text='),t='';
    if(i>-1){t=decodeURIComponent(h.slice(i+5).split('&')[0].replace(/\+/g,' '));h=h.slice(0,i-1)}
    if(t.indexOf('Ref: '+id)>-1)return;
    t=t+(t?'\n\n':'')+'Ref: '+id;
    a.href=h+(h.indexOf('?')>-1?'&':'?')+'text='+encodeURIComponent(t);
  },true);
})();
