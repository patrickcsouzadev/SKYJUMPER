"""SKY JUMPER - Compact Platformer Game"""
import pgzrun
from pygame import Rect
from config import *
from entities import Player, Enemy

# Game state
state = "menu"
sound_on = True
lives = invuln = timer = 0
player, enemies, platforms = None, [], []
music_playing = False

# Menu buttons
btn_start = Rect(250, 300, 300, 60)
btn_sound = Rect(250, 380, 300, 60)
btn_exit = Rect(250, 460, 300, 60)
btn_restart = Rect(250, 350, 300, 60)
btn_menu = Rect(250, 430, 300, 60)

def play_sound(name):
    if sound_on:
        try:
            getattr(sounds, name).play()
        except:
            pass

def play_music(name):
    global music_playing
    if sound_on and not music_playing:
        try:
            music.play(name)
            music_playing = True
        except:
            pass

def stop_music():
    global music_playing
    try:
        music.stop()
        music_playing = False
    except:
        pass

def init_game():
    global player, enemies, platforms, lives, invuln, timer, music_playing
    platforms = [Rect(0, HEIGHT-40, WIDTH, 40), Rect(100, 450, 150, 20), Rect(350, 380, 150, 20), Rect(550, 450, 150, 20), Rect(200, 300, 120, 20), Rect(480, 250, 140, 20)]
    player = Player(100, HEIGHT - 100)
    player.sound_callback = play_sound
    enemies = [Enemy(350, 350, 350, 480), Enemy(550, 420, 550, 680), Enemy(480, 220, 480, 600), Enemy(200, HEIGHT-100, 200, 600)]
    lives, invuln, timer = 3, 0, 0
    stop_music()
    music_playing = False
    play_music('background')

def draw():
    screen.clear()
    if state == "menu":
        screen.draw.filled_rect(Rect(0, 0, WIDTH, HEIGHT), SKY_TOP)
        screen.draw.text("SKY JUMPER", center=(WIDTH//2, 150), fontsize=80, color=(255,255,255), shadow=(2,2), scolor=(0,0,0))
        screen.draw.text("A Platformer Adventure", center=(WIDTH//2, 220), fontsize=30, color=(255,255,255))
        draw_btn(btn_start, "START GAME", (100,200,100))
        draw_btn(btn_sound, f"SOUND: {'ON' if sound_on else 'OFF'}", (100,150,255) if sound_on else (150,150,150))
        draw_btn(btn_exit, "EXIT", (255,100,100))
        screen.draw.text("ARROWS to move | SPACE to jump", center=(WIDTH//2, HEIGHT-50), fontsize=20, color=(255,255,255))
    elif state == "playing":
        screen.draw.filled_rect(Rect(0, 0, WIDTH, HEIGHT//2), SKY_TOP)
        screen.draw.filled_rect(Rect(0, HEIGHT//2, WIDTH, HEIGHT//2), SKY_BOTTOM)
        for p in platforms: screen.draw.filled_rect(p, PLATFORM); screen.draw.rect(p, (80,160,80))
        for e in enemies: e.draw(screen)
        if player: player.draw(screen, invuln)
        for i in range(lives):
            screen.draw.filled_rect(Rect(20 + i*40, 20, 30, 30), (255,100,100))
            screen.draw.text("♥", center=(35 + i*40, 35), fontsize=30, color=(255,255,255))
        screen.draw.text(f"Time: {int(timer)}s", topright=(WIDTH-20, 20), fontsize=30, color=(255,255,255), shadow=(1,1), scolor=(0,0,0))
    elif state == "game_over":
        screen.draw.filled_rect(Rect(0, 0, WIDTH, HEIGHT//2), SKY_TOP)
        screen.draw.filled_rect(Rect(0, HEIGHT//2, WIDTH, HEIGHT//2), SKY_BOTTOM)
        for p in platforms: screen.draw.filled_rect(p, PLATFORM)
        screen.draw.filled_rect(Rect(0, 0, WIDTH, HEIGHT), (0,0,0,180))
        screen.draw.text("GAME OVER", center=(WIDTH//2, 150), fontsize=80, color=(255,100,100), shadow=(3,3), scolor=(0,0,0))
        screen.draw.text(f"You survived {int(timer)} seconds!", center=(WIDTH//2, 250), fontsize=35, color=(255,255,255))
        draw_btn(btn_restart, "RESTART", (100,200,100))
        draw_btn(btn_menu, "MAIN MENU", (100,150,255))

def draw_btn(btn, txt, col):
    screen.draw.filled_rect(btn, col)
    screen.draw.rect(btn, (255,255,255))
    screen.draw.text(txt, center=btn.center, fontsize=30, color=(255,255,255), shadow=(1,1), scolor=(0,0,0))

def update(dt):
    global state, lives, invuln, timer
    if state == "playing":
        timer += dt
        if player: player.update(dt, keyboard, platforms)
        for e in enemies: e.update(dt)

        if invuln > 0: invuln -= dt
        else:
            for e in enemies:
                if player and player.rect.colliderect(e.rect):
                    lives -= 1
                    invuln = INVULN_TIME
                    play_sound('hit')
                    break

        if player and player.rect.top > HEIGHT: lives = 0
        if lives <= 0: state = "game_over"; play_sound('gameover'); stop_music()

def on_mouse_down(pos):
    global state, sound_on, music_playing
    if state == "menu":
        if btn_start.collidepoint(pos): state = "playing"; init_game()
        elif btn_sound.collidepoint(pos):
            sound_on = not sound_on
            if sound_on:
                music_playing = False
                play_music('menu')
            else:
                stop_music()
        elif btn_exit.collidepoint(pos): exit()
    elif state == "game_over":
        if btn_restart.collidepoint(pos): state = "playing"; init_game()
        elif btn_menu.collidepoint(pos):
            state = "menu"
            stop_music()
            music_playing = False
            play_music('menu')

# Inicializar música do menu
play_music('menu')

pgzrun.go()
