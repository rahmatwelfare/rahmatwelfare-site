const t=require('topojson-client'),w=require('./node_modules/world-atlas/countries-50m.json'),d3=require('d3-geo');
const rough=require('roughjs/bundled/rough.cjs.js');
const f=t.feature(w,w.objects.countries).features.find(x=>x.properties.name==='Pakistan');
const W=520,H=520;const proj=d3.geoMercator().fitExtent([[24,20],[W-24,H-20]],f);
function dp(pts,eps){if(pts.length<3)return pts;let dmax=0,idx=0;const [a,b]=[pts[0],pts[pts.length-1]];
 for(let i=1;i<pts.length-1;i++){const p=pts[i];const num=Math.abs((b[1]-a[1])*p[0]-(b[0]-a[0])*p[1]+b[0]*a[1]-b[1]*a[0]);const den=Math.hypot(b[1]-a[1],b[0]-a[0])||1;const d=num/den;if(d>dmax){dmax=d;idx=i}}
 if(dmax>eps){const l=dp(pts.slice(0,idx+1),eps),r=dp(pts.slice(idx),eps);return l.slice(0,-1).concat(r)}return [a,b]}
const polys=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;
let d='';for(const poly of polys){const ring=poly[0].map(c=>proj(c));const h=Math.floor(ring.length/2);const s=dp(ring.slice(0,h+1),1.1).slice(0,-1).concat(dp(ring.slice(h),1.1));if(s.length<4)continue;
 // smooth with catmull-rom -> bezier
 d+='M'+s[0].map(v=>v.toFixed(1)).join(',');for(let i=0;i<s.length-1;i++){const p0=s[i-1]||s[i],p1=s[i],p2=s[i+1],p3=s[i+2]||p2;
  const c1=[p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],c2=[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6];
  d+='C'+[c1,c2,p2].map(q=>q.map(v=>v.toFixed(1)).join(',')).join(' ')}d+='Z';}
const g=rough.generator();
const R=x=>x.replace(/-?\d+\.\d+/g,m=>(+m).toFixed(1));
const P=o=>g.toPaths(o).map(p=>R(p.d));
const outline=g.path(d,{roughness:0.3,bowing:0.2,strokeWidth:2,seed:11,disableMultiStroke:true});
const fill=g.path(d,{roughness:0.4,stroke:'none',fill:'#000',fillStyle:'hachure',hachureGap:10,disableMultiStrokeFill:true,hachureAngle:-38,fillWeight:1,seed:5});
const cities={faisalabad:[73.079,31.418],lahore:[74.3587,31.5204],islamabad:[73.0479,33.6844],karachi:[67.0099,24.8607]};
const pt={};for(const k in cities){const [x,y]=proj(cities[k]);pt[k]=[+x.toFixed(1),+y.toFixed(1)]}
const ring=g.ellipse(pt.faisalabad[0],pt.faisalabad[1],34,30,{roughness:1.4,strokeWidth:2,seed:3});
const out={W,H,outline:P(outline),fill:P(fill).filter(x=>x),ring:P(ring),pt};
require('fs').writeFileSync('map.json',JSON.stringify(out));
console.log(pt,out.outline.map(x=>x.length),out.fill.map(x=>x.length));
