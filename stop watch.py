from tkinter import*
import time

class TimerStopwatch:
    def __init__(self):
        self.startTimer = None
        self.RunTimer = False
        self.ElapsedTimer = 0

    def start(self):
        if not self.RunTimer:
            self.ElapsedTimer = time.perf_counter() - self.ElapsedTimer
            self.RunTimer = True

    def stop(self):
        if not self.RunTimer:
            self.startTimer = time.perf_counter() - self.ElapsedTimer
            self.RunTimer = False

    def reset(self):
        self.startTimer = None
        self.RunTimer = False
        self.ElapsedTimer = 0

    def update(self):
        if self.RunTimer:
            self.ElapsedTimer = time.perf_counter() - self.startTimer
        minutes = int(self.ElapsedTimer / 60)
        seconds = int(self.ElapsedTimer - minutes *60.0)
        hundredths = int((self.ElapsedTimer - minutes * 60.0 - seconds) * 100.0)
        return f'{minutes:02d}:{seconds:02d}:{hundredths:02d}'


class App:
    def __init__(self):
        self.root = root
        self.root.title("Stop watch")
        self.stopwatch = TimerStopwatch()
        root.geometry("1140x600+100+50")
        self.root.configure(bg = "cadet blue")

root = Tk()
app = App()
root.mainloop()
root.destroy()