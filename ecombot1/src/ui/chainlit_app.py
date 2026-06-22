"""Chainlit UI - Modern chat interface with rich components."""

import chainlit as cl


@cl.on_chat_start
async def on_start():
    """Send welcome message when chat starts."""
    print("DEBUG: Chat started")
    msg = cl.Message(content="Loading...")
    await msg.send()
    
    msg.content = """# 👋 Welcome to eComBot v10

**Multi-Agent E-Commerce Assistant**

---

## 🎯 Quick Start

Try asking:
• "Where is my order?"
• "Show me phones under ₹40,000"
• "What's the warranty?"

---

I can help with:
✅ Order tracking & management  
✅ Product discovery & recommendations  
✅ FAQ & warranty information  
✅ Pricing & availability  

Type a message below to get started!"""
    
    await msg.update()


@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages from the user."""
    print(f"DEBUG: Received message: {message.content}")
    
    response_text = f"""🤖 **eComBot Response**

You asked: **{message.content}**

### 📊 Available Commands:
- **Order tracking**: "Where is order ORD-001?"
- **Product search**: "Show me phones under ₹40k"
- **Warranty info**: "What's the warranty on Galaxy A55?"
- **Compare**: "Compare Galaxy A55 vs iPhone 15"

---

**Demo Mode**: This shows what responses will look like when integrated with agents.

Type another question to continue!"""
    
    await cl.Message(content=response_text).send()

