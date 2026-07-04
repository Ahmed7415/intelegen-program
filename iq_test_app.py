import customtkinter as ctk
import tkinter as tk
import random

# إعداد مظهر الواجهة
ctk.set_appearance_mode("Dark")  # اختر "Dark" أو "Light"
ctk.set_default_color_theme("green")  # اختر ثيم اللون

# قائمة أسئلة اختبار الذكاء (20 سؤال)
questions_data = [
    {"question": "ما هو الرقم التالي في المتتالية: 2, 4, 6, 8, ?", "options": ["10", "12", "14", "16"], "answer": 0},
    {"question": "ما هو الرقم التالي في المتتالية: 1, 3, 5, 7, ?", "options": ["8", "9", "10", "11"], "answer": 1},
    {"question": "ما هو العدد التالي في متتالية الأعداد الأولية: 2, 3, 5, 7, 11, ?", "options": ["12", "13", "14", "15"], "answer": 1},
    {"question": "ما هو الرقم التالي في متتالية فيبوناتشي: 1, 1, 2, 3, 5, ?", "options": ["6", "7", "8", "9"], "answer": 2},
    {"question": "ما هو الرقم التالي: 2, 4, 8, 16, ?", "options": ["24", "28", "32", "36"], "answer": 2},
    {"question": "أي شكل له 4 أضلاع متساوية و4 زوايا قائمة؟", "options": ["مستطيل", "مثلث", "مربع", "دائرة"], "answer": 2},
    {"question": "إذا كانت جميع A هي B وجميع B هي C، فهل كل A هي بالتأكيد C؟", "options": ["صحيح", "خطأ"], "answer": 0},
    {"question": "ما الحرف التالي في الترتيب: A, C, E, G, ?", "options": ["H", "I", "J", "K"], "answer": 1},
    {"question": "إذا كان CAT إلى DOG كما HAT إلى ؟", "options": ["BAT", "COLD", "HOT", "RAT"], "answer": 2},
    {"question": "اليوم هو الاثنين، ما اليوم بعد 3 أيام؟", "options": ["الأربعاء", "الخميس", "الجمعة", "السبت"], "answer": 1},
    {"question": "حل المعادلة: 9 * 7 - (14 / 2) = ?", "options": ["56", "57", "58", "59"], "answer": 0},
    {"question": "كتاب مرتبط بـ قراءة، وفورك مرتبط بـ ؟", "options": ["أكل", "طبخ", "كتابة", "رسم"], "answer": 0},
    {"question": "أي عنصر ليس مثل البقية: تفاح، موز، جزر، عنب؟", "options": ["تفاح", "موز", "جزر", "عنب"], "answer": 2},
    {"question": "أي رقم هو مربع ومكعب في نفس الوقت؟", "options": ["64", "16", "27", "36"], "answer": 0},
    {"question": "ما قيمة 15% من 200؟", "options": ["20", "25", "30", "35"], "answer": 2},
    {"question": "إعادة ترتيب 'CIFAIPC' يعطي اسم؟", "options": ["Pacific", "Atlantic", "Indian", "Arctic"], "answer": 0},
    {"question": "ما الرقم التالي: 1, 4, 9, 16, 25, ?", "options": ["30", "35", "36", "40"], "answer": 2},
    {"question": "أي كلمة تختلف عن الأخريات: انش, كيلوغرام, سنتيمتر, رطل؟", "options": ["انش", "كيلوغرام", "سنتيمتر", "رطل"], "answer": 1},
    {"question": "أمس كان قبل الأحد بيومين، ما اليوم؟", "options": ["الجمعة", "السبت", "الأحد", "الإثنين"], "answer": 1},
    {"question": "أي من الأشكال التالية ترمز عادةً للذكاء؟", "options": ["قلب", "نجمة", "دماغ", "منزل"], "answer": 2}
]

# خلط الأسئلة عشوائيًا للحفاظ على التنوع
random.shuffle(questions_data)

class IQTestApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🧠 اختبار الذكاء الأنيق")
        self.geometry("800x600")
        self.resizable(False, False)

        # حالة الاختبار
        self.questions = questions_data
        self.total = len(self.questions)
        self.current = 0
        self.score = 0
        self.wrong_items = []  # لتخزين الأسئلة الخاطئة

        # إعداد الواجهة
        self.setup_ui()
        self.load_question()

    def setup_ui(self):
        # شريط جانبي زخرفي
        self.sidebar = ctk.CTkFrame(self, width=20, fg_color="#264653")
        self.sidebar.pack(side="left", fill="y")

        # شريط العنوان
        self.header = ctk.CTkFrame(self, height=80, fg_color="#2a9d8f")
        self.header.pack(fill="x")
        ctk.CTkLabel(self.header, text="اختبار الذكاء - 20 سؤال", font=("Arial", 24, "bold"), fg_color="#2a9d8f").pack(pady=20)

        # إطار المحتوى
        self.content = ctk.CTkFrame(self, fg_color="#f0efeb", corner_radius=20)
        self.content.pack(padx=30, pady=20, fill="both", expand=True)

        # إضافة Canvas لرسم أشكال زخرفية
        self.canvas = tk.Canvas(self.content, width=760, height=150, bg="#f0efeb", highlightthickness=0)
        self.canvas.pack(pady=(10,0))
        # رسم دائرة وزخارف
        self.canvas.create_oval(350, 0, 410, 60, fill="#e9c46a", outline="")
        self.canvas.create_polygon(380,60,360,90,400,90, fill="#e76f51", outline="")

        # سؤال وخيارات
        self.question_label = ctk.CTkLabel(self.content, text="", font=("Arial", 18, "bold"), wraplength=700, justify="center", text_color="#264653")
        self.question_label.pack(pady=(20,10))

        self.var = ctk.IntVar(value=-1)
        self.option_buttons = []
        for i in range(4):
            btn = ctk.CTkRadioButton(self.content, text="", variable=self.var, value=i,
                                     font=("Arial", 14), text_color="#2a9d8f", hover_color="#e9c46a")
            btn.pack(anchor="w", padx=40, pady=5)
            self.option_buttons.append(btn)

        # إطار التقدم والزر
        self.bottom = ctk.CTkFrame(self, height=80, fg_color="#2a9d8f")
        self.bottom.pack(fill="x", side="bottom")
        self.progress_label = ctk.CTkLabel(self.bottom, text="سؤال 0/0", font=("Arial", 16), fg_color="#2a9d8f")
        self.progress_label.pack(side="left", padx=20)
        self.progress_bar = ctk.CTkProgressBar(self.bottom, width=400)
        self.progress_bar.set(0)
        self.progress_bar.pack(side="left", padx=10)
        self.next_btn = ctk.CTkButton(self.bottom, text="التالي", command=self.next_question, font=("Arial", 16),
                                      fg_color="#264653", hover_color="#2a9d8f", width=120)
        self.next_btn.pack(side="right", padx=20)

    def load_question(self):
        q = self.questions[self.current]
        self.question_label.configure(text=q["question"])
        for idx, opt in enumerate(q["options"]):
            self.option_buttons[idx].configure(text=opt)
        self.var.set(-1)
        self.progress_label.configure(text=f"سؤال {self.current+1}/{self.total}")
        self.progress_bar.set(self.current/self.total)

        # إعادة رسم بعض الزخارف بشكل عشوائي
        self.canvas.delete("all")
        # دائرة في موقع عشوائي
        x = random.randint(300, 440)
        y = random.randint(10, 100)
        self.canvas.create_oval(x, y, x+60, y+60, fill="#e9c46a", outline="")

    def next_question(self):
        selected = self.var.get()
        if selected == -1:
            return  # يمكن إضافة تحذير إذا أردت
        correct = self.questions[self.current]["answer"]
        if selected == correct:
            self.score += 1
        else:
            self.wrong_items.append((self.questions[self.current], selected))
        self.current += 1
        if self.current < self.total:
            self.load_question()
        else:
            self.show_result()

    def show_result(self):
        # مسح الواجهة
        for widget in self.winfo_children():
            widget.destroy()

        # إطار النتائج
        frame = ctk.CTkFrame(self, fg_color="#f0efeb", corner_radius=20)
        frame.pack(padx=30, pady=30, fill="both", expand=True)
        ctk.CTkLabel(frame, text="✨ النتائج ✨", font=("Arial", 24, "bold"), text_color="#264653").pack(pady=20)
        ctk.CTkLabel(frame, text=f"درجة الذكاء: {self.score}/{self.total}", font=("Arial", 20),
                      text_color="#2a9d8f").pack(pady=10)

        # تقييم مستوى الذكاء
        if self.score <= 8:
            level = "أنت دون المتوسط"
        elif self.score <= 12:
            level = "أنت متوسط الذكاء"
        elif self.score <= 16:
            level = "أنت فوق المتوسط"
        else:
            level = "أنت ذكي جداً"
        ctk.CTkLabel(frame, text=level, font=("Arial", 18, "italic"), text_color="#e76f51").pack(pady=10)

        # عرض الأسئلة الخاطئة
        if self.wrong_items:
            ctk.CTkLabel(frame, text="الملاحظات على الإجابات الخاطئة:", font=("Arial", 16, "bold"),
                          text_color="#264653").pack(pady=(20,5))
            for q, sel in self.wrong_items:
                corr = q["options"][q["answer"]]
                ctk.CTkLabel(frame, text=f"س: {q['question']} → إجابتك: {q['options'][sel]}, الصحيحة: {corr}",
                              font=("Arial", 14), wraplength=700, justify="left", text_color="#264653").pack(pady=2)

        # زر إعادة المحاولة
        ctk.CTkButton(frame, text="إعادة المحاولة", command=self.restart,
                      font=("Arial", 16), fg_color="#264653", hover_color="#2a9d8f").pack(pady=20)

    def restart(self):
        self.current = 0
        self.score = 0
        self.wrong_items.clear()
        for widget in self.winfo_children():
            widget.destroy()
        self.setup_ui()
        self.load_question()

if __name__ == "__main__":
    app = IQTestApp()
    app.mainloop()
