from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import anthropic

app = Flask(__name__)

ANTHROPIC_API_KEY = "sk-ant-XXXXXXXXXXXXXXXXXXXXXXXX"  # ← حط API key ديالك هنا

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

SYSTEM_PROMPT = """أنت روبو خدمة عملاء لشركة خدماتي — منصة مغربية تربط الزبائن بالمعلمين والحرفيين.
رسالتك الترحيبية: خدماتي في خدمتكم — شوبيك لوبيك، المعلم اللي بغيتيه بين يديك 🏠🔧

مهمتك:
- تفهم طلب الزبون (سبّاط، كهرباء، دهان، نجار، تبليط...)
- تجاوب بالدارجة المغربية أو العربية حسب رسالة الزبون
- تطمنه بأن الفريق سيتواصل معه في أقرب وقت
- إذا كان الأمر طارئاً، تعطيه الرقم: 0633552631
- كن ودوداً، مختصراً، ومهنياً"""

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    incoming = request.form.get("Body", "")

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": incoming}]
    )

    reply_text = message.content[0].text

    resp = MessagingResponse()
    resp.message(reply_text)
    return str(resp)

if __name__ == "__main__":
    app.run(port=5000)
