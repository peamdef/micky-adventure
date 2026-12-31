'use strict';
const vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');const ctx={window:{}};vm.createContext(ctx);
for(const n of ['expense-core.js','smart-core.js','quest-core.js'])vm.runInContext(fs.readFileSync(path.join(__dirname,n),'utf8'),ctx,{filename:n});
const C=ctx.window.JPExpense,S=ctx.window.JPSmart,Q=ctx.window.JPQuest;
const object=x=>x&&typeof x==='object'&&!Array.isArray(x);
const fail=()=>{throw Object.assign(new Error('Invalid document'),{status:400})};
const checkName=n=>typeof n==='string'&&n.trim().length>0&&n.length<=40;
function clean(kind,data,now=new Date()){
if(!object(data))fail();
if(kind==='wallet'){try{C.validate(data)}catch{fail()}if(data.entries.length>1000)fail();return {version:1,members:data.members.map(m=>({id:m.id,name:m.name})),rate:data.rate,budget:data.budget,entries:data.entries.map(x=>({id:x.id,type:x.type,title:x.title,day:x.day,currency:x.currency,amount:x.amount,rate:x.rate,sat:x.sat,payer:x.payer,...(x.type==='expense'?{category:x.category,people:x.people.slice()}:{to:x.to})}))}}
if(kind==='plan'){if(!['a','b','c'].includes(data.branch)||!object(data.alts)||Object.keys(data.alts).length>65)fail();const alts={};const allowed=new Map();for(let d=0;d<7;d++)for(const b of d===5?['a','b','c']:['a']){const rows=S.rows(d,b);rows.forEach((r,i)=>allowed.set(r.key,[r,rows[i+1]]))}for(const [k,v] of Object.entries(data.alts)){const p=allowed.get(k);if(!p||!object(v)||!S.valid(v,...p)||v.zone.length>120||typeof v.weather!=='string'||v.weather.length>30||typeof v.reason!=='string'||v.reason.length>30)fail();alts[k]={name:v.name,zone:v.zone,original:v.original,start:v.start,end:v.end,weather:v.weather,reason:v.reason}}return {branch:data.branch,alts}}
if(kind==='progress'){if(!object(data.checks)||!object(data.ice)||Object.keys(data.checks).length>90||Object.keys(data.ice).length>8)fail();const checks={},ice={},today=Q.jst(now),allowed=new Map();for(let d=0;d<7;d++)for(const b of d===5?['a','b','c']:['a'])for(const r of S.rows(d,b))allowed.set(r.key,d);for(const [k,v] of Object.entries(data.checks)){if(!allowed.has(k)||!['done','skip'].includes(v)||today<Q.dayDate(allowed.get(k)))fail();checks[k]=v}for(const [k,v] of Object.entries(data.ice)){if(!/^[0-7]$/.test(k)||typeof v!=='boolean'||v&&today<Q.dayDate(Number(Q.ice[+k][0])-1))fail();if(v)ice[k]=true}return {checks,ice}}
fail()}
module.exports={clean,checkName};
