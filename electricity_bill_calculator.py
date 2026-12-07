
def calculate_electricity_bill(units):

    if units < 0:
        raise ValueError("Units cannot be negative.")

    if units <= 50:
        bill = units * 3.50

    elif units <= 150:
        bill = (50 * 3.50) + ((units - 50) * 4.00)

    elif units <= 250:
        bill = (50 * 3.50) + (100 * 4.00) + ((units - 150) * 5.20)

    else:
        bill = (50 * 3.50) + (100 * 4.00) + (100 * 5.20) + ((units - 250) * 6.50)

    return bill


def main():

    print("===== ELECTRICITY BILL CALCULATOR =====")

    try:
        units = float(input("Enter electricity units consumed: "))

        total_bill = calculate_electricity_bill(units)

        print("\n========== BILL SUMMARY ==========")
        print(f"Units Consumed: {units:g}")
        print(f"Total Bill: Rs. {total_bill:,.2f}")

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
