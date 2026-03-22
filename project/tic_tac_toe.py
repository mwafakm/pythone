# لعبة Tic Tac Toe (X و O)
# باستخدام tkinter

import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة X و O - Tic Tac Toe")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # إعدادات اللعبة
        self.board = ['' for _ in range(9)]  # لوحة اللعبة (9 خانات)
        self.current_player = 'X'  # اللاعب الحالي
        self.game_active = True
        self.player_vs_computer = False  # وضع اللعب: لاعبين أو ضد الكمبيوتر
        
        # إنشاء الواجهة
        self.create_widgets()
        
    def create_widgets(self):
        # عنوان اللعبة
        title_label = tk.Label(
            self.root,
            text="لعبة X و O",
            font=("Arial", 24, "bold"),
            fg="darkblue"
        )
        title_label.pack(pady=10)
        
        # إطار اختيار وضع اللعب
        mode_frame = tk.Frame(self.root)
        mode_frame.pack(pady=10)
        
        tk.Label(
            mode_frame,
            text="اختر وضع اللعب:",
            font=("Arial", 12)
        ).pack(side=tk.LEFT, padx=5)
        
        self.mode_var = tk.StringVar(value="player")
        tk.Radiobutton(
            mode_frame,
            text="لاعبين",
            variable=self.mode_var,
            value="player",
            font=("Arial", 10),
            command=self.change_mode
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Radiobutton(
            mode_frame,
            text="ضد الكمبيوتر",
            variable=self.mode_var,
            value="computer",
            font=("Arial", 10),
            command=self.change_mode
        ).pack(side=tk.LEFT, padx=5)
        
        # إطار اللوحة
        board_frame = tk.Frame(self.root)
        board_frame.pack(pady=20)
        
        # إنشاء الأزرار (9 أزرار للوحة)
        self.buttons = []
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(
                    board_frame,
                    text="",
                    font=("Arial", 30, "bold"),
                    width=4,
                    height=2,
                    bg="lightgray",
                    activebackground="lightblue",
                    command=lambda row=i, col=j: self.make_move(row * 3 + col)
                )
                btn.grid(row=i, column=j, padx=5, pady=5)
                row.append(btn)
            self.buttons.append(row)
        
        # إطار معلومات اللاعب
        info_frame = tk.Frame(self.root)
        info_frame.pack(pady=10)
        
        self.status_label = tk.Label(
            info_frame,
            text=f"دور اللاعب: {self.current_player}",
            font=("Arial", 14, "bold"),
            fg="darkgreen"
        )
        self.status_label.pack()
        
        # زر إعادة اللعب
        restart_btn = tk.Button(
            self.root,
            text="إعادة اللعب",
            font=("Arial", 12, "bold"),
            bg="orange",
            fg="white",
            activebackground="darkorange",
            command=self.reset_game,
            width=15,
            height=2
        )
        restart_btn.pack(pady=10)
        
    def change_mode(self):
        """تغيير وضع اللعب"""
        self.player_vs_computer = (self.mode_var.get() == "computer")
        self.reset_game()
        
    def make_move(self, position):
        """تنفيذ حركة اللاعب"""
        if not self.game_active:
            return
            
        if self.board[position] != '':
            messagebox.showwarning("تحذير", "هذه الخانة محجوزة!")
            return
        
        # تحديث اللوحة
        self.board[position] = self.current_player
        self.buttons[position // 3][position % 3].config(
            text=self.current_player,
            state="disabled",
            bg="lightyellow" if self.current_player == 'X' else "lightpink"
        )
        
        # التحقق من الفوز
        if self.check_winner():
            self.game_active = False
            winner = self.current_player
            messagebox.showinfo("تهانينا!", f"اللاعب {winner} فاز!")
            self.disable_all_buttons()
            return
        
        # التحقق من التعادل
        if self.check_draw():
            self.game_active = False
            messagebox.showinfo("تعادل!", "اللعبة انتهت بالتعادل!")
            return
        
        # تبديل اللاعب
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.status_label.config(text=f"دور اللاعب: {self.current_player}")
        
        # إذا كان الوضع ضد الكمبيوتر وكان دور الكمبيوتر
        if self.player_vs_computer and self.current_player == 'O' and self.game_active:
            self.root.after(500, self.computer_move)  # تأخير بسيط للوضوح
    
    def computer_move(self):
        """حركة الكمبيوتر"""
        if not self.game_active:
            return
        
        # محاولة الفوز أولاً
        move = self.find_winning_move('O')
        
        # إذا لم يكن هناك حركة فوز، حاول منع اللاعب من الفوز
        if move == -1:
            move = self.find_winning_move('X')
        
        # إذا لم يكن هناك حركة دفاعية، اختر حركة عشوائية
        if move == -1:
            available_moves = [i for i in range(9) if self.board[i] == '']
            if available_moves:
                move = random.choice(available_moves)
        
        if move != -1:
            self.make_move(move)
    
    def find_winning_move(self, player):
        """البحث عن حركة فوز أو دفاع"""
        for i in range(9):
            if self.board[i] == '':
                # تجربة الحركة
                self.board[i] = player
                if self.check_winner_for_player(player):
                    self.board[i] = ''  # إعادة اللوحة
                    return i
                self.board[i] = ''  # إعادة اللوحة
        return -1
    
    def check_winner_for_player(self, player):
        """التحقق من فوز لاعب معين"""
        # الصفوف
        for i in range(0, 9, 3):
            if self.board[i] == self.board[i+1] == self.board[i+2] == player:
                return True
        
        # الأعمدة
        for i in range(3):
            if self.board[i] == self.board[i+3] == self.board[i+6] == player:
                return True
        
        # القطر الرئيسي
        if self.board[0] == self.board[4] == self.board[8] == player:
            return True
        
        # القطر الثانوي
        if self.board[2] == self.board[4] == self.board[6] == player:
            return True
        
        return False
    
    def check_winner(self):
        """التحقق من وجود فائز"""
        return self.check_winner_for_player(self.current_player)
    
    def check_draw(self):
        """التحقق من التعادل"""
        return '' not in self.board
    
    def disable_all_buttons(self):
        """تعطيل جميع الأزرار"""
        for row in self.buttons:
            for btn in row:
                btn.config(state="disabled")
    
    def reset_game(self):
        """إعادة بدء اللعبة"""
        self.board = ['' for _ in range(9)]
        self.current_player = 'X'
        self.game_active = True
        
        # إعادة تعيين الأزرار
        for row in self.buttons:
            for btn in row:
                btn.config(
                    text="",
                    state="normal",
                    bg="lightgray"
                )
        
        self.status_label.config(text=f"دور اللاعب: {self.current_player}")
        
        # إذا كان الوضع ضد الكمبيوتر وكان دور الكمبيوتر أولاً
        if self.player_vs_computer and self.current_player == 'O':
            self.root.after(500, self.computer_move)

def main():
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()

if __name__ == "__main__":
    main()
