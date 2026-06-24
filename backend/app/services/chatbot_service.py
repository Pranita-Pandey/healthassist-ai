def get_response(question: str):

    question = question.lower()

    if "diabetes" in question:
        answer = """
Common symptoms of diabetes include:
- Frequent urination
- Increased thirst
- Fatigue
- Blurred vision
"""
    elif "fever" in question:
        answer = """
Common causes of fever include viral and bacterial infections.
Drink fluids and consult a doctor if symptoms persist.
"""
    else:
        answer = "Please consult a healthcare professional for detailed medical advice."

    return {
        "response": answer,
        "disclaimer": "This system is not a substitute for professional medical advice."
    }