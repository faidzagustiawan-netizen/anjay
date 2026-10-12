const fs=require('fs'),path=require('path'),vm=require('vm'),assert=require('assert/strict');
const ctx={console};vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(__dirname,'citeproc.js'),'utf8'),ctx);
const citations=JSON.parse(fs.readFileSync(path.join(__dirname,'sitasi-uji-kurung.json'),'utf8'));
const records={};
for(const citation of citations)for(const item of citation.citationItems)records[item.id]=item.itemData;
const engine=new ctx.CSL.Engine({retrieveLocale:lang=>fs.readFileSync(path.join(__dirname,lang==='en-GB'?'locales-en-GB.xml':'locales-en-US.xml'),'utf8'),retrieveItem:id=>records[id]},fs.readFileSync(path.join(__dirname,'filkom-harvard-anglia-id.csl'),'utf8'),'en-GB');
engine.setOutputFormat('text');engine.updateItems(Object.keys(records));
let changed=0,legal=0;
for(const citation of citations){
  const items=citation.citationItems.map(item=>({...item,...(item.itemData.type==='legislation'?{'author-only':true}:{})}));
  const result=engine.makeCitationCluster(items);
  let expected=citation.manualOverride.citeprocText;
  if(items.length>1){expected=expected.replaceAll('); (','; ');changed++;}
  if(items.some(item=>item.prefix)){
    expected='(Lehman, 1997 disitasi dalam Pressman, 2010, p.762)';changed++;
  }
  if(items.some(item=>item.itemData.type==='legislation'))legal++;
  assert.equal(result,expected,citation.citationID);
  if(items.length>1||items.some(item=>item.prefix))console.log(result);
}
assert.equal(citations.length,83);assert.equal(changed,2);assert.equal(legal,4);
console.log('PASS: all 83 citation outputs; combined/secondary corrected; four legal references unchanged.');
