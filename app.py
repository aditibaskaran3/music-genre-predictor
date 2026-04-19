import streamlit as st
import numpy as np
import pickle

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Genre mapping (EDIT if needed)
genre_dict = {
    0: "Pop",
    1: "Rock",
    2: "Jazz",
    3: "Hip-Hop",
    4: "Classical",
    5: "Electronic",
    6: "Blues",
    7: "Country"
}

# Title
st.title("🎵 Music Genre Predictor")

# Input sliders
danceability = st.slider("Danceability", 0.0, 1.0)
energy = st.slider("Energy", 0.0, 1.0)
loudness = st.slider("Loudness", -60.0, 0.0)
speechiness = st.slider("Speechiness", 0.0, 1.0)
acousticness = st.slider("Acousticness", 0.0, 1.0)
instrumentalness = st.slider("Instrumentalness", 0.0, 1.0)
liveness = st.slider("Liveness", 0.0, 1.0)
valence = st.slider("Valence", 0.0, 1.0)
tempo = st.slider("Tempo", 50, 200)

# Predict button
if st.button("Predict Genre"):
    features = np.array([[danceability, energy, loudness, speechiness,
                          acousticness, instrumentalness, liveness,
                          valence, tempo]])

    prediction = model.predict(features)

    # Convert number to genre
    genre = genre_dict.get(prediction[0], "Unknown")

    st.success(f"Predicted Genre: {genre}")