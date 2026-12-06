def draw_shape(canvas, shape):
    tool = shape["tool"]
    points = shape["points"]
    color = shape["color"]
    width = shape["width"]

    if tool in ("pen", "eraser"):
        return canvas.create_line(
            *points,
            fill=color,
            width=width,
            capstyle="round",
            joinstyle="round"
        )

    elif tool == "line":
        return canvas.create_line(
            *points,
            fill=color,
            width=width
        )

    elif tool == "rectangle":
        return canvas.create_rectangle(
            *points,
            outline=color,
            width=width
        )

    elif tool == "oval":
        return canvas.create_oval(
            *points,
            outline=color,
            width=width
        )
