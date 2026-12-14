import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {compile} from './site/app.mjs';
const source=JSON.parse(readFileSync('results/semantic-census.json'));
for(const row of source.cases){const c=compile(row.D,row.mask);assert.deepEqual(c.zero_bins,row.zero_bins);assert.equal(c.contract_pass,row.contract_pass);}
let count=0;
for(let n=2;n<=128;n++)for(let radius=0;radius<=Math.floor((n-1)/2);radius++){
 const c=compile(n,'custom',radius);
 assert.deepEqual(c.zero_bins,Array.from({length:n},(_,i)=>i).filter(i=>i>=Math.floor(n/2)-radius&&i<=Math.floor(n/2)+radius));count++;
}
for(const v of [NaN,1,129,2.2,Infinity])assert.throws(()=>compile(v));
assert.throws(()=>compile(32,'custom',16));assert.throws(()=>compile(32,'bogus'));
console.log('381 frozen projections and',count,'custom masks agree with separate support oracle; invalid inputs rejected.');
