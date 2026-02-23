def MakeDiagDom(Aaug):
    n = len(Aaug)

    for i in range(n):
        max_row = i
        max_val = abs(Aaug[i][i])

        for k in range(i + 1, n):
            if abs(Aaug[k][i]) > max_val:
                max_val = abs(Aaug[k][i])
                max_row = k

        if max_row != i:
            Aaug[i], Aaug[max_row] = Aaug[max_row], Aaug[i]

    return Aaug


def ForwardElimination(Aaug):
    n = len(Aaug)

    for i in range(n):
        pivot = Aaug[i][i]
        if pivot == 0:
            raise ZeroDivisionError("Zero pivot encountered.")

        for j in range(i + 1, n):
            factor = Aaug[j][i] / pivot
            for k in range(i, n + 1):
                Aaug[j][k] -= factor * Aaug[i][k]

    return Aaug


def BackSubstitution(Aaug):
    n = len(Aaug)
    x = [0.0] * n

    for i in reversed(range(n)):
        rhs = Aaug[i][n]
        for j in range(i + 1, n):
            rhs -= Aaug[i][j] * x[j]
        x[i] = rhs / Aaug[i][i]

    return x


def GaussElimination(A, b):
    n = len(A)

    Aaug = [A[i] + [b[i]] for i in range(n)]

    Aaug = MakeDiagDom(Aaug)
    Aaug = ForwardElimination(Aaug)
    x = BackSubstitution(Aaug)

    return x
