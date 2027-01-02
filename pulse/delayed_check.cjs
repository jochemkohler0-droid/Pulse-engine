function audit(data) {
  const mean = a => a.length ? a.reduce((x,y)=>x+y,0)/a.length : null;
  function stats(rows) {
    const values = key => rows.map(r=>r[key]);
    return {n:rows.length,capacity:rows.filter(r=>r.capacity).length,
      wins:rows.filter(r=>r.net_proxy_bp>0).length,
      gross:mean(values("gross_bp")),net:mean(values("net_proxy_bp")),stress:mean(values("stress_bp"))};
  }
  const out = {};
  for (const h of [15,30,60,240,1440]) {
    const paths = data.flatMap(p=>Object.values(p.assets).map(a=>a.paths[h]));
    const valid = paths.filter(x=>Number.isFinite(x.net_proxy_bp));
    const contrasts = {};
    for (const m of [1,5]) for (const key of Object.keys(data[0].controls[5])) {
      const rows = [];
      let missing = 0;
      for (const {assets,controls} of data) {
        const pool = Object.keys(assets).filter(k=>key in assets[k].flags[m]);
        if (!pool.length) continue;
        const {selected,random} = controls[m][key];
        if (!selected.length || selected.length===pool.length) continue;
        if (random.length!==selected.length || [...random,...selected].some(k=>!pool.includes(k))) throw Error("Control mismatch");
        if (pool.some(k=>!Number.isFinite(assets[k].paths[h].net_proxy_bp))) {missing++;continue;}
        const score = keys=>mean(keys.map(k=>assets[k].paths[h].net_proxy_bp));
        rows.push([score(selected),score(pool),score(random)]);
      }
      contrasts[m+"m_"+key]={panels:rows.length,missing,means:[0,1,2].map(i=>mean(rows.map(r=>r[i])))};
    }
    out[h]={all:stats(valid),missing:paths.length-valid.length,contrasts};
  }
  return out;
}
const ids = ["43ccf5db11e380975aea7f994e8dd42cdc85a5680c3988a273e5f2f67a894955","ba08d7cae977436969dd9ded3a13b71afa6eef4c2a1cf074cb53edde4f275daa","9c45ee64c1508081b5c444f507d6151d7e14a889c0f335093f802eac8eb917ae","e624eae4d1932660792f3c26276dac6de8806fb3a40a8656437c77574f34d56d"];
const result = audit(ids.map(id=>require("../registry/"+id+"/result.json")));
if (result[1440].all.n!==11 || result[1440].all.capacity || Object.values(result).some(x=>x.all.n+x.missing!==12)) throw Error("Coverage mismatch");
console.log(JSON.stringify(result,null,2));
