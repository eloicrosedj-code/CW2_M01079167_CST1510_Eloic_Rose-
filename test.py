import google.generativeai as genai

genai.configure(api_key="AIzaSyA-AJtycwY-2RCkThOik-eN0ybnk7AC3-g")

for m in genai.list_models():
    print(m.name, "=>", m.supported_generation_methods)