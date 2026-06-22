"""Simple FastAPI web interface for eComBot."""

from fastapi import FastAPI, WebSocket
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import json
import asyncio

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def index():
    """Serve the main chat interface."""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>eComBot</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: Arial, sans-serif; 
                background-color: #f5f5f5; 
                padding: 20px;
            }
            .container {
                max-width: 800px;
                margin: 0 auto;
                background-color: white;
                border-radius: 8px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
                overflow: hidden;
                display: flex;
                flex-direction: column;
                height: 600px;
            }
            .header {
                background-color: #333;
                color: white;
                padding: 20px;
                border-bottom: 1px solid #ddd;
            }
            .header h1 { margin: 0; font-size: 24px; }
            .header p { margin: 5px 0 0 0; font-size: 14px; color: #ccc; }
            #chatArea { 
                flex: 1;
                border: 1px solid #ddd; 
                height: auto;
                overflow-y: auto; 
                padding: 15px;
                background-color: #fafafa;
            }
            .message {
                margin: 10px 0;
                padding: 10px;
                border-radius: 4px;
                line-height: 1.4;
                word-wrap: break-word;
            }
            .footer {
                border-top: 1px solid #ddd;
                padding: 15px;
                background-color: white;
                display: flex;
                gap: 10px;
            }
            input { 
                flex: 1;
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 4px;
                font-size: 14px;
            }
            input:focus {
                outline: none;
                border-color: #333;
                box-shadow: 0 0 4px rgba(51,51,51,0.2);
            }
            button { 
                padding: 10px 20px;
                background-color: #333;
                color: white;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                font-size: 14px;
                font-weight: bold;
            }
            button:hover { background-color: #555; }
            button:active { background-color: #222; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>eComBot</h1>
                <p>E-Commerce Assistant</p>
            </div>
            <div id="chatArea">
                <div class="message">
                    Welcome to eComBot
                </div>
                <div class="message">
                    I can help with:<br>
                    - Order tracking and management<br>
                    - Product discovery and recommendations<br>
                    - FAQ and warranty information<br>
                    - Pricing and availability
                </div>
            </div>
            <div class="footer">
                <input type="text" id="messageInput" placeholder="Type your message...">
                <button id="sendBtn" onclick="sendMessage()">Send</button>
            </div>
        </div>

        <script>
            const chatArea = document.getElementById('chatArea');
            const messageInput = document.getElementById('messageInput');
            const sendBtn = document.getElementById('sendBtn');

            messageInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') sendMessage();
            });

            async function sendMessage() {
                const message = messageInput.value.trim();
                if (!message) return;

                addMessage('User: ' + message);
                messageInput.value = '';

                try {
                    const response = await fetch('/api/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message })
                    });
                    const data = await response.json();
                    addMessage('Bot: ' + data.response);
                } catch (error) {
                    addMessage('Error: ' + error.message);
                }
            }

            function addMessage(text) {
                const div = document.createElement('div');
                div.className = 'message';
                div.textContent = text;
                chatArea.appendChild(div);
                chatArea.scrollTop = chatArea.scrollHeight;
            }
        </script>
    </body>
    </html>
    """


@app.post("/api/chat")
async def chat(request: dict):
    """Handle chat messages."""
    message = request.get("message", "").lower()

    # Simple keyword-based responses
    if any(word in message for word in ["order", "status", "track", "where"]):
        response = """Order Status

Order ID: ORD-001
Status: Shipped
Estimated Delivery: June 24, 2026
Customer: Demo User
Invoice: INV-001

Your package is on its way! You can track it using the order ID."""

    elif any(word in message for word in ["phone", "product", "buy", "show", "price", "recommend", "compare"]):
        response = """Product Recommendation

Samsung Galaxy A55
- Display: 6.6 inch 120Hz AMOLED
- RAM: 8GB
- Storage: 128GB
- Camera: 50MP + 12MP
- Battery: 5000mAh
- Price: 39999
- Stock: Available

Other options: iPhone 15, Redmi Note 13, OnePlus 12

Would you like to compare any of these?"""

    elif any(word in message for word in ["warranty", "guarantee", "protect", "faq"]):
        response = """Warranty and Support

Standard Warranty: 1 Year
- Manufacturing defects covered
- Physical damage excluded

Extended Warranty: Available
- 2-3 years options
- Accident protection add-on

How to Claim:
1. Contact support with order ID
2. Provide proof of purchase
3. Device inspection if needed
4. Replacement or repair

Support: 1-800-ECOMBOT"""

    else:
        response = f"""Thank you for your question: "{message}"

I am here to help with:
- Orders: Track, cancel, or modify orders
- Products: Find, compare, and get recommendations
- Support: Warranty, returns, and FAQ
- Prices: Check availability and pricing

How can I assist you today?"""

    return {"response": response}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
