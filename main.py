import tkinter as tk
from tkinter import colorchooser
from canvas import DrawingCanvas
from file_manager import save_project, open_project, export_image


class CanvasStudio:
    def __init__(self, root):
        self.root = root
        self.root.title("Canvas Studio")
        self.root.geometry("1100x720")
        self.root.minsize(800, 500)
        self.root.configure(bg="#e9edf2")

        self.tool_buttons = {}
        self.create_header()
        self.create_workspace()
        self.create_statusbar()
        self.create_shortcuts()
        self.select_tool("pen", "畫筆")

    def create_header(self):
        header = tk.Frame(self.root, bg="#23354d", height=65)
        header.pack(fill="x")

        tk.Label(
            header,
            text="Canvas Studio",
            font=("Arial", 20, "bold"),
            bg="#23354d",
            fg="white"
        ).pack(side="left", padx=20, pady=15)

        actions = [
            ("開啟專案", lambda: open_project(self.canvas)),
            ("儲存專案", lambda: save_project(self.canvas)),
            ("匯出 PNG", lambda: export_image(self.canvas))
        ]

        for text, command in reversed(actions):
            tk.Button(
                header,
                text=text,
                command=command,
                bg="#3b506b",
                fg="white",
                activebackground="#506985",
                activeforeground="white",
                relief="flat",
                padx=14,
                pady=7
            ).pack(side="right", padx=5, pady=12)

    def create_workspace(self):
        workspace = tk.Frame(self.root, bg="#e9edf2")
        workspace.pack(fill="both", expand=True)

        sidebar = tk.Frame(workspace, bg="#f5f6f8", width=170)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        self.canvas = DrawingCanvas(workspace)
        self.canvas.pack(
            side="right",
            fill="both",
            expand=True,
            padx=18,
            pady=18
        )

        tk.Label(
            sidebar,
            text="DRAWING TOOLS",
            bg="#f5f6f8",
            fg="#687587",
            font=("Arial", 10, "bold")
        ).pack(pady=(20, 12))

        tools = [
            ("pen", "畫筆"),
            ("eraser", "橡皮擦"),
            ("line", "直線"),
            ("rectangle", "矩形"),
            ("oval", "橢圓")
        ]

        for tool, name in tools:
            button = tk.Button(
                sidebar,
                text=name,
                command=lambda t=tool, n=name: self.select_tool(t, n),
                relief="flat",
                bg="#e3e8ef",
                fg="#23354d",
                pady=7
            )

            button.pack(fill="x", padx=15, pady=3)
            self.tool_buttons[tool] = button

        tk.Label(
            sidebar,
            text="畫筆顏色",
            bg="#f5f6f8"
        ).pack(pady=(20, 5))

        self.color_button = tk.Button(
            sidebar,
            bg="#222222",
            command=self.choose_color,
            relief="flat",
            height=2
        )
        self.color_button.pack(fill="x", padx=15)

        tk.Label(
            sidebar,
            text="筆刷粗細",
            bg="#f5f6f8"
        ).pack(pady=(15, 0))

        self.size = tk.Scale(
            sidebar,
            from_=1,
            to=30,
            orient="horizontal",
            command=self.change_width,
            bg="#f5f6f8",
            highlightthickness=0
        )

        self.size.set(3)
        self.size.pack(fill="x", padx=15)

        actions = [
            ("Undo", self.canvas.undo),
            ("Redo", self.canvas.redo),
            ("清除畫布", self.canvas.clear)
        ]

        for text, command in actions:
            tk.Button(
                sidebar,
                text=text,
                command=command,
                relief="flat",
                bg="#dce3eb",
                fg="#23354d",
                pady=6
            ).pack(fill="x", padx=15, pady=4)

    def create_statusbar(self):
        statusbar = tk.Frame(self.root, bg="#23354d")
        statusbar.pack(fill="x")

        self.status = tk.Label(
            statusbar,
            text="目前工具：畫筆",
            bg="#23354d",
            fg="white"
        )
        self.status.pack(side="left", padx=15, pady=6)

        self.position = tk.Label(
            statusbar,
            text="X: 0   Y: 0",
            bg="#23354d",
            fg="white"
        )
        self.position.pack(side="right", padx=15)

        self.canvas.bind("<Motion>", self.update_position)

    def select_tool(self, tool, name):
        self.canvas.tool = tool

        for button in self.tool_buttons.values():
            button.configure(bg="#e3e8ef", fg="#23354d")

        self.tool_buttons[tool].configure(
            bg="#3b506b",
            fg="white"
        )

        self.status.configure(text=f"目前工具：{name}")

    def choose_color(self):
        color = colorchooser.askcolor(
            color=self.canvas.color
        )[1]

        if color:
            self.canvas.color = color
            self.color_button.configure(bg=color)

    def change_width(self, value):
        self.canvas.width = int(value)

    def update_position(self, event):
        self.position.configure(
            text=f"X: {event.x}   Y: {event.y}"
        )

    def create_shortcuts(self):
        self.root.bind(
            "<Control-z>",
            lambda event: self.canvas.undo()
        )

        self.root.bind(
            "<Control-y>",
            lambda event: self.canvas.redo()
        )

        self.root.bind(
            "<Control-s>",
            lambda event: save_project(self.canvas)
        )

        self.root.bind(
            "<Control-o>",
            lambda event: open_project(self.canvas)
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CanvasStudio(root)
    root.mainloop()
