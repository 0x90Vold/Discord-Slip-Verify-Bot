import discord
from module.config import TARGET_CHANNEL_ID
from module.api_client import verify_slip
from module.embed_builder import create_beautiful_embed
from module.utils import safe_print


def setup_events(bot):
    @bot.event
    async def on_ready():
        r = f'Bot is ready! Logged in as {bot.user}'
        i = f'Bot ID: {bot.user.id}'
        c = f'Target Channel ID: {TARGET_CHANNEL_ID}'
        try:
            print(r)
            print(i)
            print(c)
        except UnicodeEncodeError:
            print(r.encode('utf-8', errors='replace').decode('utf-8'))
            print(i.encode('utf-8', errors='replace').decode('utf-8'))
            print(c.encode('utf-8', errors='replace').decode('utf-8'))
        await bot.change_presence(
            activity=discord.Game(name="Slip Verify"),
            status=discord.Status.online
        )

    @bot.event
    async def on_message(msg):
        if msg.author == bot.user:
            return
        if msg.channel.id == TARGET_CHANNEL_ID and msg.attachments:
            for att in msg.attachments:
                if att.content_type and att.content_type.startswith('image/'):
                    try:
                        b = await att.read()
                        res = await verify_slip(b)
                        if res and res.get('data'):
                            em = create_beautiful_embed(res, msg.author)
                            await msg.channel.send(embed=em)
                        else:
                            await msg.channel.send("❌ ไม่พบข้อมูลสลิป อาจเนื่องจากสลิปหมดอายุหรือข้อมูลไม่ถูกต้อง")
                    except Exception as e:
                        safe_print(f"Error processing image: {e}")
                        await msg.channel.send("❌ เกิดข้อผิดพลาดในการประมวลผลภาพ กรุณาลองใหม่")
        await bot.process_commands(msg)
