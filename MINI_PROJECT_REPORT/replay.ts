import {readFileSync} from 'node:fs'
import {simulateUntil} from '../client/src/lib/patrol/simulation.ts'
import {scoreDeployment} from '../client/src/lib/patrol/scoring.ts'
import {initialDeployment,baselineDeployment,optimizeDeployment} from '../client/src/lib/patrol/optimizer.ts'
const read=p=>readFileSync('client/public/data/'+p)
const json=p=>JSON.parse(read(p+'.json'))
const data={scenario:json('scenarios/demo_corridor_patrol'),fallback:json('scenarios/optimizer_fallback'),region:json('routing/corridor_region'),hexIndex:json('routing/hex_index'),coverage:new Uint32Array(Uint8Array.from(read('routing/coverage_bitsets.bin')).buffer),durations:new Float32Array(Uint8Array.from(read('routing/duration_matrix.bin')).buffer)}
const plans={opening:initialDeployment(data,2),baseline:baselineDeployment(data,2),stored:data.fallback.deployment,local:optimizeDeployment(data,7,2).deployment}
for(const [key,plan] of Object.entries(plans))for(const rain of [false,true]){
 const s=scoreDeployment(data,plan,7,2,rain,false)
 const r=simulateUntil(data,plan,10000,rain,false)
 console.log(key,rain?'rain':'dry',s.total,(s.coverageRatio*100).toFixed(2),s.p50Minutes.toFixed(2),s.p90Minutes.toFixed(2),r.completed,r.missed,r.dispatches.filter(x=>x.responseMinutes!==null&&x.responseMinutes<=7).length)
}
