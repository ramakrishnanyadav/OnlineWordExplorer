import nltk
nltk.download('wordnet', quiet=True)
from nltk.corpus import wordnet
import streamlit as st
import wikipedia
from PyDictionary import PyDictionary
from nltk.corpus import wordnet

# Ensure NLTK wordnet is downloaded
import nltk
nltk.download('wordnet')

# Page config
st.set_page_config(page_title="Online Word Explorer", page_icon="🌐", layout="centered")

# Title
st.markdown(
    "<h1 style='text-align: center; color: #4B0082; font-family: Verdana;'>🌐 Online Word Explorer</h1>",
    unsafe_allow_html=True
)

# Word input
word = st.text_input("Enter a word:", placeholder="Type a word here...")

if word:
    dictionary = PyDictionary()
    
    # Get definition (try PyDictionary first, fallback to WordNet)
    definition = dictionary.meaning(word)
    if not definition:
        synsets = wordnet.synsets(word)
        if synsets:
            definition = {"WordNet": [syn.definition() for syn in synsets[:3]]}  # first 3 meanings
        else:
            definition = None

    # Get Wikipedia summary safely
    try:
        wiki_summary = wikipedia.summary(word, sentences=3, auto_suggest=False)
    except wikipedia.DisambiguationError as e:
        wiki_summary = f"Multiple results found: {', '.join(e.options[:5])}..."
    except wikipedia.PageError:
        wiki_summary = "No summary found."
    except Exception:
        wiki_summary = "No summary found."

    # Definition container
    st.markdown(
        f"""
        <div style="
            border: 2px solid #4B0082; 
            border-radius: 12px; 
            padding: 20px; 
            background-color: #F3E5F5;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        ">
        <h3 style='color: #4B0082;'>📖 Definition:</h3>
        {''.join([f"<b>{pos}:</b> {', '.join(defs)}<br>" for pos, defs in definition.items()]) if definition else "No dictionary definition found."}
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Summary container with book icon
    st.markdown(
        f"""
        <div style="
            border: 2px solid #FF8C00; 
            border-radius: 12px; 
            padding: 20px; 
            background-color: #FFF3E0;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        ">
        <h3 style='color: #FF8C00;'>📚 Generated Summary:</h3>
        {wiki_summary}
        </div>
        """,
        unsafe_allow_html=True
    )
