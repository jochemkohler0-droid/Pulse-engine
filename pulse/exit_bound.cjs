function audit(data) {
 const hs=[10,30,60,300], mean=a=>a.reduce((a,b)=>a+b,0)/a.length;
 const panels=data.map(p=>Object.values(p[1].data));
 const entries=panels.flat(), latency=entries.map(e=>e.latency);
 if(entries.length!==15 || panels.some(p=>p.length!==3)) throw Error("Unexpected universe");
 function stats(a) {
   if(a.some(r=>r.status!=="complete" || ![r.net,r.gross,r.stress,r.mfe,r.mae].every(Number.isFinite))) throw Error("Incomplete");
   return {n:a.length,positiveGross:a.filter(r=>r.gross>0).length,wins:a.filter(r=>r.net>0).length,
     ...Object.fromEntries(["gross","net","stress","mfe","mae"].map(k=>[k,mean(a.map(r=>r[k]))])),
     bestGross:Math.max(...a.map(r=>r.gross)),bestNet:Math.max(...a.map(r=>r.net))};
 }
 const best=a=>a.reduce((x,y)=>x.net>=y.net?x:y);
 const results={};
 for(const h of hs) results[h]={all:stats(entries.map(e=>e.rows[h])),bestAsset:stats(panels.map(p=>best(p.map(e=>e.rows[h]))))};
 const choices=panels.map(p=>best(p.flatMap(e=>hs.map(h=>e.rows[h]))));
 return {latency:[Math.min(...latency),Math.max(...latency)],results,oracle:stats(choices),panelBest:choices.map(x=>x.net)};
}
const ids=["97287cfea7e877995a43720ac4d9289b77e9f1558c5ca35ee4d03725bac1946a","c37956c70c9a060a02241a2ff06cda3afe0c94809629e7e7b8dde838a3dd2341","04abd5146b11b021782d4e2b1554bc59ba5bd02c335469f76e807812c6b77dc0","e41829a4a0837291c255707b5a57173b455e156e3330a5a35b6f805ba1d3d6e8","dbc792045d1435bd55ab291c74c83a2de91e3a3480cdf264674fa350a4935907"];
const out=audit(ids.map(id=>require("../registry/"+id+"/result.json")));
console.log(JSON.stringify(out,null,2));
