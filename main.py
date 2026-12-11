import sys, os
from collections import deque
def solve():
    i=os.listdir('/input')[0]
    data=open('/input/'+i).read().splitlines()
    if not data: return
    t=int(data[0].strip()); idx=1; out=[]
    for _ in range(t):
        while idx<len(data) and not data[idx].strip(): idx+=1
        R,C=map(int,data[idx].split()); idx+=1
        grid=data[idx:idx+R]; idx+=R
        s=e=-1
        for r,row in enumerate(grid):
            j=row.find('S')
            if j>=0: s=r*C+j
            j=row.find('E')
            if j>=0: e=r*C+j
        if s<0 or e<0:
            out.append('-1'); continue
        dist=[-1]*(R*C); dist[s]=0; q=deque([s])
        while q:
            u=q.popleft()
            if u==e: break
            r,c=divmod(u,C); nd=dist[u]+1
            if r>0 and grid[r-1][c]!='#' and dist[u-C]<0: dist[u-C]=nd; q.append(u-C)
            if r+1<R and grid[r+1][c]!='#' and dist[u+C]<0: dist[u+C]=nd; q.append(u+C)
            if c>0 and grid[r][c-1]!='#' and dist[u-1]<0: dist[u-1]=nd; q.append(u-1)
            if c+1<C and grid[r][c+1]!='#' and dist[u+1]<0: dist[u+1]=nd; q.append(u+1)
        out.append(str(dist[e]))
    open('/output/'+i[:-3]+'.out','w').write('\n'.join(out)+'\n')
if __name__=='__main__': solve()
