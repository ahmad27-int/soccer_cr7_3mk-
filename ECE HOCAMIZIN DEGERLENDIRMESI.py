import pygame
import math
import random

pygame.init()

WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sunum Değerlendirmesi: Beğendiniz mi?")

# --- Modern Renkler ---
BG_COLOR = (240, 248, 255)  # Açık Mavi/Beyaz
TEXT_COLOR = (44, 62, 80)   # Koyu Mavi Gri
YES_COLOR = (46, 204, 113)  # Canlı Yeşil
YES_HOVER = (88, 214, 141)
NO_COLOR = (231, 76, 60)    # Canlı Kırmızı
NO_HOVER = (235, 98, 83)

font_title = pygame.font.SysFont("segoe print", 72, bold=True)
font_button = pygame.font.SysFont("segoe print", 48, bold=True)
font_message = pygame.font.SysFont("segoe print", 60, bold=True) # Başarı mesajı için
font_score_request = pygame.font.SysFont("segoe print", 50, bold=True) # Not isteği için

# --- Buton Boyutları ve Konumları ---
INITIAL_YES_W, INITIAL_YES_H = 300, 100
INITIAL_NO_W, INITIAL_NO_H = 160, 90 # Kare Hayır butonu

# "Evet" (Sabit ve Büyüyen)
yes_x, yes_y = WIDTH // 2 - INITIAL_YES_W // 2, HEIGHT // 2
current_yes_w, current_yes_h = INITIAL_YES_W, INITIAL_YES_H
target_yes_w, target_yes_h = INITIAL_YES_W, INITIAL_YES_H

# "Hayır" (Sürekli Kaçan)
no_x, no_y = WIDTH // 2 + 300, HEIGHT // 2 + 10
no_w, no_h = INITIAL_NO_W, INITIAL_NO_H

# HIZLI KAÇIŞ AYARI
no_move_speed = 5
MAX_ESCAPE_RANGE = 300 

clock = pygame.time.Clock()

# --- Yardımcı Fonksiyonlar ---

def smooth_move(current, target, speed=0.1):
    """Hedefe doğru yumuşak geçiş yapar."""
    return current + (target - current) * speed

def draw_button(surface, color, rect, text, font, text_color, radius=15):
    """Yuvarlak köşeli modern buton çizer."""
    pygame.draw.rect(surface, color, rect, border_radius=radius)
    t = font.render(text, True, text_color)
    surface.blit(t, (rect.x + rect.width/2 - t.get_width()/2,
                     rect.y + rect.height/2 - t.get_height()/2))

# --- Ana Döngü ---
running = True
while running:
    clock.tick(120)
    mouse = pygame.mouse.get_pos()
    
    # Mevcut buton rect'lerini hesapla
    yes_rect = pygame.Rect(yes_x, yes_y, current_yes_w, current_yes_h)
    no_rect = pygame.Rect(no_x, no_y, no_w, no_h)

    # --- 1. Hayır Butonu Kaçış Mantığı (Sürekli) ---
    dx = mouse[0] - (no_x + no_w / 2)
    dy = mouse[1] - (no_y + no_h / 2)
    distance = math.sqrt(dx**2 + dy**2)
    
    if distance < MAX_ESCAPE_RANGE:
        # Fareden uzaklaşmak için kaçış kuvvetini hesapla
        escape_factor = (MAX_ESCAPE_RANGE - distance) / MAX_ESCAPE_RANGE
        
        # Hayır butonunun yeni hedefini belirle (farenin tam tersi yöne)
        if distance > 1:
            # Kaçış kuvveti hesaplanırken no_move_speed kullanılıyor ve katsayıyı artırıyoruz
            target_no_x = no_x - (dx / distance) * (no_move_speed * escape_factor * 30) 
            target_no_y = no_y - (dy / distance) * (no_move_speed * escape_factor * 30)
            
            # Kenar Kısıtlaması: Butonun ekrandan kaçmasını engelle
            target_no_x = max(50, min(WIDTH - no_w - 50, target_no_x))
            target_no_y = max(100, min(HEIGHT - no_h - 50, target_no_y))
            
            # Evet butonu büyüme hedefi artar (kaçtıkça ödül)
            target_yes_w += escape_factor * 0.5
            target_yes_h += escape_factor * 0.2
            
            # Buton konumlarını yumuşak hareketle güncelle
            no_x = smooth_move(no_x, target_no_x, speed=0.3)
            no_y = smooth_move(no_y, target_no_y, speed=0.3)
            
    # --- 2. Evet Butonu Büyüme Animasyonu ---
    current_yes_w = smooth_move(current_yes_w, target_yes_w)
    current_yes_h = smooth_move(current_yes_h, target_yes_h)
    
    # Büyüyünce Evet butonunu merkezde tut
    yes_x = WIDTH // 2 - current_yes_w // 2
    yes_y = HEIGHT // 2 - current_yes_h // 2 + 50 # Hafifçe aşağı kaydır

    # --- 3. Olay Yönetimi ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Hayır butonu tıklanırsa (eğer yakalanabilirse)
            if no_rect.collidepoint(mouse):
                # Hayır'a tıklamak zor olduğu için, tıklandığında sadece Evet'i çok büyüt
                target_yes_w += 400
                target_yes_h += 150
                # Hayır'ı ekranın rastgele bir yerine fırlat
                no_x = random.randint(100, WIDTH - 200)
                no_y = random.randint(100, HEIGHT - 200)

            # Evet butonu tıklanırsa KAZAN
            if yes_rect.collidepoint(mouse):
                screen.fill(BG_COLOR)
                
                # Birinci satır
                text1 = font_message.render("İşte bu! Sunumunuzu Beğendiğinize Çok Sevindik hocam! :) ", True, YES_COLOR)
                
                # İkinci satır
                text2 = font_score_request.render("UMARIZ PROJEMIZEDE 100 GIRERSINIZ!", True, TEXT_COLOR)
                
                # Metinleri ekranın ortasına hizala
                total_height = text1.get_height() + text2.get_height() + 20 # 20 piksel boşluk
                start_y = HEIGHT // 2 - total_height // 2
                
                screen.blit(text1, (WIDTH//2 - text1.get_width()//2, start_y))
                screen.blit(text2, (WIDTH//2 - text2.get_width()//2, start_y + text1.get_height() + 20))
                
                pygame.display.update()
                pygame.time.delay(10000)  # 10 saniye bekle
                running = False

    # --- 4. Çizim ---
    screen.fill(BG_COLOR)

    # Başlık
    title = font_title.render("SUNUMUMUZ NASILDI, BEĞENDİNİZ Mİ HOCAM?", True, TEXT_COLOR)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 100))

    # --- Evet Butonu ---
    current_yes_rect = pygame.Rect(yes_x, yes_y, current_yes_w, current_yes_h)
    yes_color_final = YES_HOVER if current_yes_rect.collidepoint(mouse) else YES_COLOR
    draw_button(screen, yes_color_final, current_yes_rect, "EVET", font_button, WIDTH, radius=25)

    # --- Hayır Butonu ---
    no_color_final = NO_HOVER if no_rect.collidepoint(mouse) else NO_COLOR
    draw_button(screen, no_color_final, no_rect, "HAYIR :(", font_button, WIDTH, radius=15)
    
    pygame.display.update()

pygame.quit()