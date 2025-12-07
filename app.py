import streamlit as st
from symptoms_data import DISEASES_SYMPTOMS, ALL_SYMPTOMS

# Page configuration
st.set_page_config(
    page_title="Symptoms Checker AI",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for premium dark theme
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0a1a0a 0%, #0a2a1a 50%, #0f2f1f 100%);
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        color: #10b981;
        font-size: 3rem;
        font-weight: 800;
    }
    
    .sub-header {
        text-align: center;
        color: #a0c0a0;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    
    /* Card styling */
    .symptom-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        margin: 1rem 0;
    }
    
    /* Disease result cards */
    .disease-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .disease-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(16, 185, 129, 0.2);
    }
    
    /* Severity badges */
    .severity-mild {
        background: linear-gradient(90deg, #10b981, #34d399);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    
    .severity-moderate {
        background: linear-gradient(90deg, #f59e0b, #fbbf24);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    
    .severity-serious {
        background: linear-gradient(90deg, #ef4444, #f87171);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    
    .severity-variable {
        background: linear-gradient(90deg, #8b5cf6, #a78bfa);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    
    /* Match percentage bar */
    .match-bar {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        height: 8px;
        overflow: hidden;
        margin-top: 0.5rem;
    }
    
    .match-fill {
        height: 100%;
        border-radius: 10px;
        transition: width 0.5s ease;
    }
    
    /* Info box */
    .info-box {
        background: rgba(16, 185, 129, 0.1);
        border-left: 4px solid #10b981;
        padding: 1rem;
        border-radius: 0 10px 10px 0;
        margin: 1rem 0;
    }
    
    /* Disclaimer */
    .disclaimer {
        background: rgba(251, 191, 36, 0.1);
        border: 1px solid rgba(251, 191, 36, 0.3);
        border-radius: 10px;
        padding: 1rem;
        margin-top: 2rem;
        color: #fbbf24;
        font-size: 0.9rem;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #10b981, #059669);
        color: white;
        border: none;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(16, 185, 129, 0.3);
    }
    
    /* Multiselect styling */
    .stMultiSelect {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

def calculate_match_percentage(user_symptoms, disease_symptoms):
    """Calculate how well user symptoms match a disease."""
    if not user_symptoms or not disease_symptoms:
        return 0
    
    user_set = set(s.lower() for s in user_symptoms)
    disease_set = set(s.lower() for s in disease_symptoms)
    
    matches = len(user_set.intersection(disease_set))
    
    # Calculate percentage based on matched symptoms relative to user input
    if len(user_set) > 0:
        user_match_pct = (matches / len(user_set)) * 100
    else:
        user_match_pct = 0
    
    # Also consider how many disease symptoms are matched
    disease_match_pct = (matches / len(disease_set)) * 100
    
    # Weighted average: prioritize matching user symptoms
    return (user_match_pct * 0.6) + (disease_match_pct * 0.4)

def get_severity_class(severity):
    """Get CSS class for severity badge."""
    severity_lower = severity.lower()
    if "mild" in severity_lower:
        return "severity-mild"
    elif "moderate" in severity_lower:
        return "severity-moderate"
    elif "serious" in severity_lower or "severe" in severity_lower:
        return "severity-serious"
    else:
        return "severity-variable"

def get_match_color(percentage):
    """Get color for match percentage bar."""
    if percentage >= 70:
        return "#10b981"
    elif percentage >= 50:
        return "#f59e0b"
    else:
        return "#8b5cf6"

# Main UI
st.markdown('<h1 class="main-header">🩺 Symptoms Checker AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Select your symptoms and get potential condition matches</p>', unsafe_allow_html=True)

# Info section
st.markdown("""
<div class="info-box">
    <strong>📋 How to use:</strong><br>
    1. Select all symptoms you're currently experiencing<br>
    2. Click "Analyze Symptoms" to see potential matches<br>
    3. Review the conditions and recommendations
</div>
""", unsafe_allow_html=True)

# Symptom categories for better UX
symptom_categories = {
    "🤧 Respiratory": ["cough", "dry cough", "mild cough", "persistent cough", "wheezing", "shortness of breath", 
                       "difficulty breathing", "rapid breathing", "chest tightness", "mucus production"],
    "🤒 Fever & Body": ["high fever", "low fever", "fever", "chills", "sweating", "body aches", "severe body aches",
                        "fatigue", "weakness", "muscle tension", "muscle weakness"],
    "🤕 Head & Throat": ["headache", "severe headache", "sore throat", "severe sore throat", "painful swallowing",
                         "sensitivity to light", "sensitivity to sound", "visual disturbances", "throbbing pain"],
    "👃 Nose & Sinus": ["runny nose", "sneezing", "congestion", "nasal congestion", "post nasal drip", 
                        "reduced smell", "loss of smell", "facial pain", "nosebleeds"],
    "🤢 Digestive": ["nausea", "vomiting", "diarrhea", "stomach cramps", "loss of appetite", "constipation"],
    "❤️ Heart & Blood": ["chest pain", "chest discomfort", "rapid heartbeat", "irregular heartbeat", 
                         "slow heart rate", "dizziness", "high blood pressure"],
    "🧠 Mental & Neurological": ["confusion", "excessive worry", "restlessness", "difficulty concentrating",
                                  "irritability", "sleep problems", "persistent sadness", "loss of interest",
                                  "feelings of worthlessness", "thoughts of death", "memory problems", "depression"],
    "🦴 Musculoskeletal": ["joint pain", "joint stiffness", "swelling", "reduced range of motion", 
                           "redness around joints", "morning stiffness"],
    "🔍 Other": ["loss of taste", "itchy eyes", "watery eyes", "itchy throat", "skin rash", "pale skin",
                 "cold hands", "cold intolerance", "dry skin", "weight gain", "unexplained weight loss",
                 "excessive thirst", "frequent urination", "burning urination", "cloudy urine", 
                 "blood in urine", "strong urine odor", "pelvic pain", "blurred vision",
                 "slow healing wounds", "numbness in extremities", "swollen lymph nodes", 
                 "white patches on tonsils"]
}

# Symptom selection
st.markdown("### 🔍 Select Your Symptoms")

selected_symptoms = []

# Create tabs for symptom categories
tabs = st.tabs(list(symptom_categories.keys()))

for tab, (category, symptoms) in zip(tabs, symptom_categories.items()):
    with tab:
        # Filter to only show symptoms that exist in our database
        available_symptoms = [s for s in symptoms if s in ALL_SYMPTOMS]
        selected = st.multiselect(
            f"Select {category.split()[0]} symptoms:",
            options=available_symptoms,
            key=f"cat_{category}"
        )
        selected_symptoms.extend(selected)

# Show selected symptoms count
if selected_symptoms:
    st.success(f"✅ You've selected **{len(selected_symptoms)}** symptom(s)")

# Analyze button
if st.button("🔬 Analyze Symptoms", type="primary", disabled=len(selected_symptoms) == 0):
    with st.spinner("🔄 Analyzing your symptoms..."):
        # Calculate matches for all diseases
        matches = []
        for disease, data in DISEASES_SYMPTOMS.items():
            match_pct = calculate_match_percentage(selected_symptoms, data["symptoms"])
            if match_pct > 0:
                matches.append({
                    "disease": disease,
                    "match": match_pct,
                    "data": data
                })
        
        # Sort by match percentage
        matches.sort(key=lambda x: x["match"], reverse=True)
        
        st.markdown("---")
        st.markdown("### 🔬 Analysis Results")
        
        if matches:
            # Show top matches
            st.markdown(f"Found **{len(matches)}** potential condition(s) matching your symptoms:")
            
            for i, match in enumerate(matches[:5]):  # Show top 5
                disease = match["disease"]
                match_pct = match["match"]
                data = match["data"]
                
                severity_class = get_severity_class(data["severity"])
                match_color = get_match_color(match_pct)
                
                st.markdown(f"""
                <div class="disease-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                        <h3 style="margin: 0; color: white;">{"🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else "📋"} {disease}</h3>
                        <span class="{severity_class}">{data["severity"]}</span>
                    </div>
                    <div style="margin: 0.5rem 0;">
                        <strong style="color: #a0a0a0;">Match Score:</strong> 
                        <span style="color: {match_color}; font-weight: bold;">{match_pct:.1f}%</span>
                    </div>
                    <div class="match-bar">
                        <div class="match-fill" style="width: {match_pct}%; background: {match_color};"></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                with st.expander(f"📖 Details for {disease}"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**Common Symptoms:**")
                        for symptom in data["symptoms"]:
                            if symptom in selected_symptoms:
                                st.markdown(f"- ✅ {symptom}")
                            else:
                                st.markdown(f"- ⬜ {symptom}")
                    
                    with col2:
                        st.markdown("**Recommendation:**")
                        st.info(data["recommendation"])
                        
                        st.markdown("**When to See a Doctor:**")
                        st.warning(data["when_to_see_doctor"])
        else:
            st.info("No matching conditions found for the selected symptoms. Please select more symptoms or consult a healthcare provider.")

# Quick symptom entry
st.markdown("---")
with st.expander("🔤 Quick Symptom Search"):
    quick_search = st.text_input("Type to search symptoms:", placeholder="e.g., headache, fever, cough...")
    if quick_search:
        matching_symptoms = [s for s in ALL_SYMPTOMS if quick_search.lower() in s.lower()]
        if matching_symptoms:
            st.write("**Matching symptoms:**")
            for sym in matching_symptoms[:10]:
                st.write(f"- {sym}")
        else:
            st.write("No matching symptoms found.")

# Disclaimer
st.markdown("""
<div class="disclaimer">
    <strong>⚠️ Medical Disclaimer:</strong><br>
    This symptom checker is for <strong>educational and informational purposes only</strong>. It does NOT provide 
    medical advice, diagnosis, or treatment recommendations. The results should NOT be used as a substitute for 
    professional medical advice. Always consult a qualified healthcare provider for any health concerns.
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<p style="text-align: center; color: #6b7280;">
    Built with Streamlit ❤️ | For Educational Purposes Only
</p>
""", unsafe_allow_html=True)
