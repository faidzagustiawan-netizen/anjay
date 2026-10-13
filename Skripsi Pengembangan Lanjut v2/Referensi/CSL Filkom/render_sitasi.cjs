// Render sitasi dan daftar referensi dengan gaya Filkom (citeproc-js), untuk
// memastikan teks di naskah sama dengan keluaran Mendeley setelah refresh.
// Pakai: node render_sitasi.cjs masukan.json keluaran.json
// masukan: {"citations": [[citationItem, ...], ...]}  (citationItem memuat itemData)
// keluaran: {"citations": ["(Kim, et al., 2020)", ...], "bibliography": {"<id>": "teks"}}
const fs=require('fs'),path=require('path'),vm=require('vm');
const [input,output]=process.argv.slice(2);
const ctx={console};vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname,'citeproc.js'),'utf8'),ctx);
const data=JSON.parse(fs.readFileSync(input,'utf8'));
const records={};
for(const cluster of data.citations)for(const item of cluster)records[item.id]=item.itemData;
const sys={
  retrieveLocale:lang=>fs.readFileSync(path.join(__dirname,lang==='en-GB'?'locales-en-GB.xml':'locales-en-US.xml'),'utf8'),
  retrieveItem:id=>records[id],
};
const style=fs.readFileSync(path.join(__dirname,'filkom-harvard-anglia-id.csl'),'utf8');
const engine=new ctx.CSL.Engine(sys,style,'en-GB');
engine.setOutputFormat('text');
engine.updateItems(Object.keys(records));
const citations=data.citations.map(cluster=>engine.makeCitationCluster(cluster.map(item=>{
  const {itemData,isTemporary,composite,...rest}=item;return rest;})));
const [meta,entries]=engine.makeBibliography();
const bibliography={};
meta.entry_ids.forEach((ids,i)=>{bibliography[ids[0]]=entries[i].trim();});
fs.writeFileSync(output,JSON.stringify({citations,bibliography},null,1));
console.log(`citeproc: ${citations.length} sitasi, ${Object.keys(bibliography).length} entri`);
