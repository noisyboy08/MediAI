from flask import Flask, request, render_template
import numpy as np
import pandas as pd
import pickle

# flask app
app = Flask(__name__)

# Load datasets ============================================
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

sym_des = pd.read_csv(os.path.join(BASE_DIR, "datasets", "symtoms_df.csv"))
precautions = pd.read_csv(os.path.join(BASE_DIR, "datasets", "precautions_df.csv"))
workout = pd.read_csv(os.path.join(BASE_DIR, "datasets", "workout_df.csv"))
description = pd.read_csv(os.path.join(BASE_DIR, "datasets", "description.csv"))
medications = pd.read_csv(os.path.join(BASE_DIR, "datasets", "medications.csv"))
diets = pd.read_csv(os.path.join(BASE_DIR, "datasets", "diets.csv"))

# Clean up column names by stripping any leading/trailing spaces
workout.columns = workout.columns.str.strip()
precautions.columns = precautions.columns.str.strip()
description.columns = description.columns.str.strip()
medications.columns = medications.columns.str.strip()
diets.columns = diets.columns.str.strip()

# Load the machine learning model ====================================
svc = pickle.load(open(os.path.join(BASE_DIR, "models", "svc_updated.pkl"), 'rb'))

# ========================================================
# Helper functions
# ============================
def helper(dis):
    # Retrieve description
    desc = description[description['Disease'] == dis]['Description'].values
    if len(desc) > 0:
        desc = desc[0]
    else:
        desc = "Description not available."

    # Retrieve precautions
    pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']].values.flatten()
    pre = [x for x in pre if str(x) != 'nan']  # Remove 'nan' values from list

    # Retrieve medications
    med_raw = medications[medications['Disease'] == dis]['Medication'].values.flatten()
    med = []
    for x in med_raw:
        if str(x) != 'nan':
            if str(x).startswith('[') and str(x).endswith(']'):
                import ast
                try:
                    med.extend(ast.literal_eval(x))
                except Exception:
                    med.append(x)
            else:
                med.append(x)

    # Retrieve diet
    die = diets[diets['Disease'] == dis]['Diet'].values.flatten()
    die = [x for x in die if str(x) != 'nan']  # Remove 'nan' values from list

    # Retrieve workout
    wrkout = workout[workout['disease'] == dis]['workout'].values.flatten()
    wrkout = [x for x in wrkout if str(x) != 'nan']  # Remove 'nan' values from list

    return desc, pre, med, die, wrkout

# Update symptoms_dict to match the model training features (Keeping original 20 symptoms for compatibility with model)
symptoms_dict = {
    'runny_nose': 0,
    'sneezing': 1,
    'cough': 2,
    'fever': 3,
    'fatigue': 4,
    'muscle_aches': 5,
    'nausea': 6,
    'vomiting': 7,
    'diarrhea': 8,
    'headache': 9,
    'sensitivity_to_light': 10,
    'wheezing': 11,
    'shortness_of_breath': 12,
    'excessive_thirst': 13,
    'frequent_urination': 14,
    'joint_pain': 15,
    'stiffness': 16,
    'swelling': 17,
    'chest_pain': 18,
    'weakness': 19
}

# Mapping disease codes to their names (adjusted based on the dataset)
diseases_list = {
    0: 'Common Cold',
    1: 'Flu (Influenza)',
    2: 'Food Poisoning',
    3: 'Migraine',
    4: 'Asthma',
    5: 'Diabetes',
    6: 'Arthritis',
    7: 'Pneumonia',
    8: 'Anemia',
    9: 'Allergies'
}

# Model prediction function
def get_predicted_value(patient_symptoms):
    input_vector = np.zeros(len(symptoms_dict))  # Initialize the input vector with zeros
    for item in patient_symptoms:
        if item in symptoms_dict:  # Ensure the symptom is in the dictionary
            input_vector[symptoms_dict[item]] = 1
    # Make prediction using the SVC model
    predicted_disease_code = svc.predict([input_vector])[0]
    return diseases_list[predicted_disease_code]

# Creating routes ==========================================
@app.route("/")
def index():
    return render_template("index.html")

@app.route('/predict', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        if symptoms == "Symptoms" or not symptoms:
            message = "Please provide valid symptoms or check for any spelling errors."
            return render_template('index.html', message=message)
        else:
            # Split the user's input into a list of symptoms
            user_symptoms = [s.strip() for s in symptoms.split(',')]
            user_symptoms = [symptom.strip("[]' ") for symptom in user_symptoms]
            # Get the predicted disease
            predicted_disease = get_predicted_value(user_symptoms)
            # Fetch additional information related to the predicted disease
            dis_des, precautions, medications, rec_diet, workout = helper(predicted_disease)

            return render_template('index.html', predicted_disease=predicted_disease, dis_des=dis_des,
                                   my_precautions=precautions, medications=medications, my_diet=rec_diet,
                                   workout=workout, symptoms=symptoms)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)
