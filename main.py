num1 = int(input("Enter a number: "))
num2 = int(input("Enter the number again to confirm: "))

if num1 == num2:
    print("Number confirmed ✔️ (Double check passed)")
else:
    print("Mismatch ❌ (Double check failed)")