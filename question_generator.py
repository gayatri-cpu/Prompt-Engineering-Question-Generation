domain = "Python"
difficulty = "Easy"

prompt1 = f"""
Generate one {difficulty} level assessment question for {domain}.
Return only the question.
"""

prompt2 = f"""
You are an assessment expert.

Generate one {difficulty} level question for {domain}.

Rules:
1. Clear and concise
2. No duplicate questions
3. Relevant to domain
4. Return only the question.
"""

prompt3 = f"""
Act as a university examiner.

Generate one {difficulty} level assessment question for {domain}.

The question should test conceptual understanding.
"""

print("PROMPT 1")
print(prompt1)

print("\nPROMPT 2")
print(prompt2)

print("\nPROMPT 3")
print(prompt3)