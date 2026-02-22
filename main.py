from fastapi import FastAPI

app = FastAPI()


@app.get("/llm/{prompt}")
async def read_root(prompt):
    #crear una logica para comunicarme con el llm
    from google import genai

    # The client gets the API key from the environment variable `GEMINI_API_KEY`.
    client = genai.Client(api_key="AIzaSyBNK0sPvxyTiDsZ47ItLQ5UwDJIlA5zwd0")

    response = client.models.generate_content(
        model="gemini-3-flash-preview", contents=prompt
    )
    print(response.text)

    return {"respuesta": + prompt.text}

