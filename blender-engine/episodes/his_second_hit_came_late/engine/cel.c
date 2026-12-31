// Fast cel renderer ("Engine B"): z-buffer, hard key light with a shadow map, crisp rims, inverted-hull ink, additive/alpha effects.
// Works in linear light like Blender, 4 rotated-grid samples per pixel. gcc -O3 -march=native -ffast-math -shared -fPIC cel.c -o cel.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef struct{float a0,b0,c0,a1,b1,c1,w0,w1,w2,fn[3];int v0,v1,v2;short m,fl;}Tri;
static Tri*TR;static int nT,cT;
static float*Z;static int*ID;static float*RGB;static int bW,bH;
static float*SM;static int smN=0;
static float*xP,*xN,*xU;static int nX,cX;  // vertices incl. the ones made by clipping
static float*cs;static int ccs;
static uint8_t LUT[4097];static int lutok=0;static float S2L[256];
#define MIN(a,b)((a)<(b)?(a):(b))
#define MAX(a,b)((a)>(b)?(a):(b))
static inline float cl01(float x){return x<0?0:x>1?1:x;}
static inline float sst(float a,float b,float x){x=cl01((x-a)/(b-a));return x*x*(3-2*x);}
static void lut(){if(lutok)return;for(int i=0;i<=4096;i++){float x=i/4096.f;x=x<=.0031308f?x*12.92f:1.055f*powf(x,1/2.4f)-.055f;LUT[i]=(uint8_t)(x*255+.5f);}for(int i=0;i<256;i++){float x=i/255.f;S2L[i]=x<=.04045f?x/12.92f:powf((x+.055f)/1.055f,2.4f);}lutok=1;}
void vnorm(int n,const float*P,int m,const int*T,float*N){memset(N,0,12L*n);
 for(int i=0;i<m;i++){const float*a=P+3*T[3*i],*b=P+3*T[3*i+1],*c=P+3*T[3*i+2];float u[3]={b[0]-a[0],b[1]-a[1],b[2]-a[2]},v[3]={c[0]-a[0],c[1]-a[1],c[2]-a[2]};float q[3]={u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]};for(int k=0;k<3;k++){float*d=N+3*T[3*i+k];d[0]+=q[0];d[1]+=q[1];d[2]+=q[2];}}
 for(int i=0;i<n;i++){float*d=N+3*i;float l=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-20f;d[0]/=l;d[1]/=l;d[2]/=l;}}
static int addx(const float*p,const float*n,const float*u){if(nX>=cX){cX=cX*2+1024;xP=realloc(xP,12L*cX);xN=realloc(xN,12L*cX);xU=realloc(xU,8L*cX);cs=realloc(cs,16L*cX);}memcpy(xP+3*nX,p,12);memcpy(xN+3*nX,n,12);xU[2*nX]=u[0];xU[2*nX+1]=u[1];return nX++;}
// camera: eye[3], R row-major 3x3 with columns right,up,back ; F focal in samples
static float eye[3],R[9],F_,CXs,CYs;static const float NEAR_=.04f;
static inline void tocam(const float*p,float*c){float d[3]={p[0]-eye[0],p[1]-eye[1],p[2]-eye[2]};c[0]=R[0]*d[0]+R[3]*d[1]+R[6]*d[2];c[1]=R[1]*d[0]+R[4]*d[1]+R[7]*d[2];c[2]=-(R[2]*d[0]+R[5]*d[1]+R[8]*d[2]);}
static void rast(int id,const Tri*t,float x0,float y0,float x1,float y1,float x2,float y2,int wr,const float*bias){
 int ya=MAX(0,(int)ceilf(MIN(y0,MIN(y1,y2))-.5f)),yb=MIN(bH-1,(int)floorf(MAX(y0,MAX(y1,y2))-.5f));float xmn=MIN(x0,MIN(x1,x2)),xmx=MAX(x0,MAX(x1,x2));if(xmx<0||xmn>bW)return;
 float dz=t->a0*(t->w0-t->w2)+t->a1*(t->w1-t->w2);
 for(int y=ya;y<=yb;y++){float fy=y+.5f,ox=(y&1)?.25f:-.25f; // odd rows shifted: four distinct sample columns
  float l0=t->b0*fy+t->c0,l1=t->b1*fy+t->c1; // l0(x)=a0*x+l0 ; need l0,l1,1-l0-l1 >=0
  float lo=xmn,hi=xmx;float A[3]={t->a0,t->a1,-t->a0-t->a1},B[3]={l0,l1,1-l0-l1};
  for(int k=0;k<3;k++){if(A[k]>1e-12f)lo=MAX(lo,-B[k]/A[k]);else if(A[k]<-1e-12f)hi=MIN(hi,-B[k]/A[k]);else if(B[k]<0){hi=lo-1;}}
  int xa=(int)ceilf(MAX(lo,-1)-.5f-ox),xb=(int)floorf(MIN(hi,bW+1.f)-.5f-ox);if(xa<0)xa=0;if(xb>bW-1)xb=bW-1;if(xa>xb)continue;
  float fx=xa+.5f+ox;float b0=t->a0*fx+l0,b1=t->a1*fx+l1;float w=b0*t->w0+b1*t->w1+(1-b0-b1)*t->w2;float*zr=Z+(long)y*bW;int*ir=ID+(long)y*bW;
  for(int x=xa;x<=xb;x++){float ww=w+dz*(x-xa);if(ww>zr[x]){zr[x]=ww;ir[x]=id;}}}}
static void tri(int a,int b,int c,const float*ca,const float*cb,const float*cc,int m,int fl,const float*fn){
 float wa=1/ca[2],wb=1/cb[2],wc=1/cc[2];float x0=CXs+F_*ca[0]*wa,y0=CYs-F_*ca[1]*wa,x1=CXs+F_*cb[0]*wb,y1=CYs-F_*cb[1]*wb,x2=CXs+F_*cc[0]*wc,y2=CYs-F_*cc[1]*wc;
 float mnx=MIN(x0,MIN(x1,x2)),mxx=MAX(x0,MAX(x1,x2)),mny=MIN(y0,MIN(y1,y2)),mxy=MAX(y0,MAX(y1,y2));if(mxx<0||mnx>bW||mxy<0||mny>bH)return;
 float D=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2);if(fabsf(D)<1e-9f)return;
 if((fl&2)&&D<0)return; // hull: keep only the far side (screen y is down, so outward faces have D<0)
 if(nT>=cT){cT=cT*2+4096;TR=realloc(TR,sizeof(Tri)*(long)cT);}Tri*t=TR+nT;float i=1/D;t->a0=(y1-y2)*i;t->b0=(x2-x1)*i;t->c0=-(t->a0*x2+t->b0*y2);t->a1=(y2-y0)*i;t->b1=(x0-x2)*i;t->c1=-(t->a1*x2+t->b1*y2);t->w0=wa;t->w1=wb;t->w2=wc;t->v0=a;t->v1=b;t->v2=c;t->m=m;t->fl=fl;if(fn)memcpy(t->fn,fn,12);
 rast(nT,t,x0,y0,x1,y1,x2,y2,1,0);nT++;}
static void clipt(int a,int b,int c,int m,int fl,const float*fn){
 float*ca=cs+4*a,*cb=cs+4*b,*cc=cs+4*c;int ia=ca[2]>NEAR_,ib=cb[2]>NEAR_,ic=cc[2]>NEAR_,n=ia+ib+ic;if(!n)return;if(n==3){tri(a,b,c,ca,cb,cc,m,fl,fn);return;}
 int v[3]={a,b,c},o[4],k=0;for(int i=0;i<3;i++){int p=v[i],q=v[(i+1)%3];float zp=cs[4*p+2],zq=cs[4*q+2];if(zp>NEAR_)o[k++]=p;if((zp>NEAR_)!=(zq>NEAR_)){float u=(NEAR_*1.0001f-zp)/(zq-zp);float P[3],N[3],U[2];for(int j=0;j<3;j++){P[j]=xP[3*p+j]+(xP[3*q+j]-xP[3*p+j])*u;N[j]=xN[3*p+j]+(xN[3*q+j]-xN[3*p+j])*u;}for(int j=0;j<2;j++)U[j]=xU[2*p+j]+(xU[2*q+j]-xU[2*p+j])*u;int e=addx(P,N,U);for(int j=0;j<3;j++)cs[4*e+j]=cs[4*p+j]+(cs[4*q+j]-cs[4*p+j])*u;o[k++]=e;}}
 for(int i=1;i<k-1;i++)tri(o[0],o[i],o[i+1],cs+4*o[0],cs+4*o[i],cs+4*o[i+1],m,fl,fn);}
/* light: 0-2 key dir,3-5 key colour,6-8 shade colour,9-11 rim dir,12-14 rim colour,15 rim k,16-18 rim2 dir,19-21 rim2 colour,22 rim2 k,23-25 fog low,26-28 fog high,29 fog start,30 fog end,31 fog max,
 32-34 shadow centre,35 shadow half size(0=off),36.. 4 point lights of 8: pos3,col3,range,k ; 68 ink width factor, 69 ink base */
void render(int W,int H,const float*cam,int n,const float*P,const float*N,const float*UV,const float*IK,int m,const int*T,const short*TM,const uint8_t*FLT,int nm,const float*MT,const float*Lt,const uint8_t*tex,int tw,int th,
 int fn_,const float*FP,const float*FC,int fm,const int*FT,const uint8_t*FB,uint8_t*out,int ss){
 lut();if(bW!=W*ss||bH!=H*ss){bW=W*ss;bH=H*ss;free(Z);free(ID);free(RGB);Z=aligned_alloc(64,((4L*bW*bH+63)/64)*64);ID=aligned_alloc(64,((4L*bW*bH+63)/64)*64);RGB=aligned_alloc(64,((12L*bW*bH+63)/64)*64);}
 memcpy(eye,cam,12);memcpy(R,cam+3,36);float tanh_=tanf(cam[12]*.5f);F_=bH*.5f/tanh_;CXs=bW*.5f;CYs=bH*.5f;memset(Z,0,4L*bW*bH);for(long i=0;i<(long)bW*bH;i++)ID[i]=-1;nT=0;
 int need=2*n+4096;if(cX<need){cX=need;xP=realloc(xP,12L*cX);xN=realloc(xN,12L*cX);xU=realloc(xU,8L*cX);cs=realloc(cs,16L*cX);}
 memcpy(xP,P,12L*n);memcpy(xN,N,12L*n);memcpy(xU,UV,8L*n);nX=n;for(int i=0;i<n;i++)tocam(xP+3*i,cs+4*i);
 for(int i=0;i<m;i++){int a=T[3*i],b=T[3*i+1],c=T[3*i+2];if(cs[4*a+2]<NEAR_&&cs[4*b+2]<NEAR_&&cs[4*c+2]<NEAR_)continue;float fn[3];const float*p=P+3*a,*q=P+3*b,*r=P+3*c;float u[3]={q[0]-p[0],q[1]-p[1],q[2]-p[2]},v[3]={r[0]-p[0],r[1]-p[1],r[2]-p[2]};fn[0]=u[1]*v[2]-u[2]*v[1];fn[1]=u[2]*v[0]-u[0]*v[2];fn[2]=u[0]*v[1]-u[1]*v[0];float l=sqrtf(fn[0]*fn[0]+fn[1]*fn[1]+fn[2]*fn[2])+1e-20f;fn[0]/=l;fn[1]/=l;fn[2]/=l;clipt(a,b,c,TM[i],FLT[i]&1,fn);}
 // ink hull
 int h0=nX;static int*map;static int cm;if(cm<n){cm=n;map=realloc(map,4L*cm);}
 for(int i=0;i<n;i++){map[i]=-1;if(IK[i]>0){float d=MAX(cs[4*i+2],.05f);float t=IK[i]*(Lt[68]*d*tanh_+Lt[69]);float q[3]={P[3*i]+N[3*i]*t,P[3*i+1]+N[3*i+1]*t,P[3*i+2]+N[3*i+2]*t};map[i]=addx(q,N+3*i,UV+2*i);tocam(q,cs+4*map[i]);}}
 for(int i=0;i<m;i++){int a=map[T[3*i]],b=map[T[3*i+1]],c=map[T[3*i+2]];if(a<0||b<0||c<0)continue;clipt(a,b,c,0,2,0);}
 (void)h0;
 // shadow map
 float hs=Lt[35];float lx[3],ly[3],lz[3]={Lt[0],Lt[1],Lt[2]};const int SN=4096;
 if(hs>0){if(!SM)SM=malloc(4L*SN*SN);for(long i=0;i<(long)SN*SN;i++)SM[i]=-1e9f;float up[3]={0,1,0};if(fabsf(lz[1])>.9f){up[0]=1;up[1]=0;}lx[0]=up[1]*lz[2]-up[2]*lz[1];lx[1]=up[2]*lz[0]-up[0]*lz[2];lx[2]=up[0]*lz[1]-up[1]*lz[0];float l=sqrtf(lx[0]*lx[0]+lx[1]*lx[1]+lx[2]*lx[2]);for(int k=0;k<3;k++)lx[k]/=l;ly[0]=lz[1]*lx[2]-lz[2]*lx[1];ly[1]=lz[2]*lx[0]-lz[0]*lx[2];ly[2]=lz[0]*lx[1]-lz[1]*lx[0];float k_=SN*.5f/hs;
  for(int i=0;i<m;i++){if(FLT[i]&4)continue;float X[3],Y[3],D_[3];for(int k=0;k<3;k++){const float*p=P+3*T[3*i+k];float d[3]={p[0]-Lt[32],p[1]-Lt[33],p[2]-Lt[34]};X[k]=SN*.5f+k_*(d[0]*lx[0]+d[1]*lx[1]+d[2]*lx[2]);Y[k]=SN*.5f+k_*(d[0]*ly[0]+d[1]*ly[1]+d[2]*ly[2]);D_[k]=d[0]*lz[0]+d[1]*lz[1]+d[2]*lz[2];}
   float mx=MAX(X[0],MAX(X[1],X[2])),mn=MIN(X[0],MIN(X[1],X[2])),My=MAX(Y[0],MAX(Y[1],Y[2])),my=MIN(Y[0],MIN(Y[1],Y[2]));if(mx<0||mn>SN||My<0||my>SN)continue;float D=(Y[1]-Y[2])*(X[0]-X[2])+(X[2]-X[1])*(Y[0]-Y[2]);if(fabsf(D)<1e-9f)continue;D=1/D;
   int ya=MAX(0,(int)floorf(my)),yb=MIN(SN-1,(int)ceilf(My)),xa=MAX(0,(int)floorf(mn)),xb=MIN(SN-1,(int)ceilf(mx));
   for(int y=ya;y<=yb;y++)for(int x=xa;x<=xb;x++){float fx=x+.5f,fy=y+.5f;float b0=((Y[1]-Y[2])*(fx-X[2])+(X[2]-X[1])*(fy-Y[2]))*D,b1=((Y[2]-Y[0])*(fx-X[2])+(X[0]-X[2])*(fy-Y[2]))*D,b2=1-b0-b1;if(b0<0||b1<0||b2<0)continue;float z=b0*D_[0]+b1*D_[1]+b2*D_[2];float*s=SM+(long)y*SN+x;if(z>*s)*s=z;}}}
 // shade
 const float*L=Lt;float iF=1/F_;const float*ink=MT;
 for(int y=0;y<bH;y++){float ox=(y&1)?.25f:-.25f;float*o=RGB+3L*y*bW;int*ir=ID+(long)y*bW;float*zr=Z+(long)y*bW;float py=(CYs-y-.5f)*iF;
  for(int x=0;x<bW;x++,o+=3){float px=(x+.5f+ox-CXs)*iF;float dir[3]={R[0]*px+R[1]*py-R[2],R[3]*px+R[4]*py-R[5],R[6]*px+R[7]*py-R[8]};float il=1/sqrtf(dir[0]*dir[0]+dir[1]*dir[1]+dir[2]*dir[2]);float el=dir[2]*il;float fq=sst(-.12f,.42f,el);float fg[3]={L[23]+(L[26]-L[23])*fq,L[24]+(L[27]-L[24])*fq,L[25]+(L[28]-L[25])*fq};
   int id=ir[x];if(id<0){o[0]=fg[0];o[1]=fg[1];o[2]=fg[2];continue;}Tri*t=TR+id;const float*M=MT+16*t->m;float d=1/zr[x];float ft=cl01((d-L[29])/(L[30]-L[29]));ft=ft*(2-ft)*L[31]*M[12];
   if(t->fl&2){for(int k=0;k<3;k++)o[k]=ink[k]+(fg[k]-ink[k])*ft;continue;}
   if(M[6]>.5f){for(int k=0;k<3;k++)o[k]=M[k]+(fg[k]-M[k])*ft*.6f;continue;}
   float fx=x+.5f+ox,fy=y+.5f;float b0=(t->a0*fx+t->b0*fy+t->c0)*t->w0*d,b1=(t->a1*fx+t->b1*fy+t->c1)*t->w1*d,b2=1-b0-b1;float nn[3];const float*n0=xN+3*t->v0,*n1=xN+3*t->v1,*n2=xN+3*t->v2;
   if(t->fl&1){nn[0]=t->fn[0];nn[1]=t->fn[1];nn[2]=t->fn[2];}else{for(int k=0;k<3;k++)nn[k]=n0[k]*b0+n1[k]*b1+n2[k]*b2;float l=1/sqrtf(nn[0]*nn[0]+nn[1]*nn[1]+nn[2]*nn[2]+1e-12f);nn[0]*=l;nn[1]*=l;nn[2]*=l;}
   float V[3]={-dir[0]*il,-dir[1]*il,-dir[2]*il};float gs=t->fn[0]*V[0]+t->fn[1]*V[1]+t->fn[2]*V[2];if(gs<0){nn[0]=-nn[0];nn[1]=-nn[1];nn[2]=-nn[2];}
   float nv=nn[0]*V[0]+nn[1]*V[1]+nn[2]*V[2];float Pw[3]={eye[0]+dir[0]*d,eye[1]+dir[1]*d,eye[2]+dir[2]*d};
   float dk=nn[0]*L[0]+nn[1]*L[1]+nn[2]*L[2];float lit=sst(-.01f,.045f,dk+M[8]);
   if(hs>0&&M[9]>0&&lit>0){float q[3]={Pw[0]+nn[0]*.03f-L[32],Pw[1]+nn[1]*.03f-L[33],Pw[2]+nn[2]*.03f-L[34]};float k_=SN*.5f/hs;float sx=SN*.5f+k_*(q[0]*lx[0]+q[1]*lx[1]+q[2]*lx[2]),sy=SN*.5f+k_*(q[0]*ly[0]+q[1]*ly[1]+q[2]*ly[2]),sz=q[0]*lz[0]+q[1]*lz[1]+q[2]*lz[2];int ix=(int)(sx-.5f),iy=(int)(sy-.5f);if(ix>=0&&iy>=0&&ix<SN-1&&iy<SN-1&&sx>1&&sy>1){float ax=sx-.5f-ix,ay=sy-.5f-iy;float*s=SM+(long)iy*SN+ix;float h=(s[0]>sz+M[9])*(1-ax)*(1-ay)+(s[1]>sz+M[9])*ax*(1-ay)+(s[SN]>sz+M[9])*(1-ax)*ay+(s[SN+1]>sz+M[9])*ax*ay;lit*=1-sst(.35f,.65f,h);}}
   float a[3]={M[0],M[1],M[2]},s_[3]={M[3],M[4],M[5]};
   if(M[11]>.5f){float u=xU[2*t->v0]*b0+xU[2*t->v1]*b1+xU[2*t->v2]*b2,v=xU[2*t->v0+1]*b0+xU[2*t->v1+1]*b1+xU[2*t->v2+1]*b2;u=u*tw-.5f;v=(1-v)*th-.5f;u=u<0?0:u>tw-1.001f?tw-1.001f:u;v=v<0?0:v>th-1.001f?th-1.001f:v;int iu=u,iv=v;float au=u-iu,av=v-iv;const uint8_t*q=tex+3*((long)iv*tw+iu);for(int k=0;k<3;k++){float c=(S2L[q[k]]*(1-au)+S2L[q[3+k]]*au)*(1-av)+(S2L[q[3*tw+k]]*(1-au)+S2L[q[3*tw+3+k]]*au)*av;float rt=s_[k]/a[k];a[k]=c;s_[k]=c*rt;}}
   float c[3];for(int k=0;k<3;k++)c[k]=s_[k]*L[6+k]*(1-lit)+a[k]*L[3+k]*lit;
   for(int i=0;i<4;i++){const float*q=L+36+8*i;if(q[7]<=0)continue;float dl[3]={q[0]-Pw[0],q[1]-Pw[1],q[2]-Pw[2]};float r=sqrtf(dl[0]*dl[0]+dl[1]*dl[1]+dl[2]*dl[2])+1e-6f;float nl=(nn[0]*dl[0]+nn[1]*dl[1]+nn[2]*dl[2])/r;float at=(sst(q[6],q[6]*.96f,r)*.45f+sst(q[6]*.58f,q[6]*.55f,r)*.55f)*sst(.05f,.12f,nl)*q[7];for(int k=0;k<3;k++)c[k]+=(a[k]*.75f+.02f)*q[3+k]*at;}
   float ed=1-fabsf(nv);float ew=(t->fl&1)?.006f:.06f;float r1=sst(.50f,.50f+ew,ed)*sst(.12f,.24f,nn[0]*L[9]+nn[1]*L[10]+nn[2]*L[11])*L[15]*M[10],r2=sst(.49f,.49f+ew,ed)*sst(.12f,.24f,nn[0]*L[16]+nn[1]*L[17]+nn[2]*L[18])*L[22]*M[10];
   if(!(t->fl&1)&&r1+r2>.01f){ // the edge light is a line along the real outline: never a flood over flat cloth
    float sx=nn[0]*R[0]+nn[1]*R[3]+nn[2]*R[6],sy=-(nn[0]*R[1]+nn[1]*R[4]+nn[2]*R[7]);float sl=1/sqrtf(sx*sx+sy*sy+1e-9f);sx*=sl;sy*=sl;float w=.034f*F_/d;float av=fabsf(nv);float thr_=.06f+.034f*1.5f*sqrtf(1-av*av)/(av+.06f);if(w<3)w=3;float e=0;int ns=(int)(w*1.15f/1.0f)+2;
    for(int i=1;i<=ns;i++){float g=(float)i/ns;int ex=(int)(x+sx*w*1.15f*g+.5f),ey=(int)(y+sy*w*1.15f*g+.5f);if(ex<0||ey<0||ex>=bW||ey>=bH){e=1;break;}long j=(long)ey*bW+ex;int q=ID[j];float ew_=1-sst(.75f,1.f,g);{long j2=fabsf(sx)>fabsf(sy)?(ey+1<bH?j+bW:j):(ex+1<bW?j+1:j);int q2=ID[j2];if(q>=0&&!(TR[q].fl&2)&&(q2<0||(TR[q2].fl&2)||1/Z[j2]>1/Z[j]+thr_)){q=q2;j=j2;}}if(q<0||(TR[q].fl&2)){if(ew_>e)e=ew_;break;}float dz=(1/Z[j]-d)/thr_;if(dz>.7f){ew_*=sst(.7f,1.5f,dz);if(ew_>e)e=ew_;if(dz>1.5f)break;}}
    r1*=e;r2*=e;}
   for(int k=0;k<3;k++){c[k]+=(L[19+k]-c[k])*r2;c[k]+=(L[12+k]-c[k])*r1;}
   if(M[7]>0){float hv[3]={V[0]+L[0],V[1]+L[1],V[2]+L[2]};float l=1/sqrtf(hv[0]*hv[0]+hv[1]*hv[1]+hv[2]*hv[2]);float sp=sst(.965f,.975f,(nn[0]*hv[0]+nn[1]*hv[1]+nn[2]*hv[2])*l)*M[7]*lit;for(int k=0;k<3;k++)c[k]+=(1-c[k])*sp;}
   for(int k=0;k<3;k++)o[k]=c[k]+(fg[k]-c[k])*ft;}}
 // effects
 int c0=nX;if(cX<nX+2*fn_+4096){cX=nX+2*fn_+4096;xP=realloc(xP,12L*cX);xN=realloc(xN,12L*cX);xU=realloc(xU,8L*cX);cs=realloc(cs,16L*cX);}
 static float*col;static int cc_;if(cc_<fn_+16){cc_=fn_*2+64;col=realloc(col,16L*cc_);}(void)c0;
 float*q4=malloc(16L*(fn_+1));for(int i=0;i<fn_;i++)tocam(FP+3*i,q4+4*i);
 for(int i=0;i<fm;i++){int v[3]={FT[3*i],FT[3*i+1],FT[3*i+2]};float X[4][3],C[4][4];int k=0;for(int j=0;j<3;j++){int p=v[j],q=v[(j+1)%3];float zp=q4[4*p+2],zq=q4[4*q+2];if(zp>NEAR_){memcpy(X[k],q4+4*p,12);memcpy(C[k],FC+4*p,16);k++;}if((zp>NEAR_)!=(zq>NEAR_)){float u=(NEAR_*1.0001f-zp)/(zq-zp);for(int e=0;e<3;e++)X[k][e]=q4[4*p+e]+(q4[4*q+e]-q4[4*p+e])*u;for(int e=0;e<4;e++)C[k][e]=FC[4*p+e]+(FC[4*q+e]-FC[4*p+e])*u;k++;}}
  for(int e=1;e<k-1;e++){int o3[3]={0,e,e+1};float sx[3],sy[3],w[3];for(int j=0;j<3;j++){w[j]=1/X[o3[j]][2];sx[j]=CXs+F_*X[o3[j]][0]*w[j];sy[j]=CYs-F_*X[o3[j]][1]*w[j];}
   float D=(sy[1]-sy[2])*(sx[0]-sx[2])+(sx[2]-sx[1])*(sy[0]-sy[2]);if(fabsf(D)<1e-9f)continue;D=1/D;float A0=(sy[1]-sy[2])*D,B0=(sx[2]-sx[1])*D,A1=(sy[2]-sy[0])*D,B1=(sx[0]-sx[2])*D,C0=-(A0*sx[2]+B0*sy[2]),C1=-(A1*sx[2]+B1*sy[2]);
   int ya=MAX(0,(int)ceilf(MAX(-1.f,MIN(sy[0],MIN(sy[1],sy[2])))-.5f)),yb=MIN(bH-1,(int)floorf(MIN(bH+1.f,MAX(sy[0],MAX(sy[1],sy[2])))-.5f));int add=FB[i];
   for(int y=ya;y<=yb;y++){float fy=y+.5f,ox=(y&1)?.25f:-.25f;float l0=B0*fy+C0,l1=B1*fy+C1,lo=-1,hi=bW+1;float A[3]={A0,A1,-A0-A1},B[3]={l0,l1,1-l0-l1};int bad=0;for(int j=0;j<3;j++){if(A[j]>1e-12f)lo=MAX(lo,-B[j]/A[j]);else if(A[j]<-1e-12f)hi=MIN(hi,-B[j]/A[j]);else if(B[j]<0)bad=1;}if(bad)continue;
    /* half-open spans so shared edges are not drawn twice */ int xa=(int)ceilf(lo-.5f-ox),xb=(int)ceilf(hi-.5f-ox)-1;if(xa<0)xa=0;if(xb>bW-1)xb=bW-1;
    for(int x=xa;x<=xb;x++){float fx=x+.5f+ox;float b0=(A0*fx+l0)*w[0],b1=(A1*fx+l1)*w[1],b2=(1-A0*fx-l0-A1*fx-l1)*w[2];float ww=b0+b1+b2;if(ww<Z[(long)y*bW+x])continue;float iw=1/ww;b0*=iw;b1*=iw;b2*=iw;float a=C[o3[0]][3]*b0+C[o3[1]][3]*b1+C[o3[2]][3]*b2;float*o=RGB+3*((long)y*bW+x);
     if(add)for(int j=0;j<3;j++)o[j]+=(C[o3[0]][j]*b0+C[o3[1]][j]*b1+C[o3[2]][j]*b2)*a;else for(int j=0;j<3;j++)o[j]+=((C[o3[0]][j]*b0+C[o3[1]][j]*b1+C[o3[2]][j]*b2)-o[j])*a;}}}}
 free(q4);
 float k_=4096.f/(ss*ss);for(int y=0;y<H;y++)for(int x=0;x<W;x++){float s[3]={0,0,0};for(int j=0;j<ss;j++){const float*o=RGB+3*((long)(y*ss+j)*bW+x*ss);for(int i=0;i<ss;i++,o+=3)for(int k=0;k<3;k++)s[k]+=o[k]<1?o[k]:1;}uint8_t*q=out+3*((long)y*W+x);for(int k=0;k<3;k++){int v=(int)(s[k]*k_+.5f);q[k]=LUT[v<0?0:v>4096?4096:v];}}
}
