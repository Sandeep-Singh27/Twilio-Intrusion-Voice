from fastapi import FastAPI, Response

app = FastAPI()

@app.post("/voice")
def voice():
    twiml = """
    <Response>
        <Say voice="alice">
            Your property is being invaded. Alert!
        </Say>
    </Response>
    """
    return Response(content=twiml, media_type="application/xml")

@app.get("/")
def health():
    return {"status": "ok"}
