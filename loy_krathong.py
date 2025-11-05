import os
import time
import random

# --- ANSI Color Codes ---
RESET = '\033[0m'
BOLD = '\033[1m'
BLUE = '\033[94m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
WHITE = '\033[97m'
BROWN = '\033[33m'
LIGHT_GREY = '\033[37m'

# --- NEW: Firework Class ---
class Firework:
    """จัดการสถานะและการวาดของพลุหนึ่งลูก"""
    
    def __init__(self, sky_height, sky_width):
        self.sky_height = sky_height
        self.sky_width = sky_width
        self.x = random.randint(10, self.sky_width - 10)
        self.y = self.sky_height - 1 # เริ่มจากด้านล่าง
        self.target_y = random.randint(3, 8) # ตำแหน่งที่จะระเบิด (สูงขึ้น)
        self.state = 'rising' # สถานะ: 'rising', 'exploding', 'dead'
        self.color = random.choice([YELLOW, MAGENTA, CYAN, WHITE, GREEN])
        self.symbol = random.choice(['|', '^', '.'])
        
        self.explosion_frame = 0 # เฟรมปัจจุบันของการระเบิด
        
        # NEW: กำหนดรูปร่างของพลุในแต่ละเฟรม (พิกัด y, x เทียบกับจุดศูนย์กลาง)
        self.frames = [
            [(0, 0)], # Frame 0: จุดเดียว
            [(-1, 0), (1, 0), (0, -1), (0, 1)], # Frame 1: กากบาท
            [(-1, -1), (-1, 1), (1, -1), (1, 1)], # Frame 2: ทแยงมุม
            [(-2, 0), (2, 0), (0, -2), (0, 2), (-1, -1), (-1, 1), (1, -1), (1, 1)], # Frame 3: ดาว
            [(-2, -2), (-2, 2), (2, -2), (2, 2), (-3, 0), (3, 0), (0, -3), (0, 3)], # Frame 4: ดาวใหญ่
            [(-3, -3), (-3, 3), (3, -3), (3, 3)], # Frame 5: จางหาย (เฉพาะมุม)
            [(-3, -3), (-3, 3), (3, -3), (3, 3)], # Frame 6: (ใช้ . จางๆ)
        ]
        self.max_frames = len(self.frames)

    def update(self):
        """อัปเดตสถานะของพลุ"""
        if self.state == 'rising':
            self.y -= 1 # เคลื่อนที่ขึ้น
            if self.y <= self.target_y:
                self.state = 'exploding'
        
        elif self.state == 'exploding':
            self.explosion_frame += 1
            if self.explosion_frame >= self.max_frames:
                self.state = 'dead' # พลุดับแล้ว

    def draw(self, canvas):
        """วาดพลุลงบน canvas"""
        if self.state == 'rising':
            if 0 <= self.y < self.sky_height and 0 <= self.x < self.sky_width:
                canvas[self.y][self.x] = f"{self.color}{self.symbol}{RESET}"
        
        elif self.state == 'exploding':
            # เลือกสัญลักษณ์ประกายไฟ
            sparkle = '.' if self.explosion_frame >= self.max_frames - 2 else '*'
            
            # ดึงพิกัดของเฟรมปัจจุบัน
            current_frame_coords = self.frames[self.explosion_frame]
            
            for dy, dx in current_frame_coords:
                px, py = self.x + dx, self.y + dy
                # ตรวจสอบว่าอยู่ในขอบเขตหน้าจอหรือไม่
                if 0 <= py < self.sky_height and 0 <= px < self.sky_width:
                    canvas[py][px] = f"{self.color}{sparkle}{RESET}"


def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

# NEW: ฟังก์ชันสำหรับวาดดวงจันทร์ลงบน canvas (แก้ไขแล้ว)
def draw_moon_on_canvas(canvas, sky_width):
    """วาดดวงจันทร์ลงบน canvas ที่ตำแหน่งบนขวา (เวอร์ชันแก้ไขบั๊ก)"""
    moon_art = [
        f"{LIGHT_GREY}   .-.   {RESET}",
        f"{LIGHT_GREY}  (   )  {RESET}",
        f"{LIGHT_GREY}   `-'   {RESET}"
    ]
    
    # คำนวณความกว้างที่แท้จริง (9 ตัวอักษร)
    moon_width = 9 
    moon_height = len(moon_art)
    
    start_row = 1 # เริ่มจากแถวที่ 1
    start_col = sky_width - moon_width - 3 # จัดชิดขวา
    
    for i in range(moon_height): # วนลูปแต่ละบรรทัดของดวงจันทร์
        row = start_row + i
        if row >= len(canvas): continue # กัน Error ถ้าแถวเกิน canvas

        char_index = 0      # ตัวชี้ตำแหน่งสำหรับอ่าน string (รวมโค้ดสี)
        display_col = 0     # ตัวชี้ตำแหน่งสำหรับ "วาด" (ไม่รวมโค้ดสี)
        current_color = ""  # สีที่กำลังใช้งาน
        
        # ใช้วิธีวนลูปแบบ while เพื่อควบคุม index เอง
        while char_index < len(moon_art[i]):
            char = moon_art[i][char_index]
            
            # ตรวจสอบว่าเจอโค้ดสีหรือไม่
            if char == '\033':
                ansi_code = ""
                # วนลูปเพื่ออ่านโค้ดสีทั้งหมดจนถึงตัว 'm'
                while char_index < len(moon_art[i]) and char != 'm':
                    ansi_code += char
                    char_index += 1
                    if char_index < len(moon_art[i]):
                        char = moon_art[i][char_index]
                
                ansi_code += 'm' # เพิ่ม 'm' ตัวสุดท้าย
                
                # เก็บสีที่ใช้ หรือ รีเซ็ตสี
                if ansi_code == RESET:
                    current_color = ""
                else:
                    current_color = ansi_code
                
                char_index += 1 # เลื่อนตัวชี้ไปหลัง 'm'
                continue # ข้ามไปอ่านตัวอักษรถัดไป
            
            # ถ้ามาถึงตรงนี้ แปลว่าเป็นตัวอักษรที่ "มองเห็น"
            col_to_draw = start_col + display_col
            
            # ตรวจสอบขอบเขตของ canvas
            if 0 <= col_to_draw < sky_width:
                # วาดตัวอักษรพร้อมกับสีที่เก็บไว้
                canvas[row][col_to_draw] = f"{current_color}{char}{RESET}"
            
            display_col += 1 # เลื่อนตำแหน่ง "วาด"
            char_index += 1  # เลื่อนตำแหน่ง "อ่าน"

def draw_krathong_and_water(water_animation_state, position):
    """
    Draws a larger, nicer ASCII krathong with a flickering flame and the animated water.
    Replaces the previous simpler krathong.
    """
    padding = " " * position

    # ไฟกระพริบสองแบบ
    flame_a = f"{YELLOW}    .^.  {RESET}"
    flame_b = f"{YELLOW}    .'.  {RESET}"
    flame = flame_a if water_animation_state == 0 else flame_b

    # เทียน / ดอกไม้ / ฐานกระทง (ขยายให้กว้างขึ้น)
    candle = f"{WHITE}    (|)  {RESET}"
    flowers = f"{MAGENTA}  <*~*~*> {RESET}"
    base_top = f"{BROWN}  /======\\ {RESET}"
    base_bottom = f"{BROWN}/  VVVV  \\{RESET}"

    # พิมพ์กระทง
    print(f"{padding}{flame}")
    print(f"{padding}{candle}")
    print(f"{padding}{flowers}")
    print(f"{padding}{base_top}")
    print(f"{padding}{base_bottom}")

    # น้ำ (เหมือนเดิม แต่ปรับความกว้างให้พอดีกับหน้าจอ)
    # ใช้ 40 คู่เครื่องหมายเวฟแบบเดิมเพื่อให้ดูต่อเนื่อง
    if water_animation_state == 0:
        water_line_1 = (f"{BLUE}~ {RESET}") * 40
        water_line_2 = (f"{BLUE} ~{RESET}") * 40
    else:
        water_line_1 = (f"{BLUE} ~{RESET}") * 40
        water_line_2 = (f"{BLUE}~ {RESET}") * 40

    print(water_line_1)
    print(water_line_2)

def main():
    """Main animation loop."""
    water_state = 0
    krathong_position = 10
    krathong_direction = 1
    min_position = 5
    max_position = 65
    
    # NEW: กำหนดขนาดท้องฟ้า
    sky_height = 15
    sky_width = 80

    # NEW: List สำหรับเก็บพลุที่กำลังทำงาน
    active_fireworks = []

    try:
        while True:
            clear_screen()
            
            title = "✨ HAPPY LOY KRATHONG 2025 ✨"
            print(f"\n{BOLD}{CYAN}{title:^80}{RESET}\n")
            
            # --- NEW: อัปเดตและวาดท้องฟ้า ---
            
            # 1. สุ่มสร้างพลุใหม่ (โอกาส 15% ในแต่ละเฟรม)
            if random.random() < 0.15:
                active_fireworks.append(Firework(sky_height, sky_width))
            
            # 2. สร้าง canvas ที่ว่างเปล่า
            canvas = [[' '] * sky_width for _ in range(sky_height)]
            
            # 3. วาดดวงจันทร์ลงบน canvas
            draw_moon_on_canvas(canvas, sky_width)
            
            # 4. อัปเดตและวาดพลุทั้งหมด
            new_firework_list = []
            for fw in active_fireworks:
                fw.update() # อัปเดตสถานะ (พุ่ง, ระเบิด, ดับ)
                fw.draw(canvas) # วาดลงบน canvas
                
                # เก็บเฉพาะพลุที่ยังไม่ "dead"
                if fw.state != 'dead':
                    new_firework_list.append(fw)
            
            active_fireworks = new_firework_list # อัปเดต list พลุ
            
            # 5. พิมพ์ท้องฟ้า (canvas) ทั้งหมดออกมา
            for line in canvas:
                print("".join(line))
            
            print("\n") # เว้นวรรคก่อนถึงน้ำ
            
            # --- จบส่วนท้องฟ้า ---

            # วาดกระทงและน้ำ (เหมือนเดิม)
            draw_krathong_and_water(water_state, krathong_position)
            
            # อัปเดตสถานะน้ำและกระทง (เหมือนเดิม)
            water_state = 1 - water_state
            
            if krathong_position >= max_position:
                krathong_direction = -1
            elif krathong_position <= min_position:
                krathong_direction = 1
            
            krathong_position += krathong_direction
            
            print(f"\n{WHITE}Press Ctrl+C to exit{RESET}")
            
            # NEW: ลดเวลา sleep เพื่อให้แอนิเมชันเร็วขึ้น
            time.sleep(0.15) 
            
    except KeyboardInterrupt:
        clear_screen()
        print("Happy Loy Krathong!\n Jeerasak A.\n")

if __name__ == "__main__":
    main()