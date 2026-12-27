const fs=require('fs');
for (const name of process.argv.slice(2)){
 const src=JSON.parse(fs.readFileSync(name,'utf8'));
 const svg=lib(52)(lib(18)(0,src,WaveSkin,false));
 fs.writeFileSync(name.replace('.json','.svg'),svg);
}
