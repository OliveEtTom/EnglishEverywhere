from mooc import Mooc
from typing import List, Dict

SECTIONS = {
    1: "Meetings and communication",
    2: "Project management",
    3: "Team management and leadership",
    4: "Software engineering",
    5: "Business and strategy",
}

LEVELS = {
    1: "Beginner",
    2: "Intermediate",
    3: "Advanced",
}

class BilingualMooc(Mooc):
    def __init__(self, questionCount: int):
        super().__init__(questionCount)
        self.__section = 1
        self.__level = 1
        self.__direction = "EN_TO_FR"

    def title(self) -> List[str]:
        res = []
        res.append(f"{self._CYAN}")
        res.append("========================================")
        res.append("     ENGINEERING MANAGER ENGLISH QUIZ")
        res.append("========================================")
        res.append(f"{self._CYAN}")
        return res

    def header(self) -> str:
        level_name = LEVELS[self.__level]
        print(f"{self._CYAN}{self.__section} - Level {self.__level}: {level_name}{self._RESET}")

    def footer(self) -> List[str]:
        res = []
        level_name = LEVELS[self.__level]
        res.append(f"Section: {self.__section}")
        res.append(f"Level: {self.__level} - {level_name}")
        return res
    
    def prompt(self, sentence) -> str:
        if self.__direction == "EN_TO_FR":
            return f"\nTranslate into French:\n{self._CYAN}{sentence}{self._RESET}"
        else:
            return f"\nTranslate into English:\n{self._CYAN}{sentence}{self._RESET}"

    def generate_question(self, previous_questions: List[str]): 
        direction = self.get_direction(0)
        if direction == "FR_TO_EN":
            source_language = "French"
            target_language = "English"
        else:
            source_language = "English"
            target_language = "French"
    
        print (f"source_language={source_language}")
        print (f"target_language={target_language}")
    
        prompt = f"""
    You are a French language teacher helping a native English speaker
    learn French for professional situations and Engineering Manager interviews.
    
    TOPIC: {self.__section}
    
    STRICT TRANSLATION RULES:
    - The sentence to translate MUST be written entirely in {source_language}.
    - The expected translation MUST be written in {target_language}.
    - Never reverse the translation direction.
    - Generate exactly one sentence.
    - Use realistic professional vocabulary.
    - Adapt the complexity to the selected difficulty level.
    
    PREVIOUS SENTENCES (avoid repeating them):
    {previous_questions}
    
    Return valid JSON with exactly these fields:
    {{
        "sentence": "Sentence written in {source_language}",
        "translation": "Translation written in {target_language}"
    }}
    """
        
        result = self.ask_llm(prompt)
    
        return result["sentence"], result["translation"]
        

    def evaluate_answer(self, sentence: str,expected: str, answer: str) -> Dict[str, str]:
        direction = self.get_direction(0)
        if direction == "FR_TO_EN":
            source_language = "French"
            target_language = "English"
        else:
            source_language = "English"
            target_language = "French"
    
        prompt = f"""
    You are a French language teacher helping a native English speaker
    learn French for professional situations.
    
    Topic: {self.__section}
    
    Original sentence ({source_language}):
    {sentence}
    
    Expected translation ({target_language}):
    {expected}
    
    User translation ({target_language}):
    {answer}
    
    Evaluate the translation.
    
    Rules:
    - Accept equivalent translations with the same meaning.
    - Accept natural alternative formulations.
    - Be particularly attentive to French grammar and vocabulary.
    - Explain mistakes in English.
    - When appropriate, explain why a French expression is more natural
        than a literal English translation.
    - Give constructive feedback.
    
    Return valid JSON:
    {{
        "correct": true,
        "feedback": "Explanation in English",
        "suggestion": "A natural French formulation"
    }}
    """
    
        return self.ask_llm(prompt)

    def select_section(self):
        print(f"\n{self._CYAN}Available sections:{self._RESET}")

        for number, name in SECTIONS.items():
            print(f"  {number}. {name}")

        while True:
            try:
                choice = int(input("\nChoose a section: "))

                if choice in SECTIONS:
                    return SECTIONS[choice]

            except ValueError:
                pass

            print(f"{self._RED}Invalid selection.{self._RESET}")


    def select_level(self):
        print(f"\n{self._CYAN}Available levels:{self._RESET}")

        for number, name in LEVELS.items():
            print(f"  {number}. {name}")

        while True:
            try:
                choice = int(input("\nChoose a level: "))

                if choice in LEVELS:
                    return choice

            except ValueError:
                pass

            print(f"{self._RED}Invalid selection.{self._RESET}")

    def get_direction(self, question_number):
        if self.__level == 3:
            return "EN_TO_FR"

        if self.__level == 2:
            return "EN_TO_FR" if question_number % 2 == 1 else "FR_TO_EN"

        if self.__level == 1:
            return "FR_TO_EN"

    def init_quiz(self):
        self.__section = self.select_section()
        self.__level = self.select_level()