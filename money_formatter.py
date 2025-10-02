def money_formatter():
    number = float(input())
    euros = int(number)
    cents = int(round((number - euros)* 100))
    if number < 0:
        print("Number must be positive")
    else:
        print(f"{euros} euro {cents}")


money_formatter()