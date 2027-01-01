function audit(frozen, pairs) {
  const parse = s=>s.trim().split(/\r?\n/).slice(1).map(x=>x.split(','))
  const key = row=>row.slice(0,3).join('/')
  const old = new Map(parse(frozen).map(r=>[key(r),r]))
  const data = parse(pairs)
  if (old.size!==2400 || new Set(data.map(key)).size!==2400 || data.length!==2400) throw Error('key count')
  for (const r of data) {
    const f=old.get(key(r))
    if (!f || f[3]!==r[3] || +f[4]!==+r[4] || f[19]!==r[5] || r[1]>=r[6] ||
        r[6]>r[11] || r[6]>r[15] || [r[11],r[15]].some(x=>x>'2026-12-18'||(r[1]<'2026'&&x>='2026'))) throw Error(key(r))
  }
  const lines=['Archived period | Side | Symbols | Dates | N | Close W/L/E | Target % | Mean % | Open W/L/E | Target % | Mean %',
    '---|---|---:|---:|---:|---|---:|---:|---|---:|---:']
  for(const period of ['Dev','Validation','2024','2025','2026','All']) for(const side of ['All','LONG','SHORT']){
    const group=data.filter(r=>(period==='All'||period===r[1].slice(0,4)||(r[1]<'2026'?'Dev':'Validation')===period)&&(side==='All'||side===r[2]))
    const unique=i=>new Set(group.map(r=>r[i])).size
    const row=[period,side,unique(0),unique(1),group.length]
    for(const i of [10,14]){
      const n=['win','loss','expired'].map(s=>group.filter(r=>r[i]===s).length)
      if(n.reduce((a,b)=>a+b)!==group.length)throw Error('missing')
      row.push(n.join('/'),(100*n[0]/group.length).toFixed(2),(group.reduce((a,r)=>a+Number(r[i+2]),0)/group.length).toFixed(3))
    }
    lines.push(row.join(' | '))
  }
  return lines.join('\n')
}

function calendar(){
const closed=new Set(`2022 1124 1226
2023 0102 0116 0220 0407 0529 0619 0704 0904 1123 1225
2024 0101 0115 0219 0329 0527 0619 0704 0902 1128 1225
2025 0101 0109 0120 0217 0418 0526 0619 0704 0901 1127 1225
2026 0101 0119 0216 0403 0525 0619 0703 0907 1126 1225`.split('\n').flatMap(line=>{const [y,...ds]=line.split(' ');return ds.map(d=>y+'-'+d.slice(0,2)+'-'+d.slice(2))}))
const dates=[]
for(let t=Date.parse('2022-11-01');t<=Date.parse('2026-12-18');t+=86400000){
  const d=new Date(t),s=d.toISOString().slice(0,10)
  if(d.getUTCDay()%6 && !closed.has(s)) dates.push(s)
}
return [dates.at(-1008),dates.at(-505),dates.at(-504),dates.filter(d=>d<'2026').at(-26),dates.at(-26),dates.at(-1)]
}
function report(frozen,pairs){
  const bounds=calendar()
  const late=pairs.trim().split(/\r?\n/).slice(1).map(x=>x.split(',')).filter(r=>r[1]>bounds[4])
  return audit(frozen,pairs)+'\n\nExpected boundaries: '+bounds.join(', ')+'\n\nBeyond the final 25-session eligibility date ('+late.length+'): '+late.map(r=>r[0]+' '+r[1]).join(', ')
}
const fs=require('node:fs')
console.log(report(fs.readFileSync('reports/backtest_stops.csv','utf8'),fs.readFileSync(process.argv[2],'utf8')))
