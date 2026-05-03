"""Credit Path Advisor.

A command-line questionnaire that collects credit-related information

and stores the user's answers for later recommendation logic.

"""

class QuestionNode:
    def __init__(
        self,
        key: str,
        prompt: str,
        question_type: str,
        choices: dict[str, str] | None = None,
        minimum: int | None = None,
        maximum: int | None = None,
    ):
        self.key = key
        self.prompt = prompt
        self.question_type = question_type
        self.choices = choices
        self.minimum = minimum
        self.maximum = maximum
        self.children = {}


    def add_child(self, answer: str, node: "QuestionNode | None") -> None:
        self.children[answer] = node


def get_integer(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        user_input = input(prompt)

        if not user_input.isdigit():
            print("Please enter a whole number.")
            continue

        number = int(user_input)

        if number < minimum or number > maximum:
            print(f"Please enter a number from {minimum} to {maximum}.")
            continue

        return number


def get_choice(prompt: str, choices: dict[str, str], key: str) -> str:

    while True:

        print(prompt)

        for k, value in choices.items():

            print(f"{k}. {value}")

        answer = input("Choose an option: ")

        if answer in choices:

            if choices[answer] == "explain this":

                if key == "credit_history":

                    print("\nCredit history is the length of time from your first opened credit line (like a bank account, a credit card, a loan etc.) to your name, to the present day.\n Longer credit history shows to financial institutions (banks, loaning agencies, etc.) that you are experienced with finances, or at least have had access to financial tools and resources for prolonged periods of time.\n Very short credit history can be seen as risky, as you are seen as inexperienced.\n")

                elif key == "has_debt":

                    print("\nDebt in this case is any loan or financial debt that you owe to an institution or person that's recorded or officially documented by a financial institution.\n Student loans, auto loans, and more are examples of such, since you’re effectively borrowing money from an institution that has already paid for what you are in debt for on your behalf.\n Loans can increase your credit score and history when paid on time consistently and for long periods of time. But can hinder you if they present large sums of debt or have delinquent payments.\n")

                elif key == "utilization":

                    print("\nUtilization refers to the percentage of your credit limit you use every month, as reported when your statement (monthly recap of your spending and usage from the financial institution your card is from that gets sent to you and to applicable credit bureaus) closes for the month on your credit card.\n It is always scored out of 100%. The lower your utilization, the better.\n")

                elif key == "missed_payments":

                    print("\nA missed payment is one of the biggest negative marks to your credit score, reputation and perceived risk. A missed payment is any delinquent payment that is officially reported by a financial institution")

                continue

            return choices[answer]

        print("Invalid choice. Please try again.\n")



def ask_node(node: QuestionNode) -> int | str:
    if node.question_type == "integer":
        return get_integer(node.prompt, node.minimum, node.maximum)

    if node.question_type == "choice":
        return get_choice(node.prompt, node.choices, node.key)

    raise ValueError("Invalid question type.")


def build_tree() -> QuestionNode:
    credit_score = QuestionNode(
        "credit_score",
        "What is your credit score? (350-850): ",
        "integer",
        minimum=350,
        maximum=850,
    )

    credit_history = QuestionNode(
        "credit_history",
        "\nWhat is your credit history?",
        "choice",
        choices={
            "1": "0-2 years",
            "2": "3-6 years",
            "3": "7-11 years",
            "4": "12+ years",
            "5": "explain this",
        },
    )

    has_credit_card = QuestionNode(
        "has_credit_card",
        "\nDo you have any active credit cards?",
        "choice",
        choices={
            "1": "yes",
            "2": "no",
        },
    )

    credit_card_count = QuestionNode(
        "credit_card_count",
        "\nHow many active credit cards do you have? (1-100): ",
        "integer",
        minimum=1,
        maximum=100,
    )

    utilization = QuestionNode(
        "utilization",
        "\nWhat is your monthly credit utilization on the card you utilize the highest?",
        "choice",
        choices={
            "1": "0-3%",
            "2": "4-10%",
            "3": "11-20%",
            "4": "Over 20%",
            "5": "explain this",
        },
    )

    missed_payments = QuestionNode(
        "missed_payments",
        "\nDo you have any missed payments in the last 5 years?",
        "choice",
        choices={
            "1": "yes",
            "2": "no",
            "3": "explain this",
        },
    )

    missed_payment_count = QuestionNode(
        "missed_payment_count",
        "\nHow many missed payments? (1-100): ",
        "integer",
        minimum=1,
        maximum=100,
    )

    has_debt = QuestionNode(
        "has_debt",
        "\nDo you have any debts or loans?",
        "choice",
        choices={
            "1": "yes",
            "2": "no",
            "3": "explain this",
        },
    )

    active_balances = QuestionNode(
        "active_balances",
        "\nHow many active balances do you have? (1-100): ",
        "integer",
        minimum=1,
        maximum=100,
    )

    debt_type = QuestionNode(
        "debt_type",
        "\nWhat type of loan/debt constitutes the most of your debt? Accounting for interest",
        "choice",
        choices={
            "1": "Auto loan",
            "2": "Home loan",
            "3": "Personal loan",
            "4": "Student loans",
            "5": "Credit card debt",
            "6": "Multiple types",
        },
    )

    total_debt = QuestionNode(
        "total_debt",
        "\nWhat is the total balance of all your debt/loans? (1-100000000): ",
        "integer",
        minimum=1,
        maximum=100000000,
    )


    credit_score.add_child("default", credit_history)

    credit_history.add_child("0-2 years", has_credit_card)
    credit_history.add_child("3-6 years", has_credit_card)
    credit_history.add_child("7-11 years", has_credit_card)
    credit_history.add_child("12+ years", has_credit_card)

    has_credit_card.add_child("yes", credit_card_count)
    has_credit_card.add_child("no", missed_payments)

    credit_card_count.add_child("default", utilization)

    utilization.add_child("0-3%", missed_payments)
    utilization.add_child("4-10%", missed_payments)
    utilization.add_child("11-20%", missed_payments)
    utilization.add_child("Over 20%", missed_payments)

    missed_payments.add_child("yes", missed_payment_count)
    missed_payments.add_child("no", has_debt)

    missed_payment_count.add_child("default", has_debt)

    has_debt.add_child("yes", active_balances)
    has_debt.add_child("no", None)

    active_balances.add_child("default", debt_type)

    debt_type.add_child("Auto loan", total_debt)
    debt_type.add_child("Home loan", total_debt)
    debt_type.add_child("Personal loan", total_debt)
    debt_type.add_child("Student loans", total_debt)
    debt_type.add_child("Credit card debt", total_debt)
    debt_type.add_child("Multiple types", total_debt)

    total_debt.add_child("default", None)

    return credit_score



def traverse_tree(root: QuestionNode) -> dict[str, object]:
    responses: dict[str, object] = {}
    current_node = root

    while current_node is not None:
        answer = ask_node(current_node)
        responses[current_node.key] = answer

        if answer in current_node.children:
            current_node = current_node.children[answer]
        else:
            current_node = current_node.children.get("default")

    if responses.get("has_credit_card") == "no":
        responses["credit_card_count"] = 0
        responses["utilization"] = "none"

    if responses.get("missed_payments") == "no":
        responses["missed_payment_count"] = 0

    if responses.get("has_debt") == "no":
        responses["active_balances"] = 0
        responses["debt_type"] = "none"
        responses["total_debt"] = 0

    return responses




def calculate_scores( responses: dict[str, object]) -> tuple[dict[str, int], list[str], dict[str, dict[str, int]]]:

    scores = {
        "risk_level": 0,
        "borrowing_power": 0,
        "credit_reputation": 0,
        "credit_portfolio": 0,
    }

    impacts = {
        "risk_level": {},
        "borrowing_power": {},
        "credit_reputation": {},
        "credit_portfolio": {},
    }


def main() -> None:
    print("Credit Path Advisor")
    print("-------------------")
    print("This tool gives general credit guidance based on your answers.")
    print()

    root = build_tree()
    responses = traverse_tree(root)


if __name__ == "__main__":
    main()

    