const { convert } = require('html-to-text');
const options = { selectors: [
  { selector: 'a', options: { baseUrl: 'https://example.com' } },
  { selector: 'img', options: { baseUrl: 'https://example.com' } }
]};
console.log(convert('<a href="//cdn.example.net/manual.pdf">Manual</a>', options));
console.log(convert('<img alt="logo" src="//cdn.example.net/logo.png">', options));
console.log(convert('<a href="/manual.pdf">Manual</a>', options));
console.log(convert('<a href="https://cdn.example.net/manual.pdf">Manual</a>', options));
