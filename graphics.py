import tkinter as tk
import time

# Minimal Zelle-like graphics implementation using tkinter
# Provides Point, Circle, Line, Rectangle, Text, GraphWin classes used by the project.

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def getX(self):
        return self.x
    def getY(self):
        return self.y

class _BaseShape:
    def __init__(self):
        self._id = None
        self._win = None
    def draw(self, win):
        raise NotImplementedError
    def undraw(self):
        if self._id is not None and self._win is not None:
            try:
                self._win.canvas.delete(self._id)
            except Exception:
                pass
            self._id = None
    def move(self, dx, dy):
        if self._id is not None and self._win is not None:
            try:
                self._win.canvas.move(self._id, dx, dy)
            except Exception:
                pass
        # update stored coordinates if present
        if hasattr(self, 'cx'):
            self.cx += dx
        if hasattr(self, 'cy'):
            self.cy += dy
        if hasattr(self, 'x1'):
            self.x1 += dx; self.x2 += dx
        if hasattr(self, 'y1'):
            self.y1 += dy; self.y2 += dy
        if hasattr(self, 'x'):
            self.x += dx
        if hasattr(self, 'y'):
            self.y += dy

class Circle(_BaseShape):
    def __init__(self, center, r):
        super().__init__()
        self.cx = center.getX()
        self.cy = center.getY()
        self.r = r
        self.fill = ''
        self.outline = 'black'
        self.width = 1
    def setFill(self, c):
        self.fill = c
    def setOutline(self, c):
        self.outline = c
    def setWidth(self, w):
        self.width = w
    def draw(self, win):
        self._win = win
        x1 = self.cx - self.r; y1 = self.cy - self.r; x2 = self.cx + self.r; y2 = self.cy + self.r
        self._id = win.canvas.create_oval(x1, y1, x2, y2, fill=self.fill, outline=self.outline, width=self.width)
    def getCenter(self):
        if self._id is None:
            return Point(self.cx, self.cy)
        try:
            coords = self._win.canvas.coords(self._id)
            return Point((coords[0]+coords[2])/2, (coords[1]+coords[3])/2)
        except Exception:
            return Point(self.cx, self.cy)

class Line(_BaseShape):
    def __init__(self, p1, p2):
        super().__init__()
        self.x1 = p1.getX(); self.y1 = p1.getY(); self.x2 = p2.getX(); self.y2 = p2.getY()
        self.fill = 'black'; self.width = 1
    def setOutline(self, c): self.fill = c
    def setWidth(self, w): self.width = w
    def draw(self, win):
        self._win = win
        self._id = win.canvas.create_line(self.x1, self.y1, self.x2, self.y2, fill=self.fill, width=self.width)

class Rectangle(_BaseShape):
    def __init__(self, p1, p2):
        super().__init__()
        self.x1 = p1.getX(); self.y1 = p1.getY(); self.x2 = p2.getX(); self.y2 = p2.getY()
        self.fill = ''
        self.outline = 'black'
        self.width = 1
    def setFill(self, c): self.fill = c
    def setOutline(self, c): self.outline = c
    def setWidth(self, w): self.width = w
    def draw(self, win):
        self._win = win
        self._id = win.canvas.create_rectangle(self.x1, self.y1, self.x2, self.y2, fill=self.fill, outline=self.outline, width=self.width)

class Text(_BaseShape):
    def __init__(self, p, text):
        super().__init__()
        self.x = p.getX(); self.y = p.getY(); self.text = text
        self.size = 12; self.fill = 'black'
    def setSize(self, s):
        try:
            self.size = int(s)
        except Exception:
            self.size = 12
    def setFill(self, c): self.fill = c
    def setText(self, t): self.text = t;
    def setTextColor(self, c): self.setFill(c)
    def setStyle(self, s): pass
    def draw(self, win):
        self._win = win
        self._id = win.canvas.create_text(self.x, self.y, text=self.text, font=("Helvetica", self.size), fill=self.fill)

class GraphWin:
    def __init__(self, title, width, height, autoflush=True):
        self._root = tk.Tk()
        self._root.title(title)
        self.canvas = tk.Canvas(self._root, width=width, height=height, bg='white')
        self.canvas.pack()
        self._keys = []
        self._root.bind('<Key>', self._on_key)
        self._root.update()
    def _on_key(self, event):
        k = (event.keysym or '')
        if len(k) == 1:
            self._keys.append(k.lower())
        else:
            self._keys.append(k.lower())
    def setBackground(self, color):
        try: self.canvas.configure(bg=color)
        except Exception: pass
    def checkKey(self):
        try: self._root.update()
        except tk.TclError: raise
        if self._keys:
            return self._keys.pop(0)
        return ''
    def getKey(self):
        while True:
            try: self._root.update()
            except tk.TclError: raise
            if self._keys:
                return self._keys.pop(0)
            time.sleep(0.01)
    def update(self):
        try: self._root.update()
        except tk.TclError: raise
    def close(self):
        try: self._root.destroy()
        except Exception: pass


def create_stick_figure(x, y, color="black", frame=0):
    """Create a stick-person centered at (x,y) with frame-based leg animation.
    frame: 0 or 1 for alternating leg positions (running animation).
    Returns list of parts (Circle and Lines) with head as first element."""
    head = Circle(Point(x, y), 10)
    head.setFill(color)
    head.setOutline(color)

    body = Line(Point(x, y + 10), Point(x, y + 40))
    left_arm = Line(Point(x, y + 20), Point(x - 15, y + 20))
    right_arm = Line(Point(x, y + 20), Point(x + 15, y + 20))
    
    # Frame-based leg animation: legs alternate positions to simulate running
    if frame == 0:
        left_leg = Line(Point(x, y + 40), Point(x - 10, y + 60))
        right_leg = Line(Point(x, y + 40), Point(x + 8, y + 50))
    else:
        left_leg = Line(Point(x, y + 40), Point(x - 8, y + 50))
        right_leg = Line(Point(x, y + 40), Point(x + 10, y + 60))

    parts = [head, body, left_arm, right_arm, left_leg, right_leg]
    for p in parts:
        p.setWidth(2)
        p.setOutline(color)
    return parts

def draw_parts(win, parts):
    for p in parts:
        p.draw(win)

def undraw_parts(parts):
    for p in parts:
        p.undraw()

def move_parts(parts, dx, dy):
    for p in parts:
        p.move(dx, dy)

def get_head_x(parts):
    # head is parts[0]
    return parts[0].getCenter().getX()

def flush_keys(win):
    """Clear any pending keystrokes in the buffer."""
    while win.checkKey():
        pass

def draw_frame_border(win, x1, y1, x2, y2, color="black", width=3):
    """Draw a rectangular border frame."""
    rect = Rectangle(Point(x1, y1), Point(x2, y2))
    rect.setOutline(color)
    rect.setWidth(width)
    rect.draw(win)
    return [rect]

def animate_welcome_screen(win, WIN_W, WIN_H):
    """Display a framed welcome/title screen animation."""
    bg = Rectangle(Point(0, 0), Point(WIN_W, WIN_H))
    bg.setFill("light cyan")
    bg.draw(win)
    
    frame_items = draw_frame_border(win, 150, 80, WIN_W - 150, WIN_H - 80, "darkblue", 4)
    
    title = Text(Point(WIN_W // 2, 120), "KEYBOARD RACER")
    title.setSize(32) # Within legal limit <= 36
    title.setFill("darkblue")
    title.setStyle("bold")
    title.draw(win)
    
    subtitle = Text(Point(WIN_W // 2, 160), "A Speed Game of Alternating Keys")
    subtitle.setSize(14)
    subtitle.draw(win)
    
    instructions = [
        "PLAYER 1: Press D, then F, then D, then F...",
        "PLAYER 2: Press J, then K, then J, then K...",
        "Alternate your keys fast to run!",
        "",
        "Press SPACE to begin"
    ]
    
    y_pos = 220
    inst_items = []
    for line in instructions:
        t = Text(Point(WIN_W // 2, y_pos), line)
        t.setSize(12)
        if "Press SPACE" in line:
            t.setFill("darkgreen")
            t.setStyle("bold")
        t.draw(win)
        inst_items.append(t)
        y_pos += 30
    
    win.update()
    
    # Wait for space key
    flush_keys(win)
    while True:
        key = win.checkKey()
        if key == 'space':
            break
        time.sleep(0.05)
    
    # Clean up
    bg.undraw()
    for item in frame_items + inst_items + [title, subtitle]:
        item.undraw()

def animate_victory(win, WIN_W, WIN_H, winner_name, final_time):
    """Display a framed victory celebration animation."""
    
    # 1. Cooldown to prevent spam-skipping
    time.sleep(1.0) 
    flush_keys(win) # Clear buffered keys from the race

    overlay = Rectangle(Point(0, 0), Point(WIN_W, WIN_H))
    overlay.setFill("lightyellow")
    overlay.draw(win)
    
    frame_items = draw_frame_border(win, 100, 50, WIN_W - 100, WIN_H - 100, "gold", 5)
    
    victory = Text(Point(WIN_W // 2, 100), "VICTORY!")
    victory.setSize(30)
    victory.setFill("darkgreen")
    victory.setStyle("bold")
    victory.draw(win)
    
    winner_text = Text(Point(WIN_W // 2, 160), f"{winner_name} wins!")
    winner_text.setSize(22)
    winner_text.setFill("darkblue")
    winner_text.draw(win)
    
    time_text = Text(Point(WIN_W // 2, 210), f"Time: {final_time:.2f}s")
    time_text.setSize(18)
    time_text.draw(win)
    
    prompt = Text(Point(WIN_W // 2, WIN_H - 80), "Press 'R' to Race Again\nPress 'Q' to Quit")
    prompt.setSize(12)
    prompt.draw(win)

    win.update()

    # Wait for valid input
    key = ""
    while key not in ['r', 'q']:
        key = win.checkKey().lower()
        time.sleep(0.05)
    
    # Clean up
    overlay.undraw()
    for item in frame_items + [victory, winner_text, time_text, prompt]:
        item.undraw()
    
    return key == 'r'

def run_race(two_player=True):
    WIN_W, WIN_H = 900, 360
    # autoflush=False is CRITICAL for smooth animations
    win = GraphWin("Keyboard Racer", WIN_W, WIN_H, autoflush=False)
    win.setBackground("light blue")
    
    animate_welcome_screen(win, WIN_W, WIN_H)

    # --- Setup Scene ---
    finish_x = WIN_W - 120
    
    # Finish line (drawn once)
    for i in range(0, WIN_H, 20):
        rect = Rectangle(Point(finish_x, i), Point(finish_x + 20, i + 20))
        rect.setFill("white" if (i // 20) % 2 == 0 else "black")
        rect.setOutline("")
        rect.draw(win)
    
    finish_text = Text(Point(finish_x + 10, 20), "FINISH")
    finish_text.setSize(10)
    finish_text.setStyle("bold")
    finish_text.setTextColor("white")
    finish_text.draw(win)

    instruct = Text(Point(WIN_W / 2, 30), "P1: D & F  |  P2: J & K")
    instruct.setSize(12)
    instruct.setStyle("bold")
    instruct.draw(win)

    timer_text = Text(Point(80, 30), "Time: 0.00s")
    timer_text.setSize(12)
    timer_text.draw(win)

    # Racers
    p1_y, p2_y = 140, 240
    p1_start_x = 100
    p2_start_x = 100
    
    p1_parts = create_stick_figure(p1_start_x, p1_y, "darkgreen", 0)
    p2_parts = create_stick_figure(p2_start_x, p2_y, "purple", 0)
    
    draw_parts(win, p1_parts)
    draw_parts(win, p2_parts)
    
    win.update() # First render

    # --- Game Loop ---
    while True:
        # Reset positions
        undraw_parts(p1_parts)
        undraw_parts(p2_parts)
        
        p1_parts = create_stick_figure(p1_start_x, p1_y, "darkgreen", 0)
        p2_parts = create_stick_figure(p2_start_x, p2_y, "purple", 0)
        
        draw_parts(win, p1_parts)
        draw_parts(win, p2_parts)
        
        p1_prev, p2_prev = "", ""
        p1_keys = ("d", "f")
        p2_keys = ("j", "k")
        anim_frame_p1 = 0
        anim_frame_p2 = 0
        
        timer_text.setText("Time: 0.00s")
        win.update()

        # Countdown
        cd_text = Text(Point(WIN_W / 2, WIN_H / 2), "")
        cd_text.setSize(36) # CHANGED: Max size allowed by graphics.py is 36
        cd_text.setTextColor("red")
        cd_text.setStyle("bold")
        cd_text.draw(win)
        
        for count in ["3", "2", "1", "GO!"]:
            cd_text.setText(count)
            win.update()
            time.sleep(0.8)
        
        cd_text.undraw()
        win.update()
        
        # Race Start
        start_time = time.time()
        race_over = False
        winner = None
        winner_time = 0
        
        # Clear any keys pressed during countdown
        flush_keys(win)

        while not race_over:
            key = win.checkKey().lower()
            
            # --- Player 1 Logic ---
            if key in p1_keys and key != p1_prev:
                p1_prev = key
                move_parts(p1_parts, 10, 0)
                
                # Animate legs: redraw sticking figure with new frame
                anim_frame_p1 = (anim_frame_p1 + 1) % 2
                current_x = get_head_x(p1_parts)
                undraw_parts(p1_parts)
                p1_parts = create_stick_figure(current_x, p1_y, "darkgreen", anim_frame_p1)
                draw_parts(win, p1_parts)

            # --- Player 2 Logic ---
            if two_player and key in p2_keys and key != p2_prev:
                p2_prev = key
                move_parts(p2_parts, 10, 0)
                
                # Animate legs
                anim_frame_p2 = (anim_frame_p2 + 1) % 2
                current_x = get_head_x(p2_parts)
                undraw_parts(p2_parts)
                p2_parts = create_stick_figure(current_x, p2_y, "purple", anim_frame_p2)
                draw_parts(win, p2_parts)

            # --- Update Timer ---
            elapsed = time.time() - start_time
            timer_text.setText(f"Time: {elapsed:.2f}s")

            # --- Check Win ---
            if get_head_x(p1_parts) >= finish_x:
                race_over = True
                winner = "Player 1"
                winner_time = elapsed
            elif two_player and get_head_x(p2_parts) >= finish_x:
                race_over = True
                winner = "Player 2"
                winner_time = elapsed

            # Update screen frame
            win.update()
            
            # Small sleep to cap CPU usage (approx 60 FPS)
            time.sleep(0.016)

        # Show Victory (returns True if playing again)
        if not animate_victory(win, WIN_W, WIN_H, winner, winner_time):
            break

    win.close()

if __name__ == "__main__":
    run_race(two_player=True)