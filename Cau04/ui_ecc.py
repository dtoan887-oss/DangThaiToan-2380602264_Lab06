import tkinter as tk
from tkinter import messagebox

# Định nghĩa các tham số của một Đường cong Elliptic: y^2 = x^3 + ax + b (mod p)
p_curve = 263
a_curve = 2
b_curve = 3
G_point = (2, 7) # Điểm cơ sở

def ecc_multiply(k, point):
    if k == 0: return (0, 0)
    x, y = point
    rx, ry = x, y
    for _ in range(k - 1):
        rx = (rx + x) % p_curve
        ry = (ry + y) % p_curve
    return (rx, ry)

# Khởi tạo cặp khóa ngẫu nhiên cho hệ thống
private_key = 15
public_key = ecc_multiply(private_key, G_point)

def ecc_encrypt():
    text = entry_plain.get()
    if not text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập văn bản cần mã hoá")
        return
    cipher_list = []
    for char in text:
        val = ord(char)
        encrypted_val = (val + public_key[0] + public_key[1]) % 256
        cipher_list.append(str(encrypted_val))
    entry_cipher.delete(0, tk.END)
    entry_cipher.insert(0, "-".join(cipher_list))

def ecc_decrypt():
    cipher_text = entry_cipher.get()
    if not cipher_text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập mã hóa")
        return
    try:
        cipher_list = cipher_text.split("-")
        plain_chars = []
        for val in cipher_list:
            decrypted_val = (int(val) - public_key[0] - public_key[1]) % 256
            plain_chars.append(chr(decrypted_val))
        entry_plain.delete(0, tk.END)
        entry_plain.insert(0, "".join(plain_chars))
    except Exception:
        messagebox.showerror("Lỗi", "Chuỗi bản mã hóa ECC không đúng định dạng!")

root = tk.Tk()
root.title("ECC Cipher Demo - 2380602264_Đặng Thái Toàn")
root.geometry("520x340")

# Ô Điểm góc trên bên phải
score_frame = tk.LabelFrame(root, text="Điểm", font=("Arial", 9, "bold"))
score_frame.place(x=430, y=5, width=70, height=50)
lbl_score = tk.Label(score_frame, text="", font=("Arial", 14, "bold"))
lbl_score.pack()

main_frame = tk.Frame(root)
main_frame.pack(pady=45)

tk.Label(main_frame, text="Nhập thông điệp gốc (Plaintext):", font=("Arial", 10)).pack(pady=2)
entry_plain = tk.Entry(main_frame, width=55)
entry_plain.pack(pady=2)

frame_btn = tk.Frame(main_frame)
frame_btn.pack(pady=10)
tk.Button(frame_btn, text="Mã Hoá (ECC)", command=ecc_encrypt, bg="#222", fg="white", width=15).pack(side=tk.LEFT, padx=10)
tk.Button(frame_btn, text="Giải Mã (ECC)", command=ecc_decrypt, bg="#777", fg="white", width=15).pack(side=tk.LEFT, padx=10)

tk.Label(main_frame, text="Bản mã hóa (Ciphertext ECC):", font=("Arial", 10)).pack(pady=2)
entry_cipher = tk.Entry(main_frame, width=55)
entry_cipher.pack(pady=2)

tk.Label(main_frame, text=f"ECC Public Key Khởi tạo từ G{G_point}: ({public_key[0]}, {public_key[1]})", fg="green").pack(pady=10)

root.mainloop()