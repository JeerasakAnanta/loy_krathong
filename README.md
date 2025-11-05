# คู่มือการใช้งาน Loy Krathong

![image](./docs/gif.gif)

ภาพรวม
- โปรแกรมจำลองงานลอยกระทงแบบตัวอักษร (ASCII) พร้อมพลุ ดวงจันทร์ และกระทง

ความต้องการขั้นต่ำ
- Python 3.12 ขึ้นไป (ดูไฟล์ [.python-version](.python-version))
- เทอร์มินัลที่รองรับ ANSI สี (Linux, macOS, Windows PowerShell/Windows Terminal)

ติดตั้ง
1. โคลนหรือดาวน์โหลดโปรเจค
2. (แนะนำ) สร้าง virtual environment:
```sh
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows
```
- run with uv 
```bash 
uv run loy_krathong.py
```

