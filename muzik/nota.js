const s=require('fs').readFileSync(process.argv[2],'utf8'); (0,eval)(s.replace('const MARS =','globalThis.M =').replace('const PERDE =','var PERDE =').replace('const ezgi =','var ezgi ='));
console.log(JSON.stringify(M.map(q=>({ad:q.ad,n:q.n,u:q.u,V:q.V,D:q.D,N:q.N.map(([p,d])=>[p,d/q.b])}))));
