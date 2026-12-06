import tkinter as tk
from history import History
from tools import draw_shape


class DrawingCanvas(tk.Canvas):
    def __init__(self, parent):
        super().__init__(
            parent,
            bg="white",
            highlightthickness=0,
            cursor="crosshair"
        )

        self.tool = "pen"
        self.color = "#222222"
        self.width = 3
        self.shapes = []
        self.history = History()
        self.current_shape = None
        self.preview = None

        self.bind("<Button-1>", self.start_draw)
        self.bind("<B1-Motion>", self.drawing)
        self.bind("<ButtonRelease-1>", self.end_draw)

    def start_draw(self, event):
        self.history.save(self.shapes)

        color = self.color

        if self.tool == "eraser":
            color = "white"

        self.current_shape = {
            "tool": self.tool,
            "color": color,
            "width": self.width,
            "points": [
                event.x, event.y,
                event.x, event.y
            ]
        }

        self.preview = draw_shape(
            self, self.current_shape
        )

    def drawing(self, event):
        if self.current_shape is None:
            return

        points = self.current_shape["points"]

        if self.current_shape["tool"] in ("pen", "eraser"):
            points.extend([event.x, event.y])
        else:
            points[2:] = [event.x, event.y]

        self.coords(self.preview, *points)

    def end_draw(self, event):
        if self.current_shape is not None:
            self.drawing(event)
            self.shapes.append(self.current_shape)
            self.current_shape = None
            self.preview = None

    def redraw(self):
        self.delete("all")

        for shape in self.shapes:
            draw_shape(self, shape)

    def undo(self):
        self.shapes = self.history.undo(self.shapes)
        self.redraw()

    def redo(self):
        self.shapes = self.history.redo(self.shapes)
        self.redraw()

    def clear(self):
        self.history.save(self.shapes)
        self.shapes = []
        self.redraw()

    def load_shapes(self, shapes):
        self.shapes = shapes
        self.history.reset()
        self.redraw()
