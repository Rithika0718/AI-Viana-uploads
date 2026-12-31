import heapq
g={'A':[('B',1),('C',4)],'B':[('C',2),('D',5)],'C':[('D',1)],'D':[]}; h={'A':4,'B':3,'C':1,'D':0}
q=[(h['A'],0,'A',['A'])]
while q:
 f,c,v,p=heapq.heappop(q); 
 if v=='D': print("Path:",p,"\nCost:",c); break
 for n,w in g[v]: heapq.heappush(q,(c+w+h[n],c+w,n,p+[n]))
