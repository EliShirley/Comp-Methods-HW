import NumericalMethods as NM


mu = float(input("Enter mean (mu): "))
sigma = float(input("Enter standard deviation (sigma): "))
args = (mu, sigma)

mode = input("Specify c and find P (enter 'c') or specify P and find c (enter 'p'): ")
case = int(input("Case 1) P(x<c) 2) P(x>c) 3) double-sided inside 4) double-sided outside: "))

if mode.lower() == 'c':
    c = float(input("Enter c: "))
    P = NM.Probability(NM.GPDF, args, c, case)
    print("Probability =", P)

else:
    P_desired = float(input("Enter desired probability: "))
    c = NM.SolveForC(NM.GPDF, args, P_desired, case)
    print("c =", c)