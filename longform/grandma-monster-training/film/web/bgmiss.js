// Welche Einstellung benutzt ein Bild, das sie nicht angemeldet hat?   node bgmiss.js <von> <bis>
const {start,open}=require('./srv.js'); (async()=>{ const s=await start(); const [a,b]=process.argv.slice(2).map(Number); const [br,p]=await open(s,'page.html?f=123456&noload=1'); console.log(a,b,(await p.evaluate(([a,b])=>window.probe(a,b),[a,b])).join('\n')); await br.close(); s.close(); })();
