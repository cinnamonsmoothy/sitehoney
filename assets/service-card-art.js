// Shared, isolated card art sourced from each service page's own hero.
(() => {
  const slugs = new Set(['google-business-profile','logo-brand-design','seo','work-email-setup','ai-chatbots','payment-integration']);
  const cards = [...document.querySelectorAll('a[href]')].filter(card => {
    const url = new URL(card.href, location.href);
    const slug = url.pathname.replace(/^\/|\/$/g, '');
    return url.origin === location.origin && slugs.has(slug) && card.querySelector('h2,h3');
  });
  if (!cards.length) return;
  const shell=document.createElement('link');shell.rel='stylesheet';shell.href='/assets/service-card-shell.css?v=9';document.head.append(shell);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  const roots = [];
  const resources = Promise.all([
    fetch('/assets/service-card-art.json?v=5').then(r => {if (!r.ok) throw Error('Service artwork unavailable');return r.json();}),
    fetch('/assets/service-card-art.css?v=chat-left-aligned').then(r => {if (!r.ok) throw Error('Service artwork styles unavailable');return r.text();})
  ]);
  function playback() {
    roots.forEach(({host,shadow}) => shadow.querySelector('.scene').classList.toggle('is-playing', visible.has(host) && !document.hidden && !reduced.matches));
  }
  const observer = new IntersectionObserver(entries => {
    entries.forEach(({target,isIntersecting}) => isIntersecting ? visible.add(target) : visible.delete(target));
    playback();
  }, {threshold:0});
  const sizeObserver = new ResizeObserver(entries => entries.forEach(({target}) => {
    const scene=target.shadowRoot.querySelector('.scene');
    const scale=Math.min(target.clientWidth/320, target.clientHeight/240);
    scene.style.setProperty('--scale',scale.toFixed(4));
  }));
  resources.then(([art,css]) => {
    cards.forEach((card,index) => {
      const slug=new URL(card.href,location.href).pathname.replace(/^\/|\/$/g,'');
      if(card.querySelector('service-card-art')) return;
      const host=document.createElement('service-card-art');
      host.setAttribute('aria-hidden','true');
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
      const style=document.createElement('style');style.textContent=css;
      const scene=document.createElement('div');scene.className=`scene art-${slug}`;
      scene.style.setProperty('--delay',`${index%3*-.6}s`);
      scene.append(template.content);
      shadow.append(style,scene);
      if(slug==='ai-chatbots') {
        const typing=document.createElement('div');typing.className='card-chat-typing';typing.innerHTML='<i></i><i></i><i></i>';
        shadow.querySelector('.chat-track').append(typing);
      }
      card.querySelector(':scope > .symbol')?.remove();
      card.querySelectorAll('.service-card-link').forEach(label=>label.remove());
      card.prepend(host);card.classList.add('has-service-art');
      roots.push({host,shadow});observer.observe(host);sizeObserver.observe(host);
    });
    playback();
  }).catch(error=>console.warn(error.message));
  reduced.addEventListener('change',playback);
  document.addEventListener('visibilitychange',playback);
})();
