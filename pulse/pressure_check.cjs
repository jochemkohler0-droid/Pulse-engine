// Post hoc sensitivity check. Run with node pulse/pressure_check.cjs
function check(input) {
  const groups = Object.values(input.records).map(g =>
    Object.values(g).filter(x => Object.keys(x.flags).length));
  function permutations(xs) {
    if (!xs.length) return [[]];
    return xs.flatMap((x,i) => permutations(xs.filter((_,j) => i!==j)).map(p => [x,...p]));
  }
  const assignments = groups.reduce((a,g) =>
    a.flatMap(t => permutations(g).map(p => [...t,p])), [[]]);
  const mean = xs => xs.reduce((a,b)=>a+b,0)/xs.length;
  const rows = [];
  for (const [key,screen] of Object.entries(input.summary)) {
    for (const [h,ref] of Object.entries(screen.contrasts)) {
      if (!ref.clusters) continue;
      const delta = perm => mean(groups.flatMap((g,i) => {
        const y = perm[i].map(x=>x.net[h]);
        if (!y.every(Number.isFinite)) throw Error("Incomplete outcome");
        const s = y.filter((_,j)=>g[j].flags[key]);
        return s.length && s.length<y.length ? [mean(s)-mean(y)] : [];
      }));
      const observed = delta(groups);
      if (Math.abs(observed-ref.selected+ref.eligible)>0.00011) throw Error("Registry mismatch");
      const tail = assignments.filter(p => delta(p)>=observed-1e-9).length;
      rows.push({key,h,clusters:ref.clusters,delta_bp:+observed.toFixed(5),tail,
        bonferroni20:Math.min(1,20*tail/assignments.length)});
    }
  }
  return {eligible:groups.map(g=>g.length),assignments:assignments.length,rows};
}
console.log(JSON.stringify(check(require("../registry/1c8335c1202677acbb964e0d78a1ca2ac35088fb47359f9d64d93de39099fa7a/result.json")),null,2));
