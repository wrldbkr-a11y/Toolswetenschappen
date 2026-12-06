// Zet img/pse-*.svg om naar PNG (3x) voor de Word-bijlage. Gebruik: node pse_png.js
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1176,height:672},deviceScaleFactor:3});
for(const n of ['kleur','leeg','blind']){const s=fs.readFileSync('/home/claude/toolswetenschappen/img/pse-'+n+'.svg','utf8');
await p.setContent('<html><body style="margin:0">'+s.replace(/width="1176"/,'width="1176" height="672"')+'</body></html>');
await p.screenshot({path:'/home/claude/word/beeld/pse_'+n+'.png',clip:{x:0,y:0,width:1176,height:672}});}
await b.close();})();
