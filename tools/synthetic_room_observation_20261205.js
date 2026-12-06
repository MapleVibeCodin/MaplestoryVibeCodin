"use strict";
// Offline standard-library reference fixture. Run: node tools/synthetic_room_observation_20261205.js
function experiment() {
  // Pure synthetic observation audit. No adapters, external state, or live geometry.
  const assert=(condition,label)=>{if(!condition)throw new Error(label)};
  function fixture(seed=17) {
    let s=seed>>>0;
    const random=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s};
    const rooms=Array.from({length:19},(_,i)=>i+2);
    for(let i=rooms.length-1;i>0;i--){const j=random()%(i+1);[rooms[i],rooms[j]]=[rooms[j],rooms[i]]}
    // Invented trace, not an executable movement or navigation plan.
    const states=[1,0];for(const r of rooms)states.push(r,0);
    return states.map((room,seq)=>({seq,room,kind:"observed"}));
  }
  function audit(records) {
    const bySeq=new Map();let duplicates=0,conflicts=0,invalid=0;
    for(const r of records) {
      if(!r||!Number.isInteger(r.seq)||r.seq<0||r.seq>39||!Number.isInteger(r.room)||r.room<0||r.room>20||r.kind!=="observed"){invalid++;continue}
      if(bySeq.has(r.seq)){
        const old=bySeq.get(r.seq);
        if(old===null||old.room!==r.room){conflicts++;bySeq.set(r.seq,null)}
        else duplicates++;
      }else bySeq.set(r.seq,r);
    }
    const visited=new Set(),exited=new Set();let missing=0;
    for(let i=0;i<40;i++){
      const r=bySeq.get(i);if(!r){missing++;continue}
      if(r.room!==0)visited.add(r.room);
      const p=bySeq.get(i-1);
      if(p&&p.room!==0&&r.room===0)exited.add(p.room);
    }
    const complete=visited.size===20&&exited.size===20&&missing===0&&conflicts===0&&invalid===0&&bySeq.get(0)?.room===1&&bySeq.get(39)?.room===0;
    return {visited:visited.size,exited:exited.size,missing,duplicates,conflicts,invalid,complete};
  }
  // Generic isolated one-dimensional collision arithmetic: artificial units only.
  function boundedStep(x,v,limit=7){if(!Number.isInteger(x)||!Number.isInteger(v)||x<0||x>limit)throw new Error("invalid synthetic state");return Math.max(0,Math.min(limit,x+v))}
  const tests=[];
  const test=(name,fn)=>{fn();tests.push(name)};
  const base=fixture();
  test("nominal 20 distinct observations and exits",()=>{const a=audit(base);assert(a.complete&&a.visited===20&&a.exited===20,"nominal")});
  test("same seed reproducible",()=>assert(JSON.stringify(fixture())===JSON.stringify(base),"seed"));
  test("duplicate observations do not inflate counts",()=>{const a=audit([...base,base[3]]);assert(a.complete&&a.duplicates===1&&a.exited===20,"duplicate")});
  test("out of order observations normalize",()=>assert(audit([...base].reverse()).complete,"ordering"));
  test("missing neutral observation blocks completion",()=>{const a=audit(base.filter(r=>r.seq!==3));assert(!a.complete&&a.exited===19&&a.missing===1,"missing")});
  test("conflicting observation fails closed",()=>{const a=audit([...base,{...base[2],room:0}]);assert(!a.complete&&a.conflicts===1,"conflict")});
  test("failed action is not an observation",()=>{const a=audit([...base.filter(r=>r.seq!==1),{seq:1,room:0,kind:"failed"}]);assert(!a.complete&&a.invalid===1&&a.exited===19,"failed")});
  test("partial trace exact coverage",()=>{const a=audit(base.slice(0,10));assert(!a.complete&&a.visited===5&&a.exited===5,"partial")});
  test("invalid observations fail closed",()=>assert(!audit([...base,{seq:40,room:21,kind:"observed"}]).complete,"invalid"));
  test("synthetic collision bounds",()=>{assert(boundedStep(2,-5)===0&&boundedStep(6,4)===7&&boundedStep(2,3)===5,"collision")});
  return {passed:tests.length,tests,nominal:audit(base),limitations:"Invented observation trace and isolated 1D arithmetic only; no full movement simulation or integration."};
}
console.log(JSON.stringify(experiment(), null, 2));
