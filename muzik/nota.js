const s=require('fs').readFileSync(process.argv[2],'utf8'); (0,eval)(s.replace('const MARS =','globalThis.M =').replace('const PERDE =','var PERDE =').replace('const ezgi =','var ezgi ='));
// K: oyuncunun vuracağı notalar [birim, güç, tek mi]; güç en kolay seviyede de varsa 1
console.log(JSON.stringify(M.map(q=>{const K={};[[4,.45],[2,.7],[0,1]].forEach(([z,g])=>parti(q,z).forEach(n=>K[n.j]=[n.j,g,n.s]));return {ad:q.ad,n:q.n,u:q.u,V:q.V,D:q.D,K:Object.values(K).sort((a,b)=>a[0]-b[0]),N:q.N.map(([p,d])=>[p,d/q.b])}})));
