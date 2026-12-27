"""Loan EMI and total interest."""
def emi(principal, annual_rate, months):
    r = annual_rate / 12 / 100
    if r == 0:
        return principal / months
    return principal * r * (1 + r) ** months / ((1 + r) ** months - 1)

if __name__ == "__main__":
    p = float(input("Loan amount: "))
    a = float(input("Annual rate %: "))
    n = int(input("Months: "))
    e = emi(p, a, n)
    print(f"EMI {e:,.2f} | Total interest {e*n-p:,.2f}")
