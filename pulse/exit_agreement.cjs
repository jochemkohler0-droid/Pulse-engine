function audit(pairs,read) {
 const rows=[];
 for(const [a,b] of pairs){
   const [p,c]=read(a),[q,t]=read(b),x=p.spec||p,y=q.spec||q;
   if(x.panel!==y.source || JSON.stringify(x.inputs)!==JSON.stringify(y.inputs)) throw Error("Panel mismatch");
   for(const asset of ["ETH-EUR","SOL-EUR","XRP-EUR"]) for(const h of [15,30,60,240,1440]){
     const r=c.assets[asset].paths[h], v=t[asset+"-"+h];
     if(!["observed","no observed sells"].includes(v.status)) throw Error("Unresolved tape");
     rows.push({panel:x.panel,asset,h,bar:r.capacity??null,tape:v.capacity,sales:v.sales,
       close:r.net_proxy_bp??null,sell:v.proxy_bp??null,gross:v.gross_bp??null});
   }
 }
 function summary(g){
   const paired=g.filter(r=>r.sell!==null&&r.close!==null);
   const diffs=paired.map(r=>Math.abs(r.sell-r.close)).sort((a,b)=>a-b);
   const n=paired.length;
   return {n:g.length,missing:g.filter(r=>r.bar===null).length,noSales:g.filter(r=>!r.sales).length,
     bar:g.filter(r=>r.bar).length,tape:g.filter(r=>r.tape).length,both:g.filter(r=>r.bar&&r.tape).length,
     paired:n,signChanges:paired.filter(r=>(r.sell>0)!==(r.close>0)).length,
     medianAbsGap:n?(diffs[Math.floor(n/2)]+diffs[Math.floor((n-1)/2)])/2:null};
 }
 return {all:summary(rows),byMinute:Object.fromEntries([15,30,60,240,1440].map(h=>[h,summary(rows.filter(r=>r.h===h))])),supported:rows.filter(r=>r.bar||r.tape)};
}
const pairs=[["43ccf5db11e380975aea7f994e8dd42cdc85a5680c3988a273e5f2f67a894955","144206eff20b827d6f439a8fef43dc9d1a320c06fb6c99311ab131870f21a3e9"],["ba08d7cae977436969dd9ded3a13b71afa6eef4c2a1cf074cb53edde4f275daa","1f45c63ff83b335a0176d809c887f36eb2410ea1ede1ce3334fb6b74026a12a8"],["9c45ee64c1508081b5c444f507d6151d7e14a889c0f335093f802eac8eb917ae","0afa006995e8299421985509752f6da91fab8cd5c9cc4af0f285a6b23653a403"],["e624eae4d1932660792f3c26276dac6de8806fb3a40a8656437c77574f34d56d","0a48df1c2ddfc2981cb93f64f9751579ce051e3e639eed0a4e38a41de53ba658"]];
const result=audit(pairs,id=>["plan","result"].map(k=>require("../registry/"+id+"/"+k+".json")));
console.log(JSON.stringify(result,null,2));
