import fs from 'node:fs'
const user='Hemanth632', owner='https://github.com/'+user+'/'
const get=async route=>{
 const r=await fetch('https://api.github.com/'+route,{headers:process.env.GITHUB_TOKEN?{Authorization:'Bearer '+process.env.GITHUB_TOKEN}:{}})
 if(!r.ok)throw Error(route+' '+r.status)
 return r.json()
}
const repos=(await get('users/'+user+'/repos?per_page=100&type=owner')).filter(r=>!r.fork&&!r.private&&!r.archived&&r.name!==user&&r.name!==user+'.github.io'&&/^[\w.-]+$/.test(r.name))
const stats={},recent=[],releases=[]
for(const repo of repos.slice(0,20)){
 const p='repos/'+user+'/'+repo.name
 if(!repo.size && repo.name!=='hourArc' && repo.name!=='c-programming-exercises') continue
 for(const [name,size] of Object.entries(await get(p+'/languages')))stats[name]=(stats[name]||0)+size
 const items=await get(p+'/releases?per_page=5')
 for(const item of items)if(item.published_at&&!item.draft)releases.push({project:repo.name,tag:item.tag_name,date:item.published_at,preview:item.prerelease})
 const commits=await get(p+'/commits?per_page=5')
 const last=commits.find(x=>x.author?.type!=='Bot')
 if(last)recent.push({project:repo.name,date:last.commit.committer.date,sha:last.sha})
}
const byDate=(a,b)=>b.date.localeCompare(a.date)
recent.sort(byDate);releases.sort(byDate)
const total=Object.values(stats).reduce((a,b)=>a+b,0)
const languages=Object.entries(stats).sort((a,b)=>b[1]-a[1])
const rows=languages.slice(0,4)
if(languages.length>4)rows.push(['Other',languages.slice(4).reduce((n,x)=>n+x[1],0)])
const calendar=fs.readFileSync('activity.svg','utf8')
const active=(calendar.match(/class="day"/g)||[]).length
const [from,to]=calendar.match(/\d{4}-\d{2}-\d{2}/g)
if(!total||!from||!to||!recent.length)throw Error('Missing dashboard data')
const colors=['#65d7a0','#65aff5','#f8bc61','#c393ee','#91a6aa']
let x=32
const bar=rows.map(([n,v],i)=>{const w=v/total*1036;const b='<rect x="'+x+'" y="109" width="'+w+'" height="14" fill="'+colors[i]+'"/>';x+=w;return b}).join('')
const text=rows.map(([n,v],i)=>'<circle cx="'+(40+i*210)+'" cy="160" r="6" fill="'+colors[i]+'"/><text x="'+(54+i*210)+'" y="167" font-size="17">'+n.replaceAll('&','&amp;').replaceAll('<','&lt;')+' '+((v/total*100).toFixed(1))+'%</text>').join('')
fs.writeFileSync('signals.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 202" width="1100" height="202"><title>Public project languages by source bytes</title>
<style>text{font-family:Consolas,monospace;fill:#e5f2ef}rect.bg{fill:#11232a}@media(prefers-color-scheme:light){text{fill:#153435}rect.bg{fill:#e7f3ef}}</style>
<rect class="bg" width="1100" height="202" rx="18"/><text x="32" y="49" font-size="26" font-weight="bold">${repos.length} public projects   /   ${active} active ${active===1?'day':'days'}</text>
<text x="32" y="83" font-size="20">Activity window  ${from} — ${to}  /  Language share by bytes</text>${bar}${text}</svg>\n`)
const release=r=>'['+r.project+' '+r.tag.replace(/[^\w.+-]/g,'')+']('+owner+r.project+'/releases/tag/'+encodeURIComponent(r.tag)+')'+(r.preview?' · preview':'')+' · '+r.date.slice(0,10)
const log=recent.slice(0,4).map(r=>'- '+r.date.slice(0,10)+' · ['+r.project+']('+owner+r.project+'/commit/'+r.sha+') · `'+r.sha.slice(0,7)+'`').join('\n')
const latest=releases.find(r=>r.project==='hourArc')
const file=fs.readFileSync('README.md','utf8')
const insert=(s,name,body)=>{const start='<!-- '+name+' -->',end='<!-- /'+name+' -->';if(!s.includes(start)||!s.includes(end))throw Error(name);return s.split(start)[0]+start+'\n'+body+'\n'+end+s.split(end)[1]}
const r=insert(file,'release',latest?'**Latest release** · '+release(latest):'[Releases]('+owner+'hourArc/releases)')
fs.writeFileSync('README.md',insert(r,'feed','**Latest changes by project**\n\n'+log+'\n\n**Recent releases**\n\n'+releases.slice(0,3).map(x=>'- '+release(x)).join('\n')))
console.log(recent.map(r=>r.project),rows,active)
