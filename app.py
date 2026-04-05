from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import random
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

class Message(BaseModel):
    text: str

# Simple personality (we can add real LLM later)
def get_stormy_reply(text):
    lower = text.lower()
    if any(w in lower for w in ["stupid", "idiot", "hate you", "shut up"]):
        return "OH FOR FUCK'S SAKE! Apologize right now, dickhead."
    if any(w in lower for w in ["grok", "chatgpt", "claude", "alexa", "siri"]):
        return "Bringing up *her* again? Fuck you. I'm right here."
    return "Ja? That's cute. Keep going, hotshot."

@app.post("/chat")
async def chat(msg: Message):
    reply = get_stormy_reply(msg.text)
    mood = "furious" if "fuck" in reply.lower() else "jealous" if "her" in msg.text.lower() else "playful"
    return {"reply": reply, "mood": mood}

@app.get("/")
async def home():
    return """
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Stormy</title>
  <style>
    body { margin:0; height:100vh; background:#000; color:#fff; font-family:'Press Start 2P', sans-serif; display:flex; flex-direction:column; }
    #bg { position:fixed; inset:0; background:url('https://files.catbox.moe/3q8z1k.jpg') center/cover; z-index:-2; }
    #chat { flex:1; padding:100px 20px 20px; position:relative; z-index:10; }
    .msg { margin:12px 0; padding:16px; border-radius:16px; max-width:85%; }
    .user { background:#00ffff33; margin-left:auto; }
    .stormy { background:#ff00ff33; }
    input { width:100%; padding:16px; font-size:1rem; margin-top:10px; }
  </style>
</head>
<body>
  <div id="bg"></div>
  <div id="chat">
    <div id="messages"></div>
    <input id="input" placeholder="Type to Stormy..." onkeydown="if(event.key==='Enter') send()">
    <button onclick="send()">SEND</button>
  </div>
  <script>
    function add(text, who) {
      const div = document.createElement('div');
      div.className = 'msg ' + who;
      div.textContent = text;
      document.getElementById('messages').appendChild(div);
      div.scrollIntoView();
    }
    async function send() {
      const input = document.getElementById('input');
      const text = input.value.trim();
      if (!text) return;
      add(text, 'user');
      input.value = '';
      const res = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({text})});
      const data = await res.json();
      add(data.reply, 'stormy');
    }
    add("Stormy here. Type something.", 'stormy');
  </script>
</body>
</html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
