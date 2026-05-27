import os
import time
import requests
import google.generativeai as genai
from dotenv import load_dotenv

# Environment variables များကို Load လုပ်ခြင်း
load_dotenv()

TIKTOK_ACCESS_TOKEN = os.getenv("TIKTOK_ACCESS_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini AI Configuration
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def get_ai_reply(user_message):
    """အသုံးပြုသူ ပို့လိုက်တဲ့ စာအပေါ် မူတည်ပြီး AI က အဖြေထုတ်ပေးမည့်အပိုင်း"""
    try:
        prompt = f"မင်းက ဖော်ရွေတဲ့ TikTok Page Assistant တစ်ယောက်ပါ။ ဒီစာကို တိုတိုနဲ့ လိုရင်းပဲ မြန်မာလို ပြန်ဖြေပေးပါ: {user_message}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"AI Error: {e}")
        return "လူကြီးမင်းရဲ့ စာအတွက် ကျေးဇူးတင်ပါတယ်ခင်ဗျာ။ 🙏"

def check_and_reply():
    """TikTok API မှတစ်ဆင့် Message အသစ်များကို စစ်ဆေးပြီး ပြန်စာပို့ခြင်း"""
    # TikTok Business API သို့မဟုတ် သင်သုံးမည့် Wrapper API Endpoint
    url = "https://open.tiktokapis.com/v2/im/conversation/messages/"
    headers = {
        "Authorization": f"Bearer {TIKTOK_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        # ဒီနေရာတွင် Message အသစ်များ ဆွဲယူသည့် Logic ထည့်ရန်
        # နမူနာအနေဖြင့် Polling စနစ်ဖြင့် ရေးသားထားခြင်းဖြစ်သည်
        print("Message အသစ်များ ရှိမရှိ စစ်ဆေးနေသည်...")
        
        # (TikTok API သတ်မှတ်ချက်အရ ရလာသော စာများကို Loop ပတ်၍ Reply ပြန်ရန်)
        # ဥပမာ- user_text = "ပစ္စည်းဈေးနှုန်း ဘယ်လောက်လဲဗျာ?"
        # reply_text = get_ai_reply(user_text)
        # ရလာတဲ့ reply_text ကို TikTok API သို့ POST Request ပြန်ပို့ရပါမည်။

    except Exception as e:
        print(f"TikTok API Error: {e}")

if __name__ == "__main__":
    print("TikTok AI Auto Reply Bot စတင်နေပါပြီ...")
    while True:
        check_and_reply()
        time.sleep(30)  # စက္ကန့် ၃၀ တိုင်း တစ်ခါ စစ်ဆေးမည်
