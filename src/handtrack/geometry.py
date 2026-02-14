import math


def angle_2d(a, b, c):
    """คำนวณมุม ABC (หน่วยองศา) จากจุด 2D ของ landmark

    เหตุผลที่ต้องมีฟังก์ชันนี้:
    - การดูแค่ค่า x/y โดยตรงอาจพังเมื่อหมุนมือหรือเอียงกล้อง
    - มุมข้อนิ้วเป็นคุณลักษณะที่ทนต่อการหมุนมากกว่า

    พารามิเตอร์ a, b, c ควรเป็น object ที่มี .x และ .y
    (เช่น MediaPipe landmark)
    """
    # เวกเตอร์ BA = A - B
    bax = a.x - b.x
    bay = a.y - b.y
    # เวกเตอร์ BC = C - B
    bcx = c.x - b.x
    bcy = c.y - b.y

    # dot product ใช้หาค่า cos(theta)
    dot = bax * bcx + bay * bcy
    # ความยาวเวกเตอร์ทั้งสอง
    norm_ba = math.hypot(bax, bay)
    norm_bc = math.hypot(bcx, bcy)

    # กันหารศูนย์เมื่อเวกเตอร์สั้นมาก
    denom = max(norm_ba * norm_bc, 1e-6)
    # clip ค่า cos ให้อยู่ในช่วงที่ acos รับได้
    cos_value = max(-1.0, min(1.0, dot / denom))
    # แปลงจากเรเดียนเป็นองศาให้อ่านง่าย
    return math.degrees(math.acos(cos_value))


def distance_2d(p, q):
    """คำนวณระยะทางแบบ Euclidean ระหว่างจุด p และ q ใน 2D"""
    return math.hypot(p.x - q.x, p.y - q.y)
