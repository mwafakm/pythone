# لعبة Tank 1990 - نسخة محسنة
# لعبة دبابات كلاسيكية مع واجهة حديثة

import tkinter as tk
from tkinter import messagebox
import random
import math

class TankGame:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة الدبابات - Tank 1990")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        self.root.configure(bg="black")
        
        # إعدادات اللعبة
        self.canvas_width = 800
        self.canvas_height = 600
        self.cell_size = 40
        self.rows = self.canvas_height // self.cell_size
        self.cols = self.canvas_width // self.cell_size
        
        # حالة اللعبة
        self.game_running = False
        self.score = 0
        self.level = 1
        self.enemies_killed = 0
        self.player_lives = 3
        
        # إنشاء Canvas
        self.canvas = tk.Canvas(
            self.root,
            width=self.canvas_width,
            height=self.canvas_height,
            bg="darkgreen",
            highlightthickness=2,
            highlightbackground="gray"
        )
        self.canvas.pack(pady=10)
        
        # إطار المعلومات
        self.info_frame = tk.Frame(self.root, bg="black")
        self.info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.score_label = tk.Label(
            self.info_frame,
            text="النقاط: 0",
            font=("Arial", 12, "bold"),
            bg="black",
            fg="yellow"
        )
        self.score_label.pack(side=tk.LEFT, padx=20)
        
        self.lives_label = tk.Label(
            self.info_frame,
            text="الأرواح: 3",
            font=("Arial", 12, "bold"),
            bg="black",
            fg="red"
        )
        self.lives_label.pack(side=tk.LEFT, padx=20)
        
        self.level_label = tk.Label(
            self.info_frame,
            text="المستوى: 1",
            font=("Arial", 12, "bold"),
            bg="black",
            fg="cyan"
        )
        self.level_label.pack(side=tk.LEFT, padx=20)
        
        # إطار الأزرار
        self.button_frame = tk.Frame(self.root, bg="black")
        self.button_frame.pack(pady=10)
        
        self.start_btn = tk.Button(
            self.button_frame,
            text="بدء اللعبة",
            font=("Arial", 12, "bold"),
            bg="green",
            fg="white",
            command=self.start_game,
            width=15
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        self.pause_btn = tk.Button(
            self.button_frame,
            text="إيقاف",
            font=("Arial", 12, "bold"),
            bg="orange",
            fg="white",
            command=self.pause_game,
            width=15,
            state="disabled"
        )
        self.pause_btn.pack(side=tk.LEFT, padx=5)
        
        self.restart_btn = tk.Button(
            self.button_frame,
            text="إعادة",
            font=("Arial", 12, "bold"),
            bg="blue",
            fg="white",
            command=self.restart_game,
            width=15
        )
        self.restart_btn.pack(side=tk.LEFT, padx=5)
        
        # تعليمات
        instructions = tk.Label(
            self.root,
            text="استخدم الأسهم للتحرك | المسافة لإطلاق النار",
            font=("Arial", 10),
            bg="black",
            fg="white"
        )
        instructions.pack(pady=5)
        
        # ربط الأحداث
        self.root.bind("<KeyPress>", self.on_key_press)
        self.root.bind("<KeyRelease>", self.on_key_release)
        self.root.focus_set()
        
        # متغيرات الحركة
        self.keys_pressed = set()
        self.player_direction = 0  # 0=up, 1=right, 2=down, 3=left
        
        # كائنات اللعبة
        self.player = None
        self.enemies = []
        self.bullets = []
        self.enemy_bullets = []
        self.walls = []
        self.steel_walls = []
        
        # مؤقتات
        self.enemy_move_timer = 0
        self.enemy_shoot_timer = 0
        
    def start_game(self):
        """بدء اللعبة"""
        self.game_running = True
        self.start_btn.config(state="disabled")
        self.pause_btn.config(state="normal")
        self.init_game()
        self.game_loop()
        
    def pause_game(self):
        """إيقاف/استئناف اللعبة"""
        self.game_running = not self.game_running
        if self.game_running:
            self.pause_btn.config(text="إيقاف")
            self.game_loop()
        else:
            self.pause_btn.config(text="استئناف")
    
    def restart_game(self):
        """إعادة بدء اللعبة"""
        self.game_running = False
        self.score = 0
        self.level = 1
        self.enemies_killed = 0
        self.player_lives = 3
        self.start_btn.config(state="normal")
        self.pause_btn.config(state="disabled", text="إيقاف")
        self.update_info()
        self.canvas.delete("all")
        
    def init_game(self):
        """تهيئة اللعبة"""
        self.canvas.delete("all")
        self.bullets = []
        self.enemy_bullets = []
        self.enemies = []
        
        # إنشاء الجدران
        self.create_walls()
        
        # إنشاء اللاعب
        self.player = {
            'x': self.cell_size * 2,
            'y': self.cell_size * (self.rows - 2),
            'direction': 0,
            'color': 'blue'
        }
        
        # إنشاء الأعداء
        self.create_enemies()
        
        self.draw_game()
    
    def create_walls(self):
        """إنشاء الجدران"""
        self.walls = []
        self.steel_walls = []
        
        # جدران عادية (قابلة للتدمير)
        wall_positions = [
            (5, 3), (6, 3), (7, 3),
            (12, 5), (13, 5), (14, 5),
            (3, 8), (4, 8), (5, 8),
            (15, 8), (16, 8), (17, 8),
            (8, 10), (9, 10), (10, 10),
            (5, 12), (6, 12), (7, 12),
            (12, 12), (13, 12), (14, 12),
        ]
        
        for col, row in wall_positions:
            if 0 <= col < self.cols and 0 <= row < self.rows:
                self.walls.append({'x': col * self.cell_size, 'y': row * self.cell_size})
        
        # جدران فولاذية (غير قابلة للتدمير)
        steel_positions = [
            (0, 0), (1, 0), (18, 0), (19, 0),
            (0, 1), (19, 1),
            (0, 14), (19, 14),
            (0, 13), (1, 13), (18, 13), (19, 13),
        ]
        
        for col, row in steel_positions:
            if 0 <= col < self.cols and 0 <= row < self.rows:
                self.steel_walls.append({'x': col * self.cell_size, 'y': row * self.cell_size})
    
    def create_enemies(self):
        """إنشاء الأعداء"""
        num_enemies = min(3 + self.level, 6)
        enemy_positions = [
            (self.cols - 2, 1),
            (self.cols - 3, 1),
            (self.cols - 4, 1),
            (self.cols - 2, 2),
            (self.cols - 3, 2),
        ]
        
        for i in range(num_enemies):
            if i < len(enemy_positions):
                col, row = enemy_positions[i]
                self.enemies.append({
                    'x': col * self.cell_size,
                    'y': row * self.cell_size,
                    'direction': random.randint(0, 3),
                    'move_timer': 0,
                    'color': 'red'
                })
    
    def on_key_press(self, event):
        """معالجة الضغط على المفاتيح"""
        if not self.game_running:
            return
        
        key = event.keysym
        self.keys_pressed.add(key)
        
        if key == "Up":
            self.player_direction = 0
        elif key == "Right":
            self.player_direction = 1
        elif key == "Down":
            self.player_direction = 2
        elif key == "Left":
            self.player_direction = 3
        elif key == "space":
            self.shoot_bullet()
    
    def on_key_release(self, event):
        """معالجة رفع المفاتيح"""
        self.keys_pressed.discard(event.keysym)
    
    def move_player(self):
        """تحريك اللاعب"""
        if not self.player:
            return
        
        dx, dy = 0, 0
        if "Up" in self.keys_pressed:
            self.player_direction = 0
            dy = -self.cell_size
        elif "Right" in self.keys_pressed:
            self.player_direction = 1
            dx = self.cell_size
        elif "Down" in self.keys_pressed:
            self.player_direction = 2
            dy = self.cell_size
        elif "Left" in self.keys_pressed:
            self.player_direction = 3
            dx = -self.cell_size
        
        if dx != 0 or dy != 0:
            new_x = self.player['x'] + dx
            new_y = self.player['y'] + dy
            
            # التحقق من التصادم
            if self.can_move(new_x, new_y):
                self.player['x'] = new_x
                self.player['y'] = new_y
                self.player['direction'] = self.player_direction
    
    def can_move(self, x, y):
        """التحقق من إمكانية الحركة"""
        # التحقق من الحدود
        if x < 0 or x >= self.canvas_width or y < 0 or y >= self.canvas_height:
            return False
        
        # التحقق من الجدران
        for wall in self.walls:
            if abs(wall['x'] - x) < self.cell_size and abs(wall['y'] - y) < self.cell_size:
                return False
        
        for wall in self.steel_walls:
            if abs(wall['x'] - x) < self.cell_size and abs(wall['y'] - y) < self.cell_size:
                return False
        
        # التحقق من الأعداء
        for enemy in self.enemies:
            if abs(enemy['x'] - x) < self.cell_size and abs(enemy['y'] - y) < self.cell_size:
                return False
        
        return True
    
    def shoot_bullet(self):
        """إطلاق قذيفة من اللاعب"""
        if not self.player:
            return
        
        # تحديد اتجاه القذيفة
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        dx, dy = directions[self.player['direction']]
        
        bullet = {
            'x': self.player['x'] + self.cell_size // 2,
            'y': self.player['y'] + self.cell_size // 2,
            'dx': dx * 5,
            'dy': dy * 5,
            'owner': 'player'
        }
        self.bullets.append(bullet)
    
    def move_enemies(self):
        """تحريك الأعداء"""
        self.enemy_move_timer += 1
        
        if self.enemy_move_timer < 30:  # تحريك كل 30 إطار
            return
        
        self.enemy_move_timer = 0
        
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        
        for enemy in self.enemies:
            # تغيير الاتجاه عشوائياً أحياناً
            if random.random() < 0.3:
                enemy['direction'] = random.randint(0, 3)
            
            dx, dy = directions[enemy['direction']]
            new_x = enemy['x'] + dx * self.cell_size
            new_y = enemy['y'] + dy * self.cell_size
            
            if self.can_move_enemy(new_x, new_y):
                enemy['x'] = new_x
                enemy['y'] = new_y
            else:
                enemy['direction'] = random.randint(0, 3)
    
    def can_move_enemy(self, x, y):
        """التحقق من إمكانية حركة العدو"""
        if x < 0 or x >= self.canvas_width or y < 0 or y >= self.canvas_height:
            return False
        
        # التحقق من الجدران
        for wall in self.walls:
            if abs(wall['x'] - x) < self.cell_size and abs(wall['y'] - y) < self.cell_size:
                return False
        
        for wall in self.steel_walls:
            if abs(wall['x'] - x) < self.cell_size and abs(wall['y'] - y) < self.cell_size:
                return False
        
        # التحقق من اللاعب
        if self.player:
            if abs(self.player['x'] - x) < self.cell_size and abs(self.player['y'] - y) < self.cell_size:
                return False
        
        # التحقق من الأعداء الآخرين
        for other_enemy in self.enemies:
            if other_enemy['x'] != x or other_enemy['y'] != y:
                if abs(other_enemy['x'] - x) < self.cell_size and abs(other_enemy['y'] - y) < self.cell_size:
                    return False
        
        return True
    
    def enemy_shoot(self):
        """إطلاق النار من الأعداء"""
        self.enemy_shoot_timer += 1
        
        if self.enemy_shoot_timer < 60:  # إطلاق كل 60 إطار
            return
        
        self.enemy_shoot_timer = 0
        
        directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
        
        for enemy in self.enemies:
            if random.random() < 0.3:  # 30% احتمال إطلاق النار
                dx, dy = directions[enemy['direction']]
                bullet = {
                    'x': enemy['x'] + self.cell_size // 2,
                    'y': enemy['y'] + self.cell_size // 2,
                    'dx': dx * 5,
                    'dy': dy * 5,
                    'owner': 'enemy'
                }
                self.enemy_bullets.append(bullet)
    
    def update_bullets(self):
        """تحديث القذائف"""
        # قذائف اللاعب
        for bullet in self.bullets[:]:
            bullet['x'] += bullet['dx']
            bullet['y'] += bullet['dy']
            
            # التحقق من الحدود
            if bullet['x'] < 0 or bullet['x'] > self.canvas_width or \
               bullet['y'] < 0 or bullet['y'] > self.canvas_height:
                self.bullets.remove(bullet)
                continue
            
            # التحقق من الاصطدام بالجدران
            hit_wall = False
            for wall in self.walls[:]:
                if abs(wall['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(wall['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.walls.remove(wall)
                    self.bullets.remove(bullet)
                    hit_wall = True
                    break
            
            if hit_wall:
                continue
            
            # التحقق من الاصطدام بالجدران الفولاذية
            for wall in self.steel_walls:
                if abs(wall['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(wall['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.bullets.remove(bullet)
                    hit_wall = True
                    break
            
            if hit_wall:
                continue
            
            # التحقق من الاصطدام بالأعداء
            for enemy in self.enemies[:]:
                if abs(enemy['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(enemy['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.enemies.remove(enemy)
                    self.bullets.remove(bullet)
                    self.enemies_killed += 1
                    self.score += 100
                    self.update_info()
                    break
        
        # قذائف الأعداء
        for bullet in self.enemy_bullets[:]:
            bullet['x'] += bullet['dx']
            bullet['y'] += bullet['dy']
            
            # التحقق من الحدود
            if bullet['x'] < 0 or bullet['x'] > self.canvas_width or \
               bullet['y'] < 0 or bullet['y'] > self.canvas_height:
                self.enemy_bullets.remove(bullet)
                continue
            
            # التحقق من الاصطدام بالجدران
            hit_wall = False
            for wall in self.walls[:]:
                if abs(wall['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(wall['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.walls.remove(wall)
                    self.enemy_bullets.remove(bullet)
                    hit_wall = True
                    break
            
            if hit_wall:
                continue
            
            # التحقق من الاصطدام بالجدران الفولاذية
            for wall in self.steel_walls:
                if abs(wall['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(wall['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.enemy_bullets.remove(bullet)
                    hit_wall = True
                    break
            
            if hit_wall:
                continue
            
            # التحقق من الاصطدام باللاعب
            if self.player:
                if abs(self.player['x'] + self.cell_size // 2 - bullet['x']) < self.cell_size // 2 and \
                   abs(self.player['y'] + self.cell_size // 2 - bullet['y']) < self.cell_size // 2:
                    self.player_lives -= 1
                    self.enemy_bullets.remove(bullet)
                    self.update_info()
                    
                    if self.player_lives <= 0:
                        self.game_over()
                    else:
                        # إعادة تعيين موقع اللاعب
                        self.player['x'] = self.cell_size * 2
                        self.player['y'] = self.cell_size * (self.rows - 2)
                    break
    
    def update_info(self):
        """تحديث معلومات اللعبة"""
        self.score_label.config(text=f"النقاط: {self.score}")
        self.lives_label.config(text=f"الأرواح: {self.player_lives}")
        self.level_label.config(text=f"المستوى: {self.level}")
    
    def check_level_complete(self):
        """التحقق من اكتمال المستوى"""
        if len(self.enemies) == 0:
            self.level += 1
            self.score += 500
            self.update_info()
            messagebox.showinfo("مستوى مكتمل!", f"تهانينا! المستوى {self.level}")
            self.init_game()
    
    def game_over(self):
        """نهاية اللعبة"""
        self.game_running = False
        self.start_btn.config(state="normal")
        self.pause_btn.config(state="disabled")
        messagebox.showinfo("انتهت اللعبة", f"لعبة رائعة! النقاط النهائية: {self.score}")
    
    def draw_game(self):
        """رسم اللعبة"""
        self.canvas.delete("all")
        
        # رسم الجدران العادية
        for wall in self.walls:
            self.canvas.create_rectangle(
                wall['x'], wall['y'],
                wall['x'] + self.cell_size, wall['y'] + self.cell_size,
                fill="brown", outline="black", width=2
            )
        
        # رسم الجدران الفولاذية
        for wall in self.steel_walls:
            self.canvas.create_rectangle(
                wall['x'], wall['y'],
                wall['x'] + self.cell_size, wall['y'] + self.cell_size,
                fill="gray", outline="black", width=2
            )
        
        # رسم اللاعب
        if self.player:
            self.draw_tank(
                self.player['x'], self.player['y'],
                self.player['direction'], self.player['color']
            )
        
        # رسم الأعداء
        for enemy in self.enemies:
            self.draw_tank(
                enemy['x'], enemy['y'],
                enemy['direction'], enemy['color']
            )
        
        # رسم القذائف
        for bullet in self.bullets:
            self.canvas.create_oval(
                bullet['x'] - 3, bullet['y'] - 3,
                bullet['x'] + 3, bullet['y'] + 3,
                fill="yellow", outline="orange"
            )
        
        for bullet in self.enemy_bullets:
            self.canvas.create_oval(
                bullet['x'] - 3, bullet['y'] - 3,
                bullet['x'] + 3, bullet['y'] + 3,
                fill="red", outline="darkred"
            )
    
    def draw_tank(self, x, y, direction, color):
        """رسم الدبابة"""
        # جسم الدبابة
        self.canvas.create_rectangle(
            x + 5, y + 5,
            x + self.cell_size - 5, y + self.cell_size - 5,
            fill=color, outline="black", width=2
        )
        
        # المدفع
        directions = [
            (x + self.cell_size // 2, y, x + self.cell_size // 2, y + 10),  # up
            (x + self.cell_size - 5, y + self.cell_size // 2, x + self.cell_size - 15, y + self.cell_size // 2),  # right
            (x + self.cell_size // 2, y + self.cell_size, x + self.cell_size // 2, y + self.cell_size - 10),  # down
            (x, y + self.cell_size // 2, x + 10, y + self.cell_size // 2),  # left
        ]
        
        x1, y1, x2, y2 = directions[direction]
        self.canvas.create_line(x1, y1, x2, y2, fill="black", width=4)
    
    def game_loop(self):
        """حلقة اللعبة الرئيسية"""
        if not self.game_running:
            return
        
        self.move_player()
        self.move_enemies()
        self.enemy_shoot()
        self.update_bullets()
        self.check_level_complete()
        self.draw_game()
        
        self.root.after(50, self.game_loop)  # تحديث كل 50ms

def main():
    root = tk.Tk()
    game = TankGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
