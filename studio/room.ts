import * as T from 'three';
import {smooth,Pose} from './library';
export function shop(canvas: HTMLCanvasElement){
  const renderer=new T.WebGLRenderer({canvas,antialias:true});
  renderer.setSize(canvas.width,canvas.height,false);
  const scene=new T.Scene();
  const camera=new T.PerspectiveCamera(2*Math.atan(400/860)*180/Math.PI,9/16,1,2200);
  const box=(x:number,y:number,z:number,w:number,h:number,d:number,color:number)=>{
    const mesh=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshStandardMaterial({color}));
    mesh.position.set(x,-y,z);
    scene.add(mesh);
    return mesh;
  };
  box(225,390,-290,900,1250,35,0x532f3f);
  const pane=box(0,336,-248,168,670,15,0x143658);
  pane.material.emissive.setHex(0x183055);
  for(const x of [-72,22,90]) box(x,336,-220,12,684,28,0x261a28);
  for(const y of [82,198,363,502]) box(0,y,-222,190,10,22,0x22192a);
  for(const x of [110,470]) box(x,333,-202,18,927,116,0x49232a);
  for(let row=0;row<5;row++){
    const y=20+row*155;
    box(305,y,-197,403,17,146,0x723d33);
    box(305,y-6,-122,403,3,5,0xbe7944);
    if(row===2)continue;
    for(let i=0;i<13;i++){
      const x=134+26*i,h=64+(i*27+row*41)%65;
      const c=[0x62323b,0x334252,0x834840,0x855438,0x493345][(row+i)%5];
      box(x,y-9-h/2,-187,23,h,90,c);
      for(const k of [14,h-13])box(x,y-9-k,-141,21,3,3,0xd39c55);
    }
  }
  for(const x of [347,395,443]){
    const ring=new T.Mesh(new T.TorusGeometry(11,3,8,28),new T.MeshStandardMaterial({color:0xd49248}));
    const y=x===395?208:222;
    ring.position.set(x,-y,-170);
    scene.add(ring);
    box(x,y+34,-170,6,45,6,0xb8844d);
    box(x+5,y+50,-170,12,6,6,0xb8844d);
    box(x+5,y+41,-170,12,4,6,0xb8844d);
  }
  // Clock case and pendulum behind the keys.
  box(213,247,-197,150,135,80,0x321e2a);
  for(const [r,color,z] of [[59,0xad7342,-147],[52,0xead19b,-144]]){
    const dial=new T.Mesh(new T.CircleGeometry(r,48),new T.MeshStandardMaterial({color}));
    dial.position.set(213,-247,z);
    scene.add(dial);
  }
  for(let j=0;j<12;j++){
    const theta=j*Math.PI/6;
    box(213+43*Math.sin(theta),247-43*Math.cos(theta),-140,4,9,2,0x42252c).rotation.z=-theta;
  }
  box(213,226,-136,4,43,2,0x351529);
  box(225,247,-135,25,4,2,0x351529);
  const warm=new T.PointLight(0xffb357,1,1000,2);
  warm.position.set(351,-142,35);
  const cyan=new T.PointLight(0x48ffdf,1,920,2);
  cyan.position.set(322,-562,90);
  scene.add(warm,cyan,new T.AmbientLight(0xbacbff,0.63));
  return {
    paint({frame,light,shot}:Pose){
      cyan.color.set('#'+shot.jar.glow);
      camera.position.set(225+12*Math.sin(frame/52),-400,860-35*smooth(0,176,frame));
      warm.intensity=156000*(1-light);
      cyan.intensity=36000*light;
      renderer.render(scene,camera);
    },
    dispose(){
      scene.traverse(obj=>{if(obj instanceof T.Mesh){obj.geometry.dispose();obj.material.dispose()}});
      renderer.dispose();
    }
  }
}

