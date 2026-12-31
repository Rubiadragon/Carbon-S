const fs = require('node:fs')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const code = fs.readFileSync('web/index.html','utf8').split('<script>')[1].split('</script>')[0]
const elements = {video:{play:async()=>{}}}
const document = {documentElement:{},querySelector:s=>elements[s]??={},addEventListener(k,f){this[k]=f}}
const mediaDevices = {}
vm.runInNewContext(code,{document, window:{addEventListener(){}}, navigator:{mediaDevices,language:'zh-CN'}})
async function test(){
  assert.equal(elements['#start'].textContent,'Enable camera')
  assert.equal(document.documentElement.lang,'en')
  assert.equal(elements['#lang'].textContent,'简体中文')
  elements['#lang'].onclick()
  assert.equal(elements['#start'].textContent,'启用相机')
  assert.equal(elements['#lang'].textContent,'English')
  assert.equal(document.documentElement.lang,'zh-CN')
  let stops = 0
  const track = {stop(){stops++}}
  const stream = {getTracks:()=>[track],getVideoTracks:()=>[track]}
  const start = elements['#start'].onclick
  assert.equal(elements.video.srcObject,undefined)
  mediaDevices.getUserMedia = async opts => {
    assert.equal(opts.audio,false)
    return stream
  }
  await start()
  assert.equal(elements.output.textContent,'这就是小模型。')
  elements['#lang'].onclick()
  assert.equal(elements.output.textContent,'Meet the small model.')
  assert.equal(elements.video.srcObject,stream)
  elements['#lang'].onclick()
  elements['#stop'].onclick()
  assert.equal(stops,1)
  await start()
  document.hidden = true
  document.visibilitychange()
  assert.equal(stops,2)
  document.hidden = false
  const pending = start()
  elements['#stop'].onclick()
  await pending
  assert.equal(stops,3)
  mediaDevices.getUserMedia = async()=>{throw Error('denied')}
  await start()
  assert.match(elements.output.textContent,/相机不可用/)
  elements['#demo'].onclick()
  assert.equal(elements['#state'].textContent,'TEXT ONLY')
  elements['#lang'].onclick()
  assert.match(elements.output.textContent,/reading this sentence/)
  await start()
  assert.match(elements.output.textContent,/Camera unavailable/)
}
test().catch(e=>{console.error(e);process.exitCode=1})
