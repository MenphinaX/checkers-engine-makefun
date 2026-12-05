import json,os,urllib.request
F="abcdefgh";ST=[];JP=[]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;st=[];jp=[]
 for dr,df in ((1,1),(1,-1),(-1,1),(-1,-1)):
  nr=r+dr;nf=f+df;st.append(nr*4+nf//2 if 0<=nr<8 and 0<=nf<8 else -1)
  nr=r+2*dr;nf=f+2*df;jp.append(nr*4+nf//2 if 0<=nr<8 and 0<=nf<8 else -1)
 ST.append(st);JP.append(jp)
def nm(q):return F[(q%4)*2+(q//4)%2]+str(q//4+1)
def ds(p,s):return (0,1,2,3) if p%2==0 else ((0,1) if s==0 else (2,3))
def gen(B,s,q,p,path,cp,R):
 f=0
 for d in ds(p,s):
  m=ST[q][d];l=JP[q][d]
  if m>=0 and l>=0 and B[m] and (B[m]-1)//2!=s and B[l]==0:
   f=1;B[q]=0;v=B[m];B[m]=0;B[l]=p
   if p%2 and l//4==(7 if s==0 else 0):R.append((path+[l],cp+[(m,v)],1))
   elif not gen(B,s,l,p,path+[l],cp+[(m,v)],R):R.append((path+[l],cp+[(m,v)],0))
   B[q]=p;B[m]=v;B[l]=0
 return f
def legal(B,s):
 R=[]
 for q in range(32):
  p=B[q]
  if p and (p-1)//2==s:gen(B,s,q,p,[q],[],R)
 if R:
  R.sort(key=lambda m:-sum(185 if x[1]%2==0 else 100 for x in m[1])-60*m[2]);return R
 for q in range(32):
  p=B[q]
  if p and (p-1)//2==s:
   for d in ds(p,s):
    t=ST[q][d]
    if t>=0 and B[t]==0:R.append(([q,t],[],1 if p%2 and t//4==(7 if s==0 else 0) else 0))
 return R
def do(B,m):
 p=B[m[0][0]];B[m[0][0]]=0
 for c,v in m[1]:B[c]=0
 B[m[0][-1]]=p+1 if m[2] else p
 return p
def undo(B,m,p):
 B[m[0][-1]]=0;B[m[0][0]]=p
 for c,v in m[1]:B[c]=v
ADV=(0,5,10,16,24,36,54,0);KV=185
def ev(B,s):
 sc=0;np=0;mt=0
 for q in range(32):
  p=B[q]
  if p:
   np+=1;r=q//4;f=(q%4)*2+r%2;ct=3-abs(2*f-7)//2;mb=0
   for d in ds(p,(p-1)//2):
    t=ST[q][d]
    if t>=0 and B[t]==0:mb+=1
   if p%2:
    pr=r if p==1 else 7-r;v=100+ADV[pr]+2*ct+3*mb+(5 if pr==0 else 0);mv=100
   else:v=KV+ct+3-abs(2*r-7)//2+4*mb;mv=KV
   if p<3:sc+=v;mt+=mv
   else:sc-=v;mt-=mv
 sc+=mt*(24-np)//40
 return sc if s==0 else -sc
TT={};N=0;BUD=12000;INF=10**9
class Ab(Exception):pass
def order(ms,tm=None):
 if tm is not None and tm in ms:ms.remove(tm);ms.insert(0,tm)
 return ms
def qs(B,s,a,b,nc,ply):
 global N;N+=1
 if N>BUD:raise Ab
 if nc>=40:return 0
 ms=legal(B,s)
 if not ms:return -100000+ply
 if not ms[0][1]:return ev(B,s)
 for m in ms:
  p=do(B,m);v=-qs(B,1-s,-b,-a,0,ply+1);undo(B,m,p)
  if v>a:a=v
  if a>=b:break
 return a
def ab(B,s,d,a,b,nc,ply):
 global N;N+=1
 if N>BUD:raise Ab
 if nc>=40:return 0
 if d<=0:return qs(B,s,a,b,nc,ply)
 key=bytes(B)+bytes((s,nc));e=TT.get(key)
 if e and e[0]>=d and (e[2]==0 or (e[2]==1 and e[1]>=b) or (e[2]==2 and e[1]<=a)):return e[1]
 ms=legal(B,s)
 if not ms:return -100000+ply
 nd=d if len(ms)==1 else d-1;best=-INF;bm=ms[0];fl=2;i=0
 for m in order(ms,e[3] if e else None):
  p=do(B,m)
  if i==0:v=-ab(B,1-s,nd,-b,-a,0 if m[1] else nc+1,ply+1)
  else:
   v=-ab(B,1-s,nd,-a-1,-a,0 if m[1] else nc+1,ply+1)
   if a<v<b:v=-ab(B,1-s,nd,-b,-a,0 if m[1] else nc+1,ply+1)
  undo(B,m,p);i+=1
  if v>best:best=v;bm=m
  if v>a:a=v;fl=0
  if a>=b:fl=1;break
 TT[key]=(d,best,fl,bm);return best
def choose(B,s,nc):
 global N,TT,BUD
 ms=legal(B,s)
 if len(ms)<=1:return ms[0] if ms else None
 np=sum(1 for x in B if x);BUD=12000+(24-np)*900;N=0;TT={};best=ms[0];B0=B[:]
 try:
  for d in range(1,40):
   a=-INF;bm=best
   for m in order(ms,best):
    p=do(B,m);v=-ab(B,1-s,d-1,-INF,-a,0 if m[1] else nc+1,1);undo(B,m,p)
    if v>a:a=v;bm=m
   best=bm
 except Ab:B[:]=B0
 return best
def pick(pos,ls):
 try:
  t=pos.split();mp={".":0,"b":1,"B":2,"w":3,"W":4}
  m=choose([mp[c] for c in t[0]],0 if t[1]=="b" else 1,int(t[2]));mv="".join(nm(q) for q in m[0])
  if mv in ls:return mv
 except Exception:pass
 return min(ls,key=lambda mv:-(len(mv)//2-1 if abs(int(mv[3])-int(mv[1]))==2 else 0))
def post(url,path,body):
 r=urllib.request.Request(url+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as x:return json.load(x)
def main():
 url=os.environ["MAKEFUN_ENV_URL"]
 while True:
  g=post(url,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=post(url,"/move",{"game":g["game"],"move":pick(g["position"],g["legal_moves"])})
if __name__=="__main__":main()
