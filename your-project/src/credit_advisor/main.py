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
        "\nWhat type of loan/debt best describes your situation?",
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