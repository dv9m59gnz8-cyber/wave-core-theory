// 焼いた世界を読みこみ，水に映して描く。動画にも，さわれる頁にも使う。
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
export const COL={sky:0xd2ad95,water:0x022e34,world:0x4d7685};
export async function hall(canvas,{base='',parts=['sculpt','floor','walls','sit','sith'],floors=[],piv={},ext='png',aa=true,reflect=1,preserve=false}={}){
  const R=new THREE.WebGLRenderer({canvas,antialias:aa,preserveDrawingBuffer:preserve,powerPreference:'high-performance',stencil:true}); R.localClippingEnabled=true; R.toneMapping=THREE.NoToneMapping; R.outputColorSpace=THREE.LinearSRGBColorSpace;
  const S=new THREE.Scene(); S.background=new THREE.Color(COL.world).convertLinearToSRGB(); const raw=h=>{const c=new THREE.Color(); c.setHex(h,THREE.LinearSRGBColorSpace); return c}; S.background=raw(COL.world);
  const cam=new THREE.PerspectiveCamera(20,9/16,1,400); cam.up.set(0,0,1); const M={},TL=new THREE.TextureLoader(),GL=new GLTFLoader();
  await Promise.all(parts.map(async n=>{const [g,t]=await Promise.all([GL.loadAsync(base+n+'.glb'),TL.loadAsync(base+n+'.'+ext)]); t.flipY=false; t.colorSpace=THREE.NoColorSpace; t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy()); const o=g.scene; o.traverse(q=>{if(q.isMesh)q.material=new THREE.MeshBasicMaterial({map:t,side:THREE.DoubleSide})}); S.add(o); M[n]=o}));
  const FT={floor:null}; for(const n of floors){const t=await TL.loadAsync(base+n+'.'+ext); t.flipY=false; t.colorSpace=THREE.NoColorSpace; t.anisotropy=8; FT[n]=t} let fm; M.floor.traverse(o=>{if(o.isMesh)fm=o.material}); FT.floor=fm.map; const setFloor=n=>{fm.map=FT[n]};
  const PV={}; for(const [n,c,yaw] of Object.values(piv)){ if(!M[n])continue; const g=new THREE.Group(); g.position.set(...c); S.remove(M[n]); M[n].position.set(-c[0],-c[1],-c[2]); g.add(M[n]); S.add(g); PV[n]=[g,new THREE.Vector3(Math.cos(yaw),Math.sin(yaw),0)]; M[n]=g }
  const head=(n,up,turn)=>{const [g,x]=PV[n]; g.quaternion.setFromAxisAngle(new THREE.Vector3(0,0,1),turn*Math.PI/180).multiply(new THREE.Quaternion().setFromAxisAngle(x,-up*Math.PI/180))};
  const skm=new THREE.MeshBasicMaterial({color:raw(COL.sky),side:THREE.DoubleSide}); const wall=(x,y,rz)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(200,90),skm); m.rotation.set(Math.PI/2,0,0); const g=new THREE.Group(); g.add(m); g.rotation.z=rz; g.position.set(x,y,20); S.add(g); return g};
  const far=[wall(0,46,0),wall(-46,0,Math.PI/2)],near=[wall(0,-46,0),wall(46,0,Math.PI/2)]; M.walls2=M.walls.clone(); M.walls2.rotation.z=Math.PI; S.add(M.walls2);
  // 水：鏡の向きからもう一度描き，見る角度で混ぜる
  const rt=new THREE.WebGLRenderTarget(4,4,{samples:aa?4:0,type:THREE.UnsignedByteType}); const mc=new THREE.PerspectiveCamera(); const tm=new THREE.Matrix4();
  const wm=new THREE.ShaderMaterial({uniforms:{r:{value:rt.texture},m:{value:tm},w:{value:raw(COL.water)},t:{value:0},k:{value:reflect}},vertexShader:`uniform mat4 m;varying vec4 q;varying vec3 p;void main(){vec4 a=modelMatrix*vec4(position,1.);p=a.xyz;q=m*a;gl_Position=projectionMatrix*viewMatrix*a;}`,
   fragmentShader:`uniform sampler2D r;uniform vec3 w;uniform float t,k;varying vec4 q;varying vec3 p;float h(vec2 a){return fract(sin(dot(a,vec2(127.1,311.7)))*43758.5453);}float n(vec2 a){vec2 i=floor(a),f=fract(a);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
   void main(){vec3 v=normalize(cameraPosition-p);vec2 d=vec2(n(p.xy*1.1+vec2(t*.35,t*.2)),n(p.xy*1.1+vec2(7.3-t*.28,3.1+t*.31)))-.5;vec2 d2=vec2(n(p.xy*3.1+t*.6),n(p.xy*3.1+9.-t*.5))-.5;float z=length(cameraPosition-p);float fa=clamp(28./z,0.,1.);fa*=fa;vec2 e=(d*.0085+d2*.0025*fa)*k*mix(.25,1.,fa);vec2 s=q.xy/q.w+e*vec2(.55,1.);float c=clamp(v.z+(d.x+d.y)*.05*fa,0.,1.);float f=.045+.955*pow(1.-c,5.);f=min(.82,f*1.35);vec3 g=texture2D(r,s).rgb;gl_FragColor=vec4(mix(w,g,f),1.);}`});
  const water=new THREE.Mesh(new THREE.PlaneGeometry(400,400),wm); S.add(water); let W=0,Hh=0;
  const size=(w,h,d=1)=>{R.setPixelRatio(d); R.setSize(w,h,false); W=w; Hh=h; rt.setSize(Math.round(w*d),Math.round(h*d)); cam.aspect=w/h};
  const look=(p,to,vw)=>{const d=Math.hypot(p[0]-to[0],p[1]-to[1],p[2]-to[2]); cam.fov=2*Math.atan(vw/2/d/(W/Hh))*180/Math.PI; cam.position.set(...p); cam.lookAt(...to); cam.updateProjectionMatrix(); cam.updateMatrixWorld()};
  const draw=(t,show={})=>{for(const k of ['pa','pb','vis','vish'])if(M[k])M[k].visible=!!show[k]; M.walls2.visible=near[0].visible=near[1].visible=!!show.back; wm.uniforms.t.value=t;
    mc.copy(cam); mc.up.set(0,0,-1); mc.position.z*=-1; const d=new THREE.Vector3(); cam.getWorldDirection(d); d.z*=-1; mc.lookAt(mc.position.clone().add(d)); mc.updateMatrixWorld(); mc.projectionMatrix.copy(cam.projectionMatrix);
    // 水の下を描かない（切り口）
    const pl=new THREE.Plane(new THREE.Vector3(0,0,1),0); R.clippingPlanes=[pl]; water.visible=false; R.setRenderTarget(rt); R.clear(); R.render(S,mc); R.setRenderTarget(null); R.clippingPlanes=[]; water.visible=true;
    tm.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(mc.projectionMatrix).multiply(mc.matrixWorldInverse); R.render(S,cam)};
  return {R,S,cam,M,size,look,draw,head,setFloor,THREE}
}
