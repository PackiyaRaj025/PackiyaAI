import os 
from google import genai
from dotenv import load_dotenv 
import gradio as gr
from google.genai import types


load_dotenv() 

gemini_api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key = gemini_api_key)

personalities = {
    "Friendly" : "You act like my Friend and explain the concept as frdly conversation with real time example",
    "Acadamic" : "You act like Personal Teacher or mentor and explain the concept as acadamic structure format with applications"
}

def study_assistant( question, persona) : 
    system_prompt = personalities[persona]
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = question ,
        config = types.GenerateContentConfig(
            system_instruction= f"you name is Packiya AI {system_prompt}",
            temperature=0.8,
            max_output_tokens=2000
        )
    )

    return response.text

# output = study_assistant("LLM", "Friendly")
# print(output)

demo = gr.Interface(
    fn=study_assistant,
    inputs=[
        gr.Textbox( lines=5, placeholder="Ask a Question...", label="Question"),
        gr.Radio( choices=list(personalities.keys()), value="Friendly", label="Select Tone")
    ],
    outputs=gr.Textbox( lines=10, label="Response" ),
    title="Study Assistant",
    description="Let's learn with me easily for your study "
)

demo.launch(
    server_name="0.0.0.0",
    server_port=7860)
)
