function audit(data){
 const rows=[];
 for(const panel of data) for(const k of ["ETH-EUR","SOL-EUR","XRP-EUR"]){
   const a=panel[1].data[k], b=panel[5].data[k], x=a.features,y=b.features;
   if(x.signal_received!==y.signal_received||a.entry_ns!==b.entry_ns||x.observed>y.observed) throw Error("Unmatched");
   if(!Object.keys(x.flags).length||!Object.keys(y.flags).length) continue;
   const buy=+y.buy_eur-(+x.buy_eur),sell=+y.sell_eur-(+x.sell_eur);
   if(Math.min(buy,sell)<-.011) throw Error("Non-nested");
   const prior=y.observed-x.observed;
   const side=prior<5||Math.abs(buy-sell)<=.021?null:Math.sign(buy-sell);
   const now=Math.sign(+x.buy_eur-(+x.sell_eur));
   const r=a.rows[300];
   if(r.status!=="complete") throw Error("Missing exit");
   rows.push({k,prior,side,now,flow:x.flags.flow,five:y.flags.flow,joint:x.flags.joint,
     gross:r.gross,net:r.net,stress:r.stress});
 }
 function stats(g){
   const avg=k=>g.length?g.reduce((s,r)=>s+r[k],0)/g.length:null;
   return {n:g.length,gross:avg("gross"),net:avg("net"),stress:avg("stress"),wins:g.filter(r=>r.net>0).length};
 }
 const known=rows.filter(r=>r.side&&r.now), high=rows.filter(r=>r.flow);
 return {eligible:stats(rows),known:stats(known),flips:stats(known.filter(r=>r.side!==r.now)),
    high:stats(high),both:stats(high.filter(r=>r.five)),joint:stats(high.filter(r=>r.joint)),
    highAfterSales:stats(high.filter(r=>r.side===-1)),highAfterBuying:stats(high.filter(r=>r.side===1)),rows};
}
const ids=["97287cfea7e877995a43720ac4d9289b77e9f1558c5ca35ee4d03725bac1946a","c37956c70c9a060a02241a2ff06cda3afe0c94809629e7e7b8dde838a3dd2341","04abd5146b11b021782d4e2b1554bc59ba5bd02c335469f76e807812c6b77dc0","e41829a4a0837291c255707b5a57173b455e156e3330a5a35b6f805ba1d3d6e8","dbc792045d1435bd55ab291c74c83a2de91e3a3480cdf264674fa350a4935907"];
console.log(JSON.stringify(audit(ids.map(id=>require("../registry/"+id+"/result.json"))),null,2));
