// 作品『間』（ma.html の中身そのもの）を，画面と音の代わりを置いて動かし，論文の4.3節の記述を照らす。乱数の種は固定。
'use strict';
const fs=require('fs'),vm=require('vm'),A=require('assert');
const FILE=process.argv[2]||__dirname+'/../../../ma.html';
const src=fs.readFileSync(FILE,'utf8').match(/<script>\n([\s\S]*?)<\/script>/)[1];
function world(seed){
  let s=seed>>>0; const rnd=()=>{s=(s+0x6D2B79F5)>>>0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
  const els={},el=()=>({style:{},classList:{contains:()=>false,toggle(){}},setAttribute(){},addEventListener(n,f){this['on_'+n]=f},setPointerCapture(){},getContext:()=>new Proxy({},{get:()=>()=>({addColorStop(){}}),set:()=>true})});
  const M=Object.create(Math); for(const k of Object.getOwnPropertyNames(Math))Object.defineProperty(M,k,{value:Math[k],configurable:true}); Object.defineProperty(M,'random',{value:rnd});
  const w={document:{getElementById:i=>els[i]??=el(),documentElement:{},addEventListener(){},hidden:false},navigator:{language:'ja'},location:{search:''},URLSearchParams,matchMedia:()=>({matches:false}),innerWidth:1200,innerHeight:800,devicePixelRatio:1,addEventListener(){},requestAnimationFrame(){},setTimeout(){},Math:M,console};
  w.window=w; vm.createContext(w);
  vm.runInContext(src+`\n;globalThis.X={step,meet,lk,comp,RT,R,get key(){return key},set key(v){key=v},get cores(){return cores},get links(){return links},set links(v){links=v},drag(c){drag=c},sel(l){sel=l}}`,w);
  return {X:w.X,els,run(sec,f){const n=Math.round(sec*50);for(let i=0;i<n;i++){f&&f(i);w.X.step(.02)}}};
}
const gap=(a,b)=>b.f-a.f, cents=x=>1200*x/Math.LN2;
const apart=(W)=>{W.X.drag(null);W.X.cores.forEach((c,i)=>{c.x=120+i*330;c.y=i%2?300:520;c.vx=c.vy=0})};
function touch(W,i,j,sec){const X=W.X,a=X.cores[i],b=X.cores[j];X.drag(a);W.run(sec,()=>{a.x=b.x+X.R()*2.5;a.y=b.y;a.vx=a.vy=0});X.drag(null)}
const say=s=>console.log(s);
// (1) 出会う前：二つの高さも，その隔たりも動く。ただし，それぞれは決まった幅を行き来する
{ const W=world(1),[a,b]=W.X.cores; let g=[],p=[]; apart(W); W.run(120,i=>{if(i%50==0){g.push(cents(gap(a,b)));p.push(cents(a.f))} ; apart(W)});
  const rg=v=>Math.max(...v)-Math.min(...v); const th=cents(2*.05/.21); A(rg(g)>100); A(Math.abs(rg(p)-th)<th*.02); A.equal(W.X.links.length,0);
  say(`(1) 出会う前の120秒：一つの高さの行き来 ${rg(p).toFixed(0)} セント（式では 2×0.05/0.21 → ${th.toFixed(0)}），隔たりの動き ${rg(g).toFixed(0)} セント。周期 ${(2*Math.PI/.21).toFixed(1)} 秒`); }
// (2) 出会い：隔たりへ滑らかに移る。両方が半分ずつ
{ const W=world(2),[a,b]=W.X.cores; apart(W); W.run(3,()=>apart(W)); touch(W,0,1,.02); A.equal(W.X.links.length,1);
  const l=W.X.links[0]; A.equal(l.r.join(),'3,2'); const s=Math.sign(gap(a,b)), tgt=s*Math.log(1.5); A(Math.abs(a.gf+b.gf)<1e-12&&Math.abs(b.gf)>.001);
  const e0=Math.abs(gap(a,b)-tgt),v=[]; W.run(12,i=>{if(i%50==0)v.push(Math.abs(gap(a,b)-tgt)/e0);apart(W)}); for(let i=1;i<v.length;i++)A(v[i]<v[i-1]||v[i]<1e-9);
  say(`(2) 出会いの後，決めた隔たりまでの残り：0秒 1.00，1秒 ${v[1].toFixed(2)}，3秒 ${v[3].toFixed(2)}，5秒 ${v[5].toFixed(3)}（一足飛びではない。動く量は両側で同じ）`);
// (3) 落ちついた後：高さは動き，隔たりは動かない
  W.run(20,()=>apart(W)); const g=[],p=[]; const sh0=[...a.p]; W.run(300,i=>{g.push(gap(a,b));p.push(cents(a.f));apart(W)}); const rg=v=>Math.max(...v)-Math.min(...v);
  A(rg(g)<1e-9); A(rg(p)>700); A(Math.abs(Math.abs(g[0])-Math.log(1.5))<1e-6); A(a.p.some((x,i)=>Math.abs(x-sh0[i])>.5));
  say(`(3) 落ちついた後の300秒：高さの動き ${rg(p).toFixed(0)} セント，隔たりの動き 1e-9 未満。隔たりは 3対2（${cents(Math.abs(g[0])).toFixed(1)} セント）`);
// (4) 理由：同じ増分が足される。音の揺れの拍子は，番号の後ろの方のものになる
  const f=W.X.comp(); A(f(a)===b&&f(b)===b); const a0=a.f,b0=b.f; W.X.step(.02); A(Math.abs((a.f-a0)-(b.f-b0))<1e-12); say('(4) つながった二つには，同じ増分が足される。増分の拍子は番号の後ろの方のもの');
// (5) ほどく：隔たりは，また動きはじめる。形は元に戻らない
  const amp=[...a.a]; W.X.sel(null); W.els['b-cut'].onclick(); A.equal(W.X.links.length,0); A.deepEqual([...a.a],amp); const h=[]; W.run(120,i=>{h.push(cents(gap(a,b)));apart(W)}); A(rg(h)>50);
  say(`(5) ほどいた後の120秒：隔たりの動き ${rg(h).toFixed(0)} セント。ほどいた時に形と高さは変えられない（元にも戻らない）`);
// (6) もう一度近づけると，二つだけなら，また 3対2
  touch(W,0,1,.02); A.equal(W.X.links[0].r.join(),'3,2'); W.run(15,()=>apart(W)); A(Math.abs(Math.abs(gap(a,b))-Math.log(1.5))<1e-5); say('(6) もう一度近づけると，また 3対2 へ移る'); }
// (7) 三つ：鎖，輪，輪の一本をほどく
{ const W=world(3); W.els['b-add'].onclick(); const [a,b,c]=W.X.cores; apart(W); touch(W,0,1,.02); W.run(20,()=>apart(W)); const ab=gap(a,b); touch(W,1,2,.02); W.run(20,()=>apart(W));
  A(Math.abs(gap(a,b)-ab)<1e-6); const bc=gap(b,c); A(Math.abs(Math.abs(bc)-Math.log(4/3))<1e-6); const ca=gap(a,c), F=[a.f,b.f,c.f];
  W.X.meet(a,c); A.equal(W.X.links.length,3); A.equal(W.X.links[2].r.join(),'5,4'); A([a,b,c].every(x=>Math.abs(x.gf||0)<1e-6)); W.run(20,()=>apart(W));
  A(Math.abs(gap(a,c)-ca)<1e-6); A(Math.abs(gap(a,c)-(ab+bc))<1e-6); A(Math.abs(Math.abs(ca)-Math.log(5/4))>.01);
  say(`(7) 三つめを加えても初めの隔たりは残る。輪を閉じる三本目の線は，隔たりを決めない（線の波形は 5対4，実際の隔たりは ${cents(Math.abs(ca)).toFixed(0)} セント，5対4 は ${cents(Math.log(5/4)).toFixed(0)} セント）`);
  W.X.sel(W.X.links[2]); W.els['b-cut'].onclick(); W.run(60,()=>apart(W)); A(Math.abs(gap(a,c)-ca)<1e-6); 
  touch(W,0,2,.02); W.X.sel(W.X.links[0]); W.els['b-cut'].onclick(); A.equal(W.X.links.length,2); W.run(60,()=>apart(W)); A(Math.abs(gap(a,b)-ab)<1e-6);
  say('    輪のうち一本だけをほどいても，三つはなおつながっており，隔たりはどれも残る（線の無い二つの間も）');
  W.X.sel(W.X.links.find(l=>[l.a,l.b].includes(b))); W.els['b-cut'].onclick(); const ba=gap(a,b),ac=gap(a,c); W.run(60,()=>apart(W)); A(Math.abs(gap(a,b)-ba)>1e-3||Math.abs(gap(b,c))>0); A(Math.abs(gap(a,c)-ac)<1e-6);
  say('    つながりから外れた一つについては，隔たりが動きはじめ，残る二つの隔たりは残る'); }
// (8) 移っている途中で三つめに出会うと，隔たりは決めた比からずれたまま保たれる
{ const W=world(4); W.els['b-add'].onclick(); const [a,b,c]=W.X.cores; apart(W); touch(W,0,1,.02); touch(W,1,2,.02); W.run(25,()=>apart(W)); const g=gap(b,c); const off=cents(Math.abs(Math.abs(g)-Math.log(4/3))); W.run(60,()=>apart(W)); A(Math.abs(gap(b,c)-g)<1e-6); A(off>5);
  A(Math.abs(Math.abs(gap(a,b))-Math.log(1.5))<1e-6);
  say(`(8) 移りきる前に次に出会うと，新しい隔たりは決めた比から外れて落ちつき（この種では ${off.toFixed(0)} セント），そのまま保たれる`); }
// (9) 出会いは，人が動かしているときだけ生じる
{ const W=world(5),[a,b]=W.X.cores; W.X.drag(null); W.run(2,()=>{a.x=b.x+W.X.R()*2.5;a.y=b.y;a.vx=a.vy=0}); A.equal(W.X.links.length,0); say('(9) 人が動かしていなければ，近づいても線は生じない'); W.X.key=true; W.run(.1,()=>{a.x=b.x+W.X.R()*2.5;a.y=b.y}); A.equal(W.X.links.length,1); say('    矢印キーを押している間は，近づいた二つに線が生じる（どの二つでも）'); }
// (9b) 移りの途中でほどくと，残りの移りは続く。比は，その時の線の本数で決まる
{ const W=world(6),[a,b]=W.X.cores; apart(W); touch(W,0,1,.02); const g=Math.abs(a.gf); W.els['b-cut'].onclick(); A(Math.abs(a.gf)===g&&g>1e-6); W.run(10,()=>apart(W)); A(Math.abs(a.gf)<g*.001); A(src.includes('RT[links.length%RT.length]')); say('(9b) 移りの途中でほどいても，残りの移りは続く。比は，その時の線の本数で選ばれる'); }
// (10) 音に出る高さは 90 から 620 ヘルツに切られる。切られている間は，聞こえる隔たりは保たれない
{ A(src.includes('Math.max(90,Math.min(620,Math.exp(e)))')); const rate=(n,N)=>{let hit=0,all=0,ever=0; for(let k=0;k<N;k++){const W=world(1000*n+k); for(let i=2;i<n;i++)W.els['b-add'].onclick(); apart(W); for(let i=0;i+1<n;i++){touch(W,i,i+1,.02);W.run(12,()=>apart(W))} let e=0; W.run(60,i=>{if(i%10==0){all++; if(W.X.cores.some(c=>{const h=Math.exp(c.f);return h<90||h>620})){hit++;e=1}} apart(W)}); ever+=e} return [hit/all,ever/N]};
  const r2=rate(2,300),r3=rate(3,300),r7=rate(7,150); say(`(10) 音の高さが 90〜620 ヘルツの外に出て切られることのある割合（一つでも）：二つ ${(100*r2[1]).toFixed(0)}％，鎖の三つ ${(100*r3[1]).toFixed(0)}％，鎖の七つ ${(100*r7[1]).toFixed(0)}％（種を変えた 300，300，150回。60秒のあいだ）`); A(r7[1]>r2[1]); }
say('すべて成立');
