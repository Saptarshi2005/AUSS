// Grid A* for a 2-layer PCB router. Layers 0..nl-1, 8-connected moves, vias between layers.
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
typedef struct { float f; int idx; } HN;
static HN* heap; static int hn, hcap;
static void hpush(float f, int idx){ if(hn>=hcap){hcap=hcap?hcap*2:1<<16; heap=realloc(heap,sizeof(HN)*hcap);} int i=hn++; heap[i].f=f; heap[i].idx=idx;
  while(i>0){int p=(i-1)/2; if(heap[p].f<=heap[i].f)break; HN t=heap[p];heap[p]=heap[i];heap[i]=t;i=p;} }
static HN hpop(void){ HN r=heap[0]; heap[0]=heap[--hn]; int i=0; for(;;){int l=2*i+1,rr=l+1,m=i; if(l<hn&&heap[l].f<heap[m].f)m=l; if(rr<hn&&heap[rr].f<heap[m].f)m=rr; if(m==i)break; HN t=heap[m];heap[m]=heap[i];heap[i]=t;i=m;} return r; }
// free_: nl*ny*nx (1 = track centre allowed), target: nl*ny*nx (1 = goal), viaok: ny*nx
// window [wx0,wx1]x[wy0,wy1] inclusive; tb = target bbox for heuristic
int astar(int nx,int ny,int nl,const uint8_t* free_,const uint8_t* target,const uint8_t* viaok,
          const int* starts,int nstarts,float via_cost,const uint8_t* pen,int allow_via,
          int wx0,int wy0,int wx1,int wy1,int tbx0,int tby0,int tbx1,int tby1,
          int* out,int maxlen, float* out_cost){
  long N=(long)nl*nx*ny;
  float* g=malloc(sizeof(float)*N); int* came=malloc(sizeof(int)*N); uint8_t* closed=calloc(N,1);
  for(long i=0;i<N;i++){g[i]=1e30f;came[i]=-1;}
  hn=0;
  const int dx[8]={1,-1,0,0,1,1,-1,-1}, dy[8]={0,0,1,-1,1,-1,1,-1};
  const float dc[8]={1,1,1,1,1.41421356f,1.41421356f,1.41421356f,1.41421356f};
  #define HEUR(x,y) ({ int ddx = (x)<tbx0? tbx0-(x) : ((x)>tbx1? (x)-tbx1:0); int ddy=(y)<tby0? tby0-(y):((y)>tby1?(y)-tby1:0); int mn=ddx<ddy?ddx:ddy; int mx=ddx<ddy?ddy:ddx; (float)(mx-mn)+1.41421356f*mn; })
  for(int s=0;s<nstarts;s++){ int id=starts[s]; g[id]=0; int x=id%nx, y=(id/nx)%ny; hpush(HEUR(x,y),id); }
  int found=-1;
  while(hn>0){
    HN h=hpop(); int id=h.idx; if(closed[id])continue; closed[id]=1;
    if(target[id]){found=id;break;}
    int x=id%nx, y=(id/nx)%ny, l=id/(nx*ny);
    float gc=g[id];
    for(int k=0;k<8;k++){ int x2=x+dx[k], y2=y+dy[k]; if(x2<wx0||x2>wx1||y2<wy0||y2>wy1)continue;
      int id2=l*nx*ny+y2*nx+x2; if(!free_[id2]||closed[id2])continue;
      if(k>=4){ // diagonal: require both orthogonal neighbours free to avoid corner cutting
        if(!free_[l*nx*ny+y*nx+x2] || !free_[l*nx*ny+y2*nx+x]) continue; }
      float ng=gc+dc[k]*(float)pen[id2];
      if(ng<g[id2]){g[id2]=ng;came[id2]=id;hpush(ng+HEUR(x2,y2),id2);} }
    if(allow_via && viaok[y*nx+x]){ for(int l2=0;l2<nl;l2++){ if(l2==l)continue; int id2=l2*nx*ny+y*nx+x; if(!free_[id2]||closed[id2])continue;
        float ng=gc+via_cost; if(ng<g[id2]){g[id2]=ng;came[id2]=id;hpush(ng+HEUR(x,y),id2);} } }
  }
  int len=-1;
  if(found>=0){ len=0; int c=found; *out_cost=g[found]; while(c>=0 && len<maxlen){ out[len++]=c; c=came[c]; } }
  free(g);free(came);free(closed);
  return len;
}
