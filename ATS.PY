import streamlit as st
from PIL import Image
import pytesseract
import re
import pandas as pd

# Skills database
df = pd.DataFrame({
    "required_skill": [
        "Python","SQL","Machine Learning","Deep Learning","NLP",
        "Tableau","Power BI","Pandas","NumPy","Scikit-learn","XGBoost"
    ]
})

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def clean_text(text):
    text = text.lower()
    text = re.sub('[^a-z\s]', ' ', text)
    return text

def main():
    st.title("ATS SCORE CHECKER")

    image_file = st.file_uploader("Upload Resume", type=['jpg','png','jpeg'])

    if st.button("Analyze"):
        if image_file is not None:

            img = Image.open(image_file)

            text = pytesseract.image_to_string(img)

            clean = clean_text(text)

            found_skills = []

            for skill in df["required_skill"]:
                if skill.lower() in clean:
                    found_skills.append(skill)

            # ATS SCORE
            score = (len(found_skills) / len(df)) * 100

            st.subheader("ATS SCORE")
            st.success(f"{score:.2f}%")

        else:
            st.warning("Upload a resume first")

main()