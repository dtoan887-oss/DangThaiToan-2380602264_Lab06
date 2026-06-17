import tkinter as tk
from tkinter import messagebox
import math

def encrypt_transposition(msg, key):
    cipher = [""] * key
    for col in range(key):
        pointer = col
        while pointer < len(msg):
            cipher[col] += msg[pointer]
            pointer += key
    return "".join(cipher)

def decrypt_transposition(cipher, key):
    num_cols = math.ceil(len(cipher) / key)
    num_rows = key
    num_shaded_boxes = (num_cols * num_rows) - len(cipher)
    
    plain_text = [""] * num_cols
    col = 0
    row = 0
    
    for symbol in cipher:
        plain_text[col] += symbol
        col += 1
        if (col == num_cols) or (col == num_cols - 1 and row >= num_rows - num_shaded_boxes):
            col = 0
            row += 1
    return "".join(plain_text)

def handle_encrypt():
    text = entry_text.get()
    try:
        key = int(entry_key.get())
        if key < 1: raise ValueError
        res = encrypt_transposition(text, key)
        entry_result.delete(0, tk.END)
        entry_result.insert(0, res)
    except ValueError:
        messagebox.showerror("Lỗi", "Khóa (Key) định dạng cột phải là số nguyên dương lớn hơn 0")

def handle_decrypt():
    cipher = entry_text.get()
    try:
        key = int(entry_key.get())
        if key < 1: raise ValueError
        res = decrypt_transposition(cipher, key)
        entry_result.delete(0, tk.END)
        entry_result.insert(0, res)
    except ValueError:
        messagebox.showerror("Lỗi", "Khóa (Key) định dạng cột phải là số nguyên dương lớn hơn 0")

# Khởi tạo giao diện UI
root = tk.Tk()
root.title("Transposition Cipher - 2380602264_Đặng Thái Toàn")
root.geometry("480x320")

# Ô Điểm ở góc trên bên phải theo phong cách hiển thị biểu mẫu bài thi
score_frame = tk.LabelFrame(root, text="Điểm", font=("Arial", 9, "bold"))
score_frame.place(x=390, y=5, width=70, height=50)
lbl_score = tk.Label(score_frame, text="", font=("Arial", 14, "bold"))
lbl_score.pack()

main_frame = tk.Frame(root)
main_frame.pack(pady=40)

tk.Label(main_frame, text="Nhập chuỗi văn bản:", font=("Arial", 11)).pack(pady=2)
entry_text = tk.Entry(main_frame, width=50)
entry_text.pack(pady=2)

tk.Label(main_frame, text="Nhập số cột xử lý (Key):", font=("Arial", 11)).pack(pady=2)
entry_key = tk.Entry(main_frame, width=15)
entry_key.pack(pady=2)

frame_btn = tk.Frame(main_frame)
frame_btn.pack(pady=10)
tk.Button(frame_btn, text="Mã Hoá", command=handle_encrypt, width=12, bg="#f0ad4e", fg="black").pack(side=tk.LEFT, padx=10)
tk.Button(frame_btn, text="Giải Mã", command=handle_decrypt, width=12, bg="#5bc0de", fg="black").pack(side=tk.LEFT, padx=10)

tk.Label(main_frame, text="Kết quả xuất bản mã/giải mã:", font=("Arial", 11)).pack(pady=2)
entry_result = tk.Entry(main_frame, width=50, font=("Arial", 11, "bold"))
entry_result.pack(pady=2)

root.mainloop()