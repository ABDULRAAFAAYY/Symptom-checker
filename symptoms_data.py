# Symptoms Database
# Maps diseases to their associated symptoms

DISEASES_SYMPTOMS = {
    "Common Cold": {
        "symptoms": ["runny nose", "sneezing", "sore throat", "mild cough", "congestion", "low fever", "body aches", "fatigue"],
        "severity": "Mild",
        "recommendation": "Rest, stay hydrated, and use over-the-counter cold medications. Usually resolves in 7-10 days.",
        "when_to_see_doctor": "If symptoms last more than 10 days or worsen significantly."
    },
    "Influenza (Flu)": {
        "symptoms": ["high fever", "severe body aches", "chills", "headache", "fatigue", "dry cough", "sore throat", "runny nose"],
        "severity": "Moderate",
        "recommendation": "Rest, fluids, antiviral medications if caught early. Fever typically lasts 3-4 days.",
        "when_to_see_doctor": "If you have difficulty breathing, persistent chest pain, or symptoms worsen after improving."
    },
    "COVID-19": {
        "symptoms": ["fever", "dry cough", "fatigue", "loss of taste", "loss of smell", "shortness of breath", "body aches", "headache", "sore throat", "diarrhea"],
        "severity": "Variable",
        "recommendation": "Isolate, rest, monitor oxygen levels. Most cases are mild and resolve at home.",
        "when_to_see_doctor": "If you experience difficulty breathing, persistent chest pressure, confusion, or bluish lips."
    },
    "Allergies": {
        "symptoms": ["sneezing", "itchy eyes", "runny nose", "congestion", "watery eyes", "itchy throat", "skin rash"],
        "severity": "Mild",
        "recommendation": "Avoid allergens, use antihistamines, nasal sprays, or allergy medications.",
        "when_to_see_doctor": "If symptoms significantly impact daily life or over-the-counter medications don't help."
    },
    "Migraine": {
        "symptoms": ["severe headache", "nausea", "vomiting", "sensitivity to light", "sensitivity to sound", "visual disturbances", "throbbing pain"],
        "severity": "Moderate",
        "recommendation": "Rest in a dark, quiet room. Pain relievers and prescription medications can help.",
        "when_to_see_doctor": "If headaches are severe, sudden, or accompanied by fever, stiff neck, or confusion."
    },
    "Gastroenteritis": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "fever", "headache", "body aches", "loss of appetite"],
        "severity": "Moderate",
        "recommendation": "Stay hydrated, rest, eat bland foods. Usually resolves in 1-3 days.",
        "when_to_see_doctor": "If you can't keep fluids down, have bloody stool, or symptoms last more than 3 days."
    },
    "Urinary Tract Infection": {
        "symptoms": ["frequent urination", "burning urination", "cloudy urine", "pelvic pain", "blood in urine", "strong urine odor", "fever"],
        "severity": "Moderate",
        "recommendation": "Drink plenty of water. Antibiotics are usually required for treatment.",
        "when_to_see_doctor": "See a doctor promptly for proper diagnosis and antibiotic prescription."
    },
    "Asthma": {
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing", "difficulty breathing", "rapid breathing"],
        "severity": "Variable",
        "recommendation": "Use prescribed inhalers, avoid triggers, follow asthma action plan.",
        "when_to_see_doctor": "If symptoms don't improve with medication or you're having a severe attack."
    },
    "Bronchitis": {
        "symptoms": ["persistent cough", "mucus production", "fatigue", "shortness of breath", "chest discomfort", "mild fever", "chills"],
        "severity": "Moderate",
        "recommendation": "Rest, fluids, humidifier. Most acute bronchitis resolves in 1-3 weeks.",
        "when_to_see_doctor": "If cough lasts more than 3 weeks, produces blood, or you have high fever."
    },
    "Pneumonia": {
        "symptoms": ["high fever", "cough", "chest pain", "shortness of breath", "fatigue", "confusion", "nausea", "chills", "sweating"],
        "severity": "Serious",
        "recommendation": "Seek medical attention. May require antibiotics, antivirals, or hospitalization.",
        "when_to_see_doctor": "Seek immediate care if you have difficulty breathing or high fever."
    },
    "Sinusitis": {
        "symptoms": ["facial pain", "nasal congestion", "headache", "runny nose", "post nasal drip", "reduced smell", "cough", "fever"],
        "severity": "Mild to Moderate",
        "recommendation": "Nasal decongestants, saline rinse, steam inhalation. Rest and hydration.",
        "when_to_see_doctor": "If symptoms last more than 10 days or you have severe symptoms."
    },
    "Strep Throat": {
        "symptoms": ["severe sore throat", "painful swallowing", "fever", "swollen lymph nodes", "white patches on tonsils", "headache", "body aches"],
        "severity": "Moderate",
        "recommendation": "Requires antibiotics. Rest and pain relievers while recovering.",
        "when_to_see_doctor": "See a doctor for proper diagnosis and antibiotic treatment."
    },
    "Food Poisoning": {
        "symptoms": ["nausea", "vomiting", "diarrhea", "stomach cramps", "fever", "weakness", "loss of appetite", "headache"],
        "severity": "Moderate",
        "recommendation": "Stay hydrated, rest, avoid solid foods initially. Usually resolves in 24-48 hours.",
        "when_to_see_doctor": "If you have bloody stool, high fever, or symptoms last more than 3 days."
    },
    "Hypertension": {
        "symptoms": ["headache", "shortness of breath", "nosebleeds", "dizziness", "chest pain", "visual changes", "fatigue"],
        "severity": "Serious",
        "recommendation": "Monitor blood pressure regularly, reduce sodium, exercise, maintain healthy weight.",
        "when_to_see_doctor": "See a doctor for proper diagnosis and medication if needed."
    },
    "Diabetes": {
        "symptoms": ["frequent urination", "excessive thirst", "unexplained weight loss", "fatigue", "blurred vision", "slow healing wounds", "numbness in extremities"],
        "severity": "Serious",
        "recommendation": "Monitor blood sugar, healthy diet, regular exercise, medication as prescribed.",
        "when_to_see_doctor": "See a doctor for proper diagnosis and treatment plan."
    },
    "Anemia": {
        "symptoms": ["fatigue", "weakness", "pale skin", "shortness of breath", "dizziness", "cold hands", "headache", "irregular heartbeat"],
        "severity": "Moderate",
        "recommendation": "Iron-rich diet, supplements if needed. Identify and treat underlying cause.",
        "when_to_see_doctor": "See a doctor for blood tests and proper diagnosis."
    },
    "Anxiety Disorder": {
        "symptoms": ["excessive worry", "restlessness", "fatigue", "difficulty concentrating", "irritability", "muscle tension", "sleep problems", "rapid heartbeat"],
        "severity": "Variable",
        "recommendation": "Relaxation techniques, regular exercise, adequate sleep. Therapy and medication may help.",
        "when_to_see_doctor": "If anxiety significantly impacts daily life or you have panic attacks."
    },
    "Depression": {
        "symptoms": ["persistent sadness", "loss of interest", "fatigue", "sleep changes", "appetite changes", "difficulty concentrating", "feelings of worthlessness", "thoughts of death"],
        "severity": "Serious",
        "recommendation": "Seek professional help. Therapy and medication are effective treatments.",
        "when_to_see_doctor": "See a mental health professional, especially if having thoughts of self-harm."
    },
    "Arthritis": {
        "symptoms": ["joint pain", "joint stiffness", "swelling", "reduced range of motion", "redness around joints", "fatigue", "morning stiffness"],
        "severity": "Variable",
        "recommendation": "Exercise, weight management, hot/cold therapy, anti-inflammatory medications.",
        "when_to_see_doctor": "See a doctor for proper diagnosis and treatment plan."
    },
    "Hypothyroidism": {
        "symptoms": ["fatigue", "weight gain", "cold intolerance", "dry skin", "constipation", "depression", "muscle weakness", "slow heart rate", "memory problems"],
        "severity": "Moderate",
        "recommendation": "Thyroid hormone replacement therapy as prescribed by doctor.",
        "when_to_see_doctor": "See a doctor for thyroid function tests and treatment."
    }
}

# All unique symptoms
ALL_SYMPTOMS = sorted(list(set(
    symptom 
    for disease_data in DISEASES_SYMPTOMS.values() 
    for symptom in disease_data["symptoms"]
)))
