import fs from 'node:fs'
const html = process.argv[2] ? fs.readFileSync(process.argv[2],'utf8')
  : await (await fetch('https://github.com/users/Hemanth632/contributions')).text()
const days = [...html.matchAll(/<td[^>]*data-date="([0-9-]+)"[^>]*data-level="([0-4])"/g)]
  .map(([,date,level])=>({date,level:+level})).sort((a,b)=>a.date.localeCompare(b.date))
if(days.length<350 || days.length>371) throw Error('Unexpected calendar size')
const colors=['#20333b','#246451','#369677','#66ce96','#b6ffd2']
const cells=[],path=[]
for(let i=0;i<days.length;i++){
  const d=days[i],col=Math.floor(i/7),row=i%7
  const x=27+col*20,y=27+row*20
  const step=col*7+(col%2?6-row:row)
  cells.push(`<rect x="${x-7}" y="${y-7}" width="14" height="14" rx="3" fill="${colors[d.level]}"${d.level?' class="day" style="animation-delay:'+((step/371)*24).toFixed(2)+'s"':''}/>`)
  path[step]=x+' '+y
}
const line='M'+path.filter(Boolean).join(' L')
fs.writeFileSync('activity.svg',`<svg xmlns="http://www.w3.org/2000/svg" width="1110" height="176" viewBox="0 0 1110 176">
<title>Public GitHub contribution levels from ${days[0].date} through ${days.at(-1).date}</title>
<style>
.snake{display:none}
@media(prefers-reduced-motion:no-preference){
  .snake{display:block;stroke-dasharray:100 10000;animation:crawl 24s linear infinite}
  .day{animation:collect 24s linear infinite}
}
@keyframes crawl{from{stroke-dashoffset:100}to{stroke-dashoffset:-7400}}
@keyframes collect{0%,5%{opacity:.16}8%,100%{opacity:1}}
@media(prefers-color-scheme:light){rect[width="1110"]{fill:#edf6f3}rect[fill="#20333b"]{fill:#d1e3df}.snake{stroke:#24689a}}
</style>
<rect width="1110" height="176" rx="16" fill="#101820"/>
${cells.join('\n')}
<path class="snake" d="${line}" stroke="#8bd7ff" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-width="10"/>
</svg>\n`)
console.log(days.length,'days,',days.filter(d=>d.level).length,'active')
