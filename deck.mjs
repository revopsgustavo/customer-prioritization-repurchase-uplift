import {Presentation,PresentationFile} from '@oai/artifact-tool'
import fs from 'node:fs'
const [pages,series]=JSON.parse(fs.readFileSync('raw/slides.json'))
const p=Presentation.create({slideSize:{width:1280,height:720}})
for(const [i,[title,key,body,note,src]] of pages.entries()){
 const s=p.slides.add(),dark=[0,5,8].includes(i),ink=dark?'#FFFFFF':'#102C40',accent=dark?'#91ECD1':'#006758'
 s.background.fill=dark?'#103448':'#FAF9F4'
 function txt(str,top,height,fontSize,bold=false,color=ink,width=1140){
 const x=s.shapes.add({geometry:'textbox',position:{left:65,top,width,height},fill:'none',line:{fill:'none',width:0,style:'solid'}})
 x.text=str;x.text.style={fontSize,bold,color,typeface:'Calibri'}
 }
 txt('GUSTAVO LAZZAROTTO     /     ESTUDO INDEPENDENTE                                             '+(i+1)+'   /   11',28,45,22,true,accent)
 txt(title,100,90,49,true)
 txt(key,205,90,42,true,accent)
 txt(body,320,145,34,false,ink,i===2?430:1140)
 txt(note,480,140,29,false,ink,i===2?430:1140)
 txt(src,650,45,21,true,accent)
 if(i===2)s.charts.add('bar',{position:{left:540,top:280,width:650,height:340},categories:['5%','10%','20%'],series,hasLegend:true,dataLabels:{showValue:true,position:'outEnd'}})
}
await (await PresentationFile.exportPptx(p)).save('Decisao.pptx')
