import os
from dotenv import load_dotenv
import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_sql_agent
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from langchain.chains import create_sql_query_chain
from langchain_community.utilities import SQLDatabase  
import base64


st.set_page_config(page_title="SQL Rag", page_icon="logo.png", layout="wide")
# Function to convert the image to Base64 encoding
def get_img_as_base64(file):
    with open(file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Convert the local image to Base64
background_img = get_img_as_base64("back1.jpeg")
# Inject CSS into the Streamlit app
page_bg_img = f"""
<style>
[data-testid="stAppViewContainer"] {{
    background-image: url("data:image/jpeg;base64,{background_img}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}}
.st-emotion-cache-1104ytp {{
    font-family: "Source Sans Pro", sans-serif;
    font-size: 1rem;
    margin-bottom: -1rem;
    color: rgb(255 255 255);
}}
p, ol, ul, dl {{
    margin: 0px 0px 1rem;
    padding: 0px;
    font-size: 1rem;
    color: white;
    font-weight: 400;
}}
.st-emotion-cache-1r4qj8v {{
    position: absolute;
    background: rgb(255 121 121);
    color: rgb(49, 51, 63);
    inset: 0px;
    color-scheme: light;
    overflow: hidden;
    color: yellow;
    content-visibility: visible;
}}




</style>
"""


        
   


# Apply the CSS
st.markdown(page_bg_img, unsafe_allow_html=True)







# Add custom CSS to style the sidebar
st.markdown(
    """
    <style>

            [data-testid="stHeader"] {
            display: none;
        
        }


           [data-testid="stSidebar"] {
            background-color: #388ecb; /* Example background color */
            border: 2px solid white; /* Add white border */
            border-radius: 10px; /* Optional: Add rounded corners */
            padding: 10px; /* Optional: Add padding for spacing */
        }
    

    
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar content
with st.sidebar:
    st.image("logo.png", use_container_width=True)
    
    # Displaying the subheader with custom styling
    st.markdown(
    '<p style="color:white; font-size:16px; font-weight:bold;"><i>Rag Using React Agent</i></p>', 
    unsafe_allow_html=True
)
    

    # HTML and CSS for the GitHub button
    github_button_html = """
    <div style="text-align: center; margin-top: 50px;">
        <a class="button" href="https://github.com/Munsif311" target="_blank" rel="noopener noreferrer">Visit my GitHub</a>
    </div>

    <style>
        /* Button styles */
        .button {
            display: inline-block;
            padding: 10px 20px;
            background-color: #ffc107;
            color: black;
            text-decoration: none;
            border-radius: 20px;
            text-align: center;
            cursor: pointer;
            transition: background-color 0.3s ease;
        }
        .button:hover {
            background-color: #000345;
            color: white;
            text-decoration: none; 
        }
    </style>
    """

    # Display the GitHub button in the sidebar
    st.markdown(github_button_html, unsafe_allow_html=True)
    
    # Footer HTML and CSS
    footer_html = """
    <div style="padding:10px; text-align:center;margin-top: 10px;">
        <p style="font-size:20px; color:white;">Created by Munsif Khan</p>
    </div>
    """

    # Display footer in the sidebar
    st.markdown(footer_html, unsafe_allow_html=True)


















# Load environment variables
load_dotenv()
DB_PATH = os.getenv("DB_PATH")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Initialize database and model
db = SQLDatabase.from_uri(f"sqlite:///{DB_PATH}")
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)

# Create SQL agent
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True
)


st.title(" SQL RAG Chatbot with Gemini + SQLite")

user_query = st.text_input("Ask me anything about your dataset:")

if st.button("Run Query"):
    if user_query.strip():
        with st.spinner("Analyzing your question and running query..."):
            try:
                response = agent_executor.invoke({"input": user_query})
                st.subheader("✅ Answer:")
                st.write(response["output"])
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a valid question.")
