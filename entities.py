"""Player and Enemy classes"""
from pygame import Rect
from config import *

class Player:
    def __init__(self, x, y):
        self.rect = Rect(x, y, 40, 50)
        self.vx = self.vy = 0
        self.on_ground = self.walking = False
        self.right = True
        self.timer = self.frame = 0
        self.sound_callback = None

    def update(self, dt, kb, plats):
        self.vx = 0
        if kb.left: self.vx, self.right, self.walking = -SPEED, False, True
        elif kb.right: self.vx, self.right, self.walking = SPEED, True, True
        else: self.walking = False

        self.rect.x += self.vx * dt
        self.rect.x = max(0, min(self.rect.x, WIDTH - 40))

        self.vy = min(self.vy + GRAVITY * dt, MAX_FALL)
        self.rect.y += self.vy * dt

        self.on_ground = False
        for p in plats:
            if self.rect.colliderect(p) and self.vy > 0:
                self.rect.bottom, self.vy, self.on_ground = p.top, 0, True

        if kb.space and self.on_ground:
            self.vy = JUMP
            if self.sound_callback: self.sound_callback('jump')

        self.timer += dt
        if self.timer >= ANIM_SPEED: self.timer, self.frame = 0, 1 - self.frame

    def draw(self, scr, invuln):
        color = PLAYER_WALK[self.frame] if self.walking else PLAYER_IDLE[self.frame]
        scr.draw.filled_rect(self.rect, color)
        scr.draw.rect(self.rect, (255, 255, 255))
        eye_x = self.rect.centerx + (10 if self.right else -10)
        scr.draw.filled_circle((eye_x, self.rect.y + 15), 4, (255, 255, 255))
        if invuln > 0 and int(invuln * 10) % 2: scr.draw.filled_rect(self.rect, (255, 255, 255, 128))

class Enemy:
    def __init__(self, x, y, x1, x2):
        self.rect = Rect(x, y, 35, 45)
        self.x1, self.x2, self.dir, self.spd = x1, x2, 1, 80
        self.timer = self.frame = 0

    def update(self, dt):
        self.rect.x += self.spd * self.dir * dt
        if self.dir == 1 and self.rect.right >= self.x2: self.dir = -1
        elif self.dir == -1 and self.rect.left <= self.x1: self.dir = 1

        self.timer += dt
        if self.timer >= ANIM_SPEED: self.timer, self.frame = 0, 1 - self.frame

    def draw(self, scr):
        scr.draw.filled_rect(self.rect, ENEMY_WALK[self.frame])
        scr.draw.rect(self.rect, (200, 50, 50))
        spike = Rect(self.rect.right - 5, self.rect.centery - 5, 8, 10) if self.dir == 1 else Rect(self.rect.left - 3, self.rect.centery - 5, 8, 10)
        scr.draw.filled_rect(spike, (200, 50, 50))
