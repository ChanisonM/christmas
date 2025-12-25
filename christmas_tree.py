import time
import os
import random
import sys

# --- การตั้งค่าสี (ANSI Escape Codes) ---
# ใช้สำหรับเปลี่ยนสีข้อความใน Terminal
class Colors:
    RESET = '\033[0m'
    GREEN = '\033[92m'    # สีเขียวสำหรับใบ
    BROWN = '\033[33m'    # สีน้ำตาล (ใช้เหลืองเข้มแทน) สำหรับลำต้น
        
    # รายการสีสำหรับไฟกระพริบ (แดง, เหลือง, ฟ้า, ม่วง, ขาว)
    LIGHTS = [
        '\033[91m', # RED
        '\033[93m', # YELLOW
        '\033[94m', # BLUE
        '\033[95m', # MAGENTA
        '\033[97m'  # WHITE
    ]

# --- ฟังก์ชันเคลียร์หน้าจอ ---
def clear_screen():
    # ตรวจสอบระบบปฏิบัติการ (Windows ใช้ 'cls', Mac/Linux ใช้ 'clear')
    os.system('cls' if os.name == 'nt' else 'clear')

# --- ฟังก์ชันสร้างส่วนประกอบของต้นไม้ในแต่ละรอบ ---
def create_tree_layer(width, is_top=False):
    """สร้างสตริงสำหรับหนึ่งชั้นของต้นไม้ โดยสุ่มใส่ไฟลงไป"""
    
    # สัญลักษณ์สำหรับยอดต้นไม้
    if is_top:
        return Colors.LIGHTS[0] + "★" + Colors.RESET

    layer_chars = []
    # โอกาสที่จะเกิดไฟในแต่ละตำแหน่ง (เช่น 20%)
    light_chance = 0.2 

    for _ in range(width):
        if random.random() < light_chance:
            # สุ่มสีไฟ และใช้สัญลักษณ์ 'o' แทนดวงไฟ
            light_color = random.choice(Colors.LIGHTS)
            layer_chars.append(f"{light_color}o{Colors.RESET}")
        else:
            # ส่วนที่เป็นใบไม้สีเขียว ใช้สัญลักษณ์ '*'
            layer_chars.append(f"{Colors.GREEN}*{Colors.RESET}")
            
    return "".join(layer_chars)

# --- ฟังก์ชันหลักในการวาดต้นไม้ ---
def draw_tree(height=15):
    """วาดต้นไม้ทั้งหมดตามความสูงที่กำหนด"""
    
    tree_width = (height * 2) - 1 # ความกว้างสุดที่ฐาน

    # 1. วาดส่วนใบและไฟ
    print("\n") # เว้นบรรทัดบนสุดนิดหน่อย
    for i in range(height):
        # แถวแรกคือยอด
        if i == 0:
             layer = create_tree_layer(1, is_top=True)
             current_width = 1
        else:
             # คำนวณความกว้างของชั้นนี้
             current_width = (i * 2) + 1
             layer = create_tree_layer(current_width)
        
        # คำนวณช่องว่างด้านหน้าเพื่อให้ต้นไม้อยู่ตรงกลาง
        padding = " " * ((tree_width - current_width) // 2)
        print(f"{padding}{layer}")

    # 2. วาดลำต้น (Trunk)
    trunk_width = 3
    trunk_height = 2
    trunk_padding = " " * ((tree_width - trunk_width) // 2)
    
    for _ in range(trunk_height):
        # ใช้สีน้ำตาลวาดลำต้น
        print(f"{trunk_padding}{Colors.BROWN}|||{Colors.RESET}")
    
    # ข้อความใต้ต้นไม้
    text = "MERRY CHRISTMAS!"
    text_padding = " " * ((tree_width - len(text)) // 2)
    print(f"\n{text_padding}{Colors.LIGHTS[0]}M{Colors.LIGHTS[1]}E{Colors.LIGHTS[2]}R{Colors.LIGHTS[3]}R{Colors.LIGHTS[4]}Y {Colors.LIGHTS[0]}C{Colors.LIGHTS[1]}H{Colors.LIGHTS[2]}R{Colors.LIGHTS[3]}I{Colors.LIGHTS[4]}S{Colors.LIGHTS[0]}T{Colors.LIGHTS[1]}M{Colors.LIGHTS[2]}A{Colors.LIGHTS[3]}S{Colors.RESET}!")
    print(f"{text_padding}(Press Ctrl+C to exit)")

# --- Main Loop ---
if __name__ == "__main__":
    # ความสูงของต้นไม้
    TREE_HEIGHT = 16
    # ความเร็วในการกระพริบ (วินาที)
    REFRESH_RATE = 0.5

    try:
        # ซ่อน Cursor เพื่อความสวยงาม (อาจไม่ทำงานในบาง Terminal)
        sys.stdout.write('\033[?25l')
        
        while True:
            clear_screen()
            draw_tree(TREE_HEIGHT)
            # หยุดรอสักครู่ก่อนเริ่มรอบใหม่ (ทำให้เกิด Effect กระพริบ)
            time.sleep(REFRESH_RATE)
            
    except KeyboardInterrupt:
        # เมื่อกด Ctrl+C ให้เคลียร์หน้าจอและแสดง Cursor กลับคืนมา
        sys.stdout.write('\033[?25h')
        clear_screen()
        print("Happy Holidays! Exited.")