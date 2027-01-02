function verify([entry,evaluation,ledger]){
  const verifyAmount=(a,b)=>{
    if(!Number.isFinite(a)||!Number.isFinite(+b)||Math.abs(a-b)>1e-8) throw Error("Amount mismatch");
  };
  const totals={};
  for(const arm of ["selected","control"]){
    const keys=entry.bands.flatMap(b=>b[arm].slice(0,2));
    const result=ledger[arm];
    if(new Set(keys).size!==4 || JSON.stringify(keys)!==JSON.stringify(result.keys)) throw Error("Composition mismatch");
    let gross=0,cost=0,fees=0,wins=0;
    for(const k of keys){
      const r=evaluation.rows[k];
      if(r.status!=="complete" || r.seconds<21600 || r.seconds>57600) throw Error("Unresolved");
      const buy=r.units*r.entry, sale=r.units*r.exit;
      if(!(buy>0 && sale>0 && buy*1.0025<=250+1e-10)) throw Error("Budget");
      const net=sale*.9975-buy*1.0025;
      verifyAmount(net,ledger.positions[k].net);
      wins+=Number(net>0);
      gross+=sale-buy;
      fees+=(sale+buy)*.0025;
      cost+=buy*1.0025;
    }
    const net=gross-fees;
    totals[arm]={gross,fees,net,cash:1000-cost,ending:1000+net,stress:net-.002*cost,wins};
    for(const [k,v] of Object.entries(totals[arm])) verifyAmount(v,result[k]);
  }
  verifyAmount(totals.selected.net-totals.control.net,ledger.excess);
  return totals;
}
const ids=["131d76154be9b2158eb395013e06f011848e73e76f00ee2e909708b970abd74b","cc2e675fcb4e1ad3c1d06d8e2d7e8ce8012d20dee21e63552d2f66da44711481","f5f14c4eccd1b33e5504885c8003c3bb086f1038a7d4ccc673cfb4c64c11ec36"];
console.log(JSON.stringify(verify(ids.map(id=>require("../registry/"+id+"/result.json"))),null,2));
