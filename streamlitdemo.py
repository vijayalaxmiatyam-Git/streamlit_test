import pandas as pd
import streamlit as st

# 1. Create the dataset
data = {
    'Income': [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    'Credit_Score': [600, 620, 610, 700, 730, 690, 720, 640, 710, 690],
    'Existing_Loan': [
        'Yes',
        'Yes',
        'No',
        'No',
        'No',
        'Yes',
        'No',
        'Yes',
        'No',
        'Yes',
    ],
    'Loan_Approved': [
        'No',
        'No',
        'No',
        'Yes',
        'Yes',
        'Yes',
        'Yes',
        'No',
        'Yes',
        'Yes',
    ],
}

df = pd.DataFrame(data)

# 2. Select features and target
X = df[['Income', 'Credit_Score', 'Existing_Loan']]
y = df['Loan_Approved']

# 3. Convert Categorical Data to 0 / 1 using LabelEncoder
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
X['Existing_Loan'] = le.fit_transform(X['Existing_Loan'])

# 4. Train the Decision Tree Model
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(criterion='gini', random_state=42)
model.fit(X, y)

# 5. Streamlit User Interface
st.title('Loan Approval Decision App')

name = st.text_input('Enter your name:')
income = st.text_input('Enter your income (in Lakhs):')
credt_score = st.text_input('Enter your Credit Score:')
existing_loan_input = st.text_input('Existing Loan? (Yes/No):')

# 6. Process and Predict on Submit
if st.button('Submit'):
  if not name or not income or not credt_score or not existing_loan_input:
    st.warning('Please fill in all the fields before submitting.')
  else:
    try:
      # Convert inputs to correct data types
      income_val = float(income)
      credit_val = int(credt_score)

      # Encode 'Yes'/'No' using the same LabelEncoder instance
      encoded_loan = le.transform([existing_loan_input.strip().capitalize()])[0]

      # Create DataFrame with exact column names used during training
      new_customer = pd.DataFrame({
          'Income': [income_val],
          'Credit_Score': [credit_val],
          'Existing_Loan': [encoded_loan],
      })

      # Make prediction
      prediction = model.predict(new_customer)[0]

      # Display result
      st.success(
          f'Thank you, {name}! Your information has been processed.\n\n'
          f'### Predicted Loan Status: **{prediction}**'
      )

    except Exception as e:
      st.error(
          f'An error occurred during prediction. Please check your inputs. (Error:'
          f' {e})'
      )
'''
st.title("Loan Approval decission")
# #st.write("stream lite is a open source application.")
name = st.text_input("enter your name :")
income = st.text_input("enter your income :")
score = st.text_input("enter your Score:")
if st.button("Submit"):
  st.success(f"Thank you {name}, your information has been submitted!")
# source /Users/shauryanagala/Python_AI_Project/projenv/bin/activate
# cd File_handling
# /Users/shauryanagala/Python_AI_Project/projenv/bin/streamlit run streamlite_test.py
'''
