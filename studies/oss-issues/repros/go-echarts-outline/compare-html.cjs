const fs=require('fs'),{JSDOM,VirtualConsole}=require('jsdom');
const map={'echarts.min.js':'echarts.js','echarts@4.min.js':'echarts4.js','echarts-liquidfill.min.js':'liquid.js'};
for(const git of ['release','head'])for(const state of ['default','on','off']){
const d=new JSDOM(fs.readFileSync(git+'-'+state+'.html','utf8'),{runScripts:'outside-only',pretendToBeVisual:true,virtualConsole:new VirtualConsole()}); const w=d.window;
w.HTMLCanvasElement.prototype.getContext=()=>({measureText:s=>({width:Array.from(String(s)).length*8}),canvas:{},setTransform(){}});
const div=w.document.getElementById('outlineDemo'); for(const [prop,n] of Object.entries({clientWidth:320,clientHeight:240}))Object.defineProperty(div,prop,{value:n}); 
for(const script of w.document.querySelectorAll('script')){if(!script.src){w.eval(script.textContent);continue;}const remote=script.getAttribute('src').split('/').pop();if(!map[remote])throw Error('unknown script '+remote);w.eval(fs.readFileSync('assets/'+map[remote],'utf8'));}
const c=w.echarts.getInstanceByDom(div);c.getZr().flush();const model=c.getModel().getSeriesByIndex(0),display=c.getZr().storage.getDisplayList(true);const outlines=display.filter(x=>String(x.style?.stroke).toLowerCase()==='#294d99'&&x.style?.lineWidth===8).length;console.log(git,state,w.echarts.version,JSON.stringify({show:model.get('outline.show')??null,border8:outlines,svgPaths:div.querySelectorAll('path').length})); c.dispose();w.close();}
