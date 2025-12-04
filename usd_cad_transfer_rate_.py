
import time

print("\nWelcome to my Currency Exchanger", end="", flush=True)
time.sleep(1)
print("!", flush=True)

print(" ")


import time
print("We are using USD/CAD Rate today! ")
time.sleep(1)

amount = float(input("What is the total amount you are converting? $"))

# Conversion rates (you can change these as needed)
usd_to_cad = 1.36
cad_to_usd = 1 / usd_to_cad

# Keep asking until the user enters a valid answer
while True:
    answer = input("Are you converting from USD or CAD? ").strip().lower()

    if answer == "usd":
        print(f"You are converting ${amount:.2f} USD to CAD.")
        converted = amount * usd_to_cad
        print(f"That equals ${converted:.2f} CAD.")
        break  # ✅ Exit the loop

    elif answer == "cad":
        print(f"You are converting ${amount:.2f} CAD to USD.")
        converted = amount * cad_to_usd
        print(f"That equals ${converted:.2f} USD.")
        break  # ✅ Exit the loop

    else:
        print("❌ Sorry, I didn’t understand. Please type 'USD' or 'CAD'.\n")











