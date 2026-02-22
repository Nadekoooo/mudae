import discord
import re
import asyncio
import random
import os # 


TOKEN = os.getenv("DISCORD_TOKEN") 

SERVER_ID = 897278336609452083   # Ganti dengan ID SERVER lu (Angka, tanpa kutip)
MUDAE_ID = 432610292342587392    # ID Official Mudae (Jangan diubah)
class MudaeSniper(discord.Client):
    async def on_ready(self):
        print("==================================================")
        print(f"🎯 SNIPER GHOST MODE AKTIF: {self.user.name}")
        print(f"Mode: SINGLE SERVER. Melototin semua channel di server lu...")
        print("==================================================")

    async def on_message(self, message):
        # 1. Pastikan pesannya ada di SERVER lu, dan murni dari Mudae
        # message.guild bisa None kalau itu DM (pesan pribadi), jadi kita cegah error di sini
        if message.guild is None or message.guild.id != SERVER_ID or message.author.id != MUDAE_ID:
            return

        # 2. Tarik nilai Kakera dari deskripsi embed
        kakera_value = 0
        if message.embeds and message.embeds[0].description:
            desc = message.embeds[0].description
            # Regex buat nangkep angka di sebelah icon kakera
            match = re.search(r'\*\*(\d+)\*\*(?:<:kakera|\s)', desc)
            if match:
                kakera_value = int(match.group(1))

        # 3. Cek apakah ada mention di pesan (Tanda Wishlist)
        has_mention = "@" in message.content

        # 4. LOGIKA EKSEKUSI (Snipe target!)
        if kakera_value > 300 or has_mention:
            alasan = "Wishlist" if has_mention else f"Kakera Tinggi ({kakera_value})"
            # Log nama channelnya juga biar lu tau Mudae-nya nongol di mana
            print(f"\n[TARGET LOCKED di #{message.channel.name}] Waifu/Husbando terdeteksi! Alasan: {alasan}")
            
            # --- AKTING MANUSIA DIMULAI ---
            # Bikin waktu tunggu acak antara 1.2 detik sampai 2.8 detik
            jeda_kaget = random.uniform(1.2, 2.8)
            print(f"[*] Menyamar jadi manusia... Menunggu {jeda_kaget:.2f} detik sebelum nge-klik.")
            
            await asyncio.sleep(jeda_kaget) 
            # --- AKTING MANUSIA SELESAI ---

            try:
                # Kita tembak emot hati ke pesan tersebut
                await message.add_reaction("❤️")
                print(f"✅ [SUKSES] Berhasil nyolong waifu di channel #{message.channel.name}!")
            except Exception as e:
                print(f"❌ [GAGAL] Gagal nge-klik di #{message.channel.name}: {e}")

# Inisialisasi bot tanpa intents aneh-aneh biar ringan
client = MudaeSniper()

# Jalankan bot
try:
    client.run(TOKEN)
except discord.errors.LoginFailure:
    print("❌ Token lu salah atau expired bro. Cek lagi config-nya.")