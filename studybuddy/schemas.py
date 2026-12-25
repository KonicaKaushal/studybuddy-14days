
from pydantic import BaseModel, Field, model_validator


class Flashcard(BaseModel):
    question: str = Field(
        description="A short question for a study flashcard"
    )
    answer: str = Field(
        description="A concise, correct answer to the question"
    )


class FlashcardSet(BaseModel):
    topic: str = Field(description="The topic of the flashcards")
    cards: list[Flashcard] = Field(
        description="Exactly five flashcards about the topic",
        min_length=5,
        max_length=5
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(
        description="Zero-based index of the correct option, from 0 to 3"
    )
    explanation: str = Field(
        description="A brief explanation of why the correct answer is right"
    )

    @model_validator(mode="after")
    def check_correct_index(self):
        if not 0 <= self.correct_index <= 3:
            raise ValueError("correct_index must be between 0 and 3")
        return self


class QuizSet(BaseModel):
    topic: str = Field(description="The quiz topic")
    questions: list[QuizQuestion] = Field(
        description="Exactly three multiple-choice questions",
        min_length=3,
        max_length=3
    )
