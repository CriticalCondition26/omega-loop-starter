/* Exercise the actual embedded script in Node. These fixtures do not test browser rendering. */
'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync('extras/Omega-Setup.html','utf8');
const code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const items={},events={};
function elem(id){
 return items[id]??=( {id,textContent:'',innerHTML:'',dataset:{},value:'',addEventListener(type,fn){events[id+type]=fn},
 focus(){},select(){},click(){},remove(){},showModal(){},close(){}} );
}
const doc={getElementById:elem,querySelector:elem,querySelectorAll(){return []},
 addEventListener(t,fn){events[t]=fn},body:{append(){}},createElement:elem};
const cx=vm.createContext({document:doc,window:{scrollTo(){}},crypto:globalThis.crypto,TextEncoder,Blob,
 URL,confirm:()=>true,setTimeout:()=>0,clearTimeout(){},console});
const run=s=>vm.runInContext(s,cx);
const click=async (data)=>events.click({target:{closest:()=>({dataset:data})}});
const edit=(key,value)=>events.maininput({target:{dataset:{key},value,type:'text'}});
async function test(){
 run(code);
 assert.equal(run('checks().some(Boolean)'),false);
 assert.equal(run('score()'),0);
 assert.equal(run('promptText("verify").includes(d.challenge)'),false);
 assert.equal(run('promptText("record").includes(d.challenge)'),true);
 for(let i=0;i<6;i++){
  await click({go:String(i)});
  const view=items.main.innerHTML;
  assert.match(view,/<h1 /);
  assert.doesNotMatch(view,/undefined|NaN|#\{/);
  const ids=[...view.matchAll(/\sid="([^"]+)"/g)].map(m=>m[1]);
  assert.equal(new Set(ids).size,ids.length);
  for(const [,id] of view.matchAll(/data-prompt="(\w+)"/g)){
   await click({prompt:id});assert.ok(items.clip.value.length>60,id);
  }
 }
 edit('role','test <x> & "name"');await click({go:'0'});
 assert.doesNotMatch(items.main.innerHTML,/<x>/);
 await click({action:'demo'});
 assert.equal(run('sample'),true);
 assert.equal(run('checks().every(Boolean)'),false);
 assert.match(run('savings()'),/125\.0 minutes/);
 assert.match(run('make()["01-Notion.md"]'),/FICTIONAL/);
 await click({action:'demo'});
 assert.equal(run('d.role'),'test <x> & "name"');
 run("d.grade0='2'");assert.equal(run('score()'),1);
 run("d.proof0='Test date, observed priority'");assert.equal(run('score()'),2);
 run("d=jane();d.confirmed=d.approved=d.composio=d.extraDone=d.cold=d.pageReady=d.reviewed=d.ownerOK=true;grades.forEach((_,i)=>{d['grade'+i]='2';d['proof'+i]='Fictional test'});sources().forEach((s,i)=>{d['account'+i]=s;d['route'+i]='Verified read';d['receipt'+i]='Observed';d['when'+i]=today()});for(const k of roles){d[k+'Check']=true;d[k+'Proof']='Read job v1';d[k+'Code']=d.challenge;d[k+'Read']='Live read'}");
 assert.equal(run('checks().every(Boolean)'),true);
 run("d.route0='Blocked'");assert.equal(run('checks()[2]'),false);
 run("d.route0='Verified read';d.hostRead='Manual'");assert.equal(run('checks()[4]'),false);
 run("d.hostRead='Live read';d.hostCode='outdated'");assert.equal(run('checks()[4]'),false);
 run("d.hostCode=d.challenge;d.host=d.maker");assert.equal(run('checks()[4]'),false);
 run("d.host='Grok Bot';d.same=false");assert.doesNotMatch(run('savings()'),/125/);
 run("d.before='10';d.same=true");assert.match(run('savings()'),/adds 50/);
 assert.equal(run('checks().every(Boolean)'),true);
 run("d.quality='Quality — Ω';d.branch='Café';d.same=false");
 const archive=run('zip(make())');
 fs.writeFileSync(process.argv[2],new Uint8Array(await archive.arrayBuffer()));
 const prev=run("JSON.stringify({format:'omega-1',step:4,data:d})");
 edit('version','other v2');assert.equal(run('checks()[4]'),false);assert.equal(run('checks()[5]'),false);
 async function resume(text){await events.filechange({target:{files:[new Blob([text])]}})}
 await resume(prev);
 assert.equal(run('checks().every(Boolean)'),true);
 const bad=JSON.parse(prev);bad.data.hostCode=true;bad.data.role='invalid';
 await resume(JSON.stringify(bad));assert.notEqual(run('d.role'),'invalid');
 edit('job','New job');
 assert.equal(run('checks().some(Boolean)'),false);
 console.log('Guide checks passed: six views, prompts, demo, grades, gates, changes, import and export.');
}
test().catch(e=>{console.error(e);process.exitCode=1});
