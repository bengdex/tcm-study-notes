const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../assets/index.html'),'utf8');
class Element {
 constructor(tag='div'){this.tag=tag;this.children=[];this.disabled=false;this.checked=false;this.hidden=false;this.value='';this.textContent='';}
 append(...nodes){this.children.push(...nodes)}
 replaceChildren(...nodes){this.children=nodes}
 setAttribute(k,v){this[k]=v}
 click(){if(!this.disabled){if(this.tag==='a')downloads.push({file:this.download,blob:blobs.get(this.href)});else this.onclick?.()}}
 remove(){}
}
const elements=new Map([...html.matchAll(/\bid="([^"]+)"/g)].map(x=>[x[1],new Element()]));
const el=id=>{assert(elements.has(id),id);return elements.get(id)}
const downloads=[],blobs=new Map();let seq=0;
const ctx={document:{getElementById:el,createElement:t=>new Element(t),createTextNode:text=>({text}),createTreeWalker:()=>({nextNode:()=>null}),querySelector:()=>new Element(),documentElement:new Element(),body:new Element()},NodeFilter:{SHOW_TEXT:4},Blob,URL:{createObjectURL:b=>{let u='blob:'+ ++seq;blobs.set(u,b);return u},revokeObjectURL:()=>{}},setTimeout:()=>{},console};
vm.createContext(ctx);
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],ctx);
let checks=0;
const check=(name,fn)=>{fn();checks++;console.log('PASS '+name)};
async function main(){
check('80候選與預填40',()=>assert.equal(vm.runInContext('core.length+elective.length',ctx),80));
check('未確認封鎖批量和匯出',()=>{assert(el('batch').disabled);assert(el('ankiDownload').disabled)});
el('generate').click();
check('咳嗽範例與7欄',()=>{assert(!el('example').hidden);assert.equal(el('example').children.length,7);assert(!el('confirm').disabled)});
el('confirm').click();
check('確認後啟用批量與單章',()=>{assert(!el('batch').disabled);assert(!el('ankiDownload').disabled)});
el('batch').click();
const tc=JSON.parse(await downloads.at(-1).blob.text());
check('實際JSON下載40病但未執行',()=>{assert.equal(tc.selected.length,40);assert.equal(new Set(tc.selected).size,40);assert.equal(tc.review_status,'confirmed');assert.equal(tc.batch_status,'not_executed')});
fs.writeFileSync(process.argv[2]||'/tmp/tcm-confirmed-tc.json',JSON.stringify(tc,null,2));
el('ankiDownload').click();let csv=await downloads.at(-1).blob.text();
check('咳嗽單章CSV與來源',()=>{assert(csv.includes('tcm-internal-cough-overview'));assert(csv.includes('https://'));assert.equal(csv.trim().split(/\r?\n/).length,6)});
el('langCN').click();
check('切語不撤確認',()=>{assert(!el('batch').disabled);assert(!el('ankiDownload').disabled);assert.equal(ctx.document.documentElement.lang,'zh-Hans')});
el('batch').click();const sc=JSON.parse(await downloads.at(-1).blob.text());
check('簡中清單與canonical相同',()=>{assert.deepEqual(sc.selected,tc.selected);assert.equal(sc.output_language,'zh-Hans')});
fs.writeFileSync((process.argv[2]||'/tmp/tcm-confirmed-tc.json')+'.sc.json',JSON.stringify(sc,null,2));
el('ankiDownload').click();let scsv=await downloads.at(-1).blob.text();
check('繁簡共ID與不同內容',()=>{assert(scsv.includes('tcm-internal-cough-overview'));assert.notEqual(csv,scsv);assert(scsv.includes('外感、内伤两类'))});
el('ankiAll').onchange();
check('全部病只產咳嗽',()=>{assert.equal(vm.runInContext('ankiRows().length',ctx),1)});
vm.runInContext('activeFields().forEach(f=>ankiSelected.add(f));renderAnki()',ctx);
check('全部章節僅概述一張、待核章節不匯出',()=>assert.equal(vm.runInContext('ankiRows().length',ctx),1));
el('clear').click();
check('更動病種撤銷確認',()=>{assert(el('batch').disabled);assert(el('ankiDownload').disabled);assert(el('generate').disabled)});
el('recommend').click();
check('重選仍須確認',()=>{assert(el('batch').disabled);assert(!el('generate').disabled)});
console.log(checks+' passed; Node DOM substitute, not real browser');
}
main().catch(e=>{console.error(e);process.exitCode=1});
