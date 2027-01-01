import {NodeIO} from '@gltf-transform/core';
import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {MeshoptDecoder} from 'meshoptimizer';
import fs from 'fs';
await MeshoptDecoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
const doc=await io.read(process.argv[2]);
const root=doc.getRoot();
const prim=root.listMeshes()[0].listPrimitives()[0];
const pos=prim.getAttribute('POSITION').getArray(),uv=prim.getAttribute('TEXCOORD_0').getArray(),nor=prim.getAttribute('NORMAL').getArray(),idx=prim.getIndices().getArray();
console.log('verts',pos.length/3,'idx',idx.length,'uvmin/max');
fs.writeFileSync('pos.f32',Buffer.from(pos.buffer,pos.byteOffset,pos.byteLength));
fs.writeFileSync('uv.f32',Buffer.from(uv.buffer,uv.byteOffset,uv.byteLength));
fs.writeFileSync('nor.f32',Buffer.from(nor.buffer,nor.byteOffset,nor.byteLength));
fs.writeFileSync('idx.u32',Buffer.from(Uint32Array.from(idx).buffer));
const m=prim.getMaterial();console.log('mat',m.getName(),m.getBaseColorFactor(),'tex base',!!m.getBaseColorTexture(),'normal',!!m.getNormalTexture(),'mr',!!m.getMetallicRoughnessTexture(),'emis',!!m.getEmissiveTexture(),'occ',!!m.getOcclusionTexture(),'alpha',m.getAlphaMode(),'ds',m.getDoubleSided());
let i=0;for(const t of root.listTextures()){const b=t.getImage();fs.writeFileSync(`tex${i}.ktx2`,b);console.log('tex',i,t.getMimeType(),b.byteLength);i++}
const bt=m.getBaseColorTexture();console.log('base is tex#',root.listTextures().indexOf(bt));
