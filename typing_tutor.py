import tkinter as tk
import random
import time

WORDS = ("the be to of and a in that have it for not on with he as you do at this but his by from they we say her she or an "
         "will my one all would there their what so up out if about who get which go me when make can like time no just him "
         "know take people into year your good some could them see other than then now look only come its over think also back "
         "after use two how our work first well way even new want because any these give day most us").split()

DURATION = 60


class App:
    def __init__(self, root):
        self.root = root
        root.title("Fast Typing Tutor")
        root.geometry("900x520")
        root.configure(bg="#1e1e2e")

        self.info = tk.Label(root, text="", font=("Segoe UI", 16), bg="#1e1e2e", fg="#cdd6f4")
        self.info.pack(pady=15)

        self.text = tk.Text(root, font=("Consolas", 22), wrap="word", height=6, width=50,
                            bg="#313244", fg="#a6adc8", relief="flat", padx=15, pady=15)
        self.text.pack(pady=10)
        self.text.tag_config("ok", foreground="#a6e3a1")
        self.text.tag_config("bad", foreground="#f38ba8", background="#45475a")
        self.text.tag_config("cur", background="#585b70")
        self.text.config(state="disabled")

        self.entry = tk.Entry(root, font=("Consolas", 20), width=40, bg="#45475a", fg="white",
                              insertbackground="white", relief="flat")
        self.entry.pack(pady=10, ipady=6)
        self.entry.bind("<KeyRelease>", self.on_key)

        self.btn = tk.Button(root, text="Restart (Esc)", font=("Segoe UI", 12), command=self.reset,
                             bg="#89b4fa", relief="flat", padx=12, pady=4)
        self.btn.pack(pady=8)
        root.bind("<Escape>", lambda e: self.reset())
        self.reset()

    def reset(self):
        self.target = " ".join(random.choice(WORDS) for _ in range(80))
        self.started = False
        self.done = False
        self.start_time = 0
        self.text.config(state="normal")
        self.text.delete("1.0", "end")
        self.text.insert("1.0", self.target)
        self.text.config(state="disabled")
        self.entry.config(state="normal")
        self.entry.delete(0, "end")
        self.entry.focus()
        self.info.config(text=f"Type karna shuru karo!  Time: {DURATION}s")

    def stats(self):
        typed = self.entry.get()
        correct = sum(1 for i, c in enumerate(typed) if i < len(self.target) and c == self.target[i])
        elapsed = max(time.time() - self.start_time, 1)
        wpm = (correct / 5) / (elapsed / 60)
        acc = (correct / len(typed) * 100) if typed else 100
        return wpm, acc

    def on_key(self, event):
        if self.done:
            return
        if not self.started and self.entry.get():
            self.started = True
            self.start_time = time.time()
            self.tick()
        typed = self.entry.get()
        self.text.config(state="normal")
        for t in ("ok", "bad", "cur"):
            self.text.tag_remove(t, "1.0", "end")
        for i, c in enumerate(typed):
            if i >= len(self.target):
                break
            tag = "ok" if c == self.target[i] else "bad"
            self.text.tag_add(tag, f"1.0+{i}c", f"1.0+{i + 1}c")
        if len(typed) < len(self.target):
            self.text.tag_add("cur", f"1.0+{len(typed)}c", f"1.0+{len(typed) + 1}c")
        self.text.config(state="disabled")

    def tick(self):
        if self.done:
            return
        left = DURATION - int(time.time() - self.start_time)
        wpm, acc = self.stats()
        if left <= 0:
            self.done = True
            self.entry.config(state="disabled")
            self.info.config(text=f"Time up!  WPM: {wpm:.0f}   Accuracy: {acc:.0f}%   (Esc = restart)")
            return
        self.info.config(text=f"Time: {left}s    WPM: {wpm:.0f}    Accuracy: {acc:.0f}%")
        self.root.after(200, self.tick)


root = tk.Tk()
App(root)
root.mainloop()
