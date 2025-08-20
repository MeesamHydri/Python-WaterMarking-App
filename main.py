from tkinter import *
from PIL import Image, ImageDraw, ImageFont, ImageTk
from tkinter import filedialog
FONT_NAME = "Courier"
SELECTED_FILE_PATH = None
img_preview = None

#Functions

def upload_image():
    global SELECTED_FILE_PATH, img_preview
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    if file_path:
        SELECTED_FILE_PATH = file_path
        print("Image Selected", SELECTED_FILE_PATH)

        #Open image and preview
        img = Image.open(file_path)
        img = img.resize((400,400))
        img_preview = ImageTk.PhotoImage(img)

        #Show it in label
        img_label.config(image=img_preview)
        img_label.image = img_preview


def apply_watermark():
    global img_label,img_preview,SELECTED_FILE_PATH

    if not SELECTED_FILE_PATH:
        print("No image selected.")
        return

    # Open the selected image
    img = Image.open(SELECTED_FILE_PATH).convert("RGBA")

    # Get watermark text from entry box
    watermark_text = text.get()
    if not watermark_text.strip():
        print("No watermark text entered.")
        return

    # Create drawing context
    draw = ImageDraw.Draw(img)

    # Load font (fallback if not found)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 50)  # macOS font
    except:
        font = ImageFont.load_default()

    # ✅ Get text size using textbbox
    bbox = draw.textbbox((0, 0), watermark_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Position watermark at bottom-right
    x = img.width - text_width - 10
    y = img.height - text_height - 10

    # Draw watermark (semi-transparent white)
    draw.text((x, y), watermark_text, font=font, fill=(255, 255, 255, 128))

    # Show preview in Tkinter
    img_preview = ImageTk.PhotoImage(img.resize((400, 400)))
    img_label.config(image=img_preview)
    img_label.image = img_preview

    # Save watermarked image
    img.save("watermarked.png")
    print("Watermark applied and saved as watermarked.png")


window = Tk()
window.title("Water Marking App")
window.config(padx=50, pady=50)


title_label = Label(text="Please upload an Image", font=(FONT_NAME, 14))
title_label.grid(column=0, row=0)

#Upload image button
upload_button = Button(text="upload", highlightthickness=0, command=upload_image)
upload_button.grid(column=1, row=0)

#Text to be provided by user
text_label = Label(text="Enter the text to be written on Image", font=(FONT_NAME, 12))
text_label.grid(column=0, row=1)
text = Entry()
text.grid(column=1, row=1)

#Save or Apply button
save_button = Button(text="apply", highlightthickness=0, command=apply_watermark)
save_button.grid(column=1, row=4)

img_label = Label(window)
img_label.grid(column=1, row=5)

window.mainloop()