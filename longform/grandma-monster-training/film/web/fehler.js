// Laufen alle Szenen ohne Fehler?   node fehler.js <von> <bis> [bilder je sekunde]
const {start,open}=require('./srv.js'); (async()=>{ const s=await start(); const [a,b,f=5]=process.argv.slice(2).map(Number); const [br,p]=await open(s,'page.html?f=123456&noload=1'); console.log(a,b,(await p.evaluate(([a,b,f])=>window.fehler(a,b,f),[a,b,f])).join('\n')); await br.close(); s.close(); })();
