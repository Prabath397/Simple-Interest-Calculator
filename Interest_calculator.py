# Simple Interest Calculator

def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

while True:
    print("\n--- Simple Interest Calculator ---")
    try:
        p = float(input("Enter Principal amount: "))
        r = float(input("Enter Rate of interest (%): "))
        t = float(input("Enter Time (in years): "))

        si = calculate_simple_interest(p, r, t)
        print(f"\n✅ Simple Interest = {si}")

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

    again = input("\nDo you want to calculate again? (y/n): ").lower()
    if again != "y":
        print("👋 Thank you for using the calculator!")
        break
