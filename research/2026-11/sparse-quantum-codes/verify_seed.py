"""Independent exact checks of the sparse seed in the recovered proof. Requires SymPy."""
from sympy import Matrix, SparseMatrix, eye, kronecker_product, nextprime

def check_seed(prime):
    chain = [prime]
    while chain[-1] > 1:
        c = chain[-1]
        chain.append((c-1)//2 if ((c-1)//2) % 2 else (c+1)//2)
    chain.reverse()
    levels = len(chain)-1
    assert levels == prime.bit_length()-1
    # Each defining relation introduces one variable with a unit pivot.
    values = [1]
    entries = {}
    def introduce(terms):
        col = len(values)
        values.append(sum(values[i]*c for i,c in terms))
        entries[col-1,col] = 1
        for i,c in terms:
            entries[col-1,i] = -c
        return col
    x = 0
    y = introduce([(x,1)])
    for before, after in zip(chain,chain[1:]):
        x = introduce([(x,1)])
        z = introduce([(y,1)])
        y = introduce([(y,1),(z,1),(x,after-2*before)])
    final_y = y
    for _ in range(3*levels):
        y = introduce([(y,1)])
    n = len(values)
    h = SparseMatrix(n-1,n,entries)
    assert h*Matrix(values) == Matrix.zeros(n-1,1)
    assert h[:,1:].is_lower and h[:,1:].diagonal() == Matrix([[1]*(n-1)])
    assert max(abs(v) for v in entries.values()) == 1
    assert max(len(h.row(i).todok()) for i in range(n-1)) <= 4
    assert max(len(h.col(i).todok()) for i in range(n)) <= 3
    for q, expected in ((2,n),(prime,n//2),(nextprime(prime),n)):
        assert sum(v % q != 0 for v in values) == expected
    if prime <= 7:
        minor = h.copy()
        minor.col_del(final_y)
        assert abs(minor.det()) == prime
        block = kronecker_product
        xcheck = block(h,eye(n)).row_join(block(eye(n-1),h.T))
        zcheck = block(eye(n),h).row_join(-block(h.T,eye(n-1)))
        assert (xcheck*zcheck.T).is_zero_matrix
    return n

if __name__ == '__main__':
    for prime in (3,5,7,11,13,17,31,101,257,65537):
        print(prime,check_seed(prime))
