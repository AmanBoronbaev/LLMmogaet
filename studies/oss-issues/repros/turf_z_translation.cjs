const t=require('@turf/turf');
const p=t.point([21,40,100]);
const z=(n,units)=>t.transformTranslate(p,0,0,{zTranslation:n,units}).geometry.coordinates[2];
console.log(z(1,'kilometers'),z(1000,'meters'));
