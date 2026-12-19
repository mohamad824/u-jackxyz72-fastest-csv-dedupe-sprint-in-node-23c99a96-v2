import os

ENTRY = """import{readFileSync as R,writeFileSync as W,readdirSync,mkdirSync}from'fs';
// One pass, no row array; Set size change = has+add in one lookup. Header never enters the Set.
const id=process.argv[2]||readdirSync('/input').find(f=>f.endsWith('.in'))?.slice(0,-3);
const s=R(`/input/${id}.in`,'utf8');
mkdirSync('/output',{recursive:true});
let i=s.indexOf('\\n');
if(i<0){W(`/output/${id}.out`,s?s+'\\n':'');process.exit(0)}
let out=s.slice(0,i+1),p=i+1;const seen=new Set();
while(p<s.length){
  let j=s.indexOf('\\n',p);if(j<0)j=s.length;
  const line=s.slice(p,j),n=seen.size;
  seen.add(line);
  if(seen.size>n)out+=line+'\\n';
  p=j+1;
}
W(`/output/${id}.out`,out);"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
