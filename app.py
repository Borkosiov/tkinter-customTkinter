import customtkinter as ctk
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("ładny tkinter")
        self.geometry("700x400")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=150)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.theme_label = ctk.CTkLabel(self.sidebar, text="motyw")
        self.theme_label.pack(pady=10)

        self.light_btn = ctk.CTkButton(self.sidebar, text="jasny", command=lambda: ctk.set_appearance_mode("Light"))
        self.light_btn.pack(pady=5, padx=10)

        self.dark_btn = ctk.CTkButton(self.sidebar, text="ciemny", command=lambda: ctk.set_appearance_mode("Dark"))
        self.dark_btn.pack(pady=5, padx=10)

        self.main = ctk.CTkFrame(self)
        self.main.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.button = ctk.CTkButton(self.main, text="buton")
        self.button.pack(pady=10)

        self.entry = ctk.CTkEntry(self.main, placeholder_text="text")
        self.entry.pack(pady=10, fill="x", padx=20)

        self.checkbox = ctk.CTkCheckBox(self.main, text="czekbox")
        self.checkbox.pack(pady=10)

        self.textbox = ctk.CTkTextbox(self.main, height=150)
        self.textbox.pack(pady=10, padx=20, fill="both", expand=True)

        self.textbox.insert("end"," 1\n 2\n 3\n 4")

app = App()
app.mainloop()