import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
# Image.MAX_IMAGE_PIXELS = None  # 移除限制
import os

image_paths = []

# 合併圖片，含間距 spacing 參數
def combine_images(image_paths, direction='horizontal', spacing=0):
    images = [Image.open(path).convert("RGBA") for path in image_paths]
    widths, heights = zip(*(img.size for img in images))

    if direction == 'horizontal':
        total_width = sum(widths) + spacing * (len(images) - 1)
        max_height = max(heights)
        result = Image.new("RGBA", (total_width, max_height), (0, 0, 0, 0))
        x_offset = 0
        for img in images:
            result.paste(img, (x_offset, 0))
            x_offset += img.width + spacing
    else:
        max_width = max(widths)
        total_height = sum(heights) + spacing * (len(images) - 1)
        result = Image.new("RGBA", (max_width, total_height), (0, 0, 0, 0))
        y_offset = 0
        for img in images:
            result.paste(img, (0, y_offset))
            y_offset += img.height + spacing

    return result

# 選擇資料夾
def select_folder():
    folder = filedialog.askdirectory()
    if folder:
        files = sorted([
            os.path.join(folder, f)
            for f in os.listdir(folder)
            if f.lower().endswith(".png")
        ])
        if not files:
            messagebox.showwarning("沒有圖片", "該資料夾中沒有 PNG 檔案")
            return
        global image_paths
        image_paths = files
        folder_label.config(text=f"已讀取 {len(files)} 張圖片")

# 匯出圖片
def export_sprite_sheet():
    if not image_paths:
        messagebox.showwarning("請選擇圖片", "請先選擇一個資料夾")
        return

    try:
        spacing = int(spacing_entry.get())
        if spacing < 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("錯誤", "間距必須是正整數或 0")
        return

    direction = direction_var.get()
    output_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not output_path:
        return

    try:
        result = combine_images(image_paths, direction, spacing)
        result.save(output_path)
        messagebox.showinfo("完成", f"已成功匯出序列圖：\n{output_path}")
    except Exception as e:
        messagebox.showerror("錯誤", f"匯出失敗：\n{e}")

# GUI 設計
root = tk.Tk()
root.title("2D 序列圖合併工具")
root.geometry("500x320")

direction_var = tk.StringVar(value="horizontal")

tk.Label(root, text="步驟 1：選擇含 PNG 圖片的資料夾").pack(pady=5)
tk.Button(root, text="📁 選擇資料夾", command=select_folder).pack()
folder_label = tk.Label(root, text="尚未選擇資料夾")
folder_label.pack()

tk.Label(root, text="步驟 2：選擇合併方向").pack(pady=5)
tk.Radiobutton(root, text="橫向（left → right）", variable=direction_var, value="horizontal").pack()
tk.Radiobutton(root, text="縱向（top → bottom）", variable=direction_var, value="vertical").pack()

tk.Label(root, text="步驟 3：設定圖片間距（像素）").pack(pady=5)
spacing_entry = tk.Entry(root)
spacing_entry.insert(0, "10")
spacing_entry.pack()

tk.Button(root, text="✅ 步驟 4：匯出序列圖", command=export_sprite_sheet,
          bg="#4CAF50", fg="white", padx=10, pady=5).pack(pady=15)

tk.Label(root, text="Powered by Pillow + Tkinter", fg="gray").pack()

root.mainloop()
