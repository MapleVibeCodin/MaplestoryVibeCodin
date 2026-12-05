// Offline bridge decision reference, 2026-12-05. Synthetic inputs only; no I/O, network, agent or transaction adapters.
// Run locally with Node if already installed. Never treats a candidate decision as authority to execute.
function bridgeDecision(s) {
  const hold = reason => ({action:"hold",reason});
  const hex = x => typeof x==="string" && /^[0-9a-f]{40}$/.test(x);
  if (!s || s.branch !== "claude/repository-recovery-suy093" || s.branchVerified !== true) return hold("branch-unverified");
  if (s.permissionOk !== true || s.scopeOk !== true || s.zeroExtraCost !== true || s.workerAvailable === false) return hold("hard-gate");
  if (s.evidenceComplete !== true || !Array.isArray(s.reports) || !Array.isArray(s.notifications) || !Array.isArray(s.openAssignments)) return hold("incomplete-evidence");
  const n = Date.parse(s.now), end = Date.parse("2026-12-12T19:00:00Z");
  if (!Number.isFinite(n)) return hold("invalid-time");
  const h=s.handoff;
  if (h && h.substantive===true) {
    if (!hex(h.blob) || !hex(h.commit) || !hex(h.workDigest) || !h.workId) return hold("invalid-handoff");
    const matches=s.reports.filter(r=>r.handoffBlob===h.blob || (r.workId===h.workId && r.workDigest===h.workDigest));
    if (matches.length>1) return hold("ambiguous-duplicate-records");
    if (matches.length===1) {
      const r=matches[0];
      if (!hex(r.reportBlob)||r.readbackVerified!==true) return hold("report-not-verified");
      if (s.notifications.some(i=>i.reportBlob===r.reportBlob)) return hold("already-notified");
      return {action:"missing-notification-only",reportBlob:r.reportBlob};
    }
    if (s.reports.filter(r=>r.workId===h.workId).length>=2) return hold("review-limit");
    return {action:"review-evidence",workId:h.workId,handoffBlob:h.blob,commit:h.commit};
  }
  if (n>=end) return hold("weekly-consolidation-or-baseline");
  if (s.openAssignments.length!==0) return hold("assignment-outstanding");
  if (!s.nextEligibleWorkId) return hold("no-eligible-work");
  if (s.notifications.some(i=>i.workId===s.nextEligibleWorkId && i.kind==="assignment")) return hold("assignment-already-dispatched");
  if (s.lastDispatchAt) {
    const d=Date.parse(s.lastDispatchAt);
    if (!Number.isFinite(d) || n-d<21600000) return hold("dispatch-spacing");
  } else if (s.notifications.some(i=>i.kind==="assignment")) return hold("dispatch-time-unknown");
  return {action:"consider-next-assignment",workId:s.nextEligibleWorkId};
}

function selfTest() {
  const a="a".repeat(40),b="b".repeat(40),c="c".repeat(40),d="d".repeat(40);
  const base={branch:"claude/repository-recovery-suy093",branchVerified:true,permissionOk:true,scopeOk:true,zeroExtraCost:true,evidenceComplete:true,reports:[],notifications:[],openAssignments:[],now:"2026-12-06T02:00:00Z",lastDispatchAt:"2026-12-05T19:15:12Z",nextEligibleWorkId:"W04-FM-LAB"};
  const handoff={substantive:true,blob:a,commit:b,workDigest:c,workId:"W01"};
  const record={handoffBlob:a,workId:"W01",workDigest:c,reportBlob:d,readbackVerified:true};
  const cases=[
    ["eligible",{}, "consider-next-assignment"],
    ["wrong branch",{branch:"main"},"hold"],
    ["permission failure",{permissionOk:false},"hold"],
    ["scope failure",{scopeOk:false},"hold"],
    ["cost failure",{zeroExtraCost:false},"hold"],
    ["missing evidence",{evidenceComplete:false},"hold"],
    ["worker unavailable",{workerAvailable:false},"hold"],
    ["outstanding W01",{openAssignments:["W01"]},"hold"],
    ["dispatch too soon",{now:"2026-12-05T22:00:00Z"},"hold"],
    ["weekly cutoff",{now:"2026-12-12T19:00:00Z"},"hold"],
    ["acknowledgment only",{handoff:{substantive:false},openAssignments:["W01"]},"hold"],
    ["new handoff",{handoff},"review-evidence"],
    ["invalid blob",{handoff:{...handoff,blob:"fake"}},"hold"],
    ["missing notification",{handoff,reports:[record]},"missing-notification-only"],
    ["duplicate notification",{handoff,reports:[record],notifications:[{reportBlob:d}]},"hold"],
    ["same work new blob",{handoff:{...handoff,blob:b},reports:[record],notifications:[{reportBlob:d}]},"hold"],
    ["unverified report",{handoff,reports:[{...record,readbackVerified:false}]},"hold"],
    ["round limit",{handoff,reports:[{...record,handoffBlob:b,workDigest:b},{...record,handoffBlob:c,workDigest:d}]},"hold"],
    ["duplicate assignment",{notifications:[{kind:"assignment",workId:"W04-FM-LAB"}]},"hold"],
    ["missing dispatch time",{lastDispatchAt:null,notifications:[{kind:"assignment",workId:"W01"}]},"hold"],
    ["invalid clock",{now:"not a date"},"hold"],
    ["ambiguous ledger",{handoff,reports:[record,record]},"hold"]
  ];
  const failed=cases.filter(([name,patch,expected])=>bridgeDecision({...base,...patch}).action!==expected).map(([name])=>name);
  return {total:cases.length,passed:cases.length-failed.length,failed};
}

if (typeof module !== 'undefined') { module.exports = { bridgeDecision, selfTest }; if (require.main === module) { const result = selfTest(); console.log(JSON.stringify(result)); if (result.failed.length) process.exitCode=1; } }
