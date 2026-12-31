from collections import deque
g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':[],'F':[]}
q=deque(['A']); visited={'A'}
while q: v=q.popleft(); print(v,end=' '); [ (visited.add(n),q.append(n)) for n in g[v] if n not in visited]
