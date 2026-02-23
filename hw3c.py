import NumericalMethods as nm

mu = float(input("Enter mean (mu): "))
sigma = float(input("Enter standard deviation (sigma): "))
P_desired = float(input("Enter desired probability (P): "))

c = nm.SolverForC(mu, sigma, P_desired)

print("Value of c =", c)