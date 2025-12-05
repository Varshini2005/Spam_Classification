import streamlit as st
import pickle


model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


st.set_page_config(
    page_title="Email Spam Detector",
    page_icon="📧",
    layout="centered"
)

st.markdown("""
    <style>
        .title {
            font-size: 40px;
            font-weight: 700;
            text-align: center;
            color: #2E86C1;
            margin-bottom: 10px;
        }
        .subtitle {
            text-align: center;
            color: #555;
            font-size: 18px;
            margin-bottom: 30px;
        }
        .result-box {
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            margin-top: 20px;
        }
        .spam {
            background-color: #FDEDEC;
            border-left: 10px solid #CB4335;
        }
        .ham {
            background-color: #E8F8F5;
            border-left: 10px solid #1ABC9C;
        }
    </style>
""", unsafe_allow_html=True)


st.markdown('<div class="title">📧 Email Spam Detection</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Identify whether an email is SPAM or SAFE</div>', unsafe_allow_html=True)

# INPUT SECTION

user_input = st.text_area(
    "Enter the email text below:",
    height=150,
    placeholder="Type or paste an email here..."
)


# PREDICTION BUTTON

if st.button("🔍 Analyze Email"):
    
    if user_input.strip() == "":
        st.warning("Please enter some text to classify.")
    else:
        features = vectorizer.transform([user_input])
        prediction = model.predict(features)

        # ---------------------------------------
        # RESULT UI
        # ---------------------------------------
        if prediction[0] == 0:
            # SPAM
            st.markdown(
                '<div class="result-box spam"><h3>🚨 Spam Detected!</h3><p>This email is likely spam.</p></div>',
                unsafe_allow_html=True
            )
            

        else:
            # HAM
            st.markdown(
                '<div class="result-box ham"><h3>✔ Safe Email</h3><p>This email looks legitimate.</p></div>',
                unsafe_allow_html=True
            )
            

st.markdown("<br><br><center>Made with ❤️ using Streamlit</center>", unsafe_allow_html=True)
