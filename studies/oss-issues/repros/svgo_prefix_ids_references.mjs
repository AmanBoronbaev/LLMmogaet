import { optimize } from 'svgo';
const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><defs><linearGradient id="paint"><stop stop-color="red"/></linearGradient><path id="p" d="M0 0h10v10z"/></defs><use class="icon" href="#p" fill="url(#paint)"/></svg>';
for (const prefixIds of [false,true]) {
 console.log(prefixIds,optimize(svg,{plugins:[{name:'prefixIds',params:{prefix:'asset',prefixIds,prefixClassNames:true}}]}).data);
}
