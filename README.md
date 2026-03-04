<p align="center">
  <img src="https://img.shields.io/badge/Discord-Bot-5865F2?style=for-the-badge&logo=discord&logoColor=white" />
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

<h1 align="center">🧾 Discord Slip Verify Bot</h1>

<p align="center">
  <b>บอท Discord สำหรับตรวจสอบสลิปเงินโอนอัตโนมัติ</b><br>
  เพียงส่งรูปสลิปในช่องที่กำหนด บอทจะตรวจสอบและแสดงผลข้อมูลการโอนเงินอย่างสวยงาม
</p>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔍 **ตรวจสอบสลิปอัตโนมัติ** | ส่งรูปสลิปในช่องที่กำหนด บอทจะตรวจสอบให้ทันที |
| 📊 **แสดงผลสวยงาม** | แสดงข้อมูลผู้โอน ผู้รับ จำนวนเงิน วันที่ และรหัสอ้างอิง ในรูปแบบ Embed |
| 🏦 **รองรับทุกธนาคาร** | รองรับสลิปจากธนาคารหลักในประเทศไทย |
| ⚡ **Cache System** | ระบบแคชช่วยให้การตรวจสอบซ้ำรวดเร็วขึ้น |
| 🛡️ **Error Handling** | จัดการข้อผิดพลาดอย่างครบถ้วน ไม่ crash |

---

## 📁 โครงสร้างโปรเจค

```
Bot Discord Slip Verify/
├── bot.py                  # Entry point
├── config.json             # TOKEN & Channel ID
└── module/
    ├── __init__.py          # Module exports
    ├── config.py            # โหลด config จาก JSON
    ├── utils.py             # Utility functions
    ├── encoding.py          # Base64 encoding
    ├── api_client.py        # เรียก API ตรวจสอบสลิป
    ├── embed_builder.py     # สร้าง Embed สวยๆ
    └── event_handler.py     # จัดการ events (on_ready, on_message)
```

---

## 🚀 Getting Started

### Prerequisites

- **Python** 3.10 หรือสูงกว่า
- **discord.py** library
- **requests** library

### 1. Clone Repository

```bash
git clone https://github.com/0x90Vold/Discord-Slip-Verify.git
cd Discord-Slip-Verify
```

### 2. Install Dependencies

```bash
pip install discord.py requests
```

### 3. ตั้งค่า config.json

สร้างไฟล์ `config.json` ที่ root ของโปรเจค:

```json
{
    "TARGET_CHANNEL_ID": 1234567890123456789,
    "TOKEN": "YOUR_BOT_TOKEN_HERE"
}
```

| Key | Description |
|-----|-------------|
| `TARGET_CHANNEL_ID` | ID ของช่องที่ต้องการให้บอทตรวจสอบสลิป |
| `TOKEN` | Discord Bot Token จาก [Discord Developer Portal](https://discord.com/developers/applications) |

### 4. รันบอท

```bash
python bot.py
```

---

## 📸 วิธีใช้งาน

1. เชิญบอทเข้า Server ของคุณ
2. ตั้งค่า `TARGET_CHANNEL_ID` ใน `config.json` ให้ตรงกับช่องที่ต้องการ
3. ส่งรูปสลิปในช่องที่กำหนด
4. บอทจะตรวจสอบและตอบกลับด้วย Embed แสดงข้อมูล:
   - 👤 ข้อมูลผู้โอน (ชื่อ, ธนาคาร, เลขบัญชี)
   - 👥 ข้อมูลผู้รับ (ชื่อ, ธนาคาร, เลขบัญชี)
   - 💰 จำนวนเงิน, วันที่, รหัสอ้างอิง
   - 🏛️ ข้อมูลธนาคารทั้งสองฝั่ง

---

## ❤️ Credits

| | |
|---|---|
| **Slip Verify API** | [OIIOIOIIIOOOIOIO/slip-verify](https://github.com/OIIOIOIIIOOOIOIO/slip-verify) |

> ระบบตรวจสอบสลิปโอนเงิน **ฟรี 100%** ไม่มีค่าใช้จ่ายแอบแฝง รองรับธนาคารไทยทุกเจ้าและ PromptPay

---

## 📄 License

This project is licensed under the MIT License.
