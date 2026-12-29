import chroma from 'chroma-js';
const configured = chroma.scale(['white','black']).out('hex');
const plain = chroma.scale(['white','black']);
console.log(configured.colors(3,null).map(x => typeof x));
console.log(plain.colors(3,null).map(x => typeof x));
console.log(configured.colors(3,'rgb'));
