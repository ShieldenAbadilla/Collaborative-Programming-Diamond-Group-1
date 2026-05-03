# --- GWA TABLE ---
def to_gwa(percent):
    if percent >= 96:
        return 1.00, "EXCELLENT"
    elif percent >= 90:
        return 1.25, "VERY GOOD"
    elif percent >= 84:
        return 1.50, "VERY GOOD"
    elif percent >= 78:
        return 1.75, "GOOD"
    elif percent >= 72:
        return 2.00, "GOOD"
    elif percent >= 66:
        return 2.25, "SATISFACTORY"
    elif percent >= 60:
        return 2.50, "SATISFACTORY"
    elif percent >= 55:
        return 2.75, "FAIR"
    elif percent >= 50:
        return 3.00, "FAIR"
    elif percent >= 40:
        return 4.00, "FAILED ON CONDITION"
    else:
        return 5.00, "FAILED"


# --- GWA → PERCENT ---
def to_percent(value):
    # If already percent
    if value > 5:
        return value

    # GWA → percent 
    mapping = {
        1.00: 96,
        1.25: 90,
        1.50: 84,
        1.75: 78,
        2.00: 72,
        2.25: 66,
        2.50: 60,
        2.75: 55,
        3.00: 50,
        4.00: 40,
        5.00: 39
    }

    return mapping.get(value, 75)


# ---------------- FA INPUT ----------------
print("\n-- FA SCORE INPUT --")
fa_count = int(input("How many FA's do you have? "))
fa_total = 0

for i in range(fa_count):
    raw = input("Enter FA score/total items: ")
    num, den = raw.split("/")
    fa_total += (float(num) / float(den)) * 100

fa_avg = fa_total / fa_count


# ---------------- SA INPUT ----------------
print("\n-- SA SCORE INPUT --")
sa_count = int(input("How many SA's do you have? "))
sa_total = 0

for i in range(sa_count):
    raw = input("Enter SA score/total items: ")
    num, den = raw.split("/")
    sa_total += (float(num) / float(den)) * 100

sa_avg = sa_total / sa_count


# ---------------- Q1 ----------------
q1 = (fa_avg * 0.4) + (sa_avg * 0.6)


# ---------------- TENTATIVE GRADES ----------------
print("\n-- TENTATIVE GRADES --")

q2_in = to_percent(float(input("TQ2 (GWA or %): ")))
q3_in = to_percent(float(input("TQ3 (GWA or %): ")))
q4_in = to_percent(float(input("TQ4 (GWA or %): ")))


# ---------------- QUARTER COMPUTATION ----------------
q2 = (3 * q1 + 2 * q2_in) / 5
q3 = (3 * q2 + 2 * q3_in) / 5
q4 = (3 * q3 + 2 * q4_in) / 5


# ---------------- FINAL CONVERSION ----------------
gwa, result = to_gwa(q4)


# ---------------- OUTPUT ----------------
print("\nFINAL RESULTS")
print("Final Quarter Grade:", format(q4, ".2f"))
print("GWA:", format(gwa, ".2f"))
print("Adjectival Equivalent:", result)
