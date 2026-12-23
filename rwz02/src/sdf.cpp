// 把一组圆锥/椭球融成一张连着的皮（surface nets），关节弯了皮跟着走
#include <cmath>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std;
// 每个图元 14 个数: 类型 k | a.xyz b.xyz r1 r2 | flat.xyz(截面压扁方向和比例,0 为不压) | sign
struct P{float t,k,ax,ay,az,bx,by,bz,r1,r2,ux,uy,uz,fl;};
static inline float prim(const P&p,float x,float y,float z){
 if(p.t<.5f){float dx=p.bx-p.ax,dy=p.by-p.ay,dz=p.bz-p.az,qx=x-p.ax,qy=y-p.ay,qz=z-p.az;float L=dx*dx+dy*dy+dz*dz;float h=L>1e-12f?(qx*dx+qy*dy+qz*dz)/L:0;h=h<0?0:h>1?1:h;qx-=dx*h;qy-=dy*h;qz-=dz*h;
  if(p.fl>0){float c=qx*p.ux+qy*p.uy+qz*p.uz;float e=c/p.fl-c;qx+=p.ux*e;qy+=p.uy*e;qz+=p.uz*e;float d=sqrtf(qx*qx+qy*qy+qz*qz)-(p.r1+(p.r2-p.r1)*h);return d*(d>0?min(1.f,p.fl*1.5f):p.fl);}
  return sqrtf(qx*qx+qy*qy+qz*qz)-(p.r1+(p.r2-p.r1)*h);}
 // 椭球：a 中心 b 半径，绕 x 轴转 r1
 float c=cosf(p.r1),s=sinf(p.r1),X=x-p.ax,Y=y-p.ay,Z=z-p.az;float y2=c*Y+s*Z,z2=-s*Y+c*Z;X/=p.bx;y2/=p.by;z2/=p.bz;float k0=sqrtf(X*X+y2*y2+z2*z2);float gx=X/p.bx,gy=y2/p.by,gz=z2/p.bz;float k1=sqrtf(gx*gx+gy*gy+gz*gz);return k1>1e-9f?k0*(k0-1)/k1:-min(p.bx,min(p.by,p.bz));}
static float field(int n,const P*p,float x,float y,float z){float d=1e9f;for(int i=0;i<n;i++){float q=prim(p[i],x,y,z);float k=fabsf(p[i].k);
  if(p[i].k>=0){if(d>1e8f){d=q;continue;}if(k<1e-5f){d=min(d,q);continue;}float h=max(k-fabsf(d-q),0.f)/k;d=min(d,q)-h*h*k*.25f;}
  else{q=-q;float h=max(k-fabsf(d-q),0.f)/k;d=max(d,q)+h*h*k*.25f;}}return d;}
extern "C"{
void sdf(int n,const P*p,int m,const float*q,float*o){
#pragma omp parallel for
 for(int i=0;i<m;i++)o[i]=field(n,p,q[3*i],q[3*i+1],q[3*i+2]);}
static vector<float> V;static vector<int> T;
int net(int n,const P*p,const float*lo,const float*hi,float h,int*nt){int X=(hi[0]-lo[0])/h+2,Y=(hi[1]-lo[1])/h+2,Z=(hi[2]-lo[2])/h+2;vector<float> f((size_t)X*Y*Z);auto I=[&](int i,int j,int k){return (size_t)(k*Y+j)*X+i;};
#pragma omp parallel for schedule(dynamic,2)
 for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++)f[I(i,j,k)]=field(n,p,lo[0]+i*h,lo[1]+j*h,lo[2]+k*h);
 vector<int> id((size_t)X*Y*Z,-1);V.clear();T.clear();
 for(int k=0;k+1<Z;k++)for(int j=0;j+1<Y;j++)for(int i=0;i+1<X;i++){float g[8];int in=0;for(int c=0;c<8;c++){g[c]=f[I(i+(c&1),j+((c>>1)&1),k+(c>>2))];in+=g[c]<0;}if(!in||in==8)continue;float s[3]={0,0,0};int m=0;
  static const int E[12][2]={{0,1},{2,3},{4,5},{6,7},{0,2},{1,3},{4,6},{5,7},{0,4},{1,5},{2,6},{3,7}};for(auto&e:E){float a=g[e[0]],b=g[e[1]];if((a<0)==(b<0))continue;float t=a/(a-b);for(int d=0;d<3;d++){float u=(e[0]>>d)&1,v=(e[1]>>d)&1;s[d]+=u+(v-u)*t;}m++;}
  id[I(i,j,k)]=V.size()/3;V.push_back(lo[0]+(i+s[0]/m)*h);V.push_back(lo[1]+(j+s[1]/m)*h);V.push_back(lo[2]+(k+s[2]/m)*h);}
 auto quad=[&](int a,int b,int c,int d,bool fl){if(a<0||b<0||c<0||d<0)return;if(fl)swap(b,d);int q[6]={a,b,c,a,c,d};T.insert(T.end(),q,q+6);};
 for(int k=1;k+1<Z;k++)for(int j=1;j+1<Y;j++)for(int i=1;i+1<X;i++){float a=f[I(i,j,k)];
  float b=f[I(i+1,j,k)];if((a<0)!=(b<0))quad(id[I(i,j-1,k-1)],id[I(i,j,k-1)],id[I(i,j,k)],id[I(i,j-1,k)],a>0);
  b=f[I(i,j+1,k)];if((a<0)!=(b<0))quad(id[I(i-1,j,k-1)],id[I(i-1,j,k)],id[I(i,j,k)],id[I(i,j,k-1)],a>0);
  b=f[I(i,j,k+1)];if((a<0)!=(b<0))quad(id[I(i-1,j-1,k)],id[I(i,j-1,k)],id[I(i,j,k)],id[I(i-1,j,k)],a>0);}
 *nt=T.size()/3;return V.size()/3;}
void get(float*v,int*t){memcpy(v,V.data(),V.size()*4);memcpy(t,T.data(),T.size()*4);}
}
