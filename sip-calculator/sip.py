"""Future value of a monthly SIP, invested at the start of each month."""
def sip_value(monthly, annual_rate, years):
    r, n = annual_rate / 12 / 100, int(years * 12)
    return monthly * n if r == 0 else monthly * ((1 + r) ** n - 1) / r * (1 + r)

if __name__ == "__main__":
    m = float(input("Monthly investment: "))
    a = float(input("Expected annual return %: "))
    y = float(input("Years: "))
    v = sip_value(m, a, y)
    print(f"Invested {m*int(y*12):,.0f} | Value {v:,.0f}")
