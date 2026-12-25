# Day 5 – Structured Output: Flashcards and Quizzes

## What I Learned
- Why structured output is easier for applications to process than free text.
- How Pydantic models define expected fields and data types.
- How `with_structured_output()` generates data matching a schema.
- How to validate generated data before using it.
- How to create flashcards and multiple-choice quizzes using LangChain.

## What I Built
- `Flashcard` and `FlashcardSet` Pydantic models.
- `QuizQuestion` and `QuizSet` models with validation.
- `make_flashcards(topic)` to generate five flashcards.
- `make_quiz(topic)` to generate three multiple-choice questions.
- A terminal quiz that checks answers and calculates the final score.

## Validation
- Exactly five flashcards are generated.
- Each quiz question contains four options.
- Correct answer index must be between 0 and 3.
- Quiz score is calculated by comparing the selected answer with the correct index.

## Key Takeaway
Structured output turns LLM responses into predictable data that Python applications can validate and use reliably.

## Challenge
14 Days of AI Agents – Day 5  
Organized by Indian Data Club and Codebasics.
