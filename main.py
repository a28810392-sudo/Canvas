import tkinter as tk
from tkinter import colorchooser, ttk
from PIL import Image, ImageDraw, ImageTk
from canvas import DrawingCanvas
from file_manager import save_project, open_project, export_image

BG = '#e8edf5'
PANEL = '#f7f9fc'
INK = '#344052'
BLUE = '#527eb8'


def rounded(canvas, x, y, w, h, color, radius=12):
    points = [x+radius,y,x+w-radius,y,x+w,y,x+w,y+radius,x+w,y+h-radius,x+w,y+h,x+w-radius,y+h,x+radius,y+h,x,y+h,x,y+h-radius,x,y+radius,x,y]
    return canvas.create_polygon(points, smooth=True, fill=color, outline='')


def icon(name, color):
    im = Image.new('RGBA', (96,96))
    d = ImageDraw.Draw(im)
    def line(points):
        d.line([(x*4,y*4) for x,y in points], fill=color, width=7, joint='curve')
    def box(coords, radius=0):
        d.rounded_rectangle(tuple(v*4 for v in coords), radius=radius*4, outline=color, width=7)
    if name == 'pen':
        line([(5,19),(6,14),(16,4),(20,8),(10,18),(5,19)])
        line([(13,7),(17,11)])
    elif name == 'eraser':
        line([(4,13),(13,4),(20,11),(11,20),(4,13)])
        line([(8,9),(15,16)])
        line([(11,20),(21,20)])
    elif name == 'line':
        line([(5,19),(19,5)])
    elif name == 'rectangle':
        box((4,5,20,19),2)
    elif name == 'oval':
        d.ellipse((16,16,80,80), outline=color,width=7)
    elif name in ('undo','redo'):
        points = [(9,5),(4,10),(9,15)]
        curve = [(4,10),(14,10),(18,12),(19,15),(17,19),(12,20)]
        if name == 'redo':
            points = [(24-x,y) for x,y in points]
            curve = [(24-x,y) for x,y in curve]
        line(points); line(curve)
    elif name == 'open':
        line([(3,19),(3,6),(10,6),(12,9),(21,9),(18,19),(3,19)])
    elif name == 'save':
        box((4,4,20,20),2); box((8,4,16,10)); box((8,14,16,20))
    elif name == 'export':
        line([(12,3),(12,15),(7,10)]); line([(12,15),(17,10)])
        line([(4,15),(4,20),(20,20),(20,15)])
    elif name == 'clear':
        line([(4,6),(20,6)]); line([(9,6),(9,3),(15,3),(15,6)])
        line([(6,6),(7,20),(17,20),(18,6)]); line([(10,10),(10,16)]); line([(14,10),(14,16)])
    return ImageTk.PhotoImage(im.resize((24,24), Image.Resampling.LANCZOS))


class IconButton(tk.Canvas):
    def __init__(self, parent, name, label, command, status):
        super().__init__(parent,width=44,height=44,bg=PANEL,highlightthickness=0,cursor='hand2')
        self.name = name
        self.normal = icon(name, INK)
        self.active = icon(name, 'white')
        self.selected = False
        self.render()
        self.bind('<Button-1>', lambda e: command())
        self.bind('<Enter>', lambda e: (self.render(True), status(label)))
        self.bind('<Leave>', lambda e: (self.render(), status('')))

    def render(self, hover=False):
        self.delete('all')
        color = BLUE if self.selected else '#e3eaf4' if hover else PANEL
        rounded(self,2,2,40,40,color,10)
        self.create_image(22,22,image=self.active if self.selected else self.normal)


class CanvasStudio:
    def __init__(self, root):
        self.root = root
        root.title('Canvas Studio')
        root.geometry('1050x680')
        root.minsize(720,480)
        root.configure(bg=BG)
        self.tool_buttons = {}
        self.tool_name = '畫筆'
        self.status = tk.StringVar(value='目前工具：畫筆')
        self.position = tk.StringVar(value='X: 0   Y: 0')
        self.create_workspace()
        self.create_shortcuts()
        self.select_tool('pen','畫筆')

    def hint(self, text):
        self.status.set(text or '目前工具：'+self.tool_name)

    def button(self, parent, name, label, command):
        return IconButton(parent,name,label,command,self.hint)

    def create_workspace(self):
        header = tk.Frame(self.root,bg=BG)
        header.pack(fill='x',padx=18,pady=(12,8))
        tk.Label(header,text='Canvas Studio',font=('Segoe UI',18,'bold'),bg=BG,fg=INK).pack(side='left')
        actions = tk.Frame(header,bg=PANEL)
        actions.pack(side='right')
        for name,label,command in [('open','開啟專案',lambda: open_project(self.canvas)),('save','儲存專案',lambda: save_project(self.canvas)),('export','匯出 PNG',lambda: export_image(self.canvas))]:
            self.button(actions,name,label,command).pack(side='left',padx=3,pady=3)
        footer = tk.Frame(self.root,bg=BG)
        footer.pack(side='bottom',fill='x',padx=20,pady=10)
        tk.Label(footer,textvariable=self.status,bg=BG,fg=INK).pack(side='left')
        tk.Label(footer,textvariable=self.position,bg=BG,fg=INK).pack(side='right')
        workspace = tk.Frame(self.root,bg=BG)
        workspace.pack(fill='both',expand=True,padx=14)
        left = tk.Frame(workspace,bg=PANEL,padx=5,pady=8)
        left.pack(side='left',fill='y',padx=(0,10))
        right = tk.Frame(workspace,bg=PANEL,padx=12,pady=12)
        right.pack(side='right',fill='y',padx=(10,0))
        holder = tk.Canvas(workspace,bg=BG,highlightthickness=0)
        holder.pack(side='left',fill='both',expand=True)
        self.canvas = DrawingCanvas(holder)
        item = holder.create_window(10,10,window=self.canvas,anchor='nw')
        def resize(event):
            holder.delete('card')
            shape = rounded(holder,1,1,event.width-2,event.height-2,'white',15)
            holder.addtag_withtag('card',shape)
            holder.tag_lower(shape)
            holder.itemconfigure(item,width=max(1,event.width-20),height=max(1,event.height-20))
        holder.bind('<Configure>',resize)
        self.canvas.bind('<Motion>',lambda e:self.position.set(f'X: {e.x}   Y: {e.y}'))
        for name,label in [('pen','畫筆'),('eraser','橡皮擦'),('line','直線'),('rectangle','矩形'),('oval','橢圓')]:
            b = self.button(left,name,label,lambda n=name,l=label:self.select_tool(n,l))
            b.pack(pady=3)
            self.tool_buttons[name] = b
        tk.Label(right,text='筆刷粗細',bg=PANEL,fg=INK,font=('Microsoft JhengHei',10)).pack(anchor='w')
        self.size_text = tk.StringVar(value='3 px')
        tk.Label(right,textvariable=self.size_text,bg=PANEL,fg=BLUE).pack(anchor='e')
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure('Brush.Horizontal.TScale',background=PANEL,troughcolor='#d9e2ef',sliderthickness=15)
        self.slider = tk.Canvas(right,width=144,height=24,bg=PANEL,highlightthickness=0,cursor='hand2')
        self.slider.pack(pady=(0,12))
        self.slider.bind('<Button-1>',self.slide)
        self.slider.bind('<B1-Motion>',self.slide)
        self.draw_slider(3)
        tk.Label(right,text='畫筆顏色',bg=PANEL,fg=INK,font=('Microsoft JhengHei',10)).pack(anchor='w',pady=(4,8))
        self.palette = tk.Canvas(right,width=144,height=144,bg=PANEL,highlightthickness=0)
        self.palette.pack()
        self.colors = ['#222222','#a5afbd','#d9dfe8','#ffffff','#f4ce66','#f49b67','#e9a8a4','#a8c987','#d6db80','#83bce5','#a5a2d6','#527eb8']
        self.draw_palette()
        self.palette.bind('<Button-1>',self.pick_color)
        self.custom = tk.Button(right,text='＋ 自訂顏色',command=self.choose_color,bg='#e5ebf4',fg=INK,relief='flat',pady=6,cursor='hand2')
        self.custom.pack(fill='x',pady=8)
        history = tk.Frame(right,bg=PANEL)
        history.pack(side='bottom')
        for name,label,command in [('undo','上一步 (Ctrl+Z)',self.canvas.undo),('redo','下一步 (Ctrl+Y)',self.canvas.redo),('clear','清除畫布',self.canvas.clear)]:
            self.button(history,name,label,command).pack(side='left')

    def draw_slider(self, value):
        self.slider.delete('all')
        self.slider.create_line(10,12,134,12,fill='#d9e2ef',width=5,capstyle='round')
        x = 10+(value-1)*124/29
        self.slider.create_line(10,12,x,12,fill=BLUE,width=5,capstyle='round')
        self.slider.create_oval(x-7,5,x+7,19,fill=BLUE,outline='white',width=1)

    def slide(self,event):
        value = max(1,min(30,round(1+(event.x-10)*29/124)))
        self.canvas.width = value
        self.size_text.set(f'{value} px')
        self.draw_slider(value)

    def draw_palette(self):
        self.palette.delete('all')
        for i,color in enumerate(self.colors):
            x = 24+(i%3)*48
            y = 18+(i//3)*36
            if color == self.canvas.color:
                self.palette.create_oval(x-16,y-16,x+16,y+16,outline=BLUE,width=2)
            self.palette.create_oval(x-12,y-12,x+12,y+12,fill=color,outline='#d6dce5')

    def pick_color(self,event):
        col,row = event.x//48,event.y//36
        if 0 <= col < 3 and 0 <= row < 4:
            self.canvas.color = self.colors[row*3+col]
            self.draw_palette()

    def choose_color(self):
        color = colorchooser.askcolor(color=self.canvas.color,parent=self.root)[1]
        if color:
            self.canvas.color = color
            self.custom.configure(bg=color,fg='white' if sum(int(color[i:i+2],16) for i in (1,3,5)) < 380 else INK)
            self.draw_palette()

    def select_tool(self,tool,name):
        self.canvas.tool = tool
        self.tool_name = name
        for key,button in self.tool_buttons.items():
            button.selected = key == tool
            button.render()
        self.hint('')

    def create_shortcuts(self):
        self.root.bind('<Control-z>',lambda e:self.canvas.undo())
        self.root.bind('<Control-y>',lambda e:self.canvas.redo())
        self.root.bind('<Control-s>',lambda e:save_project(self.canvas))
        self.root.bind('<Control-o>',lambda e:open_project(self.canvas))


if __name__ == '__main__':
    root = tk.Tk()
    app = CanvasStudio(root)
    root.mainloop()
