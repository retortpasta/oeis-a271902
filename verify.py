"""Finite identities and direct two-dimensional check for Rule 427."""
from itertools import product
from math import comb

W = tuple(map(int,"001111101010"))
P = [1,6,18,44,61,96,88,68,7,26,6,0,-5]

def value(n,r):
    if r>n:
        return n%2
    toggle = (n%4 == 0 and n-r <= 1) or (n%4 == 3 and n == r)
    return W[(r-4*n)%12] ^ toggle

def step(a,b,c):
    return (427 >> (b+4*(a+c))) & 1

def count(n):
    if n==0:
        return 1
    return (W[(-4*n)%12] + 4*sum(r*W[(r-4*n)%12] for r in range(1,n+1))
            + 2*n*(n+1)*(n%2) + (8*n-4)*(n%4==0) - 4*n*(n%4==3))

def multiply(*polys):
    a = [1]
    for b in polys:
        c = [0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j] += x*y
        a = c
    return a

def main():
    for a,b,c in product(range(2),repeat=3):
        for k in (1,2,3):
            assert step(a,b,c) == (427 >> (b + 2*(k*a+(4-k)*c))) & 1
    for j in range(12):
        assert step(W[j-1],W[j],W[(j+1)%12]) == W[(j-4)%12]
    for n in range(4,8):
        assert W[(1-4*n)%12] == W[(-1-4*n)%12]
        for r in range(n-2,n+2):
            assert step(*(value(n,k) for k in (r-1,r,r+1))) == value(n+1,r)
    # Direct square grid initialized with the single active cell.
    board = {(0,0):1}
    for n in range(41):
        assert all(bit == value(n,abs(x)+abs(y)) for (x,y),bit in board.items())
        assert sum(board.values()) == count(n)
        nxt = {}
        for i,j in product(range(-n-1,n+2),repeat=2):
            k = sum(board.get(p,n%2) for p in ((i,j-1),(i,j+1),(i-1,j),(i+1,j)))
            nxt[i,j] = (427 >> (board.get((i,j),n%2)+2*k)) & 1
        board = nxt
    D = multiply(*([[1,-1]]*3+[[1,1]]*3+[[1,0,1]]*2+[[1,1,1]]))
    assert multiply([count(n) for n in range(37)],D)[:37] == P+[0]*24
    # Reduced numerator residues at 1, -1, i, primitive cube root.
    assert sum(P) == 416 and sum((-1)**j*v for j,v in enumerate(P)) == -64
    assert [sum((-1)**(j//2)*P[j] for j in range(k,len(P),2)) for k in (0,1)] == [-48,16]
    assert [sum(P[k::3])-sum(P[2::3]) for k in (0,1)] == [33,20]
    assert sum(W)==7
    print("A271902 and A271904 verified. Least count quasiperiod 12.")

if __name__=="__main__":
    main()
