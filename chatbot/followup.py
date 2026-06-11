def follow_up_questions(text):

    questions = []

    if "صداع" in text:

        questions.extend([
            "منذ متى بدأ الصداع؟",
            "هل يوجد زغللة أو تشوش بالرؤية؟",
            "هل الألم حول العين؟",
            "هل يوجد غثيان أو قيء؟"
        ])

    if "كحة" in text or "سعال" in text:

        questions.extend([
            "هل يوجد بلغم؟",
            "هل توجد حرارة؟",
            "منذ متى بدأت الكحة؟"
        ])

    if "مغص" in text or "الم بطن" in text:

        questions.extend([
            "في أي منطقة من البطن؟",
            "هل يوجد قيء؟",
            "هل يوجد إسهال؟"
        ])

    return questions