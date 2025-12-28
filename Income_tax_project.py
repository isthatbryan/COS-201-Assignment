taxable_income_input = int(input("Enter your Taxable Income: "))

print("\n"
      "Select one:\n" 
      "0. Single\n"
      "1. Married filing jointly / qualified widow(er)\n"
      "2. Married filing separately\n"
      "3. Head of household")

tax = 0

userinput = int(input(""))

if userinput == 0:

    if taxable_income_input <= 8350:
        tax = taxable_income_input * 0.10
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 33950:
        tax = taxable_income_input * 0.15
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 82250:
        tax = taxable_income_input * 0.25
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 171550:
        tax = taxable_income_input * 0.28
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 372950:
        tax = taxable_income_input * 0.33
        print(f"The Personal tax is: {tax:.2f}")
    else:
        tax = taxable_income_input * 0.35
        print(f"The Personal tax is: {tax:.2f}")

elif userinput == 1:

    if taxable_income_input <= 16700:
        tax = taxable_income_input * 0.10
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 67900:
        tax = taxable_income_input * 0.15
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 137050:
        tax = taxable_income_input * 0.25
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 208850:
        tax = taxable_income_input * 0.28
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 372950:
        tax = taxable_income_input * 0.33
        print(f"The Personal tax is: {tax:.2f}")
    else:
        tax = taxable_income_input * 0.35
        print(f"The Personal tax is: {tax:.2f}")

elif userinput == 2:

    if taxable_income_input <= 8350:
        tax = taxable_income_input * 0.10
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 33950:
        tax = taxable_income_input * 0.15
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 68525:
        tax = taxable_income_input * 0.25
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 104425:
        tax = taxable_income_input * 0.28
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 186475:
        tax = taxable_income_input * 0.33
        print(f"The Personal tax is: {tax:.2f}")
    else:
        tax = taxable_income_input * 0.35
        print(f"The Personal tax is: {tax:.2f}")

elif userinput == 3:
    if taxable_income_input <= 11950:
        tax = taxable_income_input * 0.10
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 45500:
        tax = taxable_income_input * 0.15
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 117450:
        tax = taxable_income_input * 0.25
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 190200:
        tax = taxable_income_input * 0.28
        print(f"The Personal tax is: {tax:.2f}")
    elif taxable_income_input <= 372950:
        tax = taxable_income_input * 0.33
        print(f"The Personal tax is: {tax:.2f}")
    else:
        tax = taxable_income_input * 0.35
        print(f"The Personal tax is: {tax:.2f}")

else:
    print("Invalid selection")