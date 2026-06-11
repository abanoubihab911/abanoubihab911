last_medical_topic = ""

def is_greeting(text):

    greetings = [
        "السلام عليكم",
        "مرحبا",
        "اهلا",
        "أهلا",
        "هاي",
        "hello",
        "hi",
        "صباح الخير",
        "مساء الخير"
    ]

    text = text.strip().lower()

    return any(g.lower() in text for g in greetings)

def is_medical_query(text):

    medical_keywords = [

        "صداع",
        "حرارة",
        "حمى",
        "كحة",
        "سعال",
        "ألم",
        "وجع",
        "دوخة",
        "غثيان",
        "قيء",
        "ضغط",
        "سكر",
        "قلب",
        "عين",
        "صدر",
        "بطن",
        "جلد",
        "مرض",
        "علاج",
        "دواء"
    ]

    text = text.lower()

    for word in medical_keywords:
        if word in text:
            return True

    return False

def is_followup(text):

    short_replies = [

        "من امبارح",
        "من يومين",
        "من اسبوع",
        "ايوه",
        "نعم",
        "لا",
        "شوية",
        "كتير"
    ]

    text = text.strip().lower()

    return text in [x.lower() for x in short_replies]

def medical_ai(user_input, image_path=None):

    global last_medical_topic

    # تحية
    if is_greeting(user_input):

        return """
🏥 أهلاً بك في EHRS AI

يسعدني مساعدتك.

يمكنك وصف الأعراض أو طرح أي استفسار طبي وسأحاول مساعدتك.
"""

    # حالة طارئة
    if emergency_check(user_input):

        return """
🚨 تنبيه طبي

الأعراض المذكورة قد تشير إلى حالة طبية طارئة.

يرجى التوجه لأقرب مستشفى أو التواصل مع الطوارئ فوراً.
"""

    # استخدام سياق المحادثة السابقة
    if memory.context().strip():

        user_input = f"""
سجل المحادثة السابق:

{memory.context()}

رسالة المستخدم الحالية:

{user_input}

اعتبر أن الرسالة الحالية استكمال للمحادثة السابقة إذا كان ذلك منطقياً.
"""

    last_medical_topic = user_input

    # Prediction
    disease, conf, top3 = predict(user_input)

    image_text = ""

    if image_path:
        image_text = analyze_image(image_path)

    risk = risk_level(conf)

    prompt = f"""
أنت EHRS AI.

مساعد طبي عربي احترافي.

الأعراض أو الرسالة الحالية:

{user_input}

نتائج النموذج:

{top3}

درجة الخطورة:

{risk}

تحليل الصورة:

{image_text}

قواعد مهمة:

- اعتمد على سياق المحادثة بالكامل.
- إذا كانت الرسالة استكمالاً لرسالة سابقة فاكمل الحوار بشكل طبيعي.
- لا تبدأ التشخيص من الصفر كل مرة.
- لا تقدم تشخيصاً نهائياً.
- لا تكتب مقالات طويلة.
- اجعل الرد مختصراً ومفيداً.
- لا تتجاوز 8 أسطر غالباً.
- إذا كانت المعلومات ناقصة اسأل من 2 إلى 4 أسئلة فقط.
- إذا كانت المعلومات كافية أعط الاحتمالات الأقرب باختصار.
- تحدث كطبيب حقيقي في محادثة طبيعية.

لا تستخدم عناوين كثيرة.
"""

    response = gemini.generate_content(prompt)

    reply = response.text

    memory.add(user_input, reply)

    return reply