import NumericalMethods as nm

mu = float(input("Enter mean (mu): "))
sigma = float(input("Enter standard deviation (sigma): "))
a = float(input("Enter lower bound a: "))
b = float(input("Enter upper bound b: "))
n = int(input("Enter number of subintervals (even number): "))

args = (mu, sigma)

probability = nm.simpson(nm.GPDF, a, b, n, args)

print("Probability between", a, "and", b, "=", probability)