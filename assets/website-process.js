// Shared four-step website process for the homepage, portfolio, and sector pages.
(() => {
const reduceMotion=matchMedia('(prefers-reduced-motion:reduce)').matches;
const clamp=(value,min,max)=>Math.max(min,Math.min(max,value));
if (!document.querySelector('#how #process-timeline')) return;
/* Sticky, cumulative four-step scroll story. The timeline and bee share one
   scroll progress value. Earlier steps NEVER disappear when later steps arrive. */
const processSection=document.getElementById('how');
// Use normal page flow whenever this page's actual text cannot fit the sticky panel.
function fitStoryToViewport(){
  if(!processSection.hasAttribute('data-timed-process'))return;
  processSection.classList.remove('process-needs-flow');
  const stick=processSection.querySelector('.process-stick');
  if(getComputedStyle(stick).position!=='sticky')return;
  const container=processSection.querySelector('.process-container');
  const timeline=processSection.querySelector('.process-timeline');
  const rows=[...timeline.querySelectorAll('.process-step')];
  const last=rows[rows.length-1];
  const availableBottom=stick.getBoundingClientRect().bottom-parseFloat(getComputedStyle(container).paddingBottom);
  const contentOverflows=last.offsetTop+last.offsetHeight>timeline.clientHeight+1;
  const panelOverflows=timeline.getBoundingClientRect().bottom>availableBottom+1;
  processSection.classList.toggle('process-needs-flow',contentOverflows||panelOverflows);
}

const processTimeline=document.getElementById('process-timeline');
const processSteps=[...document.querySelectorAll('[data-process-step]')];
const timelineFill=document.getElementById('timeline-line-fill');
const timelineLine=document.querySelector('.timeline-line');
const timelineSVG=document.getElementById('timeline-flight');
const timelinePath=document.getElementById('timeline-flight-path');
const timelineDots=document.getElementById('timeline-flight-dots');
const timelineFlyer=document.getElementById('timeline-flyer');
const dotCount=38;
const dots=Array.from({length:dotCount},(_,i)=>{
  const node=document.createElementNS('http://www.w3.org/2000/svg','circle');
  node.setAttribute('r',String(Math.max(.95,2.5-i*.033)));
  node.setAttribute('fill','#201c13');
  node.style.opacity='0';
  timelineDots.append(node);
  return node;
});
let pathLength=0,flightTickPending=false,storyCurrent=0,storyFrameTime=0;
let flowingStory=false,flightStart=0,flightEnd=1;
function layoutStoryBee(){
  const bounds=processTimeline.getBoundingClientRect();
  const w=bounds.width,h=bounds.height;
  flowingStory=getComputedStyle(processSection.querySelector('.process-stick')).position!=='sticky';
  if(!w||!h)return;
  timelineSVG.setAttribute('viewBox',`0 0 ${w} ${h}`);
  // Offset positions ignore the entrance transform, so the flight stays on the badges.
  const centres=processSteps.map(step=>{
    const number=step.querySelector('.process-number');
    return step.offsetTop+number.offsetTop+number.offsetHeight*.5;
  });
  if(timelineLine && centres.length){
    const firstStep=processSteps[0],firstNumber=firstStep.querySelector('.process-number');
    timelineLine.style.left=(firstStep.offsetLeft+firstNumber.offsetLeft+firstNumber.offsetWidth/2)+'px';
    timelineLine.style.top=centres[0]+'px';
    timelineLine.style.height=(centres[centres.length-1]-centres[0])+'px';
    timelineLine.style.bottom='auto';
  }
  // Match the terms page's rounded loops and tangent-aligned joins.
  const mobile=innerWidth<800;
  const left=mobile?9:14, right=mobile?48:84;
  const usable=right-left;
  const x=fraction=>left+usable*fraction;
  const start=centres[0], finish=centres[centres.length-1]+40;
  flightStart=start; flightEnd=finish;
  const span=finish-start, y=fraction=>start+span*fraction;
  const segments=[`M ${x(.68)} ${start}`];
  let cursor={x:x(.68),y:start}, tangent={x:0,y:1};
  function connect(point,direction){
    const reach=Math.min(span*.065,Math.hypot(point.x-cursor.x,point.y-cursor.y)*.36);
    segments.push(`C ${cursor.x+tangent.x*reach} ${cursor.y+tangent.y*reach} ${point.x-direction.x*reach} ${point.y-direction.y*reach} ${point.x} ${point.y}`);
    cursor=point; tangent=direction;
  }
  function circle(cx,cy,radius,angle,direction){
    const at=a=>({x:cx+radius*Math.cos(a),y:cy+radius*Math.sin(a)});
    const along=a=>({x:-Math.sin(a)*direction,y:Math.cos(a)*direction});
    connect(at(angle),along(angle));
    for(let step=1;step<=2;step++){
      const nextAngle=angle+direction*(Math.PI*11/6)*step/2;
      cursor=at(nextAngle); tangent=along(nextAngle);
      segments.push(`A ${radius} ${radius} 0 0 ${direction>0?1:0} ${cursor.x} ${cursor.y}`);
    }
  }
  circle(x(.50),y(.29),usable*.46,Math.PI,-1);
  connect({x:x(.48),y:y(.48)},{x:.55,y:.835});
  circle(x(.53),y(.67),usable*.39,0,1);
  connect({x:x(.20),y:y(.87)},{x:-.35,y:.937});
  connect({x:x(.65),y:finish},{x:.4,y:.9165});
  const path=segments.join(' ');
  timelinePath.setAttribute('d',path);
  pathLength=timelinePath.getTotalLength();
}
function updateStory(now=performance.now()){
  flightTickPending=false;
  const bounds=processSection.getBoundingClientRect();
  const travel=processSection.offsetHeight-innerHeight;
  const timelineBounds=processTimeline.getBoundingClientRect();
  // Natural-flow panels follow the badges through the viewport instead of
  // dividing by the sticky section's scroll distance (which can be zero).
  const p=flowingStory
    ?clamp((innerHeight*.60-timelineBounds.top-flightStart)/Math.max(1,flightEnd-flightStart),0,1)
    :clamp(-bounds.top/Math.max(1,travel),0,1);
  // Four steps arrive in order and stay visible as the story progresses.
  const thresholds=[.055,.275,.50,.735];
  processSteps.forEach((step,i)=>{
    const active=flowingStory||p>=thresholds[i];
    step.classList.toggle('is-revealed',active);
    step.classList.toggle('is-passed',active);
  });
  timelineFill.style.height=(p*100)+'%';
  if(reduceMotion||!pathLength){timelineFlyer.style.opacity='0';return;}
  // Let the bee leave naturally with the section instead of fading early.
  const show=flowingStory
    ?timelineBounds.top<innerHeight&&timelineBounds.bottom>0
    :bounds.top<innerHeight*.85&&bounds.bottom>0;
  timelineFlyer.style.opacity=show?'1':'0';
  if(!show){dots.forEach(dot=>dot.style.opacity='0');storyFrameTime=0;return;}
  // Stretch the flight over the entire sticky scroll, finishing near the exit.
  const target=flowingStory?p:clamp((p-.015)/.90,0,1);
  const elapsed=storyFrameTime?Math.min(64,now-storyFrameTime):16.67;
  storyFrameTime=now;
  storyCurrent+=(target-storyCurrent)*(1-Math.exp(-elapsed/130));
  if(Math.abs(target-storyCurrent)<.0005){storyCurrent=target;storyFrameTime=0;}
  else queueStory();
  const distance=storyCurrent*pathLength;
  const pt=timelinePath.getPointAtLength(distance);
  const a=timelinePath.getPointAtLength(Math.max(0,distance-9));
  const b=timelinePath.getPointAtLength(Math.min(pathLength,distance+9));
  const bank=clamp((b.x-a.x)*.7,-25,25);
  timelineFlyer.style.transform=`translate3d(${pt.x}px,${pt.y}px,0) translate(-50%,-50%) rotate(${bank.toFixed(1)}deg)`;
  dots.forEach((dot,i)=>{
    const prev=distance-(i+1)*9;
    if(prev<=0){dot.style.opacity='0';return;}
    const pos=timelinePath.getPointAtLength(prev);
    dot.setAttribute('cx',pos.x.toFixed(2));
    dot.setAttribute('cy',pos.y.toFixed(2));
    dot.style.opacity=String(.55*(1-i/dotCount));
  });
}
function queueStory(){if(!flightTickPending){flightTickPending=true;requestAnimationFrame(updateStory)}}
fitStoryToViewport();layoutStoryBee();updateStory();
addEventListener('scroll',queueStory,{passive:true});
addEventListener('resize',()=>{fitStoryToViewport();layoutStoryBee();queueStory()},{passive:true});
if(document.fonts?.ready)document.fonts.ready.then(()=>{fitStoryToViewport();layoutStoryBee();queueStory()});

// Reuse each fill's exact curve so the outline stays on top of the liquid edge.
document.querySelectorAll('.hero-honey-drip, .pricing-honey-bottom, .pricing-honey-top, .process-liquid-edge').forEach(svg => {
  const fill = svg.querySelector('path');
  const shape = fill?.getAttribute('d');
  if (!shape) return;
  let contour;
  if (svg.classList.contains('pricing-honey-top') || (svg.classList.contains('process-liquid-bottom') && !svg.classList.contains('process-liquid-bottom--mobile'))) {
    contour = shape.match(/^(M[\s\S]*?)\s+V100\b/)?.[1];
  } else {
    const match = shape.match(/H\s*([\d.]+)\s+V\s*([\d.]+)\s+(C[\s\S]*?)\s*Z\s*$/i);
    if (match) contour = `M${match[1]} ${match[2]} ${match[3]}`;
  }
  if (!contour) return;
  const outline = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  outline.setAttribute('class', 'honey-contour');
  outline.setAttribute('d', contour);
  if (fill.hasAttribute('transform')) outline.setAttribute('transform', fill.getAttribute('transform'));
  svg.append(outline);
});

})();
