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