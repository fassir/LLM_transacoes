import customtkinter as ctk

class ChatInterface(ctk.CTkFrame):
    def __init__(self, master, send_callback, **kwargs):
        super().__init__(master, **kwargs)
        self.send_callback = send_callback

        # Layout configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)  # Chat area
        self.grid_rowconfigure(1, weight=0)  # Input area

        # Chat Text Box (Read-only display)
        self.chat_display = ctk.CTkTextbox(self, state="disabled", wrap="word", font=("Roboto", 14))
        self.chat_display.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="nsew")

        # Input Frame
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.grid(row=1, column=0, padx=10, pady=(5, 10), sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        # Entry Widget
        self.entry_var = ctk.StringVar()
        self.entry = ctk.CTkEntry(self.input_frame, textvariable=self.entry_var, placeholder_text="Digite sua mensagem...", font=("Roboto", 14), height=40)
        self.entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.entry.bind("<Return>", self.on_send)

        # Send Button
        self.send_btn = ctk.CTkButton(self.input_frame, text="Enviar", command=self.on_send, width=80, height=40)
        self.send_btn.grid(row=0, column=1)

    def on_send(self, event=None):
        msg = self.entry_var.get().strip()
        if msg:
            self.add_message("Você", msg)
            self.entry_var.set("")
            if self.send_callback:
                self.send_callback(msg)

    def add_message(self, sender, message):
        self.chat_display.configure(state="normal")
        
        if sender == "Você":
            self.chat_display.insert("end", f"\n{sender}: {message}\n", "user")
        else:
            self.chat_display.insert("end", f"\n{sender}:\n{message}\n", "ai")
            
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def clear(self):
        self.chat_display.configure(state="normal")
        self.chat_display.delete("0.0", "end")
        self.chat_display.configure(state="disabled")

    def set_loading_state(self, is_loading):
        if is_loading:
            self.entry.configure(state="disabled")
            self.send_btn.configure(state="disabled", text="Digitando...")
        else:
            self.entry.configure(state="normal")
            self.send_btn.configure(state="normal", text="Enviar")
            self.entry.focus()
