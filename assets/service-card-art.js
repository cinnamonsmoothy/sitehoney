// Shared, isolated card art sourced from each service page's own hero.
(() => {
  const slugs = new Set(['google-business-profile','logo-brand-design','seo','work-email-setup','ai-chatbots','payment-integration']);
  const cards = [...document.querySelectorAll('a[href]')].filter(card => {
    const url = new URL(card.href, location.href);
    const slug = url.pathname.replace(/^\/|\/$/g, '');
    return url.origin === location.origin && slugs.has(slug) && card.querySelector('h2,h3');
  });
  if (!cards.length) return;
  const shell=document.createElement('link');shell.rel='stylesheet';shell.href='/assets/service-card-shell.css?v=card-performance';document.head.append(shell);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  const roots = [];
  const scenes = new WeakMap();
  const resources = Promise.all([
    fetch('/assets/service-card-art.json?v=mobile-art-fixes').then(r => {if (!r.ok) throw Error('Service artwork unavailable');return r.json();}),
    fetch('/assets/service-card-art.css?v=mobile-art-fixes').then(r => {if (!r.ok) throw Error('Service artwork styles unavailable');return r.text();})
  ]);
  function playback() {
    roots.forEach(({host,scene}) => scene.classList.toggle('is-playing', visible.has(host) && !document.hidden && !reduced.matches));
  }
  const observer = new IntersectionObserver(entries => {
    entries.forEach(({target,isIntersecting}) => {
      if (isIntersecting) visible.add(target); else visible.delete(target);
      scenes.get(target)?.classList.toggle('is-playing', isIntersecting && !document.hidden && !reduced.matches);
    });
  }, {threshold:0});
  const sizeObserver = new ResizeObserver(entries => entries.forEach(({target,contentRect}) => {
    const scene=scenes.get(target);
    const scale=Math.min(contentRect.width/320, contentRect.height/240).toFixed(4);
    if (scene && scene.style.getPropertyValue('--scale') !== scale) scene.style.setProperty('--scale',scale);
  }));
  resources.then(([art,css]) => {
    // Parse one stylesheet for all shadow roots when the browser supports it.
    let sheet;
    if ('adoptedStyleSheets' in ShadowRoot.prototype && 'replaceSync' in CSSStyleSheet.prototype) {
      sheet=new CSSStyleSheet();sheet.replaceSync(css);
    }
    const pending=new WeakMap();
    const mountObserver=new IntersectionObserver(entries => entries.forEach(({target,isIntersecting}) => {
      if (!isIntersecting) return;
      mountObserver.unobserve(target);
      const mount=pending.get(target);
      pending.delete(target);
      mount?.();
    }), {rootMargin:'200px 0px'});
    cards.forEach((card,index) => {
      const slug=new URL(card.href,location.href).pathname.replace(/^\/|\/$/g,'');
      if(card.querySelector('service-card-art')) return;
      const host=document.createElement('service-card-art');
      host.setAttribute('aria-hidden','true');
      card.querySelector(':scope > .symbol')?.remove();
      card.querySelectorAll('.service-card-link').forEach(label=>label.remove());
      card.prepend(host);card.classList.add('has-service-art');
      // Off-screen cards reserve their space without decoding images or creating animations.
      pending.set(host, () => {
        const shadow=host.attachShadow({mode:'open'});
        const template=document.createElement('template');
        template.innerHTML=art[slug];
        // Local IDs avoid collisions when the same service appears more than once.
        template.content.querySelectorAll('[id]').forEach(el => {
          const old=el.id, next=`service-card-${index}-${old}`;
          el.id=next;
          template.content.querySelectorAll('*').forEach(node => [...node.attributes].forEach(attr => {
            if(attr.value.includes(`#${old}`)) node.setAttribute(attr.name,attr.value.replaceAll(`#${old}`,`#${next}`));
          }));
        });
        template.content.querySelectorAll('img').forEach(img=>{img.loading='lazy';img.decoding='async';img.alt='';});
        if (sheet) shadow.adoptedStyleSheets=[sheet];
        else {const style=document.createElement('style');style.textContent=css;shadow.append(style);}
        const scene=document.createElement('div');scene.className=`scene art-${slug}`;
        scene.style.setProperty('--delay',`${index%3*-.6}s`);
        scene.append(template.content);
        shadow.append(scene);
        if(slug==='ai-chatbots') {
          const typing=document.createElement('div');typing.className='card-chat-typing';typing.innerHTML='<svg viewBox="0 0 26 6" aria-hidden="true"><circle cx="3" cy="3" r="3"/><circle cx="13" cy="3" r="3"/><circle cx="23" cy="3" r="3"/></svg>' ;
          shadow.querySelector('.chat-track').append(typing);
        }
        scenes.set(host,scene);
        roots.push({host,scene});observer.observe(host);sizeObserver.observe(host);
      });
      mountObserver.observe(host);
    });
    playback();
  }).catch(error=>console.warn(error.message));
  reduced.addEventListener('change',playback);
  document.addEventListener('visibilitychange',playback);
})();
