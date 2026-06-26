
def get_response(question: str):

    question = question.lower()

    knowledge_base = {

        "diabetes":
        """
Symptoms of diabetes include:
• Frequent urination
• Increased thirst
• Fatigue
• Blurred vision
• Unexplained weight loss
        """,

        "fever":
        """
Common causes of fever include:
• Viral infections
• Bacterial infections
• Inflammatory diseases

Drink plenty of fluids and consult a doctor if symptoms persist.
        """,

        "headache":
        """
Common causes of headache include:
• Stress
• Migraine
• Dehydration
• Eye strain
• Lack of sleep
        """,

        "asthma":
        """
Common symptoms of asthma include:
• Wheezing
• Shortness of breath
• Chest tightness
• Coughing
        """,

        "covid":
        """
Common COVID symptoms include:
• Fever
• Cough
• Fatigue
• Loss of smell
• Shortness of breath
        """,

        "heart":
        """
Heart disease symptoms may include:
• Chest pain
• Shortness of breath
• Fatigue
• Irregular heartbeat
        """,

        "cancer":
        """
Cancer symptoms vary but may include:
• Weight loss
• Fatigue
• Persistent pain
• Unusual bleeding
        """
    }

    for disease, answer in knowledge_base.items():
        if disease in question:
            return {
                "response": answer,
                "disclaimer":
                "This system is not a substitute for professional medical advice."
            }

    return {
        "response":
        f"I understand your question about '{question}'. Please consult a healthcare professional for a detailed diagnosis.",
        "disclaimer":
        "This system is not a substitute for professional medical advice."
    }
