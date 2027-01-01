import fs from 'fs';import {createRequire} from 'module';
const require=createRequire(import.meta.url);
const BASIS=new Function('require','module','__dirname',fs.readFileSync('./node_modules/three/examples/jsm/libs/basis/basis_transcoder.js','utf8')+';return BASIS;')(require,{exports:{}},process.cwd());
const wasm=fs.readFileSync('./node_modules/three/examples/jsm/libs/basis/basis_transcoder.wasm');
const B=await BASIS({wasmBinary:wasm});B.initializeBasis();
for(const n of [0,1]){
 const f=new B.KTX2File(new Uint8Array(fs.readFileSync(`tex${n}.ktx2`)));
 if(!f.isValid()){console.log(n,'invalid');continue}
 const w=f.getWidth(),h=f.getHeight(),L=f.getLevels();console.log(n,'size',w,h,'levels',L);
 if(!f.startTranscoding()){console.log('start fail');continue}
 const fmt=13;const sz=f.getImageTranscodedSizeInBytes(0,0,0,fmt);const dst=new Uint8Array(sz);
 const ok=f.transcodeImage(dst,0,0,0,fmt,0,-1,-1);console.log('ok',ok,sz);
 fs.writeFileSync(`tex${n}.rgba`,Buffer.from(dst));fs.writeFileSync(`tex${n}.json`,JSON.stringify({w,h}));f.close();f.delete();
}
