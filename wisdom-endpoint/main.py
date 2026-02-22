from fastapi import FastAPI, Response
import random
import os

app = FastAPI()

def get_random_quote():
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "quotes.txt")
    
    try:
        if not os.path.exists(file_path):
            return "quotes.txt not found."
            
        with open(file_path, "r", encoding="utf-8") as f:
            quotes = [line.strip().strip('"') for line in f if line.strip()]
            
        return random.choice(quotes) if quotes else "Wisdom database empty."
    except Exception as e:
        return f"Error: {str(e)}"

@app.get("/")
@app.get("/quote.svg")
def get_quote():
    quote = get_random_quote()
    
    safe_quote = quote.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    
    svg_content = f'''
    <svg width="600" height="150" viewBox="0 0 600 150" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="2" y="2" width="596" height="146" rx="12" fill="#0d1117" stroke="#2ea043" stroke-width="2"/>
        <foreignObject x="20" y="10" width="560" height="130">
            <div xmlns="http://www.w3.org/1999/xhtml" style="color: #2ea043; font-family: 'Fira Code', monospace; font-size: 15px; text-align: center; display: flex; flex-direction: column; justify-content: center; height: 100%; overflow: hidden;">
                <p style="margin: 0; padding: 0 10px; line-height: 1.4;">
                    <span style="color: #33F78E;">&gt;</span> "{safe_quote}"
                </p>
                <p style="text-align: right; color: #58a6ff; font-size: 12px; margin-top: 8px; font-style: italic;">— Cyber Sun Tzu</p>
            </div>
        </foreignObject>
    </svg>
    '''
    headers = {
        "Cache-Control": "no-cache, no-store, must-revalidate",
        "Pragma": "no-cache",
        "Expires": "0"
    }
    return Response(content=svg_content, media_type="image/svg+xml", headers=headers)