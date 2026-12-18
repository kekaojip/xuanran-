// 软件三维光栅：透视贴图 + 阴影图 + 雾。gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
#include <stdint.h>
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
typedef struct{int w,h,n,op,tr;uint8_t*m[14];int mw[14],mh[14];}Tex;
typedef struct{float p[3],u,v,a,d;}Vt;           // 世界坐标、贴图坐标、环境光、日光
typedef struct{Vt v[3];int tex,fl;float op,key;}Tri; // fl:1投影 2接影 4不吃雾 8立牌接影(偏移大) 16只投影不画
static Tex T[1200];static int nT;
static void mk(Tex*t,uint8_t*bgra,int w,int h);
int r3_tex(uint8_t*b,int w,int h){mk(&T[nT],b,w,h);return nT++;}
void r3_set(int i,uint8_t*b,int w,int h){for(int k=0;k<T[i].n;k++)free(T[i].m[k]);mk(&T[i],b,w,h);}
static void mk(Tex*t,uint8_t*bgra,int w,int h){t->n=0;t->op=0;t->tr=0;for(long i=0;i<(long)w*h;i+=3){if(bgra[4*i+3]>=251)t->op=1;else if(bgra[4*i+3]>1)t->tr=1;else t->tr|=2;}uint8_t*s=malloc((long)w*h*4);memcpy(s,bgra,(long)w*h*4);while(1){t->m[t->n]=s;t->mw[t->n]=w;t->mh[t->n]=h;t->n++;if((w<2&&h<2)||t->n>=13||w<2||h<2)break;int W=w/2,H=h/2;uint8_t*d=malloc((long)W*H*4);for(int y=0;y<H;y++)for(int x=0;x<W;x++)for(int k=0;k<4;k++)d[4*(y*(long)W+x)+k]=(s[4*(2*y*(long)w+2*x)+k]+s[4*(2*y*(long)w+2*x+1)+k]+s[4*((2*y+1)*(long)w+2*x)+k]+s[4*((2*y+1)*(long)w+2*x+1)+k]+2)>>2;s=d;w=W;h=H;}}
static inline void samp(const Tex*t,float u,float v,float lod,float*o){ if(lod<0)lod=0;int l=(int)lod;float f=(lod-l-.3f)*2.5f;f=f<0?0:f;if(f>=1){l++;f=0;}if(l>=t->n-1){l=t->n-1;f=0;}float c[2][4];for(int j=0;j<2;j++){int L=l+j;if(j&&f<=0.f){memcpy(c[1],c[0],16);break;}if(L>=t->n)L=t->n-1;int w=t->mw[L],h=t->mh[L];float x=u*w-.5f,y=v*h-.5f;int X=(int)floorf(x),Y=(int)floorf(y);float fx=x-X,fy=y-Y;int X1=X+1,Y1=Y+1;X=X<0?0:X>=w?w-1:X;X1=X1<0?0:X1>=w?w-1:X1;Y=Y<0?0:Y>=h?h-1:Y;Y1=Y1<0?0:Y1>=h?h-1:Y1;const uint8_t*m=t->m[L],*a=m+4*(Y*(long)w+X),*b=m+4*(Y*(long)w+X1),*d=m+4*(Y1*(long)w+X),*e=m+4*(Y1*(long)w+X1);for(int k=0;k<4;k++)c[j][k]=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(d[k]*(1-fx)+e[k]*fx)*fy;}for(int k=0;k<4;k++)o[k]=c[0][k]+(c[1][k]-c[0][k])*f;}
#define SM 2560
static float*sh,*shs; static float SX[3],SY[3],SZ[3],SO[3],SS;
static void sproj(const float*p,float*o){float q[3]={p[0]-SO[0],p[1]-SO[1],p[2]-SO[2]};o[0]=(q[0]*SX[0]+q[1]*SX[1]+q[2]*SX[2])*SS+SM/2;o[1]=(q[0]*SY[0]+q[1]*SY[1]+q[2]*SY[2])*SS+SM/2;o[2]=q[0]*SZ[0]+q[1]*SZ[1]+q[2]*SZ[2];}
static void shadow(const Tri*tr,int n,float*sh){for(int i=0;i<n;i++){const Tri*q=&tr[i];if(!(q->fl&1))continue;float P[3][3];for(int j=0;j<3;j++)sproj(q->v[j].p,P[j]);float A=(P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[1][1]-P[0][1])*(P[2][0]-P[0][0]);if(fabsf(A)<1e-6f)continue;float iA=1/A;int x0=fmaxf(0,floorf(fminf(P[0][0],fminf(P[1][0],P[2][0])))),x1=fminf(SM-1,ceilf(fmaxf(P[0][0],fmaxf(P[1][0],P[2][0])))),y0=fmaxf(0,floorf(fminf(P[0][1],fminf(P[1][1],P[2][1])))),y1=fminf(SM-1,ceilf(fmaxf(P[0][1],fmaxf(P[1][1],P[2][1]))));const Tex*t=&T[q->tex];
 float lod=.5f*log2f(fmaxf(1e-6f,fabsf((q->v[1].u-q->v[0].u)*(q->v[2].v-q->v[0].v)-(q->v[1].v-q->v[0].v)*(q->v[2].u-q->v[0].u))*t->mw[0]*t->mh[0]/fabsf(A)));
 for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float b1=((x-P[0][0])*(P[2][1]-P[0][1])-(y-P[0][1])*(P[2][0]-P[0][0]))*iA,b2=((P[1][0]-P[0][0])*(y-P[0][1])-(P[1][1]-P[0][1])*(x-P[0][0]))*iA,b0=1-b1-b2;if(b0<0||b1<0||b2<0)continue;float z=b0*P[0][2]+b1*P[1][2]+b2*P[2][2];float*S=&sh[y*(long)SM+x];if(z<=*S)continue;float c[4];samp(t,b0*q->v[0].u+b1*q->v[1].u+b2*q->v[2].u,b0*q->v[0].v+b1*q->v[1].v+b2*q->v[2].v,lod,c);if(c[3]*q->op>110)*S=z;}}}
static const float PS[12][2]={{-.33f,-.4f},{.84f,-.07f},{-.7f,.46f},{.2f,.18f},{.52f,.76f},{-.94f,-.09f},{.34f,-.8f},{-.26f,.93f},{.03f,-.2f},{-.6f,-.75f},{.75f,.4f},{-.2f,.4f}};
static float lit(const float*p,float bias,float rad){float q[3];sproj(p,q);float s=0;for(int i=0;i<12;i++){if(i==4&&(s==0||s==4))return s/4;int x=(int)(q[0]+PS[i][0]*rad),y=(int)(q[1]+PS[i][1]*rad);if(x<0||y<0||x>=SM||y>=SM){s+=1;continue;}s+=sh[y*(long)SM+x]<=q[2]+bias;}return s/12;}
static float EV[6]={1,1,1,.8f,.95f,1.1f};static float LP[12][7];static int NL;
void r3_env(const float*e,const float*l,int n){memcpy(EV,e,24);NL=n>12?12:n;memcpy(LP,l,NL*28);}
typedef struct{float x,y,iz,u,v,a,d,p[3];}Sv;
typedef struct{const Tri*tr;const int*ord;int n,nop;int W,H;float*col;float*zb;const float*cam;const float*fog;int id,nt;}Job;
// cam: x y z cosY sinY cosP sinP f cx cy rollc rolls ；fog: b g r near far max
static void ras(Job*J,const Tri*t,const Sv*s,int pass){int W=J->W;float A=(s[1].x-s[0].x)*(s[2].y-s[0].y)-(s[1].y-s[0].y)*(s[2].x-s[0].x);if(fabsf(A)<1e-4f)return;float iA=1/A;int x0=fmaxf(0,floorf(fminf(s[0].x,fminf(s[1].x,s[2].x)))),x1=fminf(W-1,ceilf(fmaxf(s[0].x,fmaxf(s[1].x,s[2].x)))),y0=fmaxf(0,floorf(fminf(s[0].y,fminf(s[1].y,s[2].y)))),y1=fminf(J->H-1,ceilf(fmaxf(s[0].y,fmaxf(s[1].y,s[2].y))));if(x0>x1||y0>y1)return;const Tex*tx=&T[t->tex];
 float a1x=(s[2].y-s[0].y)*iA,a1y=-(s[2].x-s[0].x)*iA,a2x=-(s[1].y-s[0].y)*iA,a2y=(s[1].x-s[0].x)*iA;
 #define AT(F,b1,b2) (s[0].F*(1-b1-b2)+s[1].F*b1+s[2].F*b2)
 float duz=s[0].u*(-a1x-a2x)+s[1].u*a1x+s[2].u*a2x,dvz=s[0].v*(-a1x-a2x)+s[1].v*a1x+s[2].v*a2x,dzz=s[0].iz*(-a1x-a2x)+s[1].iz*a1x+s[2].iz*a2x;float duy=s[0].u*(-a1y-a2y)+s[1].u*a1y+s[2].u*a2y,dvy=s[0].v*(-a1y-a2y)+s[1].v*a1y+s[2].v*a2y,dzy=s[0].iz*(-a1y-a2y)+s[1].iz*a1y+s[2].iz*a2y;
 for(int y=y0;y<=y1;y++){if(((y>>4)%J->nt)!=J->id)continue;float b1=(x0+.5f-s[0].x)*a1x+(y+.5f-s[0].y)*a1y,b2=(x0+.5f-s[0].x)*a2x+(y+.5f-s[0].y)*a2y;for(int x=x0;x<=x1;x++,b1+=a1x,b2+=a2x){if(b1<0||b2<0||b1+b2>1)continue;float iz=AT(iz,b1,b2);float*Z=&J->zb[y*(long)W+x];if(iz<*Z*(pass?.99995f:1.f))continue;float z=1/iz,u=AT(u,b1,b2)*z,v=AT(v,b1,b2)*z;
  float ux=(duz-u*dzz)*z*tx->mw[0],vx=(dvz-v*dzz)*z*tx->mh[0],uy=(duy-u*dzy)*z*tx->mw[0],vy=(dvy-v*dzy)*z*tx->mh[0];float ra=ux*ux+vx*vx,rb=uy*uy+vy*vy,mx=ra>rb?ra:rb,mn=ra>rb?rb:ra;float c[4];if(tx->tr&2){float q=.5f*log2f(fmaxf(mx,1e-6f));int L=q<1?1:(int)q+2;if(L<tx->n){int tw=tx->mw[L],th=tx->mh[L],X=(int)(u*tw),Y=(int)(v*th);X=X<0?0:X>=tw?tw-1:X;Y=Y<0?0:Y>=th?th-1:Y;const uint8_t*e=tx->m[L]+4*(Y*(long)tw+X);if(!e[3]){int X2=X+(u*tw-X>.5f?1:-1),Y2=Y+(v*th-Y>.5f?1:-1);X2=X2<0?0:X2>=tw?tw-1:X2;Y2=Y2<0?0:Y2>=th?th-1:Y2;if(!tx->m[L][4*(Y*(long)tw+X2)+3]&&!tx->m[L][4*(Y2*(long)tw+X)+3]&&!tx->m[L][4*(Y2*(long)tw+X2)+3])continue;}}}
  if(mx>mn*5&&mx>1.5f){float k=sqrtf(mx/fmaxf(mn,1));int N=k>5?5:(int)(k+.5f);if(N<2)N=2;float lod=.5f*log2f(fmaxf(mx/(N*N),mn));float gx=(ra>rb?ux:uy)/tx->mw[0],gy=(ra>rb?vx:vy)/tx->mh[0];c[0]=c[1]=c[2]=c[3]=0;for(int i=0;i<N;i++){float e[4],w=(i+.5f)/N-.5f;samp(tx,u+gx*w,v+gy*w,lod,e);for(int q=0;q<4;q++)c[q]+=e[q]/N;}}else samp(tx,u,v,.5f*log2f(fmaxf(mx,1e-6f))-.25f,c);
  if(t->fl&64){float e[4];samp(tx,u,v,.5f*log2f(fmaxf(mx,1e-6f))+(tx->mw[0]>256?4.2f:1.f),e);c[3]=e[3];}float al=c[3]/255*t->op;if(t->fl&64){float q0=1-al;float*q=&J->col[3*(y*(long)W+x)];q[0]*=1-al*.82f;q[1]*=q0;q[2]*=q0;continue;}if(pass==0){if(al<.985f)continue;}else if(al<.006f||al>=.985f)continue;
  float L=1,Lw=0;float a=AT(a,b1,b2)*z,d=AT(d,b1,b2)*z;if(d>.001f){float s1=1;if(t->fl&10){float p[3];for(int k=0;k<3;k++)p[k]=AT(p[k],b1,b2)*z;s1=lit(p,((t->fl&8)?.5f:.125f),(t->fl&8)?9:4.f);}Lw=d*s1;}L=a;
  float fo=0;if(!(t->fl&4)){fo=(z-J->fog[3])/(J->fog[4]-J->fog[3]);fo=fo<0?0:fo>J->fog[5]?J->fog[5]:fo;}
  float o[3],lg[3]={0,0,0};if(NL&&!(t->fl&4)){float p[3];for(int k=0;k<3;k++)p[k]=AT(p[k],b1,b2)*z;for(int i=0;i<NL;i++){float dx=p[0]-LP[i][0],dy=p[1]-LP[i][1],dz=p[2]-LP[i][2],q=1-(dx*dx+dy*dy+dz*dz)/(LP[i][6]*LP[i][6]);if(q>0){q*=q;for(int k=0;k<3;k++)lg[k]+=LP[i][3+k]*q;}}}
  if(lg[2]+lg[1]+lg[0]>0){float bm=0,lm=0;for(int k=0;k<3;k++){float b=L*EV[k]+Lw*EV[3+k];bm=b>bm?b:bm;lm=lg[k]>lm?lg[k]:lm;}float room=((t->fl&2)?1.75f:1.12f)-bm;room=room<.04f?.04f:room;float s=room/(room*room+lm*lm>0?sqrtf(room*room+lm*lm):1);for(int k=0;k<3;k++)lg[k]*=s;} // 灯再亮也不把脸照爆
  if(t->fl&32){for(int k=0;k<3;k++)o[k]=c[k]*L;}else for(int k=0;k<3;k++)o[k]=c[k]*(L*EV[k]+Lw*EV[3+k]+lg[k]);for(int k=0;k<3;k++)o[k]=(o[k]*(1-fo)+J->fog[k]*al/ (t->op>0?t->op:1)*fo)*t->op;
  float*q=&J->col[3*(y*(long)W+x)];if(pass==0){q[0]=o[0];q[1]=o[1];q[2]=o[2];*Z=iz;}else{for(int k=0;k<3;k++)q[k]=q[k]*(1-al)+o[k];}}}}
static void*work(void*v){Job*J=v;const float*c=J->cam;for(int pass=0;pass<2;pass++)for(int oi=0;oi<J->n;oi++){const Tri*t=&J->tr[J->ord[pass?oi:J->n-1-oi]];if(t->fl&16)continue;if((t->fl&64)&&!pass)continue;if(!(t->fl&64)&&(pass?(!T[t->tex].tr&&t->op>.985f):(!T[t->tex].op||t->op<.985f)))continue;Sv s[4];int m=0;float V[3][3];int in[3];for(int j=0;j<3;j++){float x=t->v[j].p[0]-c[0],y=t->v[j].p[1]-c[1],z=t->v[j].p[2]-c[2];float x1=x*c[3]-z*c[4],z1=x*c[4]+z*c[3];V[j][0]=x1;V[j][1]=y*c[5]-z1*c[6];V[j][2]=y*c[6]+z1*c[5];in[j]=V[j][2]>.12f;}
  for(int j=0;j<3;j++){int k=(j+1)%3;for(int e=0;e<2;e++){float f;if(e==0){if(!in[j])continue;f=0;}else{if(in[j]==in[k])continue;f=(.12f-V[j][2])/(V[k][2]-V[j][2]);}float w[3];for(int q=0;q<3;q++)w[q]=V[j][q]+(V[k][q]-V[j][q])*f;const Vt*A=&t->v[j],*B=&t->v[k];float iz=1/w[2];Sv*S=&s[m++];S->x=c[8]+c[7]*w[0]*iz;S->y=c[9]-c[7]*w[1]*iz;S->iz=iz;
    #define L(F) ((A->F+(B->F-A->F)*f)*iz)
    S->u=L(u);S->v=L(v);S->a=L(a);S->d=L(d);for(int q=0;q<3;q++)S->p[q]=L(p[q]);}}
  if(m>=3)ras(J,t,s,pass);if(m==4){Sv r[3]={s[0],s[2],s[3]};ras(J,t,r,pass);}}return 0;}
static const Tri*gT;static const float*gk;static int cmp(const void*a,const void*b){float x=gk[*(int*)a],y=gk[*(int*)b];return x>y?-1:x<y?1:*(int*)a-*(int*)b;}
void r3_draw(const Tri*tr,int n,const float*cam,const float*sun,const float*so,float span,const float*fog,float*col,float*zb,int W,int H,int nt,int redo,int ns){
 if(!sh)sh=malloc((long)SM*SM*4);if(!shs)shs=malloc((long)SM*SM*4);if(redo==1){float l=sqrtf(sun[0]*sun[0]+sun[1]*sun[1]+sun[2]*sun[2]);for(int k=0;k<3;k++)SZ[k]=sun[k]/l;float lx=sqrtf(SZ[0]*SZ[0]+SZ[2]*SZ[2]);SX[0]=SZ[2]/lx;SX[1]=0;SX[2]=-SZ[0]/lx;SY[0]=SZ[1]*SX[2]-SZ[2]*SX[1];SY[1]=SZ[2]*SX[0]-SZ[0]*SX[2];SY[2]=SZ[0]*SX[1]-SZ[1]*SX[0];memcpy(SO,so,12);SS=SM/span;for(long i=0;i<(long)SM*SM;i++)shs[i]=-1e9f;shadow(tr,ns,shs);}if(redo!=2){memcpy(sh,shs,(long)SM*SM*4);shadow(tr+ns,n-ns,sh);}
 float*k=malloc((size_t)n*4);int*ord=malloc((size_t)n*4);for(int i=0;i<n;i++){float s=0;for(int j=0;j<3;j++){float x=tr[i].v[j].p[0]-cam[0],z=tr[i].v[j].p[2]-cam[2];s+=x*cam[4]+z*cam[3];}k[i]=s/3+tr[i].key;ord[i]=i;}gk=k;qsort(ord,n,4,cmp);
 pthread_t th[8];Job J[8];for(int i=0;i<nt;i++){J[i]=(Job){tr,ord,n,0,W,H,col,zb,cam,fog,i,nt};pthread_create(&th[i],0,work,&J[i]);}for(int i=0;i<nt;i++)pthread_join(th[i],0);free(k);free(ord);}

// 后期：缩小、景深、泛光、调色、暗角、纸纹 → BGR8
static void box1(float*a,int W,int H,int r){float*t=malloc((size_t)W*H*12);for(int p=0;p<2;p++){for(int y=0;y<H;y++)for(int k=0;k<3;k++){float s=0;for(int i=-r;i<=r;i++)s+=a[3*(y*W+(i<0?0:i>=W?W-1:i))+k];for(int x=0;x<W;x++){t[3*(y*W+x)+k]=s/(2*r+1);int o=x-r,n=x+r+1;s+=a[3*(y*W+(n>=W?W-1:n))+k]-a[3*(y*W+(o<0?0:o))+k];}}for(int x=0;x<W;x++)for(int k=0;k<3;k++){float s=0;for(int i=-r;i<=r;i++)s+=t[3*((i<0?0:i>=H?H-1:i)*W+x)+k];for(int y=0;y<H;y++){a[3*(y*W+x)+k]=s/(2*r+1);int o=y-r,n=y+r+1;s+=t[3*((n>=H?H-1:n)*W+x)+k]-t[3*((o<0?0:o)*W+x)+k];}}}free(t);}
typedef struct{const float*col,*zb;int W,H,ow,oh;float foc,dof;float*im,*c,*bl,*gl;const uint8_t*gr,*vg;const float*G;uint8_t*out;int id,nt,st;}PJ;
static void*pw(void*v){PJ*J=v;int ow=J->ow,oh=J->oh;float sx=(float)J->W/ow,sy=(float)J->H/oh;int y0=oh*(long)J->id/J->nt,y1=oh*(long)(J->id+1)/J->nt;const float*G=J->G;
 if(J->st==0){for(int y=y0;y<y1;y++){float a=y*sy,b=(y+1)*sy;for(int x=0;x<ow;x++){float c=x*sx,d=(x+1)*sx,s[3]={0,0,0},w=0,iz=0;for(int Y=(int)a;Y<b&&Y<J->H;Y++){float wy=fminf(b,Y+1)-fmaxf(a,Y);for(int X=(int)c;X<d&&X<J->W;X++){float q=wy*(fminf(d,X+1)-fmaxf(c,X));const float*p=J->col+3*(Y*(long)J->W+X);for(int k=0;k<3;k++)s[k]+=p[k]*q;iz+=J->zb[Y*(long)J->W+X]*q;w+=q;}}float*o=J->im+3*(y*(long)ow+x);for(int k=0;k<3;k++)o[k]=s[k]/w;iz/=w;float e=fabsf(iz*J->foc-1)*1.1f-.38f;e=iz<1e-5f?.5f:e<0?0:e>1?1:e;J->c[y*(long)ow+x]=e*J->dof;}}}
 else for(int y=y0;y<y1;y++)for(int x=0;x<ow;x++){long i=y*(long)ow+x;float c=J->c[i],*a=J->im+3*i;float fx=(x+.5f)/2-.5f,fy=(y+.5f)/2-.5f;int hw=ow/2,hh=oh/2,X=fx<0?0:(int)fx,Y=fy<0?0:(int)fy,X1=X+1<hw?X+1:hw-1,Y1=Y+1<hh?Y+1:hh-1;fx-=X;fy-=Y;if(fx<0)fx=0;if(fy<0)fy=0;int qw=ow/8,qh=oh/8;float gx=(x+.5f)/8-.5f,gy=(y+.5f)/8-.5f;int U=gx<0?0:(int)gx,V=gy<0?0:(int)gy,U1=U+1<qw?U+1:qw-1,V1=V+1<qh?V+1:qh-1;gx-=U;gy-=V;if(gx<0)gx=0;if(gy<0)gy=0;float o[3];for(int k=0;k<3;k++){float b=c>.01f?(J->bl[3*(Y*hw+X)+k]*(1-fx)+J->bl[3*(Y*hw+X1)+k]*fx)*(1-fy)+(J->bl[3*(Y1*hw+X)+k]*(1-fx)+J->bl[3*(Y1*hw+X1)+k]*fx)*fy:0;float g=(J->gl[3*(V*qw+U)+k]*(1-gx)+J->gl[3*(V*qw+U1)+k]*gx)*(1-gy)+(J->gl[3*(V1*qw+U)+k]*(1-gx)+J->gl[3*(V1*qw+U1)+k]*gx)*gy;float z=a[k]*(1-c)+b*c+g*G[7];z=z<0?0:z>255?255:z;float n=z/255;o[k]=(n*.86f+.14f*n*n*(3-2*n))*255;}
  float m=(o[0]+o[1]+o[2])/3;float vg=1-(1-J->vg[i]/255.f)*G[4];for(int k=0;k<3;k++){float q=(m+(o[k]-m)*G[0])*G[1+k]*vg+(J->gr[i]-128)*.9f+G[5+0]*0;q=q*(1-G[5])+G[8+k]*G[5]*(m/150);q*=G[6];J->out[3*i+k]=q<0?0:q>255?255:(uint8_t)(q+.5f);}}
 return 0;}
static void run(PJ*p,int st,int nt){pthread_t th[8];PJ J[8];for(int i=0;i<nt;i++){J[i]=*p;J[i].id=i;J[i].nt=nt;J[i].st=st;pthread_create(&th[i],0,pw,&J[i]);}for(int i=0;i<nt;i++)pthread_join(th[i],0);}
// G: 饱和 调色B G R 暗角量 回忆褪色量 亮度 泛光 回忆色BGR
void r3_post(const float*col,const float*zb,int W,int H,int ow,int oh,float foc,float dof,const uint8_t*gr,const uint8_t*vg,const float*G,uint8_t*out,int nt){static float*im,*c,*bl,*gl;if(!im){im=malloc((size_t)ow*oh*12);c=malloc((size_t)ow*oh*4);bl=malloc((size_t)ow*oh*3);gl=malloc((size_t)ow*oh);}PJ J={col,zb,W,H,ow,oh,foc,dof,im,c,bl,gl,gr,vg,G,out};run(&J,0,nt);int hw=ow/2,hh=oh/2,qw=ow/8,qh=oh/8;for(int y=0;y<hh;y++)for(int x=0;x<hw;x++)for(int k=0;k<3;k++)bl[3*(y*hw+x)+k]=(im[3*(2*y*(long)ow+2*x)+k]+im[3*(2*y*(long)ow+2*x+1)+k]+im[3*((2*y+1)*(long)ow+2*x)+k]+im[3*((2*y+1)*(long)ow+2*x+1)+k])*.25f;for(int y=0;y<qh;y++)for(int x=0;x<qw;x++)for(int k=0;k<3;k++){float s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++){float v=bl[3*((y*4+j)*hw+x*4+i)+k]-178;s+=v>0?v:0;}gl[3*(y*qw+x)+k]=s/16;}if(dof>.01f)box1(bl,hw,hh,1);box1(gl,qw,qh,3);run(&J,1,nt);}

// ---------- 快渲：两张关键背景按真实深度推算中间帧 ----------
// 关键帧 c: BGR8 (W×H)，z: 1/深度；相机数组同 r3_draw（x y z cosY sinY cosP sinP f cx cy）
typedef struct{const uint8_t*c[2];const float*z[2];const float*k[2];int W,H;const float*cam;float w;float*col,*zb;int ow,oh,id,nt;}WJ;
static void*ww(void*v){WJ*J=v;const float*c=J->cam;int W=J->W,H=J->H,ow=J->ow,oh=J->oh;
 // 目标像素→关键帧的旋转和平移
 float R[2][9],T3[2][3],Rb[2][9],Tb[2][3];for(int j=0;j<2;j++){const float*k=J->k[j];float A[9]={c[3],-c[4]*c[6],c[4]*c[5], 0,c[5],c[6], -c[4],-c[3]*c[6],c[3]*c[5]}; // 列=目标相机的右上前（世界）
  float B[9]={k[3],0,-k[4], -k[4]*k[6],k[5],-k[3]*k[6], k[4]*k[5],k[6],k[3]*k[5]}; // 行=关键相机的右上前
  for(int a=0;a<3;a++)for(int b=0;b<3;b++){R[j][3*a+b]=B[3*a]*A[b]+B[3*a+1]*A[3+b]+B[3*a+2]*A[6+b];}
  float d[3]={c[0]-k[0],c[1]-k[1],c[2]-k[2]};for(int a=0;a<3;a++)T3[j][a]=B[3*a]*d[0]+B[3*a+1]*d[1]+B[3*a+2]*d[2];
  for(int a=0;a<3;a++)for(int b=0;b<3;b++)Rb[j][3*a+b]=R[j][3*b+a];for(int a=0;a<3;a++)Tb[j][a]=-(Rb[j][3*a]*T3[j][0]+Rb[j][3*a+1]*T3[j][1]+Rb[j][3*a+2]*T3[j][2]);}
 int y0=oh*(long)J->id/J->nt,y1=oh*(long)(J->id+1)/J->nt;
 for(int y=y0;y<y1;y++){float gi[2]={-1,-1};for(int x=0;x<ow;x++){float rx=(x+.5f-c[8])/c[7],ry=-(y+.5f-c[9])/c[7];float U[2],V[2],E[2],Z[2];
  for(int j=0;j<2;j++){const float*k=J->k[j],*r=R[j],*t=T3[j];float qx=r[0]*rx+r[1]*ry+r[2],qy=r[3]*rx+r[4]*ry+r[5],qz=r[6]*rx+r[7]*ry+r[8];float iz=gi[j];if(iz<0){int X=(int)((x+.5f)*W/ow),Y=(int)((y+.5f)*H/oh);iz=J->z[j][Y*(long)W+X];}
   float bu=0,bv=0,be=1e9f,bz=iz;for(int it=0;it<5;it++){float X=qx+t[0]*iz,Y=qy+t[1]*iz,Q=qz+t[2]*iz;if(Q<1e-4f)break;float u=k[8]+k[7]*X/Q,v=k[9]-k[7]*Y/Q;int ui=(int)u,vi=(int)v;ui=ui<0?0:ui>=W?W-1:ui;vi=vi<0?0:vi>=H?H-1:vi;float kz=J->z[j][vi*(long)W+ui];
     float e,nz;if(kz<1e-5f){nz=0;e=iz*k[7]*(fabsf(t[0])+fabsf(t[1])+fabsf(t[2]));}else{ // 关键帧那点在目标里的深度
      float px=(u-k[8])/k[7],py=-(v-k[9])/k[7],D=1/kz;float wz=Rb[j][6]*px*D+Rb[j][7]*py*D+Rb[j][8]*D+Tb[j][2];nz=wz>1e-3f?1/wz:iz;e=fabsf(nz-iz)*k[7]*(fabsf(t[0])+fabsf(t[1])+fabsf(t[2])*(fabsf(rx)+fabsf(ry)));}
     if(u<-.5f||v<-.5f||u>W-.5f||v>H-.5f)e+=3;if(e<be){be=e;bu=u;bv=v;bz=nz;}if(e<.08f)break;iz=nz;}
   U[j]=bu;V[j]=bv;E[j]=be;Z[j]=bz;gi[j]=bz;}
  float wa=(1-J->w)+1e-4f,wb=J->w+1e-4f;float q0=E[0]>.5f?E[0]-.5f:0,q1=E[1]>.5f?E[1]-.5f:0;wa/=(1+q0*q0*60);wb/=(1+q1*q1*60);if(fabsf(Z[0]-Z[1])>.04f*fmaxf(Z[0],Z[1])){if(E[0]<.6f&&E[1]<.6f){if(J->w<.5f)wb*=.02f;else wa*=.02f;}}
  float s=wa+wb;wa/=s;wb/=s;float o[3]={0,0,0};for(int j=0;j<2;j++){float w=j?wb:wa;if(w<.01f)continue;float fx=U[j]-.5f,fy=V[j]-.5f;int X=(int)floorf(fx),Y=(int)floorf(fy);fx-=X;fy-=Y;int X1=X+1,Y1=Y+1;X=X<0?0:X>=W?W-1:X;X1=X1<0?0:X1>=W?W-1:X1;Y=Y<0?0:Y>=H?H-1:Y;Y1=Y1<0?0:Y1>=H?H-1:Y1;const uint8_t*m=J->c[j],*a=m+3*(Y*(long)W+X),*b=m+3*(Y*(long)W+X1),*d=m+3*(Y1*(long)W+X),*e=m+3*(Y1*(long)W+X1);for(int q=0;q<3;q++)o[q]+=w*((a[q]*(1-fx)+b[q]*fx)*(1-fy)+(d[q]*(1-fx)+e[q]*fx)*fy);}
  long i=y*(long)ow+x;for(int q=0;q<3;q++)J->col[3*i+q]=o[q];J->zb[i]=wa>wb?Z[0]:Z[1];}}
 return 0;}
void r3_warp(const uint8_t*c0,const float*z0,const float*k0,const uint8_t*c1,const float*z1,const float*k1,int W,int H,const float*cam,float w,float*col,float*zb,int ow,int oh,int nt){pthread_t th[8];WJ J[8];for(int i=0;i<nt;i++){J[i]=(WJ){{c0,c1},{z0,z1},{k0,k1},W,H,cam,w,col,zb,ow,oh,i,nt};pthread_create(&th[i],0,ww,&J[i]);}for(int i=0;i<nt;i++)pthread_join(th[i],0);}
void r3_u8(const float*a,uint8_t*b,long n){for(long i=0;i<n;i++){float v=a[i]+.5f;b[i]=v<0?0:v>255?255:(uint8_t)v;}}
