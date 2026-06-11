def risk_level(conf):
    if conf > 0.75:
        return "🟢 منخفض"
    elif conf > 0.5:
        return "🟡 متوسط"
    else:
        return "🔴 عالي"

def emergency_check(text):

    text = text.lower()

    red_flags = [

        "ضيق تنفس",
        "الم في الصدر",
        "ألم في الصدر",
        "فقدان الوعي",
        "اغماء",
        "شلل",
        "تشنجات",
        "نزيف",
        "زغللة مفاجئة",
        "عدم القدرة على الكلام",
        "صعوبة الكلام"
    ]

    for flag in red_flags:

        if flag in text:
            return True

    return False