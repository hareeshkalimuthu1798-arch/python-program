import pandas as pd

data = {
    "Prompt_ID": ["P101","P102","P103","P104","P105"],
    "Task": ["Explain photosynthesis","Write a formal email","Python debugging","Summarize a report","Compare algorithms"],
    "Weak_Prompt": ["Explain this.","Write an email.","Fix my code.","Summarize it.","Compare them."],
    "Improved_Prompt": [
        "Act as a science teacher for a student. Explain photosynthesis in five bullet points and include an example in a table.",
        "You are a communication assistant. Draft a formal email for a college student in under 150 words with a subject line.",
        "Act as a Python tutor. Review this project code, explain the error, and show the corrected code in bullet points.",
        "You are a report analyst. Summarize this project report in five bullet points and include the key findings.",
        "Act as a programming instructor. Compare these algorithms in a table and give one example."
    ]
}
df = pd.DataFrame(data)

def evaluate_prompt(prompt):
    text = prompt.lower()
    features = {
        "Role": any(w in text for w in ["act as","you are"]),
        "Context": any(w in text for w in ["student","manager","college","project","report"]),
        "Clear task": any(w in text for w in ["explain","draft","review","summarize","compare"]),
        "Constraints": any(w in text for w in ["words","bullet","under","three","five"]),
        "Output format": any(w in text for w in ["table","subject","bullet points","example"])
    }
    return sum(features.values()), features

print("----- PROMPT DESIGN AND EVALUATION -----")
for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])
    improved_score, features = evaluate_prompt(row["Improved_Prompt"])
    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")
    print(f"Weak prompt score     : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")
    print("Satisfied features    :", ", ".join(k for k,v in features.items() if v))
    print("Evaluation            :", "Improved" if improved_score > weak_score else "Needs review")

df["Weak_Score"] = df["Weak_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
df["Improved_Score"] = df["Improved_Prompt"].apply(lambda x: evaluate_prompt(x)[0])
print("\n----- OVERALL SUMMARY -----")
print("Average weak prompt score    :", round(df["Weak_Score"].mean(), 2))
print("Average improved prompt score:", round(df["Improved_Score"].mean(), 2))
print("\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation.")
