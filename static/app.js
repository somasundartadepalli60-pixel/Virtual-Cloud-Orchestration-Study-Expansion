'use strict';
const $ = id => document.getElementById(id);
const specs = [
 ['hosts','Hosts',4,1,30], ['slots','Slots per host',8,1,30],
 ['replicas','Initial replicas',4,1,900], ['demand','Requests per tick',50,0,5000],
 ['throughput','Requests per replica',15,1,1000], ['ticks','Duration (ticks)',40,1,200],
 ['failure','Failure probability',.03,0,1,.01], ['recovery','Recovery probability',.4,0,1,.01],
 ['seed','Random seed',42,0,2147483647], ['budget','Budget (units)',100,0,1000000,.01],
 ['host_cost','Host cost per tick',.1,0,100,.01], ['replica_cost','Replica cost per tick',.04,0,100,.01]
];
function element(tag, text, cls) {
 const node = document.createElement(tag);
 if(text !== undefined) node.textContent = text;
 if(cls) node.className = cls;
 return node;
}
for(const [id,label,value,min,max,step=1] of specs){
 const wrap=element('label',label), input=element('input');
 Object.assign(input,{id,type:'number',value,min,max,step,required:true});
 wrap.append(input); $('fields').append(wrap);
}
for(const [id,label,options] of [['policy','Placement policy',['spread','pack']],['workload','Workload',['burst','steady','ramp','random']]]){
 const wrap=element('label',label), select=element('select'); select.id=id;
 for(const option of options) select.append(element('option',option));
 wrap.append(select); $('fields').append(wrap);
}
const scale=element('label','Autoscaling','check'), check=element('input');
 Object.assign(check,{id:'autoscale',type:'checkbox',checked:true}); scale.append(check); $('fields').append(scale);
let result=null;
function config(){return Object.fromEntries([...specs.map(([id])=>[id,Number($(id).value)]),['policy',$('policy').value],['workload',$('workload').value],['autoscale',$('autoscale').checked]]);}
async function api(path,method='GET',body){
 const response=await fetch(path,{method,headers:body?{'Content-Type':'application/json'}:{},body:body?JSON.stringify(body):undefined});
 const data=await response.json(); if(!response.ok) throw Error(data.error||'Request failed'); return data;
}
async function action(fn){try{$('status').textContent='Working…';await fn();$('status').textContent='Ready';}catch(error){$('status').textContent=error.message;}}
function render(data){
 result=data; $('metrics').replaceChildren();
 for(const [label,value] of [['Demand',data.demand],['Served',data.served],['Dropped',data.dropped],['Service rate',data.availability===null?'N/A':data.availability+'%'],['Cost units',data.cost.toFixed(2)]]){
  const card=element('div',undefined,'metric');card.append(element('strong',value),element('span',label));$('metrics').append(card);
 }
 $('recommendations').replaceChildren(...data.recommendations.map(x=>element('li',x)));
 $('tick').max=data.timeline.length; $('tick').value=1;$('tick').disabled=false;
 $('export').disabled=false;$('csv').disabled=false;inspect();draw();
}
function inspect(){if(!result)return;const row=result.timeline[Number($('tick').value)-1];
 $('tickInfo').textContent=`Tick ${row.tick} · ${row.running}/${row.desired} replicas running · ${row.pending} pending`;
 $('hosts').replaceChildren(...row.healthy.map((up,i)=>{const card=element('div',undefined,'host '+(up?'up':'down'));card.append(element('strong',`Host ${i+1}`),element('span',`${up?'Online':'Failed'} · ${row.allocation[i]} replicas`));return card;}));
 $('events').textContent=row.events.join(' | ')||'No state changes';
}
function draw(){const canvas=$('chart'),ctx=canvas.getContext('2d'),rows=result.timeline,w=canvas.width,h=canvas.height,max=Math.max(1,...rows.map(r=>r.demand));ctx.clearRect(0,0,w,h);ctx.strokeStyle='#34445b';ctx.beginPath();ctx.moveTo(25,15);ctx.lineTo(25,h-25);ctx.lineTo(w-15,h-25);ctx.stroke();
 for(const [key,color] of [['demand','#e9ad55'],['served','#68dcc6']]){ctx.strokeStyle=color;ctx.lineWidth=3;ctx.beginPath();rows.forEach((r,i)=>{const x=25+i*(w-50)/Math.max(1,rows.length-1),y=h-25-r[key]*(h-45)/max;if(i===0)ctx.moveTo(x,y);else ctx.lineTo(x,y);});ctx.stroke();}}
async function history(){const rows=await api('/api/history');$('history').replaceChildren();for(const row of rows){const item=element('div',undefined,'history-row'),open=element('button','Open'),del=element('button','Delete');open.onclick=()=>action(async()=>render(await api('/api/history/'+row.id)));del.onclick=()=>action(async()=>{await api('/api/history/'+row.id,'DELETE');await history();});item.append(element('span',`Experiment ${row.id} · ${row.created}`),open,del);$('history').append(item);}if(!rows.length)$('history').textContent='No saved experiments.';}
function download(name,text,type){const url=URL.createObjectURL(new Blob([text],{type})),a=element('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
$('config').onsubmit=e=>{e.preventDefault();action(async()=>{render(await api('/api/run','POST',config()));await history();});};
$('compare').onclick=()=>{if(!$('config').reportValidity())return;action(async()=>{const rows=await api('/api/compare','POST',config());$('comparison').replaceChildren(...rows.map(({name,result:r})=>{const tr=element('tr');for(const x of [name,r.served,r.dropped,r.availability===null?'N/A':r.availability+'%',r.cost.toFixed(2)])tr.append(element('td',x));return tr;}));});};
$('reset').onclick=()=>{for(const [id,,value] of specs)$(id).value=value;$('policy').value='spread';$('workload').value='burst';$('autoscale').checked=true;};
$('outage').onclick=()=>{$('reset').click();$('failure').value=.4;$('recovery').value=.1;};
$('tick').oninput=inspect;$('refresh').onclick=()=>action(history);
$('export').onclick=()=>download('cloud-experiment.json',JSON.stringify(result,null,2),'application/json');
$('csv').onclick=()=>{const keys=['tick','demand','served','dropped','desired','running','pending','cost'];download('cloud-timeline.csv',[keys.join(','),...result.timeline.map(r=>keys.map(k=>r[k]).join(','))].join('\n'),'text/csv');};
action(history);
