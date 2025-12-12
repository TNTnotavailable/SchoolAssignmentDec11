from graphics import *
import time

# Provide a local GraphWin fallback if graphics module does not define it
try:
    GraphWin
except NameError:
    import tkinter as _tk

    class GraphWin:
        def __init__(self, title, width, height, autoflush=True):
            self._root = _tk.Tk()
            self._root.title(title)
            self.canvas = _tk.Canvas(self._root, width=width, height=height, bg='white')
            self.canvas.pack()
            self._keys = []
            self._root.bind('<Key>', self._on_key)
            # Ensure window exists
            self._root.update()

        def _on_key(self, event):
            k = (event.keysym or '')
            self._keys.append(k.lower())

        def setBackground(self, color):
            try:
                self.canvas.configure(bg=color)
            except Exception:
                pass

        def checkKey(self):
            try:
                self._root.update()
            except _tk.TclError:
                raise
            if self._keys:
                return self._keys.pop(0)
            return ''

        def getKey(self):
            while True:
                try:
                    self._root.update()
                except _tk.TclError:
                    raise
                if self._keys:
                    return self._keys.pop(0)
                time.sleep(0.01)

        def update(self):
            try:
                self._root.update()
            except _tk.TclError:
                raise

        def close(self):
            try:
                self._root.destroy()
            except Exception:
                pass


def create_stick_figure(x, y, color="black", frame=0):
    """Create a stick-person centered at (x,y) with frame-based leg animation.
    frame: 0 or 1 for alternating leg positions (running animation).
    Returns list of parts (Circle and Lines) with head as first element."""
    head = Circle(Point(x, y), 10)
    head.setFill(color)
    head.setOutline(color)

    body = Line(Point(x, y + 10), Point(x, y + 40))
    # Arms move with frame: frame 0 = arms down (spread), frame 1 = arms up (pointing upwards)
    if frame == 0:
        # arms down and out to sides
        left_arm = Line(Point(x, y + 20), Point(x - 15, y + 20))
        right_arm = Line(Point(x, y + 20), Point(x + 15, y + 20))
    else:
        # arms pointing upwards above the head
        left_arm = Line(Point(x, y + 6), Point(x - 12, y - 18))
        right_arm = Line(Point(x, y + 6), Point(x + 12, y - 18))
    
    # Frame-based leg animation: legs alternate positions to simulate running
    if frame == 0:
        # legs spread
        left_leg = Line(Point(x, y + 40), Point(x - 10, y + 60))
        right_leg = Line(Point(x, y + 40), Point(x + 10, y + 60))
    else:
        # legs in (knees up)
        left_leg = Line(Point(x, y + 40), Point(x - 6, y + 52))
        right_leg = Line(Point(x, y + 40), Point(x + 6, y + 52))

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
    title.setSize(32)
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

    # Simple star animation loop while waiting for input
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
    p1_start_x = p2_start_x = 100
    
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
        
        p1_x = p1_start_x
        p2_x = p2_start_x
        p1_parts = create_stick_figure(p1_x, p1_y, "darkgreen", 0)
        p2_parts = create_stick_figure(p2_x, p2_y, "purple", 0)
        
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
        cd_text.setSize(48)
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
                p1_x += 10
                # Recreate stick figure at new x with animated legs
                anim_frame_p1 = (anim_frame_p1 + 1) % 2
                undraw_parts(p1_parts)
                p1_parts = create_stick_figure(p1_x, p1_y, "darkgreen", anim_frame_p1)
                draw_parts(win, p1_parts)

            # --- Player 2 Logic ---
            if two_player and key in p2_keys and key != p2_prev:
                p2_prev = key
                p2_x += 10
                # Recreate stick figure at new x with animated legs
                anim_frame_p2 = (anim_frame_p2 + 1) % 2
                undraw_parts(p2_parts)
                p2_parts = create_stick_figure(p2_x, p2_y, "purple", anim_frame_p2)
                draw_parts(win, p2_parts)
            # --- Update Timer ---
            elapsed = time.time() - start_time
            timer_text.setText(f"Time: {elapsed:.2f}s")

            # --- Check Win ---
            if p1_x >= finish_x:
                race_over = True
                winner = "Player 1"
                winner_time = elapsed
            elif two_player and p2_x >= finish_x:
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