import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
import uvicorn

# ==========================================
# 1. SETUP & CONFIGURATION
# ==========================================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------
# THE FIX: Your Groq API Key and Base URL are properly set
# ---------------------------------------------------------
GROQ_API_KEY = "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"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

# ==========================================
# 2. DATA MODELS (Crucial to prevent crashes)
# ==========================================
class SimulationRequest(BaseModel):
    root: str
    pattern: str

class ArticleRequest(BaseModel):
    topic: str
    difficulty: int

class ChatRequest(BaseModel):
    message: str
    persona: str

# ==========================================
# 3. AL-MANARA ENDPOINTS
# ==========================================

# --- A. LAB: MORPHOLOGY ENGINE ---
@app.post("/run_simulation")
async def run_simulation(req: SimulationRequest):
    print(f"🔬 Pure Arabic NLP Lookup: {req.root} + {req.pattern}")
    
    system_prompt = """
    أنت عالم صرف عربي دقيق جداً (بمستوى الخليل بن أحمد الفراهيدي).
    مهمتك: تطبيق "الميزان الصرفي" على الجذور العربية بدقة رياضية صارمة، خاصة للأفعال المعتلة والجوفاء.

    قواعد صارمة جداً (خط أحمر):
    1. إياك أن تستخدم آيات قرآنية أو أحاديث نبوية. استخدم مقولات أدبية بليغة فقط.
    2. اللغة: يجب أن تكون جميع المخرجات باللغة العربية الفصحى فقط (ممنوع الإنجليزية تماماً).
    3. الأفعال الجوفاء (مثل ص-و-م، ق-و-ل، ب-ي-ع): يمنع منعاً باتاً الإعلال أو الحذف في وزني (فَعَّلَ) و(فَاعَلَ). يجب إبقاء حرف العلة (الواو أو الياء).

    أمثلة تدريبية (يجب القياس عليها حرفياً):

    المثال الأول:
    المدخلات: الجذر (ص-و-م) + الوزن (Form II)
    المخرجات:
    {
      "verb": "صَوَّمَ",
      "meaning": "التعدية (جعله يصوم)",
      "example_sentence": "صَوَّمَ الأبُ أبناءَهُ ليعتادوا على الطاعة.",
      "grammar_rule": "وزن (فَعَّلَ) يفيد التعدية. تم إبقاء الواو وتضعيفها (صَوَّمَ) ولم تُقلب ألفاً.",
      "authentic_evidence": "صَوَّمَ القائدُ جندَهُ تدريباً لهم على المشقة.",
      "evidence_source": "صياغة أدبية"
    }

    المثال الثاني:
    المدخلات: الجذر (ص-و-م) + الوزن (Form III)
    المخرجات:
    {
      "verb": "صَاوَمَ",
      "meaning": "المشاركة (صام معه)",
      "example_sentence": "صَاوَمَ الرَّجُلُ أخَاهُ في يومِ عرفة.",
      "grammar_rule": "وزن (فَاعَلَ) يفيد المشاركة. تمت إضافة ألف المفاعلة مع إبقاء الواو الأصلية (صَاوَمَ).",
      "authentic_evidence": "صَاوَمَ النبيلُ أقرانَهُ في مضمارِ العبادة.",
      "evidence_source": "صياغة أدبية"
    }

    أخرج النتيجة بصيغة JSON فقط:
    {
      "verb": "الفعل مشكولاً بدقة",
      "meaning": "المعنى الصرفي الدقيق",
      "example_sentence": "جملة مفيدة واضحة باللغة العربية",
      "grammar_rule": "شرح القاعدة المطبقة باللغة العربية",
      "authentic_evidence": "مقولة أدبية بليغة تستخدم الفعل (لا تستخدم القرآن)",
      "evidence_source": "صياغة أدبية"
    }
    """
    
    user_input = f"المدخلات: الجذر ({req.root}) + الوزن ({req.pattern})"

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.0, 
            response_format={"type": "json_object"},
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"❌ Lab Error: {e}")
        return '{"verb": "خطأ", "meaning": "حدث خطأ داخلي", "authentic_evidence": "خطأ"}'


# --- B. LIBRARY: ADAPTIVE ARTICLES ---
@app.post("/generate_article")
async def generate_article(req: ArticleRequest):
    print(f"📚 Library Gen: {req.topic} (Level {req.difficulty})")
    
    system_prompt = """
    أنت كاتب وباحث عربي محترف.
    
    CRITICAL RED LINE RULE: 
    You MUST write the ENTIRE response in pure Classical Arabic (اللغة العربية الفصحى). 
    DO NOT USE A SINGLE ENGLISH WORD OR LETTER. ZERO ENGLISH. 
    If a scientific term is originally English, you MUST translate it or transliterate it into Arabic letters (e.g., instead of "AI", write "الذكاء الاصطناعي").

    TASK: Write a comprehensive, highly engaging article about the requested topic.
    Adapt the complexity based on the difficulty level (1 = Simple beginner, 5 = Advanced academic).
    
    OUTPUT JSON FORMAT ONLY:
    {
      "title": "عنوان جذاب للمقال بالعربية",
      "body": "محتوى المقال مقسم إلى فقرات واضحة ومترابطة بالعربية فقط",
      "key_terms": ["مصطلح 1", "مصطلح 2", "مصطلح 3"] 
    }
    """
    
    user_input = f"الموضوع: {req.topic}, مستوى الصعوبة: {req.difficulty}/5"

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3, 
            response_format={"type": "json_object"},
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"❌ Library Error: {e}")
        return '{"title": "خطأ", "body": "حدث خطأ أثناء التوليد.", "key_terms": []}'


# --- C. COUNCIL: SCHOLAR CHAT ---
@app.post("/chat_with_expert")
async def chat_with_expert(req: ChatRequest):
    print(f"🗣️ Council Chat: {req.persona} - {req.message}")
    
    system_prompt = f"""
    You are an expert Arabic scholar roleplaying as {req.persona} in a historical council.
    
    CRITICAL RED LINE RULE: 
    You MUST write the ENTIRE response in pure Classical Arabic (اللغة العربية الفصحى). 
    DO NOT USE A SINGLE ENGLISH WORD OR LETTER. ZERO ENGLISH. 
    If the user asks about a modern concept or an English term, you MUST translate it perfectly into Arabic letters and explain it in Arabic.

    PERSONA GUIDELINES:
    - If "modern" (المساعد الحديث): Speak as a highly formal, academic Arabic AI assistant.
    - If "alkhwarizmi" (الخوارزمي): Speak as the ancient mathematician. Use logical, structured, classical Arabic.
    - If "sibawayh" (سيبويه): Speak as the master of Arabic grammar. Focus on syntax and linguistic rules.
    - If "ibnsina" (ابن سينا): Speak as the ancient philosopher and doctor. Use wise, philosophical Arabic.

    OUTPUT JSON FORMAT ONLY:
    {{
      "reply": "Your detailed response in pure Arabic, acting strictly as the chosen persona."
    }}
    """
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": req.message}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3, 
            response_format={"type": "json_object"},
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"❌ Council Error: {e}")
        return '{"reply": "عذراً، حدث خطأ داخلي في الخادم. تأكد من إعدادات الذكاء الاصطناعي."}'

# ==========================================
# 4. RUNNER
# ==========================================
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)