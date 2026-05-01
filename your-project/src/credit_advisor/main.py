
def main() -> None:

    print("Credit Path Advisor")

    print("-------------------")

    print("This tool gives general credit-building guidance based on your answers.")

    print()

    credit_score = input("Enter your credit score range (poor/fair/good/excellent): ")

    utilization = input("Enter your utilization range (low/moderate/high): ")

    credit_history = input("Enter your credit history (none/limited/moderate/long): ")

    print()

    print("Summary of your answers:")

    print(f"Credit score range: {credit_score}")

    print(f"Utilization: {utilization}")

    print(f"Credit history: {credit_history}")

if __name__ == "__main__":

    main()