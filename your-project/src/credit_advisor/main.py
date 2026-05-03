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

                    print("\nCredit history is the length of time from your first opened credit line (like a bank account, a credit card, a loan etc.) to your name, to the present day.\nLonger credit history shows to financial institutions (banks, loaning agencies, etc.) that you are experienced with finances,\nor at least have had access to financial tools and resources for prolonged periods of time.\nVery short credit history can be seen as risky, as you are seen as inexperienced.\n")

                elif key == "has_debt":

                    print("\nDebt in this case is any loan or financial debt that you owe to an institution or person that's recorded or officially documented by a financial institution.\nStudent loans, auto loans, and more are examples of such, since youre effectively borrowing money from an institution that has already paid for what you are in debt for on your behalf.\nLoans can increase your credit score and history when paid on time consistently and for long periods of time. But can hinder you if they present large sums of debt or have delinquent payments.\n")

                elif key == "utilization":

                    print("\nUtilization refers to the percentage of your credit limit you use every month, as reported when your statement \n(monthly recap of your spending and usage from the financial institution your card is from that gets sent to you and to applicable credit bureaus) closes for the month on your credit card.\nIt is always scored out of 100%. The lower your utilization, the better.\n")

                elif key == "missed_payments":

                    print("\nA missed payment is one of the biggest negative marks to your credit score, reputation and perceived risk.\nA missed payment is any delinquent payment that is officially reported by a financial institution")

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

    def add_score(category: str, amount: int, question_key: str) -> None:

        scores[category] += amount
        impacts[category][question_key] = impacts[category].get(question_key, 0) + amount

    recommendations = []

    credit_score = int(responses["credit_score"])

    if credit_score < 600:
        add_score("borrowing_power", -1, "credit_score")
        add_score("credit_reputation", -2, "credit_score")
        add_score("risk_level", 5, "credit_score")
    elif credit_score < 650:
        add_score("borrowing_power", 0, "credit_score")
        add_score("credit_reputation", 0, "credit_score")
        add_score("risk_level", 3, "credit_score")
    elif credit_score < 700:
        add_score("borrowing_power", 1, "credit_score")
        add_score("credit_reputation", 2, "credit_score")
        add_score("risk_level", 1, "credit_score")
    elif credit_score < 750:
        add_score("borrowing_power", 4, "credit_score")
        add_score("credit_reputation", 4, "credit_score")
        add_score("risk_level", 0, "credit_score")
    elif credit_score < 800:
        add_score("borrowing_power", 5, "credit_score")
        add_score("credit_reputation", 5, "credit_score")
        add_score("risk_level", 0, "credit_score")
    else:
        add_score("borrowing_power", 6, "credit_score")
        add_score("credit_reputation", 6, "credit_score")
        add_score("risk_level", 0, "credit_score")

    credit_history = str(responses["credit_history"])

    if credit_history == "0-2 years":
        add_score("risk_level", 5, "credit_history")
        add_score("credit_reputation", 0, "credit_history")
        add_score("borrowing_power", -2, "credit_history")
    elif credit_history == "3-6 years":
        add_score("risk_level", 2, "credit_history")
        add_score("credit_reputation", 2, "credit_history")
        add_score("borrowing_power", 0, "credit_history")
    elif credit_history == "7-11 years":
        add_score("risk_level", 0, "credit_history")
        add_score("credit_reputation", 4, "credit_history")
        add_score("borrowing_power", 1, "credit_history")
    elif credit_history == "12+ years":
        add_score("risk_level", 0, "credit_history")
        add_score("credit_reputation", 6, "credit_history")
        add_score("borrowing_power", 2, "credit_history")

    has_credit_card = str(responses["has_credit_card"])

    if has_credit_card == "no":
        add_score("credit_portfolio", 0, "has_credit_card")

        if credit_score >= 650:
            recommendations.append("Consider getting a credit card to start building a stronger credit profile.")
        else:
            recommendations.append("Consider starting with a secured credit card to build credit safely.")

    if has_credit_card == "yes":
        credit_card_count = int(responses["credit_card_count"])

        if credit_card_count == 1:
            add_score("credit_portfolio", 1, "credit_card_count")
        elif 2 <= credit_card_count <= 3:
            add_score("credit_portfolio", 2, "credit_card_count")
        elif 4 <= credit_card_count <= 6:
            add_score("credit_portfolio", 3, "credit_card_count")
        elif 7 <= credit_card_count <= 9:
            add_score("credit_portfolio", 4, "credit_card_count")
        else:
            add_score("credit_portfolio", 5, "credit_card_count")

        utilization = str(responses["utilization"])

        if utilization == "0-3%":
            add_score("risk_level", 0, "utilization")
        elif utilization == "4-10%":
            add_score("risk_level", 2, "utilization")
        elif utilization == "11-20%":
            add_score("risk_level", 4, "utilization")
            recommendations.append("Lower credit card utilization monthly to stabilize your credit and lower your risk profile")
        elif utilization == "Over 20%":
            add_score("risk_level", 7, "utilization")
            recommendations.append("Lower credit card utilization monthly to stabilize your credit and lower your risk profile")

    missed_payments = str(responses["missed_payments"])

    if missed_payments == "no":
        add_score("credit_reputation", 5, "missed_payments")

    elif missed_payments == "yes":
        add_score("credit_reputation", 0, "missed_payments")

        missed_payment_count = int(responses["missed_payment_count"])

        if missed_payment_count == 1:
            add_score("risk_level", 2, "missed_payment_count")
            add_score("credit_reputation", -1, "missed_payment_count")
        elif missed_payment_count == 2:
            add_score("risk_level", 3, "missed_payment_count")
            add_score("credit_reputation", -3, "missed_payment_count")
        elif missed_payment_count == 3:
            add_score("risk_level", 4, "missed_payment_count")
            add_score("credit_reputation", -4, "missed_payment_count")
        elif 4 <= missed_payment_count <= 6:
            add_score("risk_level", 5, "missed_payment_count")
            add_score("credit_reputation", -5, "missed_payment_count")
        elif 7 <= missed_payment_count <= 9:
            add_score("risk_level", 7, "missed_payment_count")
            add_score("credit_reputation", -7, "missed_payment_count")
        else:
            add_score("risk_level", 9, "missed_payment_count")
            add_score("credit_reputation", -9, "missed_payment_count")

    has_debt = str(responses["has_debt"])

    if has_debt == "yes":
        add_score("credit_portfolio", 0, "has_debt")

        active_balances = int(responses["active_balances"])

        if active_balances == 1:
            add_score("credit_portfolio", 1, "active_balances")
        elif active_balances == 2:
            add_score("credit_portfolio", 3, "active_balances")
        elif active_balances == 3:
            add_score("credit_portfolio", 5, "active_balances")
            add_score("risk_level", 1, "active_balances")
        elif active_balances == 4:
            add_score("credit_portfolio", 6, "active_balances")
            add_score("risk_level", 2, "active_balances")
        else:
            add_score("credit_portfolio", 7, "active_balances")
            add_score("risk_level", 4, "active_balances")

        debt_type = str(responses["debt_type"])

        if debt_type == "Credit card debt":
            add_score("risk_level", 7, "debt_type")
            recommendations.append("Focus on paying off credit card debt as one of your main priorities.")
        elif debt_type == "Personal loan":
            add_score("risk_level", 3, "debt_type")

        total_debt = int(responses["total_debt"])

        if 1 <= total_debt <= 10_000:
            add_score("borrowing_power", -1, "total_debt")
            add_score("risk_level", 1, "total_debt")
        elif 10_001 <= total_debt <= 50_000:
            add_score("borrowing_power", -3, "total_debt")
            add_score("risk_level", 3, "total_debt")
        elif 50_001 <= total_debt <= 100_000:
            add_score("borrowing_power", -4, "total_debt")
            add_score("risk_level", 4, "total_debt")
            recommendations.append("If your credit improves over time, consider researching refinancing options for applicable loans.")
        elif 100_001 <= total_debt <= 250_000:
            add_score("borrowing_power", -6, "total_debt")
            add_score("risk_level", 6, "total_debt")
            recommendations.append("If your credit improves over time, consider researching refinancing options for applicable loans.")
        else:
            add_score("borrowing_power", -8, "total_debt")
            add_score("risk_level", 8, "total_debt")
            recommendations.append("If your credit improves over time, consider researching refinancing options for applicable loans.")

    else:
        add_score("credit_portfolio", 0, "has_debt")

    return scores, recommendations, impacts


def generate_threshold_recommendations(scores: dict[str, int]) -> list[tuple[int, str]]:

    threshold_recommendations = []

    risk_level = scores["risk_level"]

    borrowing_power = scores["borrowing_power"]

    credit_reputation = scores["credit_reputation"]

    credit_portfolio = scores["credit_portfolio"]

    if risk_level >= 23:

        threshold_recommendations.append(

            (2, "Your risk level is very high. Focus on lowering major risk factors before applying for new credit.")

        )

    elif risk_level >= 14:

        threshold_recommendations.append(

            (1, "Your risk level needs work. Lowering utilization, debt, or negative payment history should be a priority.")

        )

    if borrowing_power <= -6:

        threshold_recommendations.append(

            (2, "Your borrowing power is very weak. Focus on reducing debt and improving your credit position before taking on new borrowing.")

        )

    elif borrowing_power <= 0:

        threshold_recommendations.append(

            (1, "Your borrowing power needs work. Reducing debt and strengthening your credit profile would help improve your options.")

        )

    if credit_reputation <= -4:

        threshold_recommendations.append(

            (2, "Your credit reputation is very weak. Focus on rebuilding trust through consistent on-time payments and avoiding negative marks.")

        )

    elif credit_reputation <= 2:

        threshold_recommendations.append(

            (1, "Your credit reputation needs work. Building positive payment history should be one of your main goals.")

        )

    if credit_portfolio == 0:

        threshold_recommendations.append(

            (2, "Your credit portfolio is very thin. Consider carefully building credit history with a starter or secured credit card.")

        )

    elif credit_portfolio <= 3:

        threshold_recommendations.append(

            (1, "Your credit portfolio needs work. Adding responsible credit history over time could strengthen your profile.")

        )

    if threshold_recommendations:

        threshold_recommendations.sort(key=lambda item: item[0], reverse=True)

        return threshold_recommendations

    if 7 <= risk_level <= 13:

        threshold_recommendations.append(

            (0, "Your risk level is average. Keep monitoring utilization, debt, and payment habits so risk does not increase.")

        )

    if 1 <= borrowing_power <= 4:

        threshold_recommendations.append(

            (0, "Your borrowing power is average. You may have some options, but strengthening your profile could improve them.")

        )

    if 3 <= credit_reputation <= 8:

        threshold_recommendations.append(

            (0, "Your credit reputation is developing. Continue building positive history and avoiding missed payments.")

        )

    if 4 <= credit_portfolio <= 7:

        threshold_recommendations.append(

            (0, "Your credit portfolio is average. Continue maintaining accounts responsibly and avoid adding unnecessary debt.")

        )

    return threshold_recommendations


def print_summary(responses: dict[str, object]) -> None:
    print("\nSummary of stored answers:")
    print("--------------------------")

    for key, value in responses.items():
        print(f"{key}: {value}")


def print_negative_impacts(impacts: dict[str, dict[str, int]]) -> None:
    print("\nBiggest negative factors:")
    print("-------------------------")

    for category, question_impacts in impacts.items():

        negative_items = []

        for question_key, amount in question_impacts.items():

            is_negative = (

                (category == "risk_level" and amount > 0)

                or (category != "risk_level" and amount < 0)

            )

            if is_negative:

                negative_items.append((amount, question_key))

        if category == "risk_level":

            negative_items.sort(key=lambda item: item[0], reverse=True)

        else:

            negative_items.sort(key=lambda item: item[0])

        print(f"\n{category}:")

        if negative_items:

            for amount, question_key in negative_items[:3]:

                print(f"- {question_key}: {amount} impact")

        else:

            print("- No major negative factors.")


def main() -> None:
    print("Credit Path Advisor")
    print("-------------------")
    print("This tool gives general credit guidance based on your answers.")
    print()

    root = build_tree()
    responses = traverse_tree(root)
    scores, recommendations, impacts = calculate_scores(responses)
    threshold_recommendations = generate_threshold_recommendations(scores)

    print_summary(responses)

    print("\nScores:")
    print("-------")
    for key, value in scores.items():
        print(f"{key}: {value}")

    print_negative_impacts(impacts)

    print("\nRecommendations:")
    print("----------------")
    print("These are general outlines meant to guide you toward actions that may help your credit based on what is affecting your profile the most.\n")

    if recommendations:
        for recommendation in recommendations:
            print(f"- {recommendation}")

    if threshold_recommendations:
        for _, recommendation in threshold_recommendations:
            print(f"- {recommendation}")

    if not recommendations and not threshold_recommendations:
        print("- No major problem areas were detected. Keep maintaining responsible credit habits.")


if __name__ == "__main__":
    main()

