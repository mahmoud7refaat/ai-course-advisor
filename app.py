import os
import tkinter as tk
from tkinter import scrolledtext, messagebox
import requests
import re

# 1. RAG Tool to read the database file
def rag_search_database(query: str) -> str:
    file_path = "courses_data.txt"
    if not os.path.exists(file_path):
        return "Database file not found."
    
    with open(file_path, "r", encoding="utf-8") as file:
        data = file.readlines()
        
    keywords = query.lower().split()
    results = []
    
    for line in data:
        # Search using lowercase to match English words even if input has mixed tokens
        if any(keyword in line.lower() for keyword in keywords) or "اسعار" in keywords or "أسعار" in keywords or "سعر" in keywords or "كورسات" in keywords or "كورس" in keywords:
            results.append(line.strip())
            
    if results:
        return "\n".join(results)
    
    # Fallback: if no specific keywords match, return all courses as default layout
    if data:
        return "\n".join([line.strip() for line in data])
    return "No matching courses found."

# 2. AI Agent Core Engine (Fully English Response)
def run_ai_agent(user_text: str) -> str:
    user_text_lower = user_text.lower()
    
    # 1. Discount Scenario
    words = re.findall(r"\w+", user_text_lower)
    if "on" in words or any(k in user_text_lower for k in ["خصم", "احسب", "discount", "percent", "%"]):
        numbers = re.findall(r'\d+', user_text)
        if len(numbers) >= 2:
            num1, num2 = float(numbers[0]), float(numbers[1])
            discount_pct = min(num1, num2)
            original_price = max(num1, num2)
            
            discount_amount = (original_price * discount_pct) / 100
            final_price = original_price - discount_amount
            
            return (
                f"📊 Discount Calculation Details:\n"
                f"-----------------------------------\n"
                f"💰 Original Course Price: {original_price:.2f}$\n"
                f"📉 Requested Discount: {discount_pct:.0f}%\n"
                f"💵 Amount Saved: {discount_amount:.2f}$\n"
                f"🎉 Final Price After Discount: {final_price:.2f}$"
            )
        return "Please specify the price and discount percentage clearly (e.g., Apply 20 percent discount on 6000)."

    # 2. RAG Scenario (Matches both Arabic & English keywords)
    elif any(k in user_text_lower for k in ["كورس", "كورسات", "course", "show", "ai", "fundamentals", "learning", "python", "web", "instructor", "مدرس", "برمجة", "وريني", "فين", "اسعار", "أسعار", "سعر", "بкам"]):
        rag_data = rag_search_database(user_text)
        prompt = f"You are a smart AI Academic Advisor for a course platform. The user asked: '{user_text}'. Here is the data from our database:\n{rag_data}\nRespond to the user professionally and fully in English based on this data. If the user asked in Arabic, translate your final response to English completely."
    
    else:
        prompt = f"You are a smart AI Academic Advisor for a course platform. Respond to this query politely and fully in English: {user_text}"

    # External API Request to guarantee AI reasoning and translation
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        # No API key set: answer from the local database only
        rag_data = rag_search_database(user_text)
        return f"Here is the available data from our database:\n\n{rag_data}"

    free_url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "google/gemini-2.5-flash",
        "messages": [{"role": "user", "content": prompt}]
    }
    
    try:
        response = requests.post(free_url, headers=headers, json=payload, timeout=10)
        res_json = response.json()
        return res_json['choices'][0]['message']['content']
    except Exception:
        # Local fallback if internet fails - also formatted in English
        rag_data = rag_search_database(user_text)
        return f"Here is the available data from our database:\n\n{rag_data}"

# 3. GUI Layout (Fully in English)
class AgentGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Course Agent Platform")
        self.root.geometry("600x650")
        self.root.configure(bg="#f4f6f9")

        header = tk.Label(
            root,
            text="🎓 Smart Academic Advisor (AI Agent)",
            font=("Arial", 14, "bold"),
            bg="#1a73e8",
            fg="white",
            pady=12
        )
        header.pack(fill=tk.X)

        self.chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Arial", 12), bg="white", state="disabled")
        self.chat_box.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)

        input_frame = tk.Frame(root, bg="#f4f6f9")
        input_frame.pack(fill=tk.X, padx=15, pady=10)

        self.user_input = tk.Entry(input_frame, font=("Arial", 13))
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=6)
        self.user_input.bind("<Return>", self.send_message)

        send_button = tk.Button(input_frame, text="Send", font=("Arial", 11, "bold"), bg="#1a73e8", fg="white", command=self.send_message, width=10, cursor="hand2")
        send_button.pack(side=tk.RIGHT)

        self.display_message("AI Agent", "Welcome! I am your smart academic advisor. Ask me about available courses or discounts.")

    def display_message(self, sender, message):
        self.chat_box.configure(state="normal")
        self.chat_box.insert(tk.END, f"{sender}: {message}\n\n")
        self.chat_box.configure(state="disabled")
        self.chat_box.yview(tk.END)

    def send_message(self, event=None):
        user_text = self.user_input.get().strip()
        if not user_text:
            return

        self.display_message("You", user_text)
        self.user_input.delete(0, tk.END)

        output = run_ai_agent(user_text)
        self.display_message("AI Agent", output)

if __name__ == "__main__":
    root = tk.Tk()
    app = AgentGUI(root)
    root.mainloop()
