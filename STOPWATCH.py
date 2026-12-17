import time
import tkinter as tk


class TimerStopwatch:
    def __init__(self):
        self.start_time = None
        self.running = False
        self.elapsed = 0.0

    def start(self):
        if not self.running:
            self.start_time = time.perf_counter() - self.elapsed
            self.running = True

    def stop(self):
        if self.running:
            self.elapsed = time.perf_counter() - self.start_time
            self.running = False

    def reset(self):
        self.start_time = None
        self.running = False
        self.elapsed = 0.0

    def get_current_elapsed(self):
        if self.running and self.start_time is not None:
            return time.perf_counter() - self.start_time
        return self.elapsed

    def format_time(self):
        total = max(0.0, self.get_current_elapsed())
        minutes = int(total // 60)
        seconds = int(total % 60)
        hundredths = int((total - int(total)) * 100)
        return f"{minutes:02d}:{seconds:02d}:{hundredths:02d}"


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Stopwatch")
        self.root.geometry("1140x600+100+50")
        self.root.configure(bg="cadet blue")
        self.root.resizable(False, False)

        self.stopwatch = TimerStopwatch()

        self.time_label = tk.Label(
            self.root,
            text="00:00:00",
            font=("Consolas", 64, "bold"),
            bg="cadet blue",
            fg="white",
        )
        self.time_label.pack(pady=(90, 30))

        controls = tk.Frame(self.root, bg="cadet blue")
        controls.pack()

        tk.Button(
            controls,
            text="Start",
            font=("Arial", 16),
            width=10,
            command=self.stopwatch.start,
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            controls,
            text="Stop",
            font=("Arial", 16),
            width=10,
            command=self.stopwatch.stop,
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            controls,
            text="Reset",
            font=("Arial", 16),
            width=10,
            command=self.reset_display,
        ).grid(row=0, column=2, padx=10)

        self._tick()

    def reset_display(self):
        self.stopwatch.reset()
        self.time_label.config(text="00:00:00")

    def _tick(self):
        self.time_label.config(text=self.stopwatch.format_time())
        self.root.after(10, self._tick)


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()