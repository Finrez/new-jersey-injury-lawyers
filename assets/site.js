(function(){
  var d=document,root=d.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var now=new Date();
  d.getElementById('yr').textContent=now.getFullYear();
  var y=now.getFullYear()-2015;d.querySelectorAll('.yrs,#yrs').forEach(function(e){e.textContent=y+' years'});
  // live Newark clock in board header
  var nowEl=d.getElementById('now');
  function tick(){try{nowEl.textContent='Newark '+new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'}).format(new Date())+' · We answer 24 hours';}catch(e){}}
  if(nowEl){tick();setInterval(tick,30000);}
  // split-flap
  var CH='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
  function flip(scope,base){
    (scope||d).querySelectorAll('.flaps').forEach(function(f,fi){fi=fi+(base||0);
      var tiles=f.querySelectorAll('.flap:not(.sp)');
      tiles.forEach(function(t,i){
        var fin=t.textContent,n=8+i*2+fi*3,k=0;
        if(rm)return;
        var iv=setInterval(function(){k++;if(k>=n){t.textContent=fin;clearInterval(iv);return}t.textContent=CH[(Math.random()*CH.length)|0]},55);
      });
    });
  }
  // hero mini board: cycle the lit row
  var mini=d.querySelector('.mini');
  if(mini){var mrs=[].slice.call(mini.querySelectorAll('.mr')),mi=0,mp=false,n2=d.getElementById('now2');
    function mtime(){try{n2.textContent='Newark '+new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'2-digit'}).format(new Date())}catch(e){}}
    mtime();setInterval(mtime,30000);
    function mon(i){mrs[mi].classList.remove('on');mi=i;mrs[mi].classList.add('on')}
    mrs[0].classList.add('on');
    function mstep(){if(mp||d.hidden)return;var r=mini.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight||!r.height)return;mon((mi+1)%mrs.length);flip(mrs[mi])}
    mini.addEventListener('mouseover',function(e){var a=e.target.closest('.mr');mp=true;if(a&&a!==mrs[mi])mon(mrs.indexOf(a))});
    mini.addEventListener('mouseleave',function(){mp=false});
    mini.addEventListener('focusin',function(e){var a=e.target.closest('.mr');mp=true;if(a)mon(mrs.indexOf(a))});
    mini.addEventListener('focusout',function(){mp=false});
    if(!rm)setTimeout(function(){setInterval(mstep,2800)},3000);
  }
  if(d.querySelector('.pf')){
  // pathfinder tabs
  var tabs=[].slice.call(d.querySelectorAll('.pf [role=tab]')),pns=[].slice.call(d.querySelectorAll('.panel-b'));
  var rl=d.querySelector('.pf .rows');function orient(){rl.setAttribute('aria-orientation',innerWidth<=980?'horizontal':'vertical')}orient();addEventListener('resize',orient);
  function sel(i,focus){if(innerWidth<=980){var t=tabs[i],L=rl.scrollLeft,r=t.getBoundingClientRect(),R=rl.getBoundingClientRect();if(r.left<R.left||r.right>R.right)rl.scrollTo({left:L+r.left-R.left-18,behavior:rm?'auto':'smooth'})}var was=pns.findIndex(function(p){return!p.hidden});tabs.forEach(function(t,j){var on=j===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;pns[j].hidden=!on});if(focus)tabs[i].focus();if(was!==i&&!rm){var pn=pns[i];pn.classList.remove('enter');void pn.offsetWidth;pn.classList.add('enter');flip(pn,-2);flip(tabs[i],-2)}}
  tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(i)});t.addEventListener('keydown',function(e){var k=e.key,n=null;if(k==='ArrowDown'||k==='ArrowRight')n=(i+1)%tabs.length;else if(k==='ArrowUp'||k==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;else if(k==='Home')n=0;else if(k==='End')n=tabs.length-1;if(n!==null){e.preventDefault();sel(n,true)}})});
  // reserve tallest panel height
  var pfp=d.getElementById('pfpanels');
  function reserve(){pfp.style.minHeight='';if(innerWidth<=980)return;var cur=pns.findIndex(function(p){return!p.hidden}),mx=0;pns.forEach(function(p){p.hidden=false;p.style.position='absolute';p.style.visibility='hidden';p.style.inset='0 0 auto 0';mx=Math.max(mx,Math.ceil(p.getBoundingClientRect().height));p.style.position='';p.style.visibility='';p.style.inset=''});pns.forEach(function(p,j){p.hidden=j!==cur});pfp.style.minHeight=mx+'px'}
  reserve();addEventListener('load',reserve);if(d.fonts)d.fonts.ready.then(reserve);addEventListener('resize',reserve);
  }
  // "Talk about my case" preselects the form chip
  d.querySelectorAll('[data-pick]').forEach(function(a){a.addEventListener('click',function(){var r=d.getElementById(a.dataset.pick);if(r)r.checked=true})});
  // ticker pause
  var tkr=d.querySelector('.ticker'),tp=d.querySelector('.tk-pause');
  if(tp)tp.addEventListener('click',function(){var on=tkr.classList.toggle('paused');tp.setAttribute('aria-pressed',on);tp.setAttribute('aria-label',on?'Play the moving text':'Pause the moving text')});

  // scroll reveals, count-ups and line draws
  var RV=['.art-sec','.toc','.dep','.rel-row li','.facts>div','.res-row','.more-col','.cards>div','.revs-grid li','.sec .h2','.lede2','.track','.note','.rules>div','.stops li','.route .cta','.results .fig','.figcap','.ledger li','.fine','.st-photo','.st-copy>*','.tl','.tl li','.revs-top>*','.revs li','.revs-link','.office-band','.office .h2','.office .cols>div','.faq .side>*','.qa details','.review .intro>*','.formcard','.break .big','.break .small','footer.site .cols>div'];
  var rvEls=[];
  if(!rm){
    RV.forEach(function(q){d.querySelectorAll(q).forEach(function(el){if(el.hasAttribute('data-r'))return;el.setAttribute('data-r',(el.classList.contains('h2'))?'h':(el.classList.contains('tl')?'line':''));rvEls.push(el)})});
    // stagger siblings that share a parent
    rvEls.forEach(function(el){var sib=[].filter.call(el.parentNode.children,function(c){return c.hasAttribute('data-r')});var k=sib.indexOf(el);if(k>0)el.style.setProperty('--rd',Math.min(k,6)*90+'ms')});
  }
  function fmt(n,dec){return dec?n.toFixed(dec):Math.round(n).toLocaleString('en-US')}
  function count(el){var to=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,pre=el.dataset.pre||'',suf=el.dataset.suf||'',t0=null,dur=1400;
    function st(t){if(!t0)t0=t;var x=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-x,4);el.textContent=pre+fmt(to*e,dec)+suf;if(x<1)requestAnimationFrame(st)}requestAnimationFrame(st)}
  var cnt=[].slice.call(d.querySelectorAll('[data-count]'));
  if(!rm)cnt.forEach(function(el){el.dataset.final=el.textContent;el.textContent=(el.dataset.pre||'')+'0'+(el.dataset.suf||'')});
  var brk=d.querySelector('.break img');
  function reveal(){var H=innerHeight;
    for(var i=rvEls.length-1;i>=0;i--){var el=rvEls[i],r=el.getBoundingClientRect();if(r.top<H*.9&&r.bottom>0){el.classList.add('in');rvEls.splice(i,1)}}
    for(var j=cnt.length-1;j>=0;j--){var c=cnt[j],q=c.getBoundingClientRect();if(q.top<H*.98&&q.bottom>0){if(!rm)count(c);cnt.splice(j,1)}}
    if(brk&&!rm&&innerWidth>980){var b=brk.parentNode.parentNode.getBoundingClientRect();if(b.bottom>0&&b.top<H){var p=(b.top+b.height/2-H/2)/H;brk.style.transform='translate3d(0,'+(p*-60).toFixed(1)+'px,0) scale(1.12)'}}
  }
  addEventListener('scroll',function(){requestAnimationFrame(reveal)},{passive:true});addEventListener('resize',reveal);
  // ready sequence
  var done=false;
  var bd=d.querySelector('.board'),flipped=false;function bcheck(){if(flipped)return;if(!bd){flipped=true;setTimeout(flip,500);return}var r=bd.getBoundingClientRect();if(r.top<innerHeight*.85){flipped=true;bd.classList.add('in');setTimeout(flip,350)}}
  function ready(){if(done)return;done=true;root.classList.add('ready');bcheck();reveal();setTimeout(function(){d.querySelector('.tabbar').classList.add('in')},rm?0:1100)}
  function go(){Promise.resolve(d.fonts&&d.fonts.ready).then(function(){setTimeout(ready,250)})}
  if(d.readyState==='complete')go();else addEventListener('load',go);
  setTimeout(ready,4000);
  // menu
  var mb=d.querySelector('.menu-btn'),menu=d.getElementById('menu');
  [].forEach.call(menu.querySelectorAll('.menu-list li,.menu-foot>*'),function(el,i){el.style.setProperty('--i',i)});
  var hdr=d.querySelector('header.site');
  function openM(){root.style.setProperty('--hdr',Math.round(hdr.getBoundingClientRect().bottom)+'px');menu.hidden=false;void menu.offsetWidth;menu.querySelector('.menu-in').scrollTop=0;menu.classList.add('open');root.classList.add('menu-open');mb.setAttribute('aria-expanded','true');mb.setAttribute('aria-label','Close menu');setTimeout(function(){menu.querySelector('a').focus()},rm?0:200)}
  function closeM(ret){if(menu.hidden)return;menu.classList.remove('open');root.classList.remove('menu-open');mb.setAttribute('aria-expanded','false');mb.setAttribute('aria-label','Open menu');setTimeout(function(){if(!menu.classList.contains('open'))menu.hidden=true},rm?0:600);if(ret)mb.focus()}
  mb.addEventListener('click',function(){menu.classList.contains('open')?closeM(true):openM()});
  menu.addEventListener('click',function(e){if(e.target.closest('a'))closeM(false)});
  d.addEventListener('keydown',function(e){if(!menu.classList.contains('open'))return;if(e.key==='Escape'){closeM(true);return}
    if(e.key==='Tab'){var f=[mb].concat([].slice.call(menu.querySelectorAll('a'))),k=f.indexOf(d.activeElement);if(e.shiftKey&&k<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&k===f.length-1){e.preventDefault();f[0].focus()}}});
  addEventListener('resize',function(){if(innerWidth>980)closeM(false)});
  // scroll spy for tab bar
  var spies=[].slice.call(d.querySelectorAll('.tabbar [data-spy]')),ticking=false;
  var secs=[['top','What happens next'],['deadlines','Your clock'],['who-pays','Who pays first'],['what-we-do','What we do'],['recoveries','Recoveries'],['michael','Michael F. Boland'],['reviews','What clients say'],['newark','Newark office'],['questions','Common questions'],['review','Free case review']],fn=d.getElementById('fo-n'),ft=d.getElementById('fo-t'),spyIds=spies.map(function(a){return a.dataset.spy}).filter(function(id){return d.getElementById(id)});
  function spy(){ticking=false;var line=innerHeight*.4,cur=null;if(done)bcheck();
    var fi=0;secs.forEach(function(x,i){var el=d.getElementById(x[0]);if(el&&el.getBoundingClientRect().top<=line)fi=i});if(fn){fn.textContent=(fi<9?'0':'')+(fi+1);ft.textContent=secs[fi][1];}
    spyIds.forEach(function(id){var el=d.getElementById(id),r=el.getBoundingClientRect();if(r.top<=line&&r.bottom>line)cur=id});
    spies.forEach(function(a){var on=a.dataset.spy===cur;a.classList.toggle('on',on&&a.classList.contains('tb'));if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})}
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(spy)}},{passive:true});spy();
  if(d.getElementById('caseform')){
  // form steps
  var form=d.getElementById('caseform'),step=1,panels=form.querySelectorAll('.panel'),lis=form.querySelectorAll('.steps li'),next=d.getElementById('next'),back=d.getElementById('back'),st=d.getElementById('formstatus');
  function render(){panels.forEach(function(p){p.hidden=+p.dataset.step!==step});
    lis.forEach(function(l,i){if(i+1===step)l.setAttribute('aria-current','step');else l.removeAttribute('aria-current');l.classList.toggle('done',i+1<step)});
    back.hidden=step===1||step===4;next.hidden=step===4;next.textContent=step===3?'Send my case review':'Next';}
  next.addEventListener('click',function(){
    if(step===1&&!form.querySelector('input[name=type]:checked')){st.textContent='Choose what happened to continue, or pick “Something else”.';return}
    if(step===3){var f=d.getElementById('f-first'),p=d.getElementById('f-phone');if(!f.value.trim()||!p.value.trim()){st.textContent='Please add your first name and a phone number so we can call you.';(f.value.trim()?p:f).focus();return}}
    st.textContent='';step++;render();
    var t=step===4?d.getElementById('thanks'):form.querySelector('.panel[data-step="'+step+'"] input, .panel[data-step="'+step+'"] textarea');if(t)t.focus();
  });
  back.addEventListener('click',function(){st.textContent='';step--;render();});
  render();
  }
})();