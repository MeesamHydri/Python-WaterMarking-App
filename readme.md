# 🖼️ Watermarking App (Tkinter + Pillow)

A simple **Python GUI application** built with **Tkinter** and **Pillow (PIL)** that allows users to upload an image, add a custom text watermark, preview it, and save the watermarked image.

---

## 🚀 Features
- Upload images (`.jpg`, `.jpeg`, `.png`, `.bmp`, `.gif`).
- Add custom watermark text through an input field.
- Preview the watermarked image in the app before saving.
- Saves the final image with watermark as **`watermarked.png`**.
- Semi-transparent watermark applied at the bottom-right corner.

---

## 📸 Demo (How It Works)
1. Run the app.  
2. Click **Upload** to select an image.  
3. Enter your watermark text.  
4. Click **Apply** to overlay the watermark.  
5. The watermarked image is saved locally as `watermarked.png`.  

---

## 🛠️ Requirements
- Python **3.10+** (tested with 3.12)
- Libraries:
  - **tkinter** (comes with Python)
  - **pillow**

Install dependencies with:
```bash
pip install pillow
