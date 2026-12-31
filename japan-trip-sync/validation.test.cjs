'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),{clean}=require('./validation.cjs');
const base=()=>({version:1,members:Array.from({length:8},(_,i)=>({id:'m'+(i+1),name:'Member '+i})),rate:.213,budget:56441,entries:[]});
test('wallet validates fixed satang and rejects tampered amount',()=>{const w=base();w.entries.push({id:'a',type:'expense',title:'Dinner',day:5,currency:'JPY',amount:8000,rate:.213,sat:170400,payer:'m1',category:'อาหาร',people:['m1','m2']});assert.equal(clean('wallet',w).entries[0].sat,170400);w.entries[0].sat++;assert.throws(()=>clean('wallet',w))});
test('wallet rejects duplicate IDs',()=>{const w=base(),x={id:'a',type:'transfer',title:'refund',day:5,currency:'THB',amount:100,rate:1,sat:100,payer:'m1',to:'m2'};w.entries=[x,x];assert.throws(()=>clean('wallet',w))});
test('protected rail slot cannot be replaced',()=>{assert.throws(()=>clean('plan',{branch:'a',alts:{'0:main:0':{name:'x',zone:'y',start:475,end:500,original:'Narita Airport',weather:'rain',reason:'weather'}}}))});
test('future check-in rejected; permitted on day',()=>{const p={checks:{'4:main:1':'done'},ice:{0:true}};assert.throws(()=>clean('progress',p,new Date('2027-02-23T12:00Z')));assert.equal(clean('progress',p,new Date('2027-02-24T12:00Z')).ice[0],true)});
test('personal progress rejects unknown keys',()=>assert.throws(()=>clean('progress',{checks:{'m2':'done'},ice:{}})));
