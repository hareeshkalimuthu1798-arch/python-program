import pandas as pd
import re

data = {
    "Topic": ["Python Programming","Python Programming","Machine Learning",
              "Artificial Intelligence","Data Science","Data Science"],
    "Concept": ["Functions","Lists","Machine Learning","Neural Networks","Data Cleaning","Data Visualization"],
    "Explanation": [
        "A function is a reusable block of code that performs a specific task.",
        "A list is an ordered and changeable collection used to store multiple items.",
        "Machine learning enables computers to learn patterns from data and make predictions.",
        "A neural network is a computational model inspired by connected neurons. It contains layers of nodes that learn patterns through training.",
        "Data cleaning is the process of identifying and correcting missing, incorrect or duplicate data.",
        "Data visualization presents information through charts and graphs to make patterns easier to understand."
    ],
    "Keywords": [
        "function def reusable code task",
        "list collection items append index",
        "machine learning data model training prediction",
        "neural network neurons nodes layers training",
        "data cleaning missing values duplicates preprocessing",
        "data visualization charts graphs matplotlib"
    ],
    "Quiz_Question": [
        "Which keyword is used to define a function in Python?",
        "Which method adds an item to a list?",
        "What does a machine learning model learn from?",
        "What are the basic units in a neural network commonly called?",
        "What is the purpose of data cleaning?",
        "Name one common data visualization library in Python."
    ],
    "Difficulty": ["Easy","Easy","Medium","Medium","Easy","Easy"],
    "Answer": ["def","append()","Patterns in data","Nodes or neurons","To improve data quality","Matplotlib"]
}
df = pd.DataFrame(data)

def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))

def retrieve_material(query):
    query_words = tokenize(query)
    scores = []
    for _, row in df.iterrows():
        searchable_text = " ".join([
            row["Topic"], row["Concept"], row["Explanation"], row["Keywords"]
        ])
        material_words = tokenize(searchable_text)
        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    best_index = scores.index(max(scores))
    if scores[best_index] == 0:
        return None, 0
    return df.iloc[best_index], scores[best_index]

def study_assistant(query):
    material, score = retrieve_material(query)
    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")
    print("\n----- QUICK QUIZ -----")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])

print("Available concepts:", ", ".join(df["Concept"].tolist()))
query = input("\nEnter a topic or concept to study: ")
study_assistant(query)
print("\nStudy assistant session completed.")
print("Note: Matching is based on keyword overlap, not a live Generative AI model.")
