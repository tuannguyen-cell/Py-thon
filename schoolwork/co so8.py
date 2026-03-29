class poi:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        pass
    def isinline(self,b,c):
        dab = ((self.x - b.x)**2 +(self.y - b.y)**2)**0.5
        dac = ((self.x - c.x)**2 +(self.y - c.y)**2)**0.5
        dbc = ((c.x - b.x)**2 +(c.y - b.y)**2)**0.5
        if dab == dac + dbc or dac == dab + dbc or dbc == dab + dac: return True
        return False
    
    def dist(self,b):
        return ((self.x - b.x)**2 +(self.y - b.y)**2)**0.5
    
    def __str__(self):
        return f"{self.x} {self.y}"
        pass


def tam(a1, a2, a3):
    # Tính định thức
    D = 2 * (a1.x * (a2.y - a3.y) +
             a2.x * (a3.y - a1.y) +
             a3.x * (a1.y - a2.y))
    
    if D == 0:
        # Ba điểm thẳng hàng thì không có đường tròn ngoại tiếp
        return None
    
    Ux = ((a1.x**2 + a1.y**2) * (a2.y - a3.y) +
          (a2.x**2 + a2.y**2) * (a3.y - a1.y) +
          (a3.x**2 + a3.y**2) * (a1.y - a2.y)) / D
    
    Uy = ((a1.x**2 + a1.y**2) * (a3.x - a2.x) +
          (a2.x**2 + a2.y**2) * (a1.x - a3.x) +
          (a3.x**2 + a3.y**2) * (a2.x - a1.x)) / D
    
    return poi(Ux, Uy)

def check(st,n,x):
    for i in range(n):
        for j in range(i+1,n):
            for k in range(j+1,n):
                if not(st[i].isinline(st[j],st[k])):
                    #print(st[i], st[j],st[k])
                    tamo = tam(st[i],st[j],st[k])
                    count = 0
                    r = tamo.dist(st[i])
                    for xx in range(n):
                        if tamo.dist(st[xx]) < r: count +=1
                    if count == x:
                        return True
    return False

for _ in range(int(input())):
    n = int(input())
    x = int(input())
    st = []
    for i in range(n):
        x,y = map(int,input().split())
        st.append(poi(x,y))
    if check(st,n,x): print("YES")
    else :print("NO")