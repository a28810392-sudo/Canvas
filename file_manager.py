import json
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw


def save_project(canvas):
    path = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("Canvas Project", "*.json")]
    )

    if not path:
        return

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(canvas.shapes, file, indent=4)

        messagebox.showinfo("Canvas Studio", "專案儲存成功")

    except OSError as error:
        messagebox.showerror("錯誤", str(error))


def open_project(canvas):
    path = filedialog.askopenfilename(
        filetypes=[("Canvas Project", "*.json")]
    )

    if not path:
        return

    try:
        with open(path, "r", encoding="utf-8") as file:
            shapes = json.load(file)

        canvas.load_shapes(shapes)

    except (OSError, ValueError, TypeError, KeyError) as error:
        messagebox.showerror("錯誤", str(error))


def export_image(canvas):
    path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not path:
        return

    image = Image.new(
        "RGB",
        (canvas.winfo_width(), canvas.winfo_height()),
        "white"
    )

    draw = ImageDraw.Draw(image)

    for shape in canvas.shapes:
        tool = shape["tool"]
        points = shape["points"]
        color = shape["color"]
        width = shape["width"]

        if tool in ("pen", "eraser", "line"):
            draw.line(
                points,
                fill=color,
                width=width,
                joint="curve"
            )

            if tool in ("pen", "eraser"):
                radius = width / 2

                for x, y in zip(points[::2], points[1::2]):
                    draw.ellipse(
                        (x-radius, y-radius, x+radius, y+radius),
                        fill=color
                    )

        else:
            x1, y1, x2, y2 = points

            box = (
                min(x1, x2),
                min(y1, y2),
                max(x1, x2),
                max(y1, y2)
            )

            if tool == "rectangle":
                draw.rectangle(
                    box,
                    outline=color,
                    width=width
                )

            elif tool == "oval":
                draw.ellipse(
                    box,
                    outline=color,
                    width=width
                )

    try:
        image.save(path)
        messagebox.showinfo("Canvas Studio", "圖片匯出成功")

    except OSError as error:
        messagebox.showerror("錯誤", str(error))
