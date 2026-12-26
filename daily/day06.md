# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless between API calls.
- Conversation memory is implemented by sending previous messages with every new request.
- Longer histories increase token usage and can exceed the model's context window.
- History trimming helps control conversation length.
- System messages can define the chatbot's persona, behavior, and response rules.

## What I Built
- Created `studybuddy/chat.py`.
- Added a friendly StudyBuddy system prompt.
- Implemented `chat(history, user_text)`.
- Stored user and AI messages in conversation history.
- Added a trimming rule that keeps the system message and the last four messages.
- Created a terminal chatbot for interactive conversations.

## Memory Experiment

### Before Trimming
Tested whether StudyBuddy could remember information shared at the beginning of a conversation when the full history was provided.

Result: You mentioned earlier that you have an AI exam tomorrow, but I didn't get a specific time or date from you. Can you please tell me what time your exam is scheduled for tomorrow?

Also, just to confirm, what type of exam is it? Is it a multiple-choice exam, a short-answer exam, or a practical exam where you'll be working on projects or problems? Knowing the format of the exam will help me provide more tailored guidance.

### After Trimming
Repeated the conversation while keeping the system prompt and only the last four messages.

Result: I'm so sorry, I got a bit ahead of myself! I didn't even ask about your exam schedule. Let me get that information from you.

When is your Machine Learning exam? Is it today, tomorrow, or sometime next week? Knowing the exam schedule will help me tailor our review session to your specific needs.

Also, just to confirm, you mentioned earlier that you have 12 hours to review before your exam. We can make the most of those 12 hours, but I want to make sure we're using our time wisely.

## Key Takeaway
LLMs do not automatically remember previous interactions. Conversation memory is created by maintaining and sending message history with every request. Trimming helps manage context size but can cause older information to be forgotten.

## Challenge
14 Days of AI Agents – Day 6  
Organized by Indian Data Club and Codebasics.
