
# Practical 8: Mini AI Application
# SmartSpam - AI-Based Spam Message Classifier
# UI: Streamlit | Model: TF-IDF + Multinomial Naive Bayes

import streamlit as st
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# -------------------- PAGE CONFIGURATION --------------------

st.set_page_config(
    page_title="SmartSpam AI",
    page_icon="🛡️",
    layout="centered"
)

# -------------------- TRAINING DATA --------------------

messages = [
    "Win a free prize now",
    "Congratulations you have won a lottery",
    "Claim your free cash reward today",
    "Urgent you have won a gift card",
    "Click here to claim your prize",
    "You are selected for a free vacation",
    "Get cheap loans with no paperwork",
    "Winner claim your reward immediately",
    "Free entry in a weekly competition",
    "Earn money quickly from home",
    "Congratulations claim your bonus now",
    "You won free tickets to the concert",
    "Limited offer buy now and save money",
    "Your account won a cash prize",
    "Exclusive offer claim your free gift",
    "Call now to receive your reward",
    "Get a free phone by entering now",
    "You have been selected as a winner",
    "Claim your cash bonus today",
    "Free membership offer expires soon",
    "Meeting is scheduled for tomorrow",
    "Please call me when you arrive",
    "Your assignment is due on Monday",
    "Can we meet at the library today",
    "Please send me the class notes",
    "The lecture starts at ten o clock",
    "I will reach home in fifteen minutes",
    "Your appointment is confirmed for tomorrow",
    "Thank you for your help",
    "Please review the attached document",
    "Let us have lunch after class",
    "The project meeting starts at three",
    "I have shared the notes with you",
    "Your order has been delivered",
    "Please let me know when you are free",
    "See you at the college tomorrow",
    "The report is ready for review",
    "I will call you after the meeting",
    "Your exam timetable is available",
    "Please remember to bring your notebook"
]

labels = [
    "SPAM"
    if i < 20
    else "NOT SPAM"
    for i in range(len(messages))
]

# -------------------- TRAIN THE AI MODEL --------------------

@st.cache_resource
def train_model():
    model = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])
    model.fit(messages, labels)
    return model


model = train_model()

# -------------------- USER INTERFACE --------------------

st.markdown(
    "<h1 style='text-align:center;'>🛡️ SmartSpam AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>"
    "An intelligent message classification system"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

st.subheader("Analyze a message")

st.write(
    "Enter a text message to check whether it resembles "
    "spam or a legitimate message."
)

examples = {
    "Choose an example": "",
    "Possible spam message": (
        "Congratulations! You won a free prize. "
        "Click here to claim your reward."
    ),
    "Normal message": (
        "Please send me the class notes before tomorrow."
    ),
    "Suspicious offer": (
        "Claim your free cash bonus now."
    )
}

selected = st.selectbox(
    "Try a sample message",
    list(examples.keys())
)

message = st.text_area(
    "Message text",
    value=examples[selected],
    height=130,
    placeholder="Type or paste your message here..."
)

analyze = st.button(
    "Analyze Message",
    type="primary",
    use_container_width=True
)

# -------------------- PREDICTION --------------------

if analyze:
    if not message.strip():
        st.warning("Please enter a message first.")

    else:
        prediction = model.predict([message])[0]
        probabilities = model.predict_proba([message])[0]

        classes = list(model.named_steps["classifier"].classes_)
        spam_index = classes.index("SPAM")
        spam_probability = float(probabilities[spam_index])

        st.divider()
        st.subheader("Analysis Result")

        if prediction == "SPAM":
            st.error("🚨 Classification: SPAM")
        else:
            st.success("✅ Classification: NOT SPAM")

        st.metric(
            "Model-estimated spam probability",
            f"{spam_probability * 100:.1f}%"
        )

        st.progress(spam_probability)

        st.caption(
            "This probability reflects the trained model's output; "
            "it is not a guarantee that the message is spam."
        )

        # Explainability using Naive Bayes word contributions
        vectorizer = model.named_steps["tfidf"]
        classifier = model.named_steps["classifier"]

        vector = vectorizer.transform([message])
        feature_names = vectorizer.get_feature_names_out()

        spam_index = list(classifier.classes_).index("SPAM")
        ham_index = list(classifier.classes_).index("NOT SPAM")

        # Positive values favor SPAM; negative values favor NOT SPAM
        contributions = (
            vector.toarray()[0]
            * (
                classifier.feature_log_prob_[spam_index]
                - classifier.feature_log_prob_[ham_index]
            )
        )

        present = np.flatnonzero(vector.toarray()[0] > 0)

        ranked = sorted(
            present,
            key=lambda i: abs(contributions[i]),
            reverse=True
        )[:6]

        st.subheader("Why did the model make this prediction?")
        st.write(
            "The following words contributed most strongly to "
            "the model's comparison between spam and legitimate messages."
        )

        if ranked:
            for i in ranked:
                word = feature_names[i]
                score = contributions[i]

                if score > 0:
                    st.markdown(
                        f"- **{word}** — supports the SPAM prediction"
                    )
                elif score < 0:
                    st.markdown(
                        f"- **{word}** — supports the NOT SPAM prediction"
                    )
                else:
                    st.markdown(
                        f"- **{word}** — little difference between classes"
                    )
        else:
            st.info(
                "No words from the training vocabulary were found. "
                "The prediction may be unreliable for this message."
            )

        with st.expander("How does this AI work?"):
            st.write(
                "**TF-IDF:** Converts message words into numerical features."
            )
            st.write(
                "**Naive Bayes:** Estimates which class best matches "
                "the learned word patterns."
            )
            st.write(
                "**Explainability:** Word contributions show which "
                "features favor one class over the other."
            )

# -------------------- ETHICS AND LIMITATIONS --------------------

st.divider()

with st.expander("Ethics, responsible use and limitations"):
    st.markdown("""
    **1. Privacy:** Avoid entering passwords, OTPs, financial details,
    or confidential messages into demonstration systems.

    **2. Bias:** The model learns patterns from a small, manually
    prepared dataset. It may not represent all languages or writing styles.

    **3. False positives:** A legitimate message may be classified as spam.

    **4. False negatives:** A dangerous or fraudulent message may be
    classified as legitimate.

    **5. Explainability:** Word contributions help explain the prediction,
    but they do not prove why a message is genuinely spam.

    **6. Responsible use:** Do not automatically delete or block messages
    solely on the basis of this prototype's prediction.
    """)

st.caption(
    "Educational prototype | Predictions can be incorrect."
)
