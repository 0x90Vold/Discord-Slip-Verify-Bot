import discord
from datetime import datetime
from module.utils import safe_str


def create_beautiful_embed(res, author):
    d = res.get('data', {})

    em = discord.Embed(
        title="> 🧾 **การตรวจสอบสลิปเงินโอน**",
        description="```diff\n+ ✅ การตรวจสอบสลิปสำเร็จแล้ว\n+ ข้อมูลถูกต้องตามกฎหมาย\n```",
        color=0x2ECC71,
        timestamp=datetime.now()
    )

    em.set_thumbnail(url="https://i.pinimg.com/1200x/ac/ce/99/acce99812fb3536e1d93fb2438d56eca.jpg")

    si = f"```yaml\n🏦 ธนาคาร: {safe_str(d.get('sender_bank_details', {}).get('name', 'N/A'))}\n👤 ชื่อบัญชี: {safe_str(d.get('sender_name', 'N/A'))}\n🔢 เลขบัญชี: {safe_str(d.get('sender_id', 'N/A'))}\n```"
    em.add_field(name="> 👤 **ข้อมูลผู้โอน**", value=si, inline=True)

    ri = f"```yaml\n🏦 ธนาคาร: {safe_str(d.get('receiver_bank_details', {}).get('name', 'N/A'))}\n👤 ชื่อบัญชี: {safe_str(d.get('receiver_name', 'N/A'))}\n🔢 เลขบัญชี: {safe_str(d.get('receiver_id', 'N/A'))}\n```"
    em.add_field(name="> 👥 **ข้อมูลผู้รับ**", value=ri, inline=True)

    amt = d.get('amount', 0)
    ti = f"```diff\n+ 💸 จำนวนเงิน: {amt:,.2f} บาท\n+ 📅 วันที่/เวลา: {safe_str(d.get('date', 'N/A'))}\n+ 🆔 รหัสอ้างอิง: {safe_str(d.get('ref', 'N/A'))}\n```"
    em.add_field(name="> 💰 **รายละเอียดการโอน**", value=ti, inline=False)

    bi = f"```yaml\n🏛️ ผู้โอน: {safe_str(d.get('sender_bank_details', {}).get('name', 'N/A'))} ({safe_str(d.get('sender_bank_details', {}).get('code', 'N/A'))})\n"
    bi += f"🏛️ ผู้รับ: {safe_str(d.get('receiver_bank_details', {}).get('name', 'N/A'))} ({safe_str(d.get('receiver_bank_details', {}).get('code', 'N/A'))})\n```"
    em.add_field(name="> 🏛️ **ข้อมูลธนาคาร**", value=bi, inline=False)

    cs = "✅ จากแคช" if res.get('fromCache') else "🔄 ตรวจสอบใหม่"
    ct = datetime.now().strftime("วันนี้ เวลา %H:%M")
    em.set_footer(
        text=f"{cs}  {ct}",
    )

    return em
