// 写实背景：路径追踪（日光、天光、灯、两次反弹、云海），带降噪。借 rt.cpp 的加速结构
#include "rt.cpp"
struct Lamp{V p,c;float r;};
static struct{V sun,sc,zen,mid,hor,glow,fog;float srad,fogd,ctop,cden,star,cl,wat,gk,expo,amb;}Q;static vector<Lamp> LS;
static bool hitf(V o,V d,float tm,Hit&h){h.inst=-1;isect(o,d,tm,h,false);return h.inst>=0;}
static float lum(V a){return .3f*a.x+.59f*a.y+.11f*a.z;}
static V clampv(V c,float m){float q=max(c.x,max(c.y,c.z));return q>m?c*(m/q):c;}
static V skq(V d,bool disc=true){float e=d.y;float s=cl(dot(d,Q.sun)),h=dot(nrm(V{d.x,0,d.z}),nrm(V{Q.sun.x,0,Q.sun.z}));float w=ss(-.4f,1.f,h);
 V hz=mix(Q.hor,Q.glow,w*Q.gk);V r=mix(mix(hz,Q.mid,ss(-.01f,.24f,e)),Q.zen,ss(.14f,.75f,e));
 if(Q.cl>0&&e>0){float k=1/(e+.14f);float x=d.x*k+TM*.01f,y=d.z*k;float wx=fbm(x*.7f+3,y*.7f,3)*1.5f;float f=fbm(x*.8f+wx*.45f,y*1.1f+wx*.45f,7),g=fbm(x*.8f+wx*.45f-Q.sun.x*.12f,y*1.1f+wx*.45f-Q.sun.z*.12f,7);float m=ss(.46f,.66f,f)*ss(.015f,.12f,e)*Q.cl;V c=mix(mix(Q.mid,Q.hor,.6f)*.86f,mix(V{1.f,.98f,.95f},Q.glow,.35f)*(lum(Q.hor)*1.18f),ss(-.06f,.07f,f-g+.01f));r=mix(r,c,m*.8f);}
 if(Q.star>0&&e>0){V a=d*210.f;int i=floorf(a.x),j=floorf(a.y),k=floorf(a.z);float q=hsh(i*7+k*131,j*13+k);if(q>.9968f){V o=a-V{i+.5f,j+.5f,k+.5f};float g=expf(-dot(o,o)*(22+60*hsh(i,k)));r=r+V{.8f,.88f,1.f}*(Q.star*ss(.05f,.4f,e)*(q-.9968f)*330.f*g);}}
 r=r+Q.glow*(Q.gk*(.35f*powf(s,10)+.5f*powf(s,60)));if(disc&&s>1-Q.srad*Q.srad*.5f)r=r+Q.sc*1.2f;return r;}
struct Sf{V a,N,em;float gl,f0,tr;};
static float cell(float x,float z,float&e1,int&ci,int&cj){int i=floorf(x),j=floorf(z);float d1=9,d2=9;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++){float px=i+a+.15f+.7f*hsh(i+a+17,j+b),pz=j+b+.15f+.7f*hsh(j+b+91,i+a);float q=(px-x)*(px-x)+(pz-z)*(pz-z);if(q<d1){d2=d1;d1=q;ci=i+a;cj=j+b;}else if(q<d2)d2=q;}e1=sqrtf(d2)-sqrtf(d1);return sqrtf(d1);}
static Sf surf_(const Hit&H,V d,float px){const Inst&I=IN[H.inst];const Mesh&M=MS[I.m];const int*t=&M.t[3*H.tri];float w=1-H.u-H.v;Sf S;S.em={0,0,0};S.gl=0;S.f0=0;S.tr=0;
 V N=nrm(mv(I.M,M.n[t[0]]*w+M.n[t[1]]*H.u+M.n[t[2]]*H.v));float C[4];for(int k=0;k<4;k++)C[k]=M.c[4*t[0]+k]*w+M.c[4*t[1]+k]*H.u+M.c[4*t[2]+k]*H.v;V a=V{C[0],C[1],C[2]}*I.tint;
 V op=M.v[t[0]]*w+M.v[t[1]]*H.u+M.v[t[2]]*H.v,on=nrm(M.n[t[0]]*w+M.n[t[1]]*H.u+M.n[t[2]]*H.v);V P=mp(I.M,op);if(dot(N,d)>0)N=N*-1;
 float fp=H.t*px/max(.08f,fabsf(dot(N,d)));auto fd=[&](float l){return ss(.55f,.12f,fp/l);};int m=M.mat;
 auto bump3=[&](auto f,V p,float e,float k){float c=f(p);V g={f(p+V{e,0,0})-c,f(p+V{0,e,0})-c,f(p+V{0,0,e})-c};g=g*(k/e);g=g-N*dot(g,N);N=nrm(N-g);return c;};
 if(m==40){ // 晒白的土石地：沙土、细颗粒，几片磨圆的旧石板半埋着
  auto sl=[&](float x,float z,float&e,float&id){x+=.22f*(fbm(x*.9f,z*.9f,3)-.4f);z+=.22f*(fbm(x*.9f+9,z*.9f,3)-.4f);float rw=floorf(z/.92f);float u=x/1.35f+.5f*fmodf(fabsf(rw),2.f)+.31f*hsh((int)rw,5);float cl_=floorf(u);float fx=(u-cl_)*1.35f,fz=(z/.92f-rw)*.92f;e=min(min(fx,1.35f-fx),min(fz,.92f-fz));id=hsh((int)cl_+37,(int)rw+11);};
  float e0,id;sl(P.x,P.z,e0,id);float bury=fbm(P.x*.42f+4,P.z*.42f+9,4);float C0=C[3]<.5f?1.f:0.f;auto M_=[&](float x,float z,float e,float id){float b=fbm(x*.42f+4,z*.42f+9,4)+.16f*(id-.5f)+.10f*(fbm(x*3,z*3,3)-.45f);return ss(.52f-.34f*C0,.44f-.34f*C0+(C0>0?.30f:0.f),b)*ss(.012f,.05f,e);};
  float mk=M_(P.x,P.z,e0,id);(void)bury;
  auto B=[&](float x,float z){float e,i_;sl(x,z,e,i_);float k=M_(x,z,e,i_);float q=(x*.35f+z*.94f+.9f*fbm(x*.5f,z*.5f,3))/.21f;return .10f*fbm(x*1.1f,z*1.1f,5)*(1-k*.8f)+.030f*fbm(x*6.f,z*6.f,4)*fd(.15f)*(1-.6f*k)+.0055f*sinf(6.2832f*q)*ss(.36f,.62f,fbm(x*.28f+5,z*.28f,3))*fd(.10f)*(1-k)+.0045f*fbm(x*42.f,z*42.f,2)*fd(.022f)+k*(.034f*ss(.0f,.07f,e)+.02f*(i_-.5f));};
  float e=.02f,b=B(P.x,P.z);N=nrm(N+V{-(B(P.x+e,P.z)-b)/e,0,-(B(P.x,P.z+e)-b)/e}*.85f);float k=fbm(P.x*.9f,P.z*.9f,4),g=fbm(P.x*.25f+3,P.z*.25f+8,4);
  V sand=mix(V{.40f,.315f,.215f},V{.56f,.46f,.33f},k*.7f+g*.45f),stone=mix(V{.38f,.345f,.285f},V{.53f,.485f,.405f},id)*(.78f+.42f*fbm(P.x*2.3f,P.z*2.3f,5));V T_=I.tint*2.05f;a=mix(sand,stone,mk)*mix(V{1,1,1},T_,.35f);a=a*(1-.42f*ss(.07f,.012f,e0)*mk*(1-mk*.2f));
  a=a*(.82f+.34f*k);a=a*(1+(.40f*(fbm(P.x*55.f,P.z*55.f,2)-.45f))*fd(.03f));{float sp=ns(P.x*34.f,P.z*30.f);a=a*(1-.42f*ss(.84f,.92f,sp)*fd(.05f)*(1-.5f*mk));}a=mix(a,V{.20f,.23f,.085f},.45f*ss(.56f,.70f,fbm(P.x*.33f+11,P.z*.33f+4,4))*(1-mk*.5f));
 }else if(m==41){ // 砌的石头：棱角磨圆、风化、青苔
  float g=fbm(P.x*1.1f+P.z*.7f,P.y*1.4f+P.z*.4f,5);auto f=[&](V p){return n3(p*4.f)*.6f*fd(.25f)+n3(p*11.f)*.28f*fd(.09f)+n3(p*34.f)*.12f*fd(.03f);};float c=bump3(f,P,.010f,.022f);a=a*(.74f+.46f*g)*(.72f+.56f*c);a=a*(1+(.30f*(fbm((P.x+P.z)*46.f,P.y*46.f+P.z*20,2)-.45f))*fd(.03f));float st=fbm((P.x+P.z)*2.6f,P.y*.35f,4);a=a*(1-.35f*ss(.45f,.65f,st)*(1-fabsf(N.y)));a=mix(a,V{.17f,.20f,.075f},.40f*ss(.52f,.64f,fbm(P.x*.9f+5,P.z*.9f+P.y*.9f,4))*ss(-.2f,.7f,N.y+.25f));S.f0=.03f;S.gl=16;
 }else if(m==42){ // 木头：纹理沿最长的那边走
  BB b=M.b.box;V L_=b.hi-b.lo;int ax=C[3]<.5f?(int)(C[3]*10+.5f):(L_.x>L_.y?(L_.x>L_.z?0:2):(L_.y>L_.z?1:2));float u=ax==0?op.x:ax==1?op.y:op.z,v=ax==0?op.y*1.3f+op.z:ax==1?op.x+op.z*1.2f:op.x+op.y*1.3f;V sc={I.M[0],I.M[5],I.M[10]};(void)sc;float id=hsh(H.inst*7+3,11)*30;
  auto gr=[&](float u,float v){float q=v*7+id+.55f*fbm(u*.8f+id,v*3,3)*3;float r=fabsf(q-floorf(q)-.5f)*2;return .55f*r*fd(.10f)+.45f*fbm(u*2.2f+id,v*70,3)*fd(.03f)+.25f*(1-fd(.10f));};float c=gr(u,v),e=.004f;float dv=(gr(u,v+e)-c)/e;V T=ax==0?V{0,0,1}:V{1,0,0};if(ax==2)T={1,0,0};N=nrm(N-mv(I.M,T-on*dot(T,on))*(dv*.0011f*fd(.05f)));
  a=a*(.58f+.62f*c)*(.80f+.40f*fbm(u*.6f+id,v*2+5,3));S.f0=.04f;S.gl=45;
 }else if(m==43){float g=fbm(P.x*.8f+P.z*.6f,P.y*.8f,5),k=fbm(P.x*5+P.z*4,P.y*5,4);auto f=[&](V p){return n3(p*9.f)*.6f+n3(p*30.f)*.3f*fd(.04f);};bump3(f,P,.01f,.006f);a=a*(.80f+.32f*g)*(.90f+.2f*k);a=a*(1-.28f*ss(.8f,.0f,P.y)*ss(.3f,.6f,g+.2f)); // 灰泥墙
 }else if(m==44){ // 石峰：晒暖的大块岩壁，竖裂、横层，绿只长在顶上和台上
  float st=fbm((P.x+P.z*.6f)*.42f,P.y*.05f,5),g=fbm(P.x*.13f+P.z*.09f,P.y*.12f,5),k=fbm((P.x-P.z)*1.6f,P.y*.7f,4),ly=fbm(P.y*.55f+fbm(P.x*.08f,P.z*.08f,3)*3,(P.x+P.z)*.02f,4);a=mix(V{.200f,.170f,.140f},V{.430f,.365f,.285f},ss(.26f,.66f,st*.55f+k*.25f+ly*.28f));a=a*(.74f+.48f*g);a=mix(a,a*V{.80f,.70f,.62f},ss(.48f,.66f,ly)*.6f);
  float ve=ss(.34f,.60f,N.y+.22f*(fbm(P.x*.35f+3,P.y*.3f+P.z*.35f,4)-.42f)*2);float q=fbm(P.x*1.7f,P.z*1.7f+P.y*1.7f,4);V gn=mix(V{.075f,.115f,.035f},V{.21f,.245f,.085f},q);
  auto f=[&](V p){return fbm((p.x+p.z*.6f)*.42f,p.y*.05f,5)*2.0f+.8f*fbm((p.x-p.z)*1.6f,p.y*.9f,4)+.5f*fbm(p.y*1.1f+fbm(p.x*.1f,p.z*.1f,2)*3,(p.x+p.z)*.06f,3);};bump3(f,P,.10f,.62f);a=mix(a,gn,ve*.95f);
 }else if(m==45){ // 红岩：一层一层
  float b=fbm(P.y*2.2f+fbm(P.x*.22f,P.z*.22f,3)*2.2f,(P.x+P.z)*.05f,5),g=fbm((P.x+P.z*.7f)*.7f,P.y*1.2f,5),cr=fbm(P.x*2.3f+P.z*1.7f,P.y*5.f,5);auto f=[&](V p){return fbm(p.y*5.f+fbm(p.x*.4f,p.z*.4f,2)*2,(p.x+p.z)*.2f,4)*.9f+fbm(p.x*3+p.z*2,p.y*7,4)*.5f*fd(.2f);};bump3(f,P,.02f,.055f);a=a*(.50f+.72f*b)*(.68f+.55f*g)*(.76f+.45f*cr);a=mix(a,a*V{1.12f,.92f,.78f},ss(.4f,.6f,g));
 }else if(m==46){ // 红土地：沙、裂缝、碎石片
  float g=fbm(P.x*.35f+3,P.z*.35f+8,5),k=fbm(P.x*2.1f,P.z*2.1f,5);float e1;int i,j;float wx=P.x+.35f*fbm(P.x*1.2f,P.z*1.2f,3),wz=P.z+.35f*fbm(P.x*1.2f+9,P.z*1.2f,3);cell(wx*.62f,wz*.95f,e1,i,j);float rk=ss(.40f,.62f,g+.25f*(k-.45f));
  auto B=[&](float x,float z){float e;int a,b;float wx=x+.35f*fbm(x*1.2f,z*1.2f,3),wz=z+.35f*fbm(x*1.2f+9,z*1.2f,3);cell(wx*.62f,wz*.95f,e,a,b);return rk*(.045f*ss(0,.06f,e)+.05f*hsh(a,b))+.05f*fbm(x*2.1f,z*2.1f,5)+.012f*fbm(x*9,z*9,3)*fd(.1f)+.004f*fbm(x*40,z*40,2)*fd(.025f);};float e=.02f,b=B(P.x,P.z);N=nrm(N+V{-(B(P.x+e,P.z)-b)/e,0,-(B(P.x,P.z+e)-b)/e}*.75f);
  a=a*(.70f+.5f*k)*(.84f+.3f*hsh(i+5,j+3)*rk+.1f);a=mix(a,a*.30f,rk*ss(.05f,.008f,e1));a=a*(1+.35f*(fbm(P.x*48,P.z*48,2)-.45f)*fd(.03f));
 }else if(m==47){S.tr=.45f;a=a*(.62f+.75f*n3(P*2.3f));                                  // 叶子、松针
 }else if(m==48){float g=fbm((op.x*1.f+op.z)*16,op.y*3.2f,4);auto f=[&](V p){return fbm((p.x+p.z)*14,p.y*3.f,4);};bump3(f,P,.012f,.03f);a=a*(.45f+1.05f*g);  // 树皮
 }else if(m==50){S.f0=.05f;S.gl=160;                                                       // 瓷、漆
 }else if(m==51){S.em=a*(C[3]*40);a={.02f,.02f,.02f};                                      // 发光
 }else if(m==53){S.f0=.55f;S.gl=70;float c=n3(P*60);a=a*(.7f+.5f*c);                       // 铜
 }else if(m==54){ // 夜里的海
  float e=max(.05f,fp*.5f);float h0=wv(P.x,P.z,fp);N=nrm(V{-(wv(P.x+e,P.z,fp)-h0)/e,1.f,-(wv(P.x,P.z+e,fp)-h0)/e});a=V{.012f,.035f,.05f}+V{.03f,.06f,.07f}*ss(.05f,.30f,h0);S.f0=.025f;S.gl=-1;
 }else if(m==55){float g=fbm(P.x*2.3f,P.z*2.3f+P.y,4);a=a*(.6f+.7f*g)*(.75f+.5f*hsh(floorf(op.x*5.f),floorf(op.z*3.3f)));a=mix(a,V{.12f,.15f,.07f},.5f*ss(.52f,.7f,fbm(P.x*.8f+7,P.z*.8f,4)));S.f0=.045f;S.gl=40;  // 瓦
 }else if(m==56){float g=fbm(P.x*.4f,P.z*.4f,4),k=fbm(P.x*6,P.z*6,4);a=mix(V{.13f,.17f,.055f},V{.27f,.28f,.11f},ss(.3f,.65f,g))*(.55f+.95f*k);auto B=[&](float x,float z){return .05f*fbm(x*6,z*6,4)+.02f*fbm(x*30,z*30,2)*fd(.03f);};float e=.012f,b=B(P.x,P.z);N=nrm(N+V{-(B(P.x+e,P.z)-b)/e,0,-(B(P.x,P.z+e)-b)/e}*.7f);
 }else if(m==57){auto f=[&](V p){return n3(p*180.f)*.5f+n3(p*42.f);};bump3(f,P,.004f,.0016f*fd(.02f));a=a*(.88f+.22f*n3(P*8)); // 布
 }
 S.a=a;S.N=N;return S;}
static float cdn(V p){ // 云海的浓淡
 float h=(Q.ctop-p.y);if(h<-1.6f)return 0;float x=p.x+TM*.35f,z=p.z;float f=fbm(x*.045f+3,z*.045f,3)*4.2f+fbm(x*.17f,z*.17f+p.y*.2f,4)*2.0f-2.75f;return cl((h+f)*.55f)*Q.cden;}
struct Rn{unsigned s;float operator()(){s=s*747796405u+2891336453u;unsigned w=((s>>((s>>28)+4))^s)*277803737u;w=(w>>22)^w;return (w>>8)/16777216.f;}};
static bool occ(V p,V l,float t){Hit h;h.t=t;return isect(p,l,.002f,h,true);}
static V direct(V P,V N,V d,const Sf&S,Rn&r,bool prim){V c{0,0,0};V X=nrm(cross(fabsf(Q.sun.y)<.95f?V{0,1,0}:V{1,0,0},Q.sun)),Y=cross(Q.sun,X);float q=Q.srad*sqrtf(r()),f=6.2832f*r();V l=nrm(Q.sun+X*(q*cosf(f))+Y*(q*sinf(f)));float nl=dot(N,l);if(S.tr>0)nl=nl>0?nl:-nl*S.tr*1.6f;
 if(nl>0&&lum(Q.sc)>0&&!occ(P,l,1500)){c=c+Q.sc*nl;}
 for(auto&K:LS){V o{r()*2-1,r()*2-1,r()*2-1};V p=K.p+nrm(o)*(K.r*r());V w=p-P;float d2=dot(w,w),dd=sqrtf(d2);w=w*(1/dd);float n=dot(N,w);if(S.tr>0)n=n>0?n:-n*S.tr;if(n<=0)continue;float k=n/(d2+K.r*K.r*.5f);if(k*lum(K.c)<.002f)continue;if(!occ(P,w,dd-K.r*1.05f))c=c+K.c*k;}
 return c;}
static V spec(V P,V N,V d,const Sf&S){V c{0,0,0};if(S.f0<=0||S.gl<=0)return c;float F=S.f0+(1-S.f0)*powf(cl(1+dot(d,N)),5.f)*.6f;V h=nrm(Q.sun-d);if(lum(Q.sc)>0&&dot(N,Q.sun)>0&&!occ(P,Q.sun,1500))c=c+Q.sc*(powf(cl(dot(N,h)),S.gl)*F*(S.gl+8)*.04f);for(auto&K:LS){V w=K.p-P;float d2=dot(w,w);w=w*(1/sqrtf(d2));V g=nrm(w-d);if(dot(N,w)>0)c=c+K.c*(powf(cl(dot(N,g)),S.gl)*F*(S.gl+8)*.04f*cl(dot(N,w))/d2);}V r=d-N*(2*dot(d,N));Hit R;R.t=1e6f;R.inst=-1;if(S.gl>=40&&!hitf(P,r,.003f,R))c=c+skq(r,false)*(F*.6f);return c;}
// a=反照率*透过率, i=落在面上的光, s=其他(天、雾、高光、发光)
static void path(V o,V d,float px,Rn&r,V&A,V&Ii,V&Sc,V&Nn,float&dep){A={0,0,0};Ii={0,0,0};Sc={0,0,0};Nn={0,0,0};Hit H;H.t=1e6f;H.inst=-1;bool hit=hitf(o,d,.05f,H);dep=hit?H.t:1e6f;float T=1;
 if(Q.cden>0){ // 云海：一步步走进去
  float t0=0,t1=min(dep,420.f);if(d.y<-1e-4f)t0=max(0.f,(Q.ctop+1.7f-o.y)/d.y);else if(d.y>1e-4f&&o.y>Q.ctop+1.7f)t0=1e9f;if(t0<t1){int n=22;float e=pow((double)(t1+4)/(t0+4),1./n),a=t0,j=r();float cc=.0f;(void)cc;for(int i=0;i<n&&T>.015f;i++){float b=(a+4)*e-4,m=a+(b-a)*j;V p=o+d*m;float q=cdn(p);if(q>.002f){float s=1-expf(-q*(b-a)*.62f);float up=cl((p.y-Q.ctop+3.2f)/4.6f);float g=cl(cdn(p+Q.sun*1.6f)*.75f/Q.cden);V c=Q.fog*(.70f+.34f*up)+(Q.sc*.30f+Q.glow*.10f)*((1-g)*(.35f+.65f*up));float fz=1-expf(-m*Q.fogd*.7f);c=mix(c,skq(nrm(V{d.x,.012f,d.z}),false),fz);Sc=Sc+c*(T*s);T*=1-s;}a=b;}}}
 float fz=hit?1-expf(-powf(H.t*Q.fogd,1.25f)):0;
 if(!hit){Sc=Sc+skq(d)*T;return;}
 V hz=mix(Q.fog,skq(nrm(V{d.x,max(.02f,d.y*.6f),d.z}),false),.55f);Sc=Sc+hz*(T*fz);T*=1-fz;Sf S=surf_(H,d,px);Nn=S.N;V P=o+d*H.t;P=P+S.N*(.004f+H.t*.0004f);if(S.gl<0){ // 水
  V R=d-S.N*(2*dot(d,S.N));R.y=fabsf(R.y)+.01f;R=nrm(R);float F=S.f0+(1-S.f0)*powf(cl(1+dot(d,S.N)),5.f);Hit h;h.t=1e6f;h.inst=-1;V c=hitf(P,R,.02f,h)?V{.02f,.025f,.03f}:skq(R,false);for(auto&K:LS){V w=K.p-P;float d2=dot(w,w);w=nrm(w);c=c+K.c*(powf(cl(dot(R,w)),90.f)*1.6f/(1+d2*.05f));}Sc=Sc+(S.a*lum(Q.hor)*2.f+c*F)*T;return;}
 A=S.a*T;Sc=Sc+(S.em+clampv(spec(P,S.N,d,S),2.f))*T;Ii=direct(P,S.N,d,S,r,true);V th{1,1,1};V p=P,n=S.N;float tr=S.tr;
 for(int b=0;b<3;b++){V X=nrm(cross(fabsf(n.y)<.9f?V{0,1,0}:V{1,0,0},n)),Y=cross(n,X);float u=r(),f=6.2832f*r(),q=sqrtf(u);V l=nrm(X*(q*cosf(f))+Y*(q*sinf(f))+n*sqrtf(1-u));if(tr>0&&r()<tr*.6f)l=l*-1;Hit h;h.t=1e6f;h.inst=-1;if(!hitf(p,l,.002f,h)){Ii=Ii+th*skq(l,false)*Q.amb;break;}
  if(l.y<0&&Q.cden>0){float tc=(Q.ctop-p.y)/l.y;if(tc>0&&tc<h.t){Ii=Ii+th*(Q.fog*.8f);break;}}
  Sf s=surf_(h,l,.02f);V hp=p+l*h.t+s.N*(.004f+h.t*.0004f);if(s.gl<0){Ii=Ii+th*(Q.hor*.2f);break;}th=th*s.a;if(b<1||lum(s.em)<1.f)Ii=Ii+(th*direct(hp,s.N,l,s,r,false));V em=s.em;Ii=Ii+clampv(th*V{1/max(.02f,s.a.x),1/max(.02f,s.a.y),1/max(.02f,s.a.z)}*em,3.f)*(LS.size()?.25f:1.f);p=hp;n=s.N;tr=s.tr;if(b){float k=max(th.x,max(th.y,th.z));if(k<.05f)break;}}
 Ii=clampv(Ii,14.f);}
extern "C"{
void pt_env(const float*e,int nl,const float*l){V*v=(V*)e;Q.sun=nrm(v[0]);Q.sc=v[1];Q.zen=v[2];Q.mid=v[3];Q.hor=v[4];Q.glow=v[5];Q.fog=v[6];const float*f=e+21;Q.srad=f[0];Q.fogd=f[1];Q.ctop=f[2];Q.cden=f[3];Q.star=f[4];Q.cl=f[5];Q.wat=f[6];Q.gk=f[7];Q.expo=f[8];Q.amb=f[9];L=Q.sun;LS.clear();for(int i=0;i<nl;i++,l+=7)LS.push_back({{l[0],l[1],l[2]},{l[3],l[4],l[5]},l[6]});}
void pt_render(int W,int H,const float*cam,float f,float time,int spp,int its,float*out,float*iz){TM=time;V o={cam[0],cam[1],cam[2]};float ya=cam[3],pi=cam[4];V F={sinf(ya)*cosf(pi),sinf(pi),cosf(ya)*cosf(pi)},R={cosf(ya),0,-sinf(ya)},U=cross(F,R);int n=W*H;vector<V> A(n),I(n),S(n),N(n);vector<float> Z(n),Va(n);
#pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int q=y*W+x;V a{0,0,0},i=a,s=a,nn=a;float zz=0,l1=0,l2=0;Rn r{(unsigned)(q*2654435761u)^0x9e3779b9u};r();for(int k=0;k<spp;k++){float jx=(k+r())/spp,jy=k*.754877f+.5f;jy-=floorf(jy);jx=k*.5698403f+.3f;jx-=floorf(jx);V d=nrm(F*f+R*(x+jx-W*.5f)+U*(H*.5f-y-jy));V a1,i1,s1,n1;float dp;path(o,d,1.f/f,r,a1,i1,s1,n1,dp);float w=max(.02f,lum(a1));a=a+a1;i=i+i1;s=s+s1;nn=nn+n1;zz+=1/(dp*dot(d,F));float L_=lum(i1);l1+=L_;l2+=L_*L_;(void)w;}
  float k=1.f/spp;A[q]=a*k;I[q]=i*k;S[q]=s*k;N[q]=nn*k;Z[q]=zz*k;float m=l1*k;Va[q]=max(0.f,l2*k-m*m)*k;}
 vector<V> J(n);vector<float> Vb(n);const float hk[3]={.375f,.25f,.0625f};
 for(int it=0;it<its;it++){int st=1<<it;
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){int q=y*W+x;float zq=Z[q];if(zq<1e-5f){J[q]=I[q];Vb[q]=Va[q];continue;}V c{0,0,0};float ws=0,vs=0,lq=lum(I[q]);float vv=0,wv_=0;for(int b=-1;b<2;b++)for(int a=-1;a<2;a++){int X=min(W-1,max(0,x+a)),Y=min(H-1,max(0,y+b));vv+=Va[Y*W+X];wv_++;}float sl=3.2f*sqrtf(vv/wv_)+.012f+.02f*lq;
   for(int b=-2;b<3;b++)for(int a=-2;a<3;a++){int X=x+a*st,Y=y+b*st;if(X<0||Y<0||X>=W||Y>=H)continue;int p=Y*W+X;float zp=Z[p];if(zp<1e-5f)continue;float dz=fabsf(zp-zq)/(zq*(.004f*st*(1+.6f*zq*0)+.012f)+1e-9f)*.35f;float nd=max(0.f,dot(N[q],N[p]));nd*=nd;nd*=nd;nd*=nd;nd*=nd;float w=hk[abs(a)]*hk[abs(b)]*expf(-dz-fabsf(lum(I[p])-lq)/sl)*nd;if(p==q)w=hk[0]*hk[0];c=c+I[p]*w;ws+=w;vs+=Va[p]*w*w;}
   J[q]=c*(1/ws);Vb[q]=vs/(ws*ws);}
  I.swap(J);Va.swap(Vb);}
#pragma omp parallel for
 for(int q=0;q<n;q++){V c=(A[q]*I[q]+S[q])*Q.expo;((V*)out)[q]=c;iz[q]=Z[q]<1.5e-6f?0:Z[q];}}
}
