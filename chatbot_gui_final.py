import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import datetime
import random
import webbrowser
import os

class EnhancedChatbotGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CodeAlpha Enhanced Chatbot")
        self.root.geometry("600x700")
        self.root.configure(bg="#2c3e50")
        self.root.resizable(False, False)
        
        # Chatbot configuration
        self.bot_name = "CodeAlpha Bot"
        self.conversation_history = []
        self.user_name = "User"
        
        # Enhanced responses
        self.responses = {
            "greeting": [
                "Hello! I'm your CodeAlpha assistant. How can I help you today?",
                "Hi there! Welcome to CodeAlpha. What can I do for you?",
                "Hey! Great to see you. How's your day going?",
                "Welcome back! Ready to chat?"
            ],
            "how_are_you": [
                "I'm doing great, thanks for asking! Ready to help you with anything.",
                "I'm fantastic! Working hard to assist you better.",
                "I'm excellent! How about you?",
                "I'm doing wonderful! Thanks for checking in."
            ],
            "name": [
                f"I'm {self.bot_name}, your friendly AI assistant!",
                f"You can call me {self.bot_name}. I'm here to help!",
                f"My name is {self.bot_name}. Nice to meet you!",
                f"I'm {self.bot_name}, your personal CodeAlpha companion!"
            ],
            "time": [
                lambda: f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}",
                lambda: f"It's {datetime.datetime.now().strftime('%H:%M')} right now",
                lambda: f"Current time: {datetime.datetime.now().strftime('%I:%M:%S %p')}"
            ],
            "date": [
                lambda: f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}",
                lambda: f"The date is {datetime.datetime.now().strftime('%d/%m/%Y')}",
                lambda: f"Current date: {datetime.datetime.now().strftime('%B %d, %Y')}"
            ],
            "help": [
                "I can help you with:\n• Greetings and basic conversation\n• Tell you the current time and date\n• Answer simple questions\n• Provide information about CodeAlpha\n• Just chat with you!",
                "Here's what I can do:\n• Engage in friendly conversation\n• Provide current time and date\n• Answer basic questions\n• Share information about our internship\n• Keep you company!"
            ],
            "codealpha": [
                "CodeAlpha is an amazing internship program! We focus on building scalable software solutions.",
                "CodeAlpha provides hands-on experience in Python development and real-world projects.",
                "CodeAlpha offers internship certificates, job opportunities, and expert mentorship!"
            ],
            "projects": [
                "We have completed 4 amazing projects: Hangman Game, Stock Portfolio Tracker, Task Automation Tool, and this Chatbot!",
                "Our projects include Python games, financial tools, automation scripts, and AI chatbots.",
                "Check out our GitHub repository for all the completed CodeAlpha projects!"
            ],
            "bye": [
                "Goodbye! Have a wonderful day!",
                "See you later! Take care!",
                "Bye! It was great chatting with you!",
                "Farewell! Hope to talk again soon!"
            ],
            "thanks": [
                "You're very welcome!",
                "My pleasure!",
                "Happy to help!",
                "Anytime! Glad I could assist."
            ],
            "joke": [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the programmer quit his job? He didn't get arrays!",
                "Why do Python programmers prefer dark mode? Because light attracts bugs!",
                "Why don't programmers like nature? It has too many bugs!"
            ],
            "default": [
                "That's interesting! Tell me more.",
                "I see. Could you elaborate?",
                "Hmm, I'm not sure I understand. Can you rephrase?",
                "Interesting point! What else would you like to discuss?",
                "That's a great question! Let me think about that."
            ]
        }
        
        self.keywords = {
            "hello": "greeting",
            "hi": "greeting",
            "hey": "greeting",
            "how are you": "how_are_you",
            "how are you doing": "how_are_you",
            "what's your name": "name",
            "who are you": "name",
            "time": "time",
            "what time is it": "time",
            "date": "date",
            "what's the date": "date",
            "help": "help",
            "bye": "bye",
            "goodbye": "bye",
            "see you": "bye",
            "thanks": "thank you",
            "thank you": "thanks",
            "codealpha": "codealpha",
            "internship": "codealpha",
            "project": "projects",
            "projects": "projects",
            "joke": "joke",
            "funny": "joke",
            "laugh": "joke"
        }
        
        self.setup_gui()
        
    def setup_gui(self):
        """Set up the enhanced GUI components."""
        # Custom styling
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Color scheme
        colors = {
            'bg': '#2c3e50',
            'fg': '#ecf0f1',
            'accent': '#3498db',
            'secondary': '#e74c3c',
            'success': '#2ecc71'
        }
        
        # Main container
        main_frame = tk.Frame(self.root, bg=colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header_frame = tk.Frame(main_frame, bg=colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(
            header_frame,
            text="CodeAlpha Enhanced Chatbot",
            font=("Segoe UI", 18, "bold"),
            bg=colors['bg'],
            fg=colors['fg']
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            header_frame,
            text="Your AI Assistant for CodeAlpha Internship",
            font=("Segoe UI", 10),
            bg=colors['bg'],
            fg=colors['accent']
        )
        subtitle_label.pack()
        
        # Chat container
        chat_frame = tk.Frame(main_frame, bg='white')
        chat_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Chat display with enhanced styling
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            wrap=tk.WORD,
            width=70,
            height=25,
            font=("Segoe UI", 11),
            bg='white',
            fg='#2c3e50',
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure tags for styling
        self.chat_display.tag_config("user", foreground='#3498db', font=("Segoe UI", 11, "bold"))
        self.chat_display.tag_config("bot", foreground='#2ecc71', font=("Segoe UI", 11, "bold"))
        self.chat_display.tag_config("system", foreground='#7f8c8d', font=("Segoe UI", 10, "italic"))
        self.chat_display.tag_config("timestamp", foreground='#95a5a6', font=("Segoe UI", 9))
        
        # Input section
        input_frame = tk.Frame(main_frame, bg=colors['bg'])
        input_frame.pack(fill=tk.X)
        
        # Name entry
        name_frame = tk.Frame(input_frame, bg=colors['bg'])
        name_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(name_frame, text="Your Name:", bg=colors['bg'], fg=colors['fg']).pack(side=tk.LEFT)
        self.name_entry = tk.Entry(name_frame, font=("Segoe UI", 10), width=15)
        self.name_entry.pack(side=tk.LEFT, padx=(5, 10))
        self.name_entry.insert(0, "User")
        
        # Message input
        message_frame = tk.Frame(input_frame, bg=colors['bg'])
        message_frame.pack(fill=tk.X)
        
        self.message_entry = tk.Entry(
            message_frame,
            font=("Segoe UI", 12),
            relief=tk.FLAT,
            bg='white',
            fg='#2c3e50',
            insertbackground='#2c3e50'
        )
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.message_entry.bind("<Return>", lambda e: self.send_message())
        
        # Buttons frame
        buttons_frame = tk.Frame(input_frame, bg=colors['bg'])
        buttons_frame.pack(fill=tk.X, pady=(5, 0))
        
        # Send button
        send_btn = tk.Button(
            buttons_frame,
            text="Send Message",
            command=self.send_message,
            bg='#3498db',
            fg='white',
            font=("Segoe UI", 10, "bold"),
            relief=tk.FLAT,
            padx=20,
            cursor='hand2'
        )
        send_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Clear button
        clear_btn = tk.Button(
            buttons_frame,
            text="Clear Chat",
            command=self.clear_chat,
            bg='#e74c3c',
            fg='white',
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            padx=15,
            cursor='hand2'
        )
        clear_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        # Save button
        save_btn = tk.Button(
            buttons_frame,
            text="Save Chat",
            command=self.save_chat,
            bg='#2ecc71',
            fg='white',
            font=("Segoe UI", 10),
            relief=tk.FLAT,
            padx=15,
            cursor='hand2'
        )
        save_btn.pack(side=tk.LEFT)
        
        # Welcome message
        self.display_message("Welcome to CodeAlpha Enhanced Chatbot! 🎉", "system")
        self.display_message("I'm your AI assistant for the CodeAlpha internship program.", "system")
        self.display_message("Type 'help' for available commands or 'bye' to exit.", "system")
        
    def get_response(self, user_input):
        """Generate a response based on user input."""
        user_input = user_input.lower().strip()
        
        # Check for exact keyword matches
        for keyword, response_type in self.keywords.items():
            if keyword in user_input:
                if response_type in ["time", "date"]:
                    return random.choice(self.responses[response_type])()
                else:
                    return random.choice(self.responses[response_type])
        
        # Default response
        return random.choice(self.responses["default"])
    
    def display_message(self, message, sender):
        """Display a message in the chat window with timestamp."""
        self.chat_display.config(state=tk.NORMAL)
        
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        
        if sender == "user":
            self.chat_display.insert(tk.END, f"\n[{timestamp}] ", "timestamp")
            self.chat_display.insert(tk.END, f"{self.user_name}: ", "user")
            self.chat_display.insert(tk.END, f"{message}\n")
        elif sender == "bot":
            self.chat_display.insert(tk.END, f"\n[{timestamp}] ", "timestamp")
            self.chat_display.insert(tk.END, "Bot: ", "bot")
            self.chat_display.insert(tk.END, f"{message}\n")
        else:  # system
            self.chat_display.insert(tk.END, f"\n{message}\n", "system")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
        
        # Save to history
        self.conversation_history.append({
            'timestamp': timestamp,
            'sender': sender,
            'message': message
        })
    
    def send_message(self):
        """Send the user's message and get a response."""
        user_message = self.message_entry.get().strip()
        
        if not user_message:
            return
        
        # Update user name if changed
        if self.name_entry.get().strip():
            self.user_name = self.name_entry.get().strip()
        
        # Display user message
        self.display_message(user_message, "user")
        
        # Clear the entry
        self.message_entry.delete(0, tk.END)
        
        # Check for exit commands
        if user_message.lower() in ['bye', 'exit', 'quit', 'goodbye']:
            self.display_message("Goodbye! Have a wonderful day! 👋", "bot")
            self.root.after(2000, self.root.quit)
            return
        
        # Check for special commands
        if user_message.lower() == 'clear':
            self.clear_chat()
            return
            
        if user_message.lower() == 'save':
            self.save_chat()
            return
        
        # Get and display bot response
        bot_response = self.get_response(user_message)
        self.display_message(bot_response, "bot")
    
    def clear_chat(self):
        """Clear the chat display."""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.conversation_history.clear()
        self.display_message("Chat cleared. How can I help you? 🤖", "system")
    
    def save_chat(self):
        """Save the conversation history to a file."""
        if not self.conversation_history:
            messagebox.showinfo("Save Chat", "No conversation to save!")
            return
        
        filename = f"chat_history_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("CodeAlpha Chatbot Conversation History\n")
                f.write("=" * 50 + "\n\n")
                for entry in self.conversation_history:
                    f.write(f"[{entry['timestamp']}] {entry['sender']}: {entry['message']}\n")
            
            messagebox.showinfo("Save Chat", f"Chat saved to {filename}")
        except Exception as e:
            messagebox.showerror("Save Error", f"Could not save chat: {e}")
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()

def main():
    """Main function to run the enhanced chatbot GUI."""
    chatbot = EnhancedChatbotGUI()
    chatbot.run()

if __name__ == "__main__":
    main()
