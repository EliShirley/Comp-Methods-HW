import math
import Gauss_Elim as GE


def GPDF(x, args):
    mu, sigma = args
    return (1 / (sigma * math.sqrt(2 * math.pi))) * math.exp(-0.5 * ((x - mu) / sigma) ** 2)


def simpson(func, a, b, n, args):
    if n % 2 == 1:
        n += 1

    h = (b - a) / n
    total = func(a, args) + func(b, args)

    for i in range(1, n):
        x_i = a + i * h
        if i % 2 == 0:
            total += 2 * func(x_i, args)
        else:
            total += 4 * func(x_i, args)

    return total * h / 3


def Probability(PDF, args, c, case):
    mu, sigma = args
    left = mu - 5 * sigma

    if case == 1:  # P(x < c)
        return simpson(PDF, left, c, 2000, args)

    if case == 2:  # P(x > c)
        return 1.0 - simpson(PDF, left, c, 2000, args)

    if case == 3:  # double-sided inside: P(mu-(c-mu) < x < mu+(c-mu))
        a = mu - (c - mu)
        b = mu + (c - mu)
        return simpson(PDF, a, b, 2000, args)

    if case == 4:  # double-sided outside
        a = mu - (c - mu)
        b = mu + (c - mu)
        inside = simpson(PDF, a, b, 2000, args)
        return 1.0 - inside

    raise ValueError("case must be 1, 2, 3, or 4")


def Secant(fcn, x0, x1, maxiter=100, xtol=1e-8):
    f0 = fcn(x0)
    f1 = fcn(x1)

    for _ in range(maxiter):
        if abs(f1 - f0) < 1e-14:
            return x1

        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)

        if abs(x2 - x1) < xtol:
            return x2

        x0, x1 = x1, x2
        f0, f1 = f1, fcn(x1)

    return x1


def SolveForC(PDF, args, P_desired, case):
    mu, sigma = args

    def root(c_val):
        return Probability(PDF, args, c_val, case) - P_desired

    return Secant(root, mu, mu + sigma)


def SolverForC(mu, sigma, P_desired):
    # Backwards-compatible helper if you ever used this older style
    return SolveForC(GPDF, (mu, sigma), P_desired, 1)