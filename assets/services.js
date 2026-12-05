(() => {
  const nav=document.getElementById('site-nav');
  const headerProcessSection=document.body.matches('.shopify-page, .editorial-service')?document.getElementById('how'):null;
  const headerProcessSticky=headerProcessSection?.querySelector('.process-stick');
  const updateHeader=()=>{
    nav.classList.toggle('is-scrolled',scrollY>36);
    if(!headerProcessSticky)return;
    const stickyStyle=getComputedStyle(headerProcessSticky);
    const bounds=headerProcessSection.getBoundingClientRect();
    const stickyTop=parseFloat(stickyStyle.top)||0;
    const pinned=stickyStyle.position==='sticky'&&bounds.top<=stickyTop&&bounds.bottom>stickyTop+headerProcessSticky.getBoundingClientRect().height;
    nav.classList.toggle('is-process-hidden',pinned);
    nav.inert=pinned;
  };
  addEventListener('scroll',updateHeader,{passive:true});
  addEventListener('resize',updateHeader,{passive:true});
  addEventListener('pageshow',updateHeader);
  document.fonts?.ready.then(updateHeader);updateHeader();
  document.getElementById('year').textContent=new Date().getFullYear();
  const reduced=matchMedia('(prefers-reduced-motion:reduce)');
  const reveals=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window && !reduced.matches){
    const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('visible');observer.unobserve(entry.target)}}),{threshold:.12});
    reveals.forEach(el=>observer.observe(el));
  }else reveals.forEach(el=>el.classList.add('visible'));
  document.querySelectorAll('.faq details').forEach(item=>item.addEventListener('toggle',()=>{if(item.open)document.querySelectorAll('.faq details').forEach(other=>{if(other!==item)other.open=false})}));
  // Keep each deliberate headline line intact; never force single-word columns.
  const heading=document.querySelector('.hero h1');
  function fitTitle(){
    heading.style.fontSize='';
    const available=heading.clientWidth;
    let widest=0;
    heading.querySelectorAll('.service-title-line').forEach(line=>{const range=document.createRange();range.selectNodeContents(line);widest=Math.max(widest,range.getBoundingClientRect().width)});
    if(widest>available)heading.style.fontSize=(parseFloat(getComputedStyle(heading).fontSize)*(available-2)/widest)+'px';
  }
  fitTitle();document.fonts?.ready.then(fitTitle);addEventListener('resize',fitTitle,{passive:true});
  const stage=document.querySelector('.service-art');
  const payments=stage.querySelector('.payment-notices');
  const swarm=stage.querySelector('.brand-swarm');
  const chat=stage.querySelector('.chat-track');
  let active=true,frame=0,last=0,time=0;
  const clamp=v=>Math.max(0,Math.min(1,v));
  const smooth=v=>{v=clamp(v);return v*v*(3-2*v)};

  // Bees cover the brand during the change, then leave the finished design alone.
  const brands=[
    {name:'bloom.',tag:'Made to grow.',paper:'#fffdf6',ink:'#201c13',back:'#201c13',mark:'<path d="M50 45C8 42 21 8 43 29C37-5 76 6 60 35C88 7 106 45 69 48C104 60 77 94 59 65C68 101 26 99 40 64C9 86 1 47 38 48Z" fill="#ffd23f" stroke="#201c13" stroke-width="3"/><circle cx="51" cy="49" r="11" fill="#201c13"/>'},
    {name:'north.',tag:'Find your own way.',paper:'#201c13',ink:'#fffdf6',back:'#ffd23f',mark:'<path d="m12 77 32-54 18 30 13-21 17 45Z" fill="#ffd23f" stroke="#fffdf6" stroke-width="3" stroke-linejoin="round"/><path d="m32 43 12 10 9-14" fill="none" stroke="#201c13" stroke-width="3"/>'},
    {name:'morrow',tag:'A brighter everyday.',paper:'#fffdf6',ink:'#201c13',back:'#ffd23f',mark:'<path d="M20 62a30 30 0 0 1 60 0Z" fill="#ffd23f" stroke="#201c13" stroke-width="3"/><path d="M12 73h76M50 8v10M16 24l7 7M84 24l-7 7" fill="none" stroke="#201c13" stroke-width="3" stroke-linecap="round"/>'},
    {name:'form.',tag:'Space to make things.',paper:'#ffd23f',ink:'#201c13',back:'#201c13',mark:'<rect x="16" y="16" width="58" height="58" rx="9" fill="#fffdf6" stroke="#201c13" stroke-width="3"/><circle cx="62" cy="62" r="25" fill="#201c13"/><path d="M50 62h24m-12-12v24" stroke="#ffd23f" stroke-width="3"/>'}
  ];
  let shownBrand=0;
  const workers=[];
  if(swarm){
    for(let i=0;i<20;i++){
      const node=document.createElementNS('http://www.w3.org/2000/svg','g');
      node.innerHTML='<svg width="80" height="65" viewBox="0 0 96 78"><use href="#bee"/></svg>';
      node.style.opacity='0';swarm.append(node);
      workers.push({node,x:100+(i%5)*79+(i%3-1)*9,y:178+Math.floor(i/5)*58+(i%2)*9,side:i%2?1:-1,index:i});
    }
  }
  function curve(a,b,c,d,t){const u=1-t;return u*u*u*a+3*u*u*t*b+3*u*t*t*c+t*t*t*d}
  function drawBrand(){
    const phase=time%12000;
    const index=Math.floor((time+2800)/12000)%brands.length;
    if(index!==shownBrand){
      const brand=brands[index],paper=stage.querySelector('.brand-paper.front');
      paper.style.background=brand.paper;paper.style.color=brand.ink;
      paper.querySelector('strong').textContent=brand.name;
      paper.querySelector('span').textContent=brand.tag;
      paper.querySelector('svg').innerHTML=brand.mark;
      stage.querySelector('.brand-paper.behind').style.background=brand.back;
      stage.dataset.brand=brand.name;shownBrand=index;
    }
    workers.forEach(w=>{
      const delay=(w.index%5)*52;
      let x,y,tilt=0;
      if(phase<7900+delay||phase>11150){w.node.style.opacity='0';return}
      if(phase<9350){
        const t=smooth((phase-7900-delay)/1150),start=w.side<0?-100:620;
        x=curve(start,start,w.x-w.side*110,w.x,t);
        y=curve(85+w.index*19,105+w.index*14,w.y-70,w.y,t);
        tilt=w.side*12*(1-t);
      }else if(phase<9600){x=w.x;y=w.y;}
      else{
        const t=smooth((phase-9600-delay)/1150),end=w.side<0?640:-120;
        x=curve(w.x,w.x+w.side*100,end,end,t);
        y=curve(w.y,w.y+55,100+w.index*19,70+w.index*20,t);
        tilt=-w.side*18*t;
      }
      w.node.style.opacity='1';w.node.setAttribute('transform',`translate(${x-40} ${y-32}) rotate(${tilt} 40 32)`);
    });
  }

  // Append messages and slide the conversation upward; never clear the thread.
  const conversations=[
    ['Do you work with small gardens?','Yes, we do. Tell us about your space and our team can help.'],
    ['How do I get a quote?','Send your postcode and a few details using our contact form. The team will get back to you.'],
    ['Can I send a photo of my garden?','Of course. A photo helps the team understand your space.'],
    ['Where can I see your work?','Our projects page has examples of the gardens we have designed.'],
    ['Can I speak to someone?','Yes. You can call the team or leave a message through our contact page.'],
    ['What should I include in my enquiry?','Your location, a little about your garden and what you would like to change.']
  ];
  let chatNext=2600,chatPhase=0,conversation=1,pruneAt=Infinity;
  function moveChat(instant=false){
    if(!chat)return;
    if(instant)chat.style.transition='none';
    const distance=Math.max(0,chat.scrollHeight-chat.parentElement.clientHeight);
    chat.style.transform=`translateY(${-distance}px)`;
    if(instant){chat.getBoundingClientRect();chat.style.transition='';}
  }
  function addChat(className,text){
    const bubble=document.createElement('div');bubble.className=className+' is-entering';
    if(className==='chat-typing')bubble.innerHTML='<i></i><i></i><i></i>';
    else bubble.textContent=text;
    chat.append(bubble);moveChat();pruneAt=time+650;
  }
  function drawChat(){
    if(time>=pruneAt){
      chat.querySelectorAll('.is-entering').forEach(bubble=>bubble.classList.remove('is-entering'));
      if(chat.children.length>10){while(chat.children.length>8)chat.firstElementChild.remove();moveChat(true);}
      pruneAt=Infinity;
    }
    if(time<chatNext)return;
    const pair=conversations[conversation%conversations.length];
    if(chatPhase===0){addChat('chat-question',pair[0]);chatPhase=1;chatNext=time+1000;}
    else if(chatPhase===1){addChat('chat-typing','');chatPhase=2;chatNext=time+1500;}
    else{
      const typing=chat.querySelector('.chat-typing');
      typing.className='chat-answer is-entering';typing.textContent=pair[1];moveChat();
      chatPhase=0;conversation++;chatNext=time+2700;pruneAt=time+650;
    }
  }
  if(chat){moveChat(true);document.fonts?.ready.then(()=>moveChat(true));addEventListener('resize',()=>moveChat(true),{passive:true});}

  // New payments keep joining the feed; old notifications leave above the screen.
  let paymentNext=2200,paymentPruneAt=Infinity,paymentSequence=5;
  const money=new Intl.NumberFormat('en-GB',{style:'currency',currency:'GBP'});
  function movePayments(instant=false){
    if(!payments)return;
    if(instant)payments.style.transition='none';
    const distance=Math.max(0,payments.scrollHeight-payments.parentElement.clientHeight);
    payments.style.transform=`translateY(${-distance}px)`;
    if(instant){payments.getBoundingClientRect();payments.style.transition='';}
  }
  function drawPayments(){
    if(time>=paymentPruneAt){
      payments.querySelectorAll('.payment-notice').forEach(notice=>notice.classList.add('is-visible'));
      if(payments.children.length>10){while(payments.children.length>8)payments.firstElementChild.remove();movePayments(true);}
      paymentPruneAt=Infinity;
    }
    if(time<paymentNext)return;
    const amount=money.format((1500+Math.floor(Math.random()*48501))/100);
    const notice=document.createElement('div');notice.className='payment-notice'+(paymentSequence++%2?' is-lilac':'');
    notice.innerHTML='<span><svg viewBox="0 0 32 32"><path d="m7 16 6 6L25 9"/></svg></span><div><strong>Payment received</strong><small></small></div>';
    notice.querySelector('small').textContent=amount;
    payments.append(notice);movePayments();paymentPruneAt=time+650;
    paymentNext=time+2200+Math.random()*900;
  }
  if(payments){movePayments(true);document.fonts?.ready.then(()=>movePayments(true));addEventListener('resize',()=>movePayments(true),{passive:true});}

  function draw(now){
    frame=0;if(!active||reduced.matches||document.hidden){last=0;return}
    time+=last?Math.min(now-last,64):0;last=now;
    if(swarm)drawBrand();
    if(chat)drawChat();
    if(payments)drawPayments();
    frame=requestAnimationFrame(draw);
  }
  function sync(){
    cancelAnimationFrame(frame);last=0;
    document.body.classList.toggle('is-art-paused',!active||document.hidden);
    if(active&&!document.hidden&&!reduced.matches&&(payments||chat||swarm))frame=requestAnimationFrame(draw);
    document.querySelectorAll('svg').forEach(svg=>{if(reduced.matches||document.hidden)svg.pauseAnimations?.();else svg.unpauseAnimations?.()});
  }
  new IntersectionObserver(entries=>{active=entries[0].isIntersecting;sync()},{threshold:0}).observe(stage);
  reduced.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);sync();
})();
