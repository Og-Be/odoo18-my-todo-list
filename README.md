# My To-Do List (Odoo 18)

Custom To-Do List module developed for **Odoo 18**  
รองรับการจัดการงานแบบ Workflow: Draft → In Progress → Complete  
ออกแบบ UI ให้ใช้งานง่าย และล็อกการแก้ไขเมื่อทำงานเสร็จแล้ว

---

## ✨ Features

- 📌 To-Do List หลัก พร้อมสถานะ
  - Draft
  - In Progress
  - Complete
- 🧩 รายการย่อย (Items)
  - Checkbox `Done` แสดงเฉพาะสถานะ **In Progress**
- 🔒 Lock ข้อมูลอัตโนมัติเมื่อสถานะเป็น **Complete**
  - ไม่สามารถแก้ไข Title, Tags, Attendees, Dates และ Items
- 🏷️ Tags สำหรับจัดกลุ่มงาน
- 👥 Attendees (ผู้เข้าร่วม)
  - แสดงแบบ Avatar (many2many_avatar_user)
- 📂 Menu แยก:
  - To-do List (ทั้งหมด)
  - To-do List Uncomplete
  - To-do List Complete

---

## 📁 Module Structure

```text
my_todo_list/
├─ __manifest__.py
├─ models/
│  ├─ todo_list.py
│  ├─ todo_list_line.py
│  └─ todo_tag.py
├─ views/
│  ├─ todo_list_views.xml
│  └─ menu.xml
├─ security/
│  └─ ir.model.access.csv
└─ data/
   └─ todo_tag_data.xml
