/* محاسبة على القهوة — مشغل ثابت مشترك */
(function(){
  var SITE='https://podcast.itqan-ifrs.com/';
  var state={eps:[],cur:null,audio:null};

  function fmt(s){
    if(!isFinite(s)||s<0)s=0; s=Math.floor(s);
    var m=Math.floor(s/60),x=s%60;
    return m+':'+(x<10?'0':'')+x;
  }
  function key(id){return 'macaq_pos_'+id;}
  function saved(id){var v=localStorage.getItem(key(id));return v?parseFloat(v):0;}

  function build(){
    var el=document.createElement('div');
    el.id='player';
    el.innerHTML=
      '<div class="pl-top">'+
        '<img id="plCover" src="logo-icon-96.png?v=2" alt="">'+
        '<div class="pl-info"><b id="plTitle">اختر حلقة</b><span id="plSub">محاسبة على القهوة</span></div>'+
        '<div class="pl-btns">'+
          '<button class="pb rate" id="plRate" aria-label="سرعة التشغيل">1x</button>'+
          '<button class="pb" id="plBack" aria-label="ارجع ١٥ ثانية">&#8634;15</button>'+
          '<button class="pb main" id="plPlay" aria-label="تشغيل">&#9654;</button>'+
          '<button class="pb" id="plFwd" aria-label="قدّم ١٥ ثانية">15&#8635;</button>'+
        '</div>'+
      '</div>'+
      '<div class="bar-wrap"><span class="time" id="plCur">0:00</span>'+
        '<div id="bar"><i></i><b></b></div>'+
        '<span class="time" id="plDur">0:00</span></div>';
    document.body.appendChild(el);
    state.audio=new Audio();
    state.audio.preload='metadata';
    state.audio.addEventListener('timeupdate',onTime);
    state.audio.addEventListener('loadedmetadata',onTime);
    state.audio.addEventListener('ended',function(){setPlayIcon(false);localStorage.removeItem(key(state.cur.id));});
    state.audio.addEventListener('play',function(){setPlayIcon(true);countPlay();});
    state.audio.addEventListener('pause',function(){setPlayIcon(false);});

    document.getElementById('plPlay').onclick=toggle;
    document.getElementById('plBack').onclick=function(){seek(state.audio.currentTime-15);};
    document.getElementById('plFwd').onclick=function(){seek(state.audio.currentTime+15);};
    document.getElementById('plRate').onclick=cycleRate;

    var bar=document.getElementById('bar'),drag=false;
    function pos(e){
      var r=bar.getBoundingClientRect();
      var x=(e.touches?e.touches[0].clientX:e.clientX)-r.left;
      return Math.min(1,Math.max(0,x/r.width));
    }
    function start(e){drag=true;state.audio.currentTime=pos(e)*state.audio.duration;onTime();}
    bar.addEventListener('pointerdown',function(e){drag=true;bar.setPointerCapture(e.pointerId);state.audio.currentTime=pos(e)*state.audio.duration;onTime();});
    bar.addEventListener('pointermove',function(e){if(drag){state.audio.currentTime=pos(e)*state.audio.duration;onTime();}});
    bar.addEventListener('pointerup',function(){drag=false;});
    bar.addEventListener('click',function(e){state.audio.currentTime=pos(e)*state.audio.duration;onTime();});

    setInterval(function(){
      if(state.cur&&state.audio.currentTime>1)localStorage.setItem(key(state.cur.id),state.audio.currentTime.toFixed(1));
    },4000);
  }

  function setPlayIcon(playing){
    var b=document.getElementById('plPlay');
    b.innerHTML=playing?'&#10074;&#10074;':'&#9654;';
    b.setAttribute('aria-label',playing?'إيقاف':'تشغيل');
  }
  function onTime(){
    var a=state.audio,d=a.duration||0,c=a.currentTime||0;
    var pct=d?Math.min(100,c/d*100):0;
    document.querySelector('#bar i').style.width=pct+'%';
    document.querySelector('#bar b').style.left=pct+'%';
    document.getElementById('plCur').textContent=fmt(c);
    document.getElementById('plDur').textContent=fmt(d);
    if(d&&state.cur){
      var sub=document.getElementById('plSub');
      var left=Math.max(0,d-c);
      sub.textContent=fmt(left)+' متبقي';
    }
  }
  function seek(t){var d=state.audio.duration||0;if(!d)return;state.audio.currentTime=Math.min(d,Math.max(0,t));onTime();}
  function toggle(){
    if(!state.cur)return;
    if(state.audio.paused){state.audio.play().catch(function(){});}
    else state.audio.pause();
  }
  function cycleRate(){
    var r=state.audio.playbackRate;
    var next=(Math.abs(r-1)<0.01)?1.5:1;
    state.audio.playbackRate=next;
    document.getElementById('plRate').textContent=next+'x';
    document.querySelectorAll('[data-rate]').forEach(function(b){b.textContent=next+'x';});
  }

  function load(ep,opts){
    opts=opts||{};
    state.cur=ep;
    state.audio.src=ep.audio;
    document.getElementById('plTitle').textContent=ep.num+'. '+ep.title;
    document.getElementById('plSub').textContent=ep.durationLabel+' · '+ep.dateLabel;
    var pos=saved(ep.id);
    if(pos>3){
      state.audio.addEventListener('loadedmetadata',function once(){
        state.audio.removeEventListener('loadedmetadata',once);
        state.audio.currentTime=pos;
        onTime();
      });
    }
    document.querySelectorAll('[data-ep]').forEach(function(r){
      r.classList.toggle('active',r.getAttribute('data-ep')===ep.id);
    });
    if(navigator.mediaSession&&window.MediaMetadata){
      try{navigator.mediaSession.metadata=new MediaMetadata({title:ep.title,artist:'السيد إبراهيم',album:'محاسبة على القهوة',artwork:[{src:SITE+'cover-600.jpg',sizes:'600x600',type:'image/jpeg'}]});}catch(e){}
    }
    if(opts.play!==false)state.audio.play().catch(function(){});
    return state.audio;
  }

  window.PodPlayer={load:load,toggle:toggle,audio:function(){return state.audio;},seek:seek,rate:cycleRate};

  document.addEventListener('DOMContentLoaded',function(){
    build();
    fetch('episodes.json?v=26',{cache:'no-cache'}).then(function(r){return r.json();}).then(function(d){
      state.eps=d.episodes||[];
      var want=document.body.getAttribute('data-ep');
      var ep=state.eps.filter(function(e){return e.id===want;})[0]||state.eps[0];
      if(!ep)return;
      // لا تشغيل تلقائي: حمّل بيانات الحلقة والموضع المحفوظ بس
      state.cur=ep;
      state.audio.src=ep.audio;
      document.getElementById('plTitle').textContent=ep.num+'. '+ep.title;
      document.getElementById('plSub').textContent=ep.durationLabel+' · '+ep.dateLabel;
      var pos=saved(ep.id);
      state.audio.addEventListener('loadedmetadata',function(){
        if(pos>3){state.audio.currentTime=pos;}
        onTime();
      });
      document.querySelectorAll('[data-ep]').forEach(function(r){
        r.classList.toggle('active',r.getAttribute('data-ep')===ep.id);
      });
      document.querySelectorAll('[data-play]').forEach(function(b){
        b.addEventListener('click',function(ev){
          ev.preventDefault();ev.stopPropagation();
          var id=b.getAttribute('data-play');
          var e=state.eps.filter(function(x){return x.id===id;})[0];
          if(!e)return;
          if(state.cur&&state.cur.id===e.id&&!state.audio.paused){state.audio.pause();}
          else if(state.cur&&state.cur.id===e.id){state.audio.play().catch(function(){});}
          else{load(e);}
        });
      });
      document.querySelectorAll('[data-ep-row]').forEach(function(r){
        r.addEventListener('click',function(ev){
          if(ev.target.closest('[data-play]'))return;
          var id=r.getAttribute('data-ep-row');
          var e=state.eps.filter(function(x){return x.id===id;})[0];
          if(e)load(e);
        });
      });
    }).catch(function(){});
  });
})();

/* ===== عدّاد مرات التشغيل (abacus.jasoncameron.dev) ===== */
var PLAYS_HIT='https://abacus.jasoncameron.dev/hit/elsayed1334/macaq-plays-v2';
var PLAYS_GET='https://abacus.jasoncameron.dev/get/elsayed1334/macaq-plays-v2';
function showPlays(v){var el=document.getElementById('plays');if(el&&typeof v==='number')el.textContent=v.toLocaleString('en-US');}
fetch(PLAYS_GET).then(function(r){return r.json();}).then(function(d){showPlays(d&&typeof d.value==='number'?d.value:0);}).catch(function(){showPlays(0);});
var lastCountAt=0;
function countPlay(){
  var now=Date.now();
  if(now-lastCountAt<5000)return;
  lastCountAt=now;
  fetch(PLAYS_HIT).then(function(r){return r.json();}).then(function(d){if(d&&typeof d.value==='number')showPlays(d.value);}).catch(function(){});
}

/* زر قناة مهنة على تلجرام — أعلى كل صفحة | MIHNA Telegram button */
(function(){
  if(window.__mihnaTop)return; window.__mihnaTop=1;
  var CSS=['.mihna-top{display:block;text-align:center;padding:6px 10px;box-sizing:border-box;position:relative;z-index:5}','.mihna-top a{display:inline-block;max-width:100%;padding:5px 12px;border:1px solid rgba(34,158,217,.42);border-radius:999px;background:rgba(34,158,217,.10);color:inherit;text-decoration:none;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;vertical-align:middle;font:600 12.5px/1.4 system-ui,-apple-system,"Segoe UI",Tahoma,Arial,sans-serif}','.mihna-top a:hover{background:rgba(34,158,217,.18)}','.mihna-top .mt-ic{display:inline-block;width:18px;height:18px;line-height:18px;border-radius:50%;background:#229ED9;color:#fff;text-align:center;font-size:10px;margin-inline-end:5px;vertical-align:-4px}','.mihna-top .mt-go{color:#229ED9;margin-inline-start:6px}','.mihna-top .mt-en{display:none}','html[lang="en"] .mihna-top .mt-ar,html[data-lang="en"] .mihna-top .mt-ar{display:none}','html[lang="en"] .mihna-top .mt-en,html[data-lang="en"] .mihna-top .mt-en{display:inline}','@media(max-width:520px){.mihna-top .mt-sub{display:none}}','@media(max-width:430px){.mihna-top{padding:5px 8px}.mihna-top a{font-size:12px;padding:5px 10px}}'].join("\n");
  function run(){
    try{
      if(document.getElementById('mihna-top'))return;
      var st=document.createElement('style'); st.textContent=CSS; document.head.appendChild(st);
      var w=document.createElement('div');
      w.id='mihna-top'; w.className='mihna-top';
      w.innerHTML='<a href="https://t.me/MIHNA870" target="_blank" rel="noopener" aria-label="قناة مهنة على تلجرام"><span class="mt-ic" aria-hidden="true">✈</span><span class="mt-ar" dir="rtl">قناة مهنة على تلجرام<span class="mt-sub"> — وظائف محاسبين كل يوم</span></span><span class="mt-en" dir="ltr">MIHNA jobs on Telegram<span class="mt-sub"> — new accounting jobs daily</span></span><span class="mt-go mt-ar" dir="rtl">· انضم ←</span><span class="mt-go mt-en" dir="ltr">· Join →</span></a>';
      if(!document.body)return;
      document.body.insertBefore(w,document.body.firstChild);
    }catch(e){}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run); else run();
})();

/* شريط شبكة إتقان — يظهر في كل صفحات الحلقات */
(function(){
  function strip(){
    try{
      if(document.getElementById('netstrip'))return;
      var A='text-decoration:none;color:#0b3b5b;background:#fff;border:1px solid #cfdde7;border-radius:999px;padding:3px 9px;margin:0 3px;flex:0 0 auto';
      var d=document.createElement('div');
      if(!document.getElementById('xnetcss')){var st=document.createElement('style');st.id='xnetcss';st.textContent="@media (max-width:640px){#netstrip{flex-wrap:nowrap!important;white-space:nowrap!important;overflow-x:auto!important;overflow-y:hidden!important;justify-content:center!important;gap:3px!important;height:34px!important;min-height:34px!important;padding:2px 5px!important;align-items:center!important;box-sizing:border-box!important}#netstrip>*{white-space:nowrap!important;flex:0 0 auto!important}#netstrip a{min-height:0!important;min-width:0!important;height:24px!important;padding:0 5px!important;display:inline-flex!important;align-items:center!important;justify-content:center!important;font-size:10.5px!important;line-height:1!important}#netstrip b{font-size:10.5px!important;padding:0 1px!important}}";document.head.appendChild(st);}
      d.id='netstrip'; d.dir='rtl';
      d.style.cssText='display:flex;align-items:center;overflow-x:auto;white-space:nowrap;padding:6px 10px;font:600 11.5px/1.7 system-ui,-apple-system,"Segoe UI",Tahoma,Arial,sans-serif;background:#eef4f8;border-bottom:1px solid #dbe4ee';
      d.innerHTML='<a href="https://network.itqan-ifrs.com/" style="color:#0b3b5b;font-weight:700;margin:0 7px 0 2px;flex:0 0 auto;text-decoration:none">شبكة إتقان</a>'
        +'<a href="https://itqan-ifrs.com/" style="'+A+'">IFRS</a>'
        +'<a href="https://zomala.itqan-ifrs.com/" style="'+A+'">SOCPA</a>'
        +'<a href="https://cia.itqan-ifrs.com/" style="'+A+'">CIA</a>'
        +'<a href="https://cma.itqan-ifrs.com/" style="'+A+'">CMA</a>'
        +'<a href="https://cpa.itqan-ifrs.com/" style="'+A+'">CPA</a>'
        +'<a href="https://quiz.itqan-ifrs.com/" style="'+A+'">Quiz</a>';
      document.body.insertBefore(d, document.body.firstChild);
    }catch(e){}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',strip); else strip();
})();
