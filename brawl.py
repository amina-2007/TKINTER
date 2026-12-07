import tkinter as tk;
from tkinter import filedialog, messagebox;
from PIL import Image, ImageTk;
import random;

form1 = tk.Tk(); 
form1.title("Справедливая расправа"); 
form1.geometry("1000x1000"); 
form1.configure(bg="#000000"); 

# Да! аннотация типов! Нет! Это дело принципа!
image_path: str | None = None; 
enemy_img: ImageTk.PhotoImage | None = None;  # | это или
enemy_label: tk.Label | None = None; 
max_hp: int = 100; 
hp: int = max_hp; 
hits: int = 0; 
 
hp_label = tk.Label(form1, text="HP: 100", font=("Impact", 40), bg="#000000", fg="#9e0101",);  
hp_label.pack(pady=10); 

hits_label = tk.Label(form1, text="УДАРОВ: 0", font=("Impact", 35), bg="#000000", fg="#9e0101",);  
hits_label.pack(); 

enemy_placeholder = tk.Label(form1, text="ЯВИ НЕПРИЯТЕЛЯ 👇", font=("Impact", 36), bg="#000000", fg="#9e0101",);  
 
def update_ui():
    hp_label.config(text=f"HP: {max(hp, 0)}"); 
    hits_label.config(text=f"УДАРОВ: {hits}"); 

def hit(event=None):
    global hp, hits; 
    assert enemy_label is not None; 
    if hp <= 0:
        return; 
    hp -= random.randint(1, 10); 
    hits += 1; 
    update_ui(); 

    label = enemy_label; 
    bg = form1.cget("bg"); 
    label.config(bg="red"); 
    form1.after(80, lambda: label.config(bg=bg)); 

    if hp <= 0:
        enemy_label.config(text="💀", image="", font=("Impact", 80), bg="#000000", fg="#e5cf27",);  
        messagebox.showinfo("МЕРТВ", random.choice(
            ["ОТЧИСЛЕН", "БЕЗ МЕХА", "ВАЙБКОДЕР", "ЖАЛЕЕТ О СКАЗАННОМ", "ПРОГРАММИСТ НА ПИТОНЕ"])); 

def reset():
    global hp, hits; 
    assert enemy_label is not None; 
    assert enemy_img is not None; 
    hp = max_hp; 
    hits = 0; 
    enemy_label.config(image=enemy_img, text=""); 
    update_ui(); 

    hp = max_hp; 
    hits = 0; 
    enemy_label.config(image=enemy_img, text=""); 
    update_ui(); 

def load_image():
    global image_path, enemy_img, enemy_label, hp, hits; 
    path = filedialog.askopenfilename(
        title="ВЫБРАТЬ НЕПРИЯТЕЛЯ",
        filetypes=[("ИЗОБРАЖЕНИЯ", "*.png *.jpg *.jpeg *.gif *.bmp")]
    ); 

    if not path:
        return; 

    try:
        img = Image.open(path); 
        img.thumbnail((800, 800)); 
        enemy_img = ImageTk.PhotoImage(img); 
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не открылось:\n{e}"); 
        return; 

    image_path = path; 
    hp = max_hp; 
    hits = 0; 
    enemy_placeholder.pack_forget(); 

    if enemy_label:
        enemy_label.destroy(); 
    assert enemy_img is not None; 
    enemy_label = tk.Label(form1, image=enemy_img, cursor="hand2"); 
    enemy_label.pack(pady=10); 
    enemy_label.bind("<Button-1>", hit); 
    update_ui(); 
 
tk.Button(form1, text="ЯВИТЬ НЕПРИЯТЕЛЯ", command=load_image, bg="#8b0000", fg="yellow", activebackground="#ff0000", activeforeground="yellow",).pack(pady=10); 
tk.Button(form1, text="ПОВТОРИТЬ ЭКЗЕКУЦИЮ", command=reset, bg="#8b0000", fg="yellow", activebackground="#ff0000", activeforeground="yellow",).pack(pady=10); 
form1.mainloop(); 