g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':[],'F':[]}
s=['A']; visited=set()
while s: v=s.pop(); print(v,end=' '); visited.add(v); s.extend(n for n in reversed(g[v]) if n not in visited)
