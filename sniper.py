import discord
import re
import asyncio
import random

# === CONFIGURATION ===
TOKEN = "TOKEN_DISCORD_LU_DISINI"
CHANNEL_ID = 123456789012345678  # Ganti dengan ID Channel tempat lu main Mudae (Angka, tanpa kutip)
MUDAE_ID = 432610292342587392    # ID Official Mudae (Jangan diubah)

class MudaeSniper(discord.Client):
    async def on_ready(self):
        print("==================================================")
        print(f"🎯 SNIPER GHOST MODE AKTIF: {self.user.name}")
        print("Mata elang mantau waifu... (Tekan Ctrl+C buat stop)")
        print("==================================================")

    async def on_message(self, message):
        # 1. Pastikan pesannya dari Mudae dan di channel yang bener
        if message.channel.id != CHANNEL_ID or message.author.id != MUDAE_ID:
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
            print(f"\n[TARGET LOCKED] Waifu/Husbando terdeteksi! Alasan: {alasan}")
            
            # --- AKTING MANUSIA DIMULAI ---
            # Bikin waktu tunggu acak antara 1.2 detik sampai 2.8 detik
            # Ini simulasi "mata baca nama -> tangan gerak ke mouse -> klik emot"
            jeda_kaget = random.uniform(1.2, 2.8)
            print(f"[*] Menyamar jadi manusia... Menunggu {jeda_kaget:.2f} detik sebelum nge-klik.")
            
            await asyncio.sleep(jeda_kaget) 
            # --- AKTING MANUSIA SELESAI ---

            try:
                # Kita tembak emot hati ke pesan tersebut
                await message.add_reaction("❤️")
                print(f"✅ [SUKSES] Berhasil nyolong waifu! (Reaction dikirim)")
            except Exception as e:
                print(f"❌ [GAGAL] Gagal nge-klik reaction: {e}")

# Inisialisasi bot tanpa intents aneh-aneh biar ringan
client = MudaeSniper()

# Jalankan bot
try:
    client.run(TOKEN)
except discord.errors.LoginFailure:
    print("❌ Token lu salah atau expired bro. Cek lagi config-nya.")