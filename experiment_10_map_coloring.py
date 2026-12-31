from itertools import product
regions=['A','B','C','D']; edges=[('A','B'),('A','C'),('B','C'),('B','D'),('C','D')]; colors=['Red','Green','Blue']
solution=next(x for x in product(colors,repeat=4) if all(x[regions.index(a)]!=x[regions.index(b)] for a,b in edges))
print(dict(zip(regions,solution)))
