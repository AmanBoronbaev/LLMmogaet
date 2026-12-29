const math = require('mathjs');
let calls = 0;
const fmt = x => { calls++; return '0x' + x.toString(16); };
console.log(math.format([10n,16n],fmt), calls);
calls = 0;
console.log(math.format([10,16],fmt), calls);
console.log(math.format(16n,{notation:'hex'}), math.format(16,{notation:'hex'}));
