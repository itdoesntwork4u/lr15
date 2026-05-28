import tkinter as tk
from tkinter import messagebox, scrolledtext
import requests
from datetime import datetime

class SightsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Достопримечательности города")
        self.root.geometry("500x550")
        self.root.resizable(False, False)
        
        self.url_search = "https://ru.wikipedia.org/w/api.php"
        
        self.create_widgets()
    
    def create_widgets(self):
        title_label = tk.Label(self.root, text="Найди достопримечательности!", 
                              font=("Helvetica", 20, "bold"))
        title_label.pack(pady=10)
        
        self.city_entry = tk.Entry(self.root, font=("Helvetica", 14), 
                                   width=30, justify="center")
        self.city_entry.pack(pady=10)
        self.city_entry.bind('<Return>', lambda event: self.get_sights())
        
        search_button = tk.Button(self.root, text="Найти", 
                                  font=("Helvetica", 12), 
                                  command=self.get_sights,
                                  bg="#2196F3", fg="white",
                                  padx=30, pady=5)
        search_button.pack(pady=10)
        
        # Поле для результатов
        self.result_text = scrolledtext.ScrolledText(self.root, 
                                                   width=55, 
                                                   height=18,
                                                   font=("Helvetica", 11))
        self.result_text.pack(pady=10, padx=20)
        self.result_text.config(state="disabled")
        
        self.date_label = tk.Label(self.root, text="", font=("Helvetica", 9))
        self.date_label.pack(pady=5)
        self.update_date_time()
    
    def get_sights(self):
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Ошибка", "Введите название города!")
            return
        
        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        
        try:
            search_params = {
                "action": "query",
                "list": "search",
                "srsearch": f"{city} достопримечательности",
                "srlimit": 5,
                "format": "json"
            }
            
            response = requests.get(self.url_search, params=search_params)
            data = response.json()
            
            if data["query"]["search"]:
                self.result_text.insert(tk.END, f"🏛️ Достопримечательности {city}:\n\n")
                
                for i, item in enumerate(data["query"]["search"], 1):
                    title = item["title"]
                    snippet = item["snippet"].replace("<span class=\"searchmatch\">", "").replace("</span>", "")
                    
                    self.result_text.insert(tk.END, f"{i}. {title}\n")
                    self.result_text.insert(tk.END, f"   {snippet}...\n\n")
            else:
                search_params = {
                    "action": "query",
                    "list": "search",
                    "srsearch": city,
                    "srlimit": 10,
                    "format": "json"
                }
                response = requests.get(self.url_search, params=search_params)
                data = response.json()
                
                if data["query"]["search"]:
                    self.result_text.insert(tk.END, f"📍 Информация о {city}:\n\n")
                    for i, item in enumerate(data["query"]["search"][:5], 1):
                        self.result_text.insert(tk.END, f"{i}. {item['title']}\n")
                        self.result_text.insert(tk.END, f"   {item['snippet'][:100]}...\n\n")
                else:
                    self.result_text.insert(tk.END, "Город не найден!")
            
            self.result_text.config(state="disabled")
                
        except requests.exceptions.RequestException:
            messagebox.showerror("Ошибка", "Проблема с подключением!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
    
    def update_date_time(self):
        current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        self.date_label.config(text=current_time)
        self.root.after(1000, self.update_date_time)

if __name__ == "__main__":
    root = tk.Tk()
    app = SightsApp(root)
    root.mainloop()