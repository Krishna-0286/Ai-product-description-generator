import streamlit as st
from groq import Groq
from openai import OpenAI

# --------------------------------
# PAGE SETTINGS
# --------------------------------
st.set_page_config(
    page_title="AI Product Description Generator",
    page_icon="🛍️",
    layout="centered"
)

# --------------------------------
# GROQ API KEY SETUP
# --------------------------------
# Safely fetch the API key from Streamlit secrets
try:
    api_key = st.secrets["GROQ_API_KEY"]
except KeyError:
    st.error("🚨 API Key not found! Please add GROQ_API_KEY to your `.streamlit/secrets.toml` file.")
    st.stop()

# Create Groq Client
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# --------------------------------
# TITLE
# --------------------------------
st.title("🛍️ AI Product Description Generator")

st.write(
    "Generate professional product descriptions using AI"
)

# --------------------------------
# INPUTS
# --------------------------------
product_name = st.text_input("Product Name")

brand = st.text_input("Brand Name")

category = st.selectbox(
    "Category",
    [
        "Mobile",
        "Laptop",
        "Headphones",
        "Shoes",
        "Watch",
        "Other"
    ]
)

price = st.text_input("Price")

features = st.text_area(
    "Main Features",
    placeholder="Example: 48MP Camera, 5000mAh Battery"
)

target_audience = st.selectbox(
    "Target Audience",
    [
        "Students",
        "Professionals",
        "Gamers",
        "Everyone"
    ]
)

tone = st.selectbox(
    "Description Tone",
    [
        "Professional",
        "Friendly",
        "Luxury",
        "Premium"
    ]
)

# --------------------------------
# BUTTON
# --------------------------------
generate_button = st.button("Generate Description")

# --------------------------------
# GENERATE DESCRIPTION
# --------------------------------
if generate_button:

    if (
        not product_name or
        not brand or
        not price or
        not features
    ):
        st.error("Please fill all fields")

    else:
        prompt = f"""
        Generate a professional Flipkart-style product description.

        Product Name: {product_name}
        Brand: {brand}
        Category: {category}
        Price: {price}
        Features: {features}
        Target Audience: {target_audience}
        Tone: {tone}

        Requirements:
        - Under 120 words
        - SEO friendly
        - Attractive
        - Human readable
        """

        with st.spinner("Generating Description..."):
            
            try:
                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.7
                )

                output = response.choices[0].message.content

                st.success("Description Generated Successfully!")

                st.subheader("Generated Description")
                st.write(output)
                
            except Exception as e:
                st.error(f"⚠️ An error occurred while generating the description: {e}")