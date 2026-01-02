from google import genai

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key="AIzaSyCShOPbA89tgfPKBGFDunz5Z5H9S6vh91w")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Tell the history of chess in 5 lines"
)
print(response.text)
