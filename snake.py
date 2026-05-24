import tkinter as tk
import random

# --- KONFIGURASI GAME ---
LEBAR_GAME = 600
TINGGI_GAME = 600
KECEPATAN = 100  # Semakin kecil angkanya, semakin cepat ularnya (dalam milidetik)
UKURAN_KOTAK = 30
WARNA_ULAR = "#2ECC71"  # Hijau
WARNA_MAKANAN = "#E74C3C"  # Merah
WARNA_BACKGROUND = "#2C3E50"  # Biru Gelap

class SnakeGame:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Game Ular Klasik")
        self.window.resizable(False, False)

        # Skor awal
        self.skor = 0
        self.arah = "down"

        # Label Skor
        self.label_skor = tk.Label(self.window, text=f"Skor: {self.skor}", font=("Arial", 20))
        self.label_skor.pack()

        # Canvas tempat game digambar
        self.canvas = tk.Canvas(self.window, bg=WARNA_BACKGROUND, height=TINGGI_GAME, width=LEBAR_GAME)
        self.canvas.pack()

        # Pusatkan jendela game di layar komputer
        self.window.update()
        lebar_layar = self.window.winfo_screenwidth()
        tinggi_layar = self.window.winfo_screenheight()
        x = int((lebar_layar/2) - (LEBAR_GAME/2))
        y = int((tinggi_layar/2) - (TINGGI_GAME/2))
        self.window.geometry(f"{LEBAR_GAME}x{TINGGI_GAME}+{x}+{y}")

        # Mengatur tombol keyboard
        self.window.bind('<Left>', lambda event: self.ubah_arah('left'))
        self.window.bind('<Right>', lambda event: self.ubah_arah('right'))
        self.window.bind('<Up>', lambda event: self.ubah_arah('up'))
        self.window.bind('<Down>', lambda event: self.ubah_arah('down'))

        # Inisialisasi Ular (mulai dengan 3 kotak di pojok kiri atas)
        self.koordinat_ular = [[0, 0], [0, 0], [0, 0]]
        self.kotak_ular = []

        for x, y in self.koordinat_ular:
            kotak = self.canvas.create_rectangle(x, y, x + UKURAN_KOTAK, y + UKURAN_KOTAK, fill=WARNA_ULAR, tag="ular")
            self.kotak_ular.append(kotak)

        # Buat makanan pertama
        self.makanan_x = 0
        self.makanan_y = 0
        self.buat_makanan()

        # Mulai siklus game
        self.game_over_status = False
        self.gambar_mata_kepala()
        self.jalankan_game()

        self.window.mainloop()

    def buat_makanan(self):
        # Menentukan posisi makanan secara acak yang pas dengan ukuran kotak
        self.makanan_x = random.randint(0, int((LEBAR_GAME / UKURAN_KOTAK)) - 1) * UKURAN_KOTAK
        self.makanan_y = random.randint(0, int((TINGGI_GAME / UKURAN_KOTAK)) - 1) * UKURAN_KOTAK

        # Hapus makanan lama (jika ada) dan gambar yang baru
        self.canvas.delete("makanan")
        self.canvas.create_oval(self.makanan_x, self.makanan_y, 
                                self.makanan_x + UKURAN_KOTAK, self.makanan_y + UKURAN_KOTAK, 
                                fill=WARNA_MAKANAN, tag="makanan")

    def ubah_arah(self, arah_baru):
        # Mencegah ular berbalik arah langsung ke tubuhnya sendiri (misal: lagi ke kanan tidak boleh langsung ke kiri)
        if arah_baru == 'left' and self.arah != 'right':
            self.arah = arah_baru
        elif arah_baru == 'right' and self.arah != 'left':
            self.arah = arah_baru
        elif arah_baru == 'up' and self.arah != 'down':
            self.arah = arah_baru
        elif arah_baru == 'down' and self.arah != 'up':
            self.arah = arah_baru

    def gambar_mata_kepala(self):
        """Menggambar mata pada kepala ular"""
        if not self.koordinat_ular:
            return
            
        x, y = self.koordinat_ular[0]
        self.canvas.delete("mata")
        
        radius_mata = 3
        
        if self.arah == "up":
            mata1_x, mata1_y = x + 8, y + 5
            mata2_x, mata2_y = x + 22, y + 5
        elif self.arah == "down":
            mata1_x, mata1_y = x + 8, y + 25
            mata2_x, mata2_y = x + 22, y + 25
        elif self.arah == "left":
            mata1_x, mata1_y = x + 5, y + 8
            mata2_x, mata2_y = x + 5, y + 22
        elif self.arah == "right":
            mata1_x, mata1_y = x + 25, y + 8
            mata2_x, mata2_y = x + 25, y + 22
        
        # Gambar mata putih
        self.canvas.create_oval(mata1_x - radius_mata, mata1_y - radius_mata,
                                mata1_x + radius_mata, mata1_y + radius_mata,
                                fill="white", tag="mata")
        self.canvas.create_oval(mata2_x - radius_mata, mata2_y - radius_mata,
                                mata2_x + radius_mata, mata2_y + radius_mata,
                                fill="white", tag="mata")
        
        # Gambar pupil hitam
        self.canvas.create_oval(mata1_x - 1, mata1_y - 1,
                                mata1_x + 1, mata1_y + 1,
                                fill="black", tag="mata")
        self.canvas.create_oval(mata2_x - 1, mata2_y - 1,
                                mata2_x + 1, mata2_y + 1,
                                fill="black", tag="mata")

    def animasi_mulut(self):
        """Animasi mulut ketika ular makan"""
        if not self.koordinat_ular:
            return
            
        x, y = self.koordinat_ular[0]
        self.canvas.delete("mulut")
        
        if self.arah == "up":
            self.canvas.create_arc(x + 5, y, x + 25, y + 10,
                                   start=0, extent=180, fill="black", tag="mulut")
        elif self.arah == "down":
            self.canvas.create_arc(x + 5, y + 20, x + 25, y + 30,
                                   start=180, extent=180, fill="black", tag="mulut")
        elif self.arah == "left":
            self.canvas.create_arc(x, y + 5, x + 10, y + 25,
                                   start=90, extent=180, fill="black", tag="mulut")
        elif self.arah == "right":
            self.canvas.create_arc(x + 20, y + 5, x + 30, y + 25,
                                   start=270, extent=180, fill="black", tag="mulut")

    def mainkan_animasi_makan(self):
        """Mainkan animasi mulut saat makan"""
        for i in range(4):
            self.animasi_mulut()
            self.window.update()
            self.window.after(100)
        self.canvas.delete("mulut")
        self.gambar_mata_kepala()

    def periksa_tabrakan(self, x, y):
        # Cek jika menabrak dinding
        if x < 0 or x >= LEBAR_GAME or y < 0 or y >= TINGGI_GAME:
            return True
        
        # Cek jika menabrak tubuh sendiri
        if [x, y] in self.koordinat_ular[1:]:
            return True

        return False

    def jalankan_game(self):
        if self.game_over_status:
            return

        # Ambil posisi kepala ular saat ini
        x, y = self.koordinat_ular[0]

        # Hitung posisi kepala baru berdasarkan arah
        if self.arah == "up":
            y -= UKURAN_KOTAK
        elif self.arah == "down":
            y += UKURAN_KOTAK
        elif self.arah == "left":
            x -= UKURAN_KOTAK
        elif self.arah == "right":
            x += UKURAN_KOTAK

        # Sisipkan kepala baru di posisi paling depan log koordinat
        self.koordinat_ular.insert(0, [x, y])

        # Gambar kotak kepala baru di canvas
        kotak = self.canvas.create_rectangle(x, y, x + UKURAN_KOTAK, y + UKURAN_KOTAK, fill=WARNA_ULAR)
        self.kotak_ular.insert(0, kotak)

        # Cek jika ular memakan makanan
        if x == self.makanan_x and y == self.makanan_y:
            self.skor += 1
            self.label_skor.config(text=f"Skor: {self.skor}")
            self.mainkan_animasi_makan()
            self.buat_makanan()
        else:
            # Jika tidak makan, hapus ekor paling belakang agar panjang ular tetap
            del self.koordinat_ular[-1]
            self.canvas.delete(self.kotak_ular[-1])
            del self.kotak_ular[-1]

        # Gambar mata kepala ular
        self.gambar_mata_kepala()

        # Cek kondisi kekalahan
        if self.periksa_tabrakan(x, y):
            self.game_over()
        else:
            # Panggil fungsi ini lagi setelah jeda waktu tertentu (looping game)
            self.window.after(KECEPATAN, self.jalankan_game)

    def game_over(self):
        self.game_over_status = True
        self.canvas.delete("all")
        
        # Background gradasi gelap
        self.canvas.create_rectangle(0, 0, 600, 600, fill="#1a1a2e")
        
        # Garis dekoratif atas
        self.canvas.create_line(0, 80, 600, 80, fill="#E74C3C", width=3)
        
        # Text GAME OVER dengan shadow
        self.canvas.create_text(300, 115, font=('Arial', 55, 'bold'), 
                                text="☠️ GAME OVER ☠️", fill="#FF6B6B")
        
        # Garis dekoratif tengah
        self.canvas.create_line(100, 160, 500, 160, fill="#E74C3C", width=2)
        
        # Skor dengan styling
        self.canvas.create_text(300, 230, font=('Arial', 30, 'bold'), 
                                text="🎯 SKOR AKHIR 🎯", fill="#FFC93A")
        self.canvas.create_text(300, 290, font=('Arial', 45, 'bold'), 
                                text=f"{self.skor}", fill="#2ECC71")
        
        # Garis dekoratif bawah
        self.canvas.create_line(100, 340, 500, 340, fill="#E74C3C", width=2)
        
        # Tombol ULANGI dengan styling gradient-like
        tombol_x1 = 150
        tombol_y1 = 400
        tombol_x2 = 450
        tombol_y2 = 500
        
        # Background tombol dengan border gross
        self.canvas.create_rectangle(tombol_x1 - 3, tombol_y1 - 3, tombol_x2 + 3, tombol_y2 + 3, 
                                     fill="#FFD700", outline="#FFD700", width=2, tag="tombol_ulangi")
        # Tombol utama
        self.canvas.create_rectangle(tombol_x1, tombol_y1, tombol_x2, tombol_y2, 
                                     fill="#2ECC71", outline="#27AE60", width=3, tag="tombol_ulangi")
        
        # Text tombol
        self.canvas.create_text(300, 450, font=('Arial', 35, 'bold'), 
                                text="▶️ ULANGI ▶️", fill="white", tag="tombol_ulangi")
        
        # Instruksi klik
        self.canvas.create_text(300, 560, font=('Arial', 12), 
                                text="Klik tombol di atas untuk bermain lagi", fill="#B0B0B0")
        
        # Binding click event
        self.canvas.bind('<Button-1>', self.on_tombol_ulangi_click)
    
    def on_tombol_ulangi_click(self, event):
        """Handle klik pada tombol ulangi"""
        tombol_x1 = 150
        tombol_y1 = 400
        tombol_x2 = 450
        tombol_y2 = 500
        
        # Cek apakah click berada dalam area tombol
        if tombol_x1 <= event.x <= tombol_x2 and tombol_y1 <= event.y <= tombol_y2:
            self.reset_game()
    
    def reset_game(self):
        """Reset game ke state awal"""
        self.canvas.unbind('<Button-1>')
        self.skor = 0
        self.arah = "down"
        self.game_over_status = False
        self.label_skor.config(text=f"Skor: {self.skor}")
        
        # Hapus semua elemen canvas (termasuk tombol ulangi)
        self.canvas.delete("all")
        
        # Reset ular
        self.koordinat_ular = [[0, 0], [0, 0], [0, 0]]
        self.kotak_ular = []
        
        for x, y in self.koordinat_ular:
            kotak = self.canvas.create_rectangle(x, y, x + UKURAN_KOTAK, y + UKURAN_KOTAK, fill=WARNA_ULAR, tag="ular")
            self.kotak_ular.append(kotak)
        
        # Buat makanan baru
        self.makanan_x = 0
        self.makanan_y = 0
        self.buat_makanan()
        
        # Gambar mata kepala
        self.gambar_mata_kepala()
        
        # Lanjut game
        self.jalankan_game()

if __name__ == "__main__":
    SnakeGame()