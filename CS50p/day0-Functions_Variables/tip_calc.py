def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print("dollars: ", dollars)
    print("percent: ", percent)
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    return_dollars = float(d.lstrip("$"))
    return return_dollars


def percent_to_float(p):
    return_percent = p.rstrip("%")
    return_percent = float(return_percent) / 100
    return return_percent


main()