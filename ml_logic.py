import os
import pickle
import numpy as np
import pandas as pd
import warnings
from sklearn.ensemble import RandomForestClassifier

# === NEW: INPUT RESET MECHANISM START ===
import streamlit as st
# === NEW: INPUT RESET MECHANISM END ===

# Suppress warnings
warnings.filterwarnings("ignore")

# Resolve absolute paths relative to this file's location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HEART_MODEL_PATH = os.path.join(BASE_DIR, "ML", "Simple_Heart.pkl")
DIABETES_MODEL_PATH = os.path.join(BASE_DIR, "ML", "Simple_Diabetes.pkl")
MIGRAINE_MODEL_PATH = os.path.join(BASE_DIR, "ML", "Simple_Migraine.pkl")
KIDNEYSTONE_MODEL_PATH = os.path.join(BASE_DIR, "ML", "Simple_KidneyStone.pkl")
THYROID_MODEL_PATH = os.path.join(BASE_DIR, "ML", "Simple_Thyroid.pkl")

# Global cache to prevent redundant loading from disk
_MODELS_CACHE = {}

def get_model(name: str, path: str):
    """Loads a pickle model and caches it globally."""
    if name in _MODELS_CACHE:
        return _MODELS_CACHE[name]
    
    if os.path.exists(path):
        try:
            with open(path, 'rb') as f:
                model = pickle.load(f)
            _MODELS_CACHE[name] = model
            return model
        except Exception:
            pass
    return None

def init_models():
    """Initializes the datasets and trains models if they don't exist or are outdated."""
    os.makedirs(os.path.join(BASE_DIR, "ML"), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "ML", "Dataset"), exist_ok=True)
    
    # Force schema migration if version marker is missing
    schema_marker = os.path.join(BASE_DIR, "ML", ".schema_v2")
    if not os.path.exists(schema_marker):
        for p in [HEART_MODEL_PATH, DIABETES_MODEL_PATH, MIGRAINE_MODEL_PATH, KIDNEYSTONE_MODEL_PATH, THYROID_MODEL_PATH]:
            if os.path.exists(p):
                try:
                    os.remove(p)
                except Exception:
                    pass
        dataset_dir = os.path.join(BASE_DIR, "ML", "Dataset")
        if os.path.exists(dataset_dir):
            for f in os.listdir(dataset_dir):
                if f.endswith(".csv"):
                    try:
                        os.remove(os.path.join(dataset_dir, f))
                    except Exception:
                        pass
        try:
            with open(schema_marker, 'w') as f:
                f.write("v2")
        except Exception:
            pass

    np.random.seed(42)
    
    # 1. Heart Attack Model
    if not os.path.exists(HEART_MODEL_PATH):
        csv_path = os.path.join(BASE_DIR, "ML", "Dataset", "heart_lifestyle.csv")
        df = pd.DataFrame({
            'Age': np.random.randint(18, 80, 1000),
            'Sex': np.random.choice([0.0, 1.0], 1000),  # 0 = Female, 1 = Male
            'Resting BP': np.random.choice([0.0, 1.0, 2.0, 3.0], 1000, p=[0.4, 0.25, 0.2, 0.15]),  # 0: <120, 1: 120-129, 2: 130-139, 3: >=140
            'Cholesterol': np.random.uniform(150, 300, 1000),
            'Fasting Blood Sugar': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.7, 0.2, 0.1]),  # 0: Normal, 1: Prediabetic, 2: Diabetic
            'Max HR': np.random.uniform(60, 200, 1000),
            'Exercise Angina': np.random.choice([0.0, 1.0], 1000, p=[0.75, 0.25]),
            'Cigarettes Smoked': np.random.randint(0, 40, 1000)
        })
        score = (
            (df['Age'] > 55) * 1.5 +
            df['Sex'] * 1.0 +
            (df['Resting BP'] >= 2.0) * 1.5 +
            (df['Cholesterol'] > 240) * 1.5 +
            (df['Fasting Blood Sugar'] >= 1.0) * 1.0 +
            (df['Max HR'] < 130) * 1.5 +
            df['Exercise Angina'] * 2.0 +
            (df['Cigarettes Smoked'] > 0) * 1.5 + (df['Cigarettes Smoked'] > 15) * 1.0
        )
        prob = 1 / (1 + np.exp(-(score - 5.0)))
        y = (prob + np.random.normal(0, 0.05, 1000) > 0.5).astype(int)
        df['Heart Attack Risk'] = y
        df.to_csv(csv_path, index=False)
        
        X = df.drop(columns=['Heart Attack Risk'])
        clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        clf.fit(X, y)
        with open(HEART_MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
            
    # 2. Diabetes Model
    if not os.path.exists(DIABETES_MODEL_PATH):
        csv_path = os.path.join(BASE_DIR, "ML", "Dataset", "diabetes_lifestyle.csv")
        df = pd.DataFrame({
            'Age': np.random.randint(18, 80, 1000),
            'BMI': np.random.uniform(15.0, 45.0, 1000),
            'Blood Pressure Tier': np.random.choice([0.0, 1.0], 1000, p=[0.6, 0.4]),  # 0: Normal, 1: High
            'HbA1c Equivalent': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.5, 0.3, 0.2]),  # 0: Normal, 1: Prediabetic, 2: Diabetic
            'Polydipsia Symptoms': np.random.choice([0.0, 1.0], 1000, p=[0.7, 0.3]),
            'Family History': np.random.choice([0.0, 1.0], 1000, p=[0.75, 0.25])
        })
        score = (
            (df['Age'] > 45) * 1.0 +
            (df['BMI'] > 25.0) * 1.5 + (df['BMI'] > 30.0) * 1.0 +
            df['Blood Pressure Tier'] * 1.5 +
            df['HbA1c Equivalent'] * 2.5 +
            df['Polydipsia Symptoms'] * 2.5 +
            df['Family History'] * 1.5
        )
        prob = 1 / (1 + np.exp(-(score - 5.0)))
        y = (prob + np.random.normal(0, 0.05, 1000) > 0.5).astype(int)
        df['Diabetes Risk'] = y
        df.to_csv(csv_path, index=False)
        
        X = df.drop(columns=['Diabetes Risk'])
        clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        clf.fit(X, y)
        with open(DIABETES_MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
            
    # 3. Migraine Model
    if not os.path.exists(MIGRAINE_MODEL_PATH):
        csv_path = os.path.join(BASE_DIR, "ML", "Dataset", "migraine_symptoms.csv")
        df = pd.DataFrame({
            'Headache Frequency': np.random.randint(0, 31, 1000),
            'Pain Duration': np.random.uniform(1.0, 72.0, 1000),
            'Pain Character': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.5, 0.3, 0.2]),  # 0: Throbbing/Pulsating, 1: Dull Ache, 2: Sharp/Stabbing
            'Visual Aura': np.random.choice([0.0, 1.0], 1000, p=[0.8, 0.2]),
            'Sensory Sensitivity': np.random.choice([0.0, 1.0], 1000, p=[0.7, 0.3]),  # Phonophobia/Photophobia
            'Sleep Disruptions': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.3, 0.4, 0.3])  # 0: Severe Insomnia, 1: Fragmented Rest, 2: Optimal Rest
        })
        score = (
            (df['Headache Frequency'] > 10) * 1.5 +
            (df['Pain Duration'] > 24) * 1.5 +
            (df['Pain Character'] == 0.0) * 1.5 + (df['Pain Character'] == 2.0) * 1.0 +
            df['Visual Aura'] * 2.0 +
            df['Sensory Sensitivity'] * 2.0 +
            (df['Sleep Disruptions'] < 2.0) * 1.5
        )
        prob = 1 / (1 + np.exp(-(score - 4.5)))
        y = (prob + np.random.normal(0, 0.05, 1000) > 0.5).astype(int)
        df['Migraine Risk'] = y
        df.to_csv(csv_path, index=False)
        
        X = df.drop(columns=['Migraine Risk'])
        clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        clf.fit(X, y)
        with open(MIGRAINE_MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
            
    # 4. Kidney Stone Model
    if not os.path.exists(KIDNEYSTONE_MODEL_PATH):
        csv_path = os.path.join(BASE_DIR, "ML", "Dataset", "kidney_stone_lifestyle.csv")
        df = pd.DataFrame({
            'Hydration Volume': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.3, 0.5, 0.2]),  # 0: Critically Low, 1: Moderate, 2: Optimal
            'Sodium Load': np.random.choice([0.0, 1.0], 1000, p=[0.6, 0.4]),  # 0: Low/Normal, 1: High
            'Protein Frequency': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.4, 0.4, 0.2]),  # 0: Daily, 1: 2-3 Times a Week, 2: Rarely/Vegetarian
            'Caffeine Intake': np.random.uniform(0.0, 10.0, 1000),
            'UTI History': np.random.choice([0.0, 1.0], 1000, p=[0.8, 0.2]),
            'Genetic Lineage': np.random.choice([0.0, 1.0], 1000, p=[0.75, 0.25])
        })
        score = (
            (df['Hydration Volume'] == 0.0) * 3.0 + (df['Hydration Volume'] == 1.0) * 1.0 +
            df['Sodium Load'] * 2.0 +
            (df['Protein Frequency'] == 0.0) * 1.5 +
            (df['Caffeine Intake'] > 4.0) * 1.5 +
            df['UTI History'] * 2.0 +
            df['Genetic Lineage'] * 2.0
        )
        prob = 1 / (1 + np.exp(-(score - 5.0)))
        y = (prob + np.random.normal(0, 0.05, 1000) > 0.5).astype(int)
        df['Kidney Stone Risk'] = y
        df.to_csv(csv_path, index=False)
        
        X = df.drop(columns=['Kidney Stone Risk'])
        clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        clf.fit(X, y)
        with open(KIDNEYSTONE_MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)
            
    # 5. Thyroid Model
    if not os.path.exists(THYROID_MODEL_PATH):
        csv_path = os.path.join(BASE_DIR, "ML", "Dataset", "thyroid_symptoms.csv")
        df = pd.DataFrame({
            'Sex': np.random.choice([0.0, 1.0], 1000, p=[0.7, 0.3]),  # 0 = Female, 1 = Male
            'Weight Flux': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.3, 0.3, 0.4]),  # 0: Gain, 1: Loss, 2: Stable
            'Goiter Palpation': np.random.choice([0.0, 1.0], 1000, p=[0.8, 0.2]),
            'Fatigue Impact': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.25, 0.45, 0.3]),  # 0: Severe, 1: Moderate, 2: Normal
            'Temperature Intolerance': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.25, 0.25, 0.5]),  # 0: Cold, 1: Heat, 2: Normal
            'TSH Equivalent': np.random.choice([0.0, 1.0, 2.0], 1000, p=[0.6, 0.25, 0.15])  # 0: Normal, 1: Elevated, 2: Depressed
        })
        score = (
            (df['Sex'] == 0.0) * 1.5 +
            (df['Weight Flux'] < 2.0) * 2.0 +
            df['Goiter Palpation'] * 2.5 +
            (df['Fatigue Impact'] < 2.0) * 1.5 +
            (df['Temperature Intolerance'] < 2.0) * 1.5 +
            (df['TSH Equivalent'] > 0.0) * 3.0
        )
        prob = 1 / (1 + np.exp(-(score - 5.0)))
        y = (prob + np.random.normal(0, 0.05, 1000) > 0.5).astype(int)
        df['Thyroid Risk'] = y
        df.to_csv(csv_path, index=False)
        
        X = df.drop(columns=['Thyroid Risk'])
        clf = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        clf.fit(X, y)
        with open(THYROID_MODEL_PATH, 'wb') as f:
            pickle.dump(clf, f)

# === NEW: INPUT RESET MECHANISM START ===
def predict_disease(disease_name: str, features_list: list = None) -> tuple:
    """
    Main compatibility interface for frontend layout forms.
    Dynamically pulls inputs from st.session_state keys if features_list is not provided,
    and runs validation to halt execution if any value is None.
    Returns:
        tuple: (pred_class, probability)
    """
    # 1. Map disease names to expected session state keys
    keys_map = {
        'heart': [
            "heart_age", "heart_sex", "heart_resting_bp", "heart_cholesterol",
            "heart_fbs", "heart_max_hr", "heart_angina", "heart_cigarettes"
        ],
        'diabetes': [
            "diabetes_age", "diabetes_weight", "diabetes_height",
            "diabetes_bp_tier", "diabetes_hba1c", "diabetes_thirst", "diabetes_fam_hist"
        ],
        'migraine': [
            "migraine_frequency", "migraine_duration", "migraine_pain_char",
            "migraine_visual_aura", "migraine_sensory", "migraine_sleep"
        ],
        'kidney': [
            "kidney_hydration", "kidney_sodium", "kidney_protein",
            "kidney_caffeine", "kidney_uti", "kidney_genetic"
        ],
        'thyroid': [
            "thyroid_sex", "thyroid_weight_flux", "thyroid_goiter",
            "thyroid_fatigue", "thyroid_temp", "thyroid_tsh"
        ]
    }

    if disease_name not in keys_map:
        raise ValueError(f"Unknown disease system: {disease_name}")

    required_keys = keys_map[disease_name]

    # 2. Verification step: Check for None or missing values in session state
    for k in required_keys:
        if k not in st.session_state or st.session_state[k] is None:
            raise ValueError("All clinical parameters must be filled in before running prediction.")

    # 3. Retrieve and pre-process features based on disease_name
    features = []
    if disease_name == 'heart':
        age = float(st.session_state.heart_age)
        sex = 1.0 if st.session_state.heart_sex == "Male" else 0.0
        
        resting_bp_str = st.session_state.heart_resting_bp
        if "Normal" in resting_bp_str:
            resting_bp = 0.0
        elif "Elevated" in resting_bp_str:
            resting_bp = 1.0
        elif "Stage 1" in resting_bp_str:
            resting_bp = 2.0
        else:
            resting_bp = 3.0
            
        cholesterol = float(st.session_state.heart_cholesterol)
        
        fbs_str = st.session_state.heart_fbs
        if "Normal" in fbs_str:
            fbs = 0.0
        elif "Prediabetic" in fbs_str:
            fbs = 1.0
        else:
            fbs = 2.0
            
        max_hr = float(st.session_state.heart_max_hr)
        angina = 1.0 if st.session_state.heart_angina == "Yes" else 0.0
        cigarettes = float(st.session_state.heart_cigarettes)
        features = [age, sex, resting_bp, cholesterol, fbs, max_hr, angina, cigarettes]

    elif disease_name == 'diabetes':
        age = float(st.session_state.diabetes_age)
        weight = float(st.session_state.diabetes_weight)
        height = float(st.session_state.diabetes_height)
        bmi = weight / ((height / 100.0) ** 2)
        
        bp_tier_str = st.session_state.diabetes_bp_tier
        bp_tier = 1.0 if bp_tier_str == "High" else 0.0
        
        hba1c_str = st.session_state.diabetes_hba1c
        if "Normal" in hba1c_str:
            hba1c = 0.0
        elif "Prediabetic" in hba1c_str:
            hba1c = 1.0
        else:
            hba1c = 2.0
            
        thirst = 1.0 if st.session_state.diabetes_thirst == "Yes" else 0.0
        fam_hist = 1.0 if st.session_state.diabetes_fam_hist == "Yes" else 0.0
        features = [age, bmi, bp_tier, hba1c, thirst, fam_hist]

    elif disease_name == 'migraine':
        frequency = float(st.session_state.migraine_frequency)
        duration = float(st.session_state.migraine_duration)
        
        pain_char_str = st.session_state.migraine_pain_char
        pain_char_map = {"Throbbing/Pulsating": 0.0, "Dull Ache": 1.0, "Sharp/Stabbing": 2.0}
        pain_char = pain_char_map[pain_char_str]
        
        visual_aura = 1.0 if st.session_state.migraine_visual_aura == "Yes" else 0.0
        sensory = 1.0 if st.session_state.migraine_sensory == "Yes" else 0.0
        
        sleep_str = st.session_state.migraine_sleep
        sleep_map = {"Severe Insomnia": 0.0, "Fragmented Rest": 1.0, "Optimal Rest": 2.0}
        sleep = sleep_map[sleep_str]
        features = [frequency, duration, pain_char, visual_aura, sensory, sleep]

    elif disease_name == 'kidney':
        hydration_str = st.session_state.kidney_hydration
        if "Critically Low" in hydration_str:
            hydration = 0.0
        elif "Moderate" in hydration_str:
            hydration = 1.0
        else:
            hydration = 2.0
            
        sodium = 1.0 if st.session_state.kidney_sodium == "High Processed Salt Intake" else 0.0
        
        protein_str = st.session_state.kidney_protein
        protein_map = {"Daily": 0.0, "2-3 Times a Week": 1.0, "Rarely/Vegetarian": 2.0}
        protein = protein_map[protein_str]
        
        caffeine = float(st.session_state.kidney_caffeine)
        uti = 1.0 if st.session_state.kidney_uti == "Yes" else 0.0
        genetic = 1.0 if st.session_state.kidney_genetic == "Yes" else 0.0
        features = [hydration, sodium, protein, caffeine, uti, genetic]

    elif disease_name == 'thyroid':
        sex_str = st.session_state.thyroid_sex
        sex = 0.0 if sex_str == "Female" else 1.0
        
        weight_flux_str = st.session_state.thyroid_weight_flux
        weight_flux_map = {"Sudden Unprompted Weight Gain": 0.0, "Sudden Unprompted Weight Loss": 1.0, "Stable": 2.0}
        weight_flux = weight_flux_map[weight_flux_str]
        
        goiter = 1.0 if st.session_state.thyroid_goiter == "Visible/Felt Swelling" else 0.0
        
        fatigue_str = st.session_state.thyroid_fatigue
        fatigue_map = {"Severe Lethargy": 0.0, "Moderate Fatigue": 1.0, "Normal Energy": 2.0}
        fatigue = fatigue_map[fatigue_str]
        
        temp_str = st.session_state.thyroid_temp
        temp_map = {"Intolerant to Cold": 0.0, "Intolerant to Heat": 1.0, "Normal Tolerance": 2.0}
        temp = temp_map[temp_str]
        
        tsh_str = st.session_state.thyroid_tsh
        tsh_map = {"Normal Baselines": 0.0, "Elevated Suspected Hypo": 1.0, "Depressed Suspected Hyper": 2.0}
        tsh = tsh_map[tsh_str]
        features = [sex, weight_flux, goiter, fatigue, temp, tsh]

    try:
        new_feats = [float(x) for x in features]
        if disease_name == 'heart':
            model = get_model('heart', HEART_MODEL_PATH)
            cols = ['Age', 'Sex', 'Resting BP', 'Cholesterol', 'Fasting Blood Sugar', 'Max HR', 'Exercise Angina', 'Cigarettes Smoked']
        elif disease_name == 'diabetes':
            model = get_model('diabetes', DIABETES_MODEL_PATH)
            cols = ['Age', 'BMI', 'Blood Pressure Tier', 'HbA1c Equivalent', 'Polydipsia Symptoms', 'Family History']
        elif disease_name == 'migraine':
            model = get_model('migraine', MIGRAINE_MODEL_PATH)
            cols = ['Headache Frequency', 'Pain Duration', 'Pain Character', 'Visual Aura', 'Sensory Sensitivity', 'Sleep Disruptions']
        elif disease_name == 'kidney':
            model = get_model('kidney', KIDNEYSTONE_MODEL_PATH)
            cols = ['Hydration Volume', 'Sodium Load', 'Protein Frequency', 'Caffeine Intake', 'UTI History', 'Genetic Lineage']
        elif disease_name == 'thyroid':
            model = get_model('thyroid', THYROID_MODEL_PATH)
            cols = ['Sex', 'Weight Flux', 'Goiter Palpation', 'Fatigue Impact', 'Temperature Intolerance', 'TSH Equivalent']
        else:
            raise ValueError(f"Unknown disease system: {disease_name}")
            
        if model is not None:
            feats_df = pd.DataFrame([new_feats], columns=cols)
            pred = int(model.predict(feats_df)[0])
            prob = float(model.predict_proba(feats_df)[0][1])
            return pred, prob
    except Exception:
        pass
        
    # Safe rule-based fallback if pickle loading fails
    try:
        floats = [float(x) for x in features]
        if disease_name == 'heart':
            age, sex, resting_bp, chol, fbs, max_hr, angina, cigarettes = floats
            pred = 1 if (age > 55 and cigarettes > 10) or (max_hr < 130 and angina == 1.0) or resting_bp >= 2.0 else 0
            prob = 0.85 if pred == 1 else 0.15
            return pred, prob
        elif disease_name == 'diabetes':
            age, bmi, bp, hba1c, thirst, fam_hist = floats
            pred = 1 if hba1c >= 1.0 or (bmi > 28.0 and thirst == 1.0) or (age > 50 and bp == 1.0) else 0
            prob = 0.78 if pred == 1 else 0.18
            return pred, prob
        elif disease_name == 'migraine':
            freq, duration, character, aura, sensory, sleep = floats
            pred = 1 if freq > 10 or aura == 1.0 or (duration > 24 and sensory == 1.0) else 0
            prob = 0.80 if pred == 1 else 0.20
            return pred, prob
        elif disease_name == 'kidney':
            hydration, sodium, protein, caffeine, uti, genetic = floats
            pred = 1 if hydration == 0.0 or sodium == 1.0 or uti == 1.0 or genetic == 1.0 else 0
            prob = 0.70 if pred == 1 else 0.22
            return pred, prob
        elif disease_name == 'thyroid':
            sex, weight_flux, goiter, fatigue, temp, tsh = floats
            pred = 1 if goiter == 1.0 or tsh >= 1.0 or (weight_flux < 2.0 and fatigue < 2.0) else 0
            prob = 0.82 if pred == 1 else 0.25
            return pred, prob
    except Exception:
        return 0, 0.10
# === NEW: INPUT RESET MECHANISM END ===
