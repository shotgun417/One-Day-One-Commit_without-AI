import tkinter as tk
from tkinter import messagebox
import time
global startButtonClicked
startButtonClicked = False
class TimerApp:
    def __init__(self,w):
        self.w = w
        self.w.title('타이머')
        self.var = tk.StringVar()
        self.var.set('00:00:00')
        self.label = tk.Label(w,text = '남은시간', font = ('', 18))
        self.label.pack()
        self.display = tk.Label(w, textvariable = self.var, font = ('',48))
        self.display.pack()
        self.time_label = tk.Label(w, text = '타이머 시간 (HH:MM:SS)')
        self.time_label.pack()
        self.time_entry = tk.Entry(w)
        self.time_entry.pack()
        self.start_bt = tk.Button(w, text = '시작' , command = self.start)
        self.start_bt.pack(side = tk.LEFT, padx = 10)
        #시작을 여러번 누를때마다 타이머가 가속되는 현상 발생
        #버튼 비활성화 혹은 버튼의 눌렸음을 확인하는 check 변수를 만들어 함수내에 넣기
        self.stop_bt = tk.Button(w, text = '정지', command = self.stop)
        self.stop_bt.pack(side = tk.RIGHT, padx = 10)

    

    def start(self):
        global startButtonClicked
        if not startButtonClicked:
            startButtonClicked = True
            input = self.time_entry.get()
            if input:
                self.var.set(input)
                self.time_left = self.parse_time(input)#사용자의 입력을 받아 parse_time에 넘김
            else:
                self.time_left = self.parse_time(self.var.get()) 
            self.update()
    def stop(self):
        if hasattr(self, 'timer'):
            self.w.after_cancel(self.timer)
            messagebox.showinfo('알람', '타이머가 정지되었습니다')

    def update(self):

        self.var.set(self.format_time(self.time_left))
        time.sleep(1) # issue #1, 1초마다 타이머가 줄어들도록 지연시간 추가
        if self.time_left > 0:
            self.time_left -= 1
            self.timer = self.w.after(100, self.update)
        else:
            messagebox.showinfo('알람', '타이머가 종료되었습니다')
    #사용자가 입력한 hh:mm:ss형식의 문자열을 초로 환산하는 함수
    def parse_time(self, time_str):
        h, m, s = map(int, time_str.split(':'))
        return h*3600 + m*60 + s
    
    def format_time(self, seconds):
        h = seconds // 3600 

        m = (seconds % 3600) // 60 
        s = (seconds % 3600) % 60  
        return f'{h:02d}:{m:02d}:{s:02d}'

if __name__ == '__main__':
    w = tk.Tk()
    appl = TimerApp(w)
    w.mainloop()