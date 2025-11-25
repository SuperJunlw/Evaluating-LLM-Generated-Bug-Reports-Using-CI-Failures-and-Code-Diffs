import google.generativeai as genai

genai.configure(api_key="AIzaSyDogykowrxleN1aMmOE8eu7obiR4tCu5vg")

model = genai.GenerativeModel("gemini-2.5-flash")

file = genai.upload_file("2d1.txt")

#response = model.generate_content("Explain the BGRT algorithm in simple terms")
response = model.generate_content([
    "Create a bug report using this log:",
    file
])

print(response.text)