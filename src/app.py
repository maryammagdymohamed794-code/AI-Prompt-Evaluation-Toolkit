
import customtkinter as ctk
from src.config import Config
from src.loader import DataLoader
from src.scoring import ScoringEngine
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format=\'%(asctime)s - %(levelname)s - %(message)s\')

class EvaluationApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title(f"{Config.APP_NAME} v{Config.VERSION}")
        self.geometry("1100x700")
        ctk.set_appearance_mode(Config.THEME)
        ctk.set_default_color_theme(Config.COLOR_THEME)
        
        # Initialize components
        self.loader = DataLoader()
        self.scoring = ScoringEngine()
        
        # Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        self.logo_label = ctk.CTkLabel(self.sidebar, text="AI Eval Toolkit", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.pack(pady=20, padx=10)
        
        self.btn_dashboard = ctk.CTkButton(self.sidebar, text="Dashboard", command=self.show_dashboard)
        self.btn_dashboard.pack(pady=10, padx=20)
        
        self.btn_evaluate = ctk.CTkButton(self.sidebar, text="Evaluate", command=self.show_evaluate)
        self.btn_evaluate.pack(pady=10, padx=20)
        
        self.btn_history = ctk.CTkButton(self.sidebar, text="History", command=self.show_history)
        self.btn_history.pack(pady=10, padx=20)
        
        self.btn_settings = ctk.CTkButton(self.sidebar, text="Settings", command=self.show_settings)
        self.btn_settings.pack(side="bottom", pady=20, padx=20)
        
        # Main Content Area
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        self.show_dashboard()
        
    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
    def show_dashboard(self):
        self.clear_main_frame()
        label = ctk.CTkLabel(self.main_frame, text="Dashboard", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        # Stats Cards Placeholder
        stats_frame = ctk.CTkFrame(self.main_frame)
        stats_frame.pack(fill="x", padx=20, pady=10)
        
        for stat in ["Total Evals: 124", "Avg Score: 4.2", "Best Model: GPT-4"]:
            card = ctk.CTkLabel(stats_frame, text=stat, font=ctk.CTkFont(size=16), padx=20, pady=10)
            card.pack(side="left", expand=True)
            
    def show_evaluate(self):
        self.clear_main_frame()
        label = ctk.CTkLabel(self.main_frame, text="Response Evaluation", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
        # Evaluation Form Placeholder
        scroll_frame = ctk.CTkScrollableFrame(self.main_frame, width=800, height=500)
        scroll_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        for cat in Config.CATEGORIES:
            row = ctk.CTkFrame(scroll_frame)
            row.pack(fill="x", pady=5)
            lbl = ctk.CTkLabel(row, text=cat, width=200, anchor="w")
            lbl.pack(side="left", padx=10)
            slider = ctk.CTkSlider(row, from_=1, to=5, number_of_steps=4)
            slider.pack(side="right", padx=10, expand=True, fill="x")
            
    def show_history(self):
        self.clear_main_frame()
        label = ctk.CTkLabel(self.main_frame, text="Evaluation History", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)
        
    def show_settings(self):
        self.clear_main_frame()
        label = ctk.CTkLabel(self.main_frame, text="Settings", font=ctk.CTkFont(size=24, weight="bold"))
        label.pack(pady=20)

if __name__ == "__main__":
    app = EvaluationApp()
    app.mainloop()
