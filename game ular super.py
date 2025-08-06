import pygame
import random
import os

# --- Inisialisasi Pygame & Mixer untuk Suara ---
pygame.init()
pygame.mixer.init()

# --- Pengaturan Layar ---
lebar_layar = 800
tinggi_layar = 600
layar = pygame.display.set_mode((lebar_layar, tinggi_layar))
pygame.display.set_caption("Game Ular Super")

# --- Warna ---
putih = (255, 255, 255)
hitam = (0, 0, 0)
merah = (255, 0, 0)
hijau = (0, 255, 0)
kuning = (255, 255, 0)

# --- Pengaturan Game ---
ukuran_blok = 20
kecepatan_awal = 10
jam = pygame.time.Clock()
font_skor = pygame.font.SysFont("comicsansms", 35)
font_level = pygame.font.SysFont("comicsansms", 50)
font_pesan = pygame.font.SysFont("comicsansms", 90)

# --- Muat Aset (Gambar dan Suara) ---
# Pastikan file gambar dan musik ada di folder yang sama!
try:
    backgrounds = [
        pygame.image.load(os.path.join("assets", "bg_level_1.jpg")), # Ganti dengan nama file gambar Anda
        pygame.image.load(os.path.join("assets", "bg_level_2.jpg")), # Ganti dengan nama file gambar Anda
        pygame.image.load(os.path.join("assets", "bg_level_3.jpg"))  # Ganti dengan nama file gambar Anda
    ]
    # Sesuaikan ukuran gambar dengan layar
    backgrounds = [pygame.transform.scale(bg, (800, 600)) for bg in backgrounds]
    
    # Muat musik latar
    pygame.mixer.music.load(os.path.join("assets", "background_music.mp3")) # Ganti dengan nama file musik Anda
    pygame.mixer.music.play(-1) # -1 akan membuat musik berulang terus
    
except pygame.error as e:
    print(f"Error saat memuat aset: {e}")
    backgrounds = [None] * 3 # Gunakan latar belakang hitam jika gambar tidak ditemukan

def tampilkan_skor(skor):
    teks_skor = font_skor.render("Skor: " + str(skor), True, kuning)
    layar.blit(teks_skor, [10, 10])

def tampilkan_level(level):
    teks_level = font_level.render("Level: " + str(level), True, kuning)
    layar.blit(teks_level, [lebar_layar - teks_level.get_width() - 10, 10])

def gambar_ular(ukuran_blok, daftar_ular):
    for x in daftar_ular:
        pygame.draw.rect(layar, hijau, [x[0], x[1], ukuran_blok, ukuran_blok])

def pesan_game_over():
    teks = font_pesan.render("Game Over!", True, merah)
    layar.blit(teks, [lebar_layar / 2 - teks.get_width() / 2, tinggi_layar / 2 - teks.get_height() / 2])
    pygame.display.flip()
    pygame.time.wait(2000)

def pesan_level_up(level_baru):
    teks = font_pesan.render(f"Level {level_baru}!", True, kuning)
    layar.blit(teks, [lebar_layar / 2 - teks.get_width() / 2, tinggi_layar / 2 - teks.get_height() / 2])
    pygame.display.flip()
    pygame.time.wait(1500) # Tunda sebentar untuk menampilkan pesan

def game_loop():
    game_keluar = False
    game_over = False
    
    # Atur level dan skor
    level = 1
    kecepatan_ular = kecepatan_awal
    skor_per_level = 10 # Ular makan 10 makanan untuk naik level
    
    posisi_x = lebar_layar / 2
    posisi_y = tinggi_layar / 2
    perubahan_x = 0
    perubahan_y = 0
    daftar_ular = []
    panjang_ular = 1 # Ubah panjang awal menjadi 1
    
    makanan_x = round(random.randrange(0, lebar_layar - ukuran_blok) / ukuran_blok) * ukuran_blok
    makanan_y = round(random.randrange(0, tinggi_layar - ukuran_blok) / ukuran_blok) * ukuran_blok

    while not game_keluar:
        while game_over:
            pesan_game_over()
            pygame.mixer.music.stop()
            game_keluar = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_keluar = True
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and perubahan_x == 0:
                    perubahan_x = -ukuran_blok
                    perubahan_y = 0
                elif event.key == pygame.K_RIGHT and perubahan_x == 0:
                    perubahan_x = ukuran_blok
                    perubahan_y = 0
                elif event.key == pygame.K_UP and perubahan_y == 0:
                    perubahan_y = -ukuran_blok
                    perubahan_x = 0
                elif event.key == pygame.K_DOWN and perubahan_y == 0:
                    perubahan_y = ukuran_blok
                    perubahan_x = 0
        
        posisi_x += perubahan_x
        posisi_y += perubahan_y
        
        # Logika Teleportasi (menembus batas)
        if posisi_x >= lebar_layar:
            posisi_x = 0
        elif posisi_x < 0:
            posisi_x = lebar_layar - ukuran_blok
        if posisi_y >= tinggi_layar:
            posisi_y = 0
        elif posisi_y < 0:
            posisi_y = tinggi_layar - ukuran_blok

        # --- Menggambar Latar Belakang ---
        layar.blit(backgrounds[level - 1], (0, 0))
        
        pygame.draw.rect(layar, merah, [makanan_x, makanan_y, ukuran_blok, ukuran_blok])
        
        kepala_ular = []
        kepala_ular.append(posisi_x)
        kepala_ular.append(posisi_y)
        daftar_ular.append(kepala_ular)
        
        if len(daftar_ular) > panjang_ular:
            del daftar_ular[0]

        # Cek jika ular menabrak dirinya sendiri
        for blok in daftar_ular[:-1]:
            if blok == kepala_ular:
                game_over = True
        
        gambar_ular(ukuran_blok, daftar_ular)
        skor = panjang_ular - 2
        tampilkan_skor(skor)
        tampilkan_level(level)
        
        pygame.display.update()
        
        # Cek jika ular memakan makanan
        if posisi_x == makanan_x and posisi_y == makanan_y:
            makanan_x = round(random.randrange(0, lebar_layar - ukuran_blok) / ukuran_blok) * ukuran_blok
            makanan_y = round(random.randrange(0, tinggi_layar - ukuran_blok) / ukuran_blok) * ukuran_blok
            panjang_ular += 2

            # --- Logika Naik Level ---
            if skor >= level * skor_per_level:
                level += 1
                kecepatan_ular += 4 # Tambah kecepatan setiap naik level
                if level <= len(backgrounds):
                    pesan_level_up(level)
                
        jam.tick(kecepatan_ular)

    pygame.quit()
    quit()

game_loop()