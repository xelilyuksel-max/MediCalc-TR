const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const script=fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]
new vm.Script(script)
const nodes={}
const document={querySelector:k=>nodes[k]??={}}
const {list,check}=vm.runInNewContext(script.split('function draw')[0]+`({list,check:(index,values)=>{i=index;form.elements=values.map(value=>({value:String(value)}));calculate();return out}})`,{document})
const cases=[
[0,[50,0,.9],104.05],[0,[50,1,.7],105.30],[1,[68,1,1,80],68],
[2,[140,70,2,100],1],[3,[40,600,2,100],30],[4,[8,3],8.8],[5,[130,300],133.2],
[6,[140,90,14],290],[7,[140,105,24],11],[8,[400,60],[400,400]],[8,[400,120],[565.685,503.968]],
[9,[75,1,1,1,1,1,1],9],[9,[65,0,0,0,0,0,0],1],[10,Array(9).fill(1),9],[11,[22,100,1],3],[11,[21,101,0],0],
[12,[400,0,150,1,70,0,0,0,15,1,500],0],[12,[99,1,19,13,60,16,0,0,5,6,100],24],
[12,[199,0,100,2,70,5,0,0,13,1,499],11]]
for(const [index,args,expected] of cases){
 const got=[].concat(list[index][3](...args))
 ;[].concat(expected).forEach((x,j)=>assert(Math.abs(x-got[j])<.01,index+' '+got))
}
assert.match(check(4,['8,2',3]).innerHTML,/9 mg/)
assert.match(check(4,[-1,3]).textContent,/0 – 40/)
assert.match(check(4,['',3]).textContent,/Tüm/)
console.log('19 calculations + 3 input checks passed')
