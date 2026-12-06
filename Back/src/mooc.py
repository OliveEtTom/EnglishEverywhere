
# Terminal colours
from typing import List, Dict
import json
import ollama
class Mooc:
    def __init__(self, questionCount: int):

        self._GREEN = "\033[92m"
        self._RED = "\033[91m"
        self._YELLOW = "\033[93m"
        self._CYAN = "\033[96m"
        self._RESET = "\033[0m"
        self._MODEL = "qwen2.5:1.5b"

        self.questionCount = questionCount

    def title(self) -> List[str]:
        ...

    def header(self) -> str:
        ...

    def footer(self) -> List[str]:
        ...

    def prompt(self, sentence) -> str:
        ...

    def generate_question(self, previous_questions: List[str]): 
        ...

    def evaluate_answer(self, sentence: str,expected: str, answer: str) -> Dict[str, str]:
        ...

    def init_quiz(self):
        ...

    # ============================================================
    # LLM helpers
    # ============================================================

    def ask_llm(self, prompt):
        response = ollama.chat(
            model=self._MODEL,
            messages=[{"role": "user", "content": prompt}],
            format="json",
            options={
                "temperature": 0.8,
                "top_p": 0.9,
                "repeat_penalty": 1.15,
                "num_ctx": 4096
            }
        )

        return json.loads(response["message"]["content"])

    def run_quiz(self):

        print("\n" + "=" * 60)
        print(self.header())
        print("=" * 60)

        print(f"\nYou will have to translate {self.questionCount} sentences.")
        input("Press Enter to start...")

        score = 0
        mistakes = []
        previous_questions = []

        for number in range(1, self.questionCount + 1):

            print(f"\n{self._YELLOW}Question {number}/{self.questionCount}{self._RESET}")

            try:
                sentence, expected = self.generate_question(
                    previous_questions
                )
            except Exception as error:
                print(f"{self._RED}Could not generate question: {error}{self._RESET}")
                break

            if (sentence in previous_questions):
                score = score + 1
                continue
            previous_questions.append(sentence)

            print(self.prompt(sentence))

            answer = input("\nYour translation: ").strip()

            if not answer:
                print(f"{self._RED}No answer provided.{self._RESET}")

            try:
                result = self.evaluate_answer(
                    sentence,
                    expected,
                    answer
                )
            except Exception as error:
                print(f"{self._RED}Could not evaluate answer: {error}{self._RESET}")
                continue

            if result["correct"]:
                score += 1
                print(f"\n{self._GREEN}CORRECT!{self._RESET}")
            else:
                print(f"\n{self._RED}INCORRECT{self._RESET}")
                mistakes.append({
                    "sentence": sentence,
                    "answer": answer,
                    "expected": expected
                })

            print(f"Feedback: {result['feedback']}")
            print(f"Suggestion: {result['suggestion']}")

            print(f"\nScore: {score}/{number}")

        # ========================================================
        # Final results
        # ========================================================

        total = self.questionCount
        percentage = (score / total) * 100

        print("\n" + "=" * 60)
        print(f"{self._CYAN}FINAL RESULTS{self._RESET}")
        print("=" * 60)

        for line in self.footer(): print(line)
        print(f"Score: {score}/{total}")
        print(f"Success rate: {percentage:.1f}%")

        if percentage >= 80:
            print(f"\n{self._GREEN}Excellent work!{self._RESET}")
        elif percentage >= 60:
            print(f"\n{self._YELLOW}Good effort! Keep practising.{self._RESET}")
        else:
            print(f"\n{self._RED}More practice is needed.{self._RESET}")

        if mistakes:
            print(f"\n{self._YELLOW}Review your mistakes:{self._RESET}")

            for index, mistake in enumerate(mistakes, 1):
                print(f"\n{index}. {mistake['sentence']}")
                print(f"Your answer: {mistake['answer']}")
                print(f"Suggested answer: {mistake['expected']}")

        print("\n" + "=" * 60)