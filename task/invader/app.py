
import tkinter as tk
import random
import pygame

from game_config import *
from player_config import *
from enemy_config import *


# --- 弾 (Bullet) クラス ---
class Bullet:
    def __init__(self, canvas, x, y, speed, color, shape="rect"):
        self.canvas = canvas
        self.speed = speed
        if shape == "oval":
            # 敵用の弾
            r = ENEMY_BULLET_RADIUS
            self.id = canvas.create_oval(
                x - r, y - r, x + r, y + r,
                fill=color, outline="white", width=1
            )
        else:
            # プレイヤー用の弾
            w, h = PLAYER_BULLET_WIDTH / 2, PLAYER_BULLET_HEIGHT / 2
            self.id = canvas.create_rectangle(x - w, y - h, x + w, y + h, fill=color)

    def move(self):
        self.canvas.move(self.id, 0, self.speed)
        coords = self.canvas.coords(self.id)
        if coords:
            # 画面外に出たらTrueを返す
            if coords[1] < 0 or coords[3] > GAME_HEIGHT:
                self.delete()
                return True
        return False

    def delete(self):
        try: self.canvas.delete(self.id)
        except tk.TclError: pass

    def get_bbox(self):
        try: return self.canvas.bbox(self.id)
        except tk.TclError: return None

# --- 回復アイテム (HealItem) クラス ---
class HealItem:
    def __init__(self, canvas, x, y, item_type="NORMAL", color="pink"):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.speed = HEAL_ITEM_SPEED
        self.item_type = item_type
        self.id = canvas.create_text(x, y, text="❤️", font=HEAL_ITEM_FONT, fill=color)

    def move(self):
        self.canvas.move(self.id, 0, self.speed)
        coords = self.canvas.coords(self.id)
        if coords:
            if coords[1] > GAME_HEIGHT:
                self.delete()
                return True
        return False

    def delete(self):
        try: self.canvas.delete(self.id)
        except tk.TclError: pass

    def get_bbox(self):
        try: return self.canvas.bbox(self.id)
        except tk.TclError: return None

# --- プレイヤー (Player) クラス ---
class Player:
    def __init__(self, canvas, image):
        self.canvas = canvas
        self.image = image # 画像を保持
        self.hp = PLAYER_HP
        self.x = GAME_WIDTH / 2
        self.y = PLAYER_Y_POS
        self.width = self.image.width()
        self.height = self.image.height()
        self.id = canvas.create_image(self.x, self.y, image=self.image)
        
        self.moving_left = False
        self.moving_right = False
        self.hp_text_id = self.canvas.create_text(
            70, 30, text=f"HP: {'❤️' * self.hp}",
            fill="white", font=UI_FONT, anchor="w"
        )

    def update_movement(self):
        dx = 0
        if self.moving_left: dx -= PLAYER_SPEED
        if self.moving_right: dx += PLAYER_SPEED
        if dx != 0:
            self.x += dx
            # 画面端でのクランプ処理
            if self.x < self.width / 2: self.x = self.width / 2
            if self.x > GAME_WIDTH - self.width / 2: self.x = GAME_WIDTH - self.width / 2
            self.update_coords()

    def update_coords(self):
        try:
            self.canvas.coords(self.id, self.x, self.y)
        except tk.TclError: pass

    def shoot(self, bullets_list):
        bullet = Bullet(self.canvas, self.x, self.y - self.height / 2, -BULLET_SPEED, "cyan")
        bullets_list.append(bullet)

    def get_hit(self):
        self.hp -= 1
        hp_display = f"HP: {'❤️' * self.hp}" if self.hp > 0 else "HP: "
        self.canvas.itemconfig(self.hp_text_id, text=hp_display)
        return self.hp <= 0

    def heal(self):
        """HPを1回復する (上限 PLAYER_HP)"""
        if self.hp < PLAYER_HP:
            self.hp += 1
            hp_display = f"HP: {'❤️' * self.hp}"
            self.canvas.itemconfig(self.hp_text_id, text=hp_display)
            return True # 回復した
        return False # HP満タン

    def full_heal(self):
        """HPを全回復する"""
        if self.hp < PLAYER_HP:
            self.hp = PLAYER_HP
            hp_display = f"HP: {'❤️' * self.hp}"
            self.canvas.itemconfig(self.hp_text_id, text=hp_display)
            return True # 回復した
        return False # もともとHP満タン

    def get_bbox(self):
        try: return self.canvas.bbox(self.id)
        except tk.TclError: return None

    def delete(self):
        try:
            self.canvas.delete(self.id)
            self.canvas.delete(self.hp_text_id)
        except tk.TclError: pass

# --- 敵 (Enemy) クラス ---
class Enemy:
    def __init__(self, canvas, x, y, hp, speed_multiplier=1.0):
        self.canvas = canvas; self.x = x; self.y = y; self.hp = hp; self.speed_multiplier = speed_multiplier
        self.id = canvas.create_text(x, y, text="👽", font=ENEMY_FONT, fill="lightgreen")

    def move(self, dx, dy):
        dx *= self.speed_multiplier
        self.x += dx
        self.y += dy
        self.canvas.move(self.id, dx, dy)

    def shoot(self, bullets_list):
        bullet = Bullet(self.canvas, self.x, self.y + 20, BULLET_SPEED, "yellow", shape="oval")
        bullets_list.append(bullet)

    def get_hit(self):
        self.hp -= 1
        if self.hp <= 0:
            self.delete()
            return True
        else:
            # 被弾したら色を変える
            self.canvas.itemconfig(self.id, fill="yellow")
        return False

    def delete(self):
        try: self.canvas.delete(self.id)
        except tk.TclError: pass

    def get_bbox(self):
        try: return self.canvas.bbox(self.id)
        except tk.TclError: return None

# --- ボス (Boss) クラス ---
class Boss:
    def __init__(self, canvas):
        self.canvas = canvas
        self.hp = BOSS_HP
        self.x = GAME_WIDTH / 2
        self.y = BOSS_Y_POS
        self.width = BOSS_WIDTH
        self.height = BOSS_HEIGHT
        self.id = canvas.create_rectangle(
            self.x - self.width / 2, self.y - self.height / 2,
            self.x + self.width / 2, self.y + self.height / 2,
            fill="purple", outline="magenta", width=4
        )
        self.direction = 1
        # HPバー
        hp_bar_y = self.y - self.height / 2 - 15
        self.hp_bar_bg_id = canvas.create_rectangle(self.x - self.width / 2, hp_bar_y - 5, self.x + self.width / 2, hp_bar_y + 5, fill="gray")
        self.hp_bar_id = canvas.create_rectangle(self.x - self.width / 2, hp_bar_y - 5, self.x + self.width / 2, hp_bar_y + 5, fill="red")

    def update(self, bullets_list, enemies_list):
        # 左右移動
        self.x += BOSS_SPEED * self.direction
        if self.x > GAME_WIDTH - self.width / 2 or self.x < self.width / 2:
            self.direction *= -1
        self.canvas.coords(self.id, self.x - self.width / 2, self.y - self.height / 2, self.x + self.width / 2, self.y + self.height / 2)
        
        self.update_hp_bar()

        # 攻撃
        if random.random() < BOSS_SHOOT_CHANCE:
            self.shoot(bullets_list)
        # 雑魚敵の召喚
        if random.random() < BOSS_SPAWN_CHANCE:
            spawn_x = random.randint(BOSS_SPAWN_MARGIN, GAME_WIDTH - BOSS_SPAWN_MARGIN)
            enemy = Enemy(self.canvas, spawn_x, BOSS_SPAWN_Y, hp=1, speed_multiplier=2.0)
            enemies_list.append(enemy)

    def shoot(self, bullets_list):
        # 3-way弾
        bullets_list.append(Bullet(self.canvas, self.x - 20, self.y + self.height / 2, BULLET_SPEED, "magenta", shape="oval"))
        bullets_list.append(Bullet(self.canvas, self.x, self.y + self.height / 2, BULLET_SPEED, "magenta", shape="oval"))
        bullets_list.append(Bullet(self.canvas, self.x + 20, self.y + self.height / 2, BULLET_SPEED, "magenta", shape="oval"))

    def update_hp_bar(self):
        hp_ratio = self.hp / BOSS_HP
        current_hp_width = hp_ratio * self.width if hp_ratio > 0 else 0
        
        hp_bar_y = self.y - self.height / 2 - 15
        self.canvas.coords(self.hp_bar_bg_id, self.x - self.width / 2, hp_bar_y - 5, self.x + self.width / 2, hp_bar_y + 5)
        self.canvas.coords(self.hp_bar_id, self.x - self.width / 2, hp_bar_y - 5, self.x - self.width / 2 + current_hp_width, hp_bar_y + 5)

    def get_hit(self):
        self.hp -= 1
        self.update_hp_bar()
        return self.hp <= 0

    def delete(self):
        try:
            self.canvas.delete(self.id)
            self.canvas.delete(self.hp_bar_id)
            self.canvas.delete(self.hp_bar_bg_id)
        except tk.TclError: pass

    def get_bbox(self):
        try: return self.canvas.bbox(self.id)
        except tk.TclError: return None

# --- ゲーム管理 (Game) クラス ---
class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("インベーダーゲーム")
        self.root.state('zoomed')

        # Pygame Mixerの初期化
        pygame.mixer.init()
        self.shoot_sound = pygame.mixer.Sound("bgm/8bitショット3.mp3")
        self.shoot_sound.set_volume(0.3)
        self.heal_sound = pygame.mixer.Sound("bgm/8bit獲得6.mp3")
        self.heal_sound.set_volume(0.3)
        self.enemy_hit_sound = pygame.mixer.Sound("bgm/8bit消滅6.mp3")
        self.enemy_hit_sound.set_volume(0.3)
        self.decide_sound = pygame.mixer.Sound("bgm/決定ボタンを押す2.mp3")
        self.decide_sound.set_volume(3.0)
        self.stage_clear_sound = pygame.mixer.Sound("bgm/戦闘機上空通過1.mp3")
        self.stage_clear_sound.set_volume(0.8)
        self.rumble_sound = pygame.mixer.Sound("bgm/地響き.mp3")
        self.rumble_sound.set_volume(1.0)
        self.explosion_sound = pygame.mixer.Sound("bgm/爆発4.mp3")
        self.explosion_sound.set_volume(0.9)
        self.victory_sound = pygame.mixer.Sound("bgm/victory.wav")
        self.victory_sound.set_volume(1.0)

        # BGMのロード
        self.title_bgm_path = "bgm/タイトル.mp3"
        self.game_bgm_path = "bgm/loop.mp3"
        self.boss_bgm_path = "bgm/bos.mp3"
        self.game_over_bgm_path = "bgm/mario5.mp3"
        self.current_bgm_path = None

        self.canvas = tk.Canvas(root, width=GAME_WIDTH, height=GAME_HEIGHT, bg="black")
        self.canvas.pack(expand=True)

        # UI用画像をロード
        self.player_image = tk.PhotoImage(file="img/F2.png")

        # ゲーム状態
        self.game_state = "START"
        self.old_game_state = None
        self.current_stage = 0

        # タイマー
        self.stage_clear_timer = 0
        self.boss_intro_timer = 0

        # 画面揺れ用
        self.shake_offset = (0, 0)

        # UI要素
        self.start_text_id = None # 初期化
        self.stage_text_id = self.canvas.create_text(
            GAME_WIDTH - 70, 30, text="",
            fill="white", font=UI_FONT, anchor="e"
        )
        self.pause_text_id = None
        self.end_text_id = None
        self.replay_button = None
        self.title_button = None
        self.help_button = None
        self.back_button = None
        self.help_text_id = None

        # ゲームオブジェクト
        self.player = None
        self.boss = None
        self.enemies = []
        self.player_bullets = []
        self.enemy_bullets = []
        self.heal_items = []

        # 敵の移動関連
        self.enemy_direction = 1
        self.enemy_needs_drop = False
        self.enemy_speed = 0
        self.enemy_shoot_chance = 0.0

        # ステートマシン
        self.state_updaters = {
            "PLAYING": self.update_playing_state,
            "STAGE_CLEAR": self.update_stage_clear_state,
            "BOSS_INTRO": self.update_boss_intro_state,
            "BOSS_FIGHT": self.update_boss_fight_state,
        }

        # キーバインド
        self.root.bind("<Return>", self.start_game)
        self.root.bind("<Escape>", self.toggle_pause)

        self._reset_to_title() # 初期画面表示
        self.game_loop()

    def start_game(self, event=None):
        if self.game_state == "START":
            self.decide_sound.play()
            self.clear_ui_elements()
            self.game_state = "PLAYING"
            self.current_stage = 1
            self.player = Player(self.canvas, self.player_image)
            self.setup_stage()
            self.bind_game_keys()

    def setup_stage(self):
        self.clear_game_objects()

        if not self.player:
            self.player = Player(self.canvas, self.player_image)
        
        self.player.x = GAME_WIDTH / 2
        self.player.y = PLAYER_Y_POS
        self.player.update_coords()

        self.canvas.itemconfig(self.stage_text_id, text=f"STAGE {self.current_stage}")

        config = ENEMY_CONFIG[self.current_stage]
        self.enemy_speed = config["speed"]
        self.enemy_shoot_chance = config["shoot_chance"]

        for r in range(config["rows"]):
            for c in range(config["cols"]):
                x = ENEMY_GRID_START_X + c * ENEMY_GRID_SPACING_X
                y = ENEMY_GRID_START_Y + r * ENEMY_GRID_SPACING_Y
                self.enemies.append(Enemy(self.canvas, x, y, config["hp"]))

        self.game_state = "PLAYING"

    # --- キー操作 ---
    def bind_game_keys(self):
        self.root.bind("<KeyPress-Left>", self.press_left)
        self.root.bind("<KeyRelease-Left>", self.release_left)
        self.root.bind("<KeyPress-Right>", self.press_right)
        self.root.bind("<KeyRelease-Right>", self.release_right)
        self.root.bind("<space>", self.shoot)

    def unbind_game_keys(self):
        self.root.unbind("<KeyPress-Left>")
        self.root.unbind("<KeyRelease-Left>")
        self.root.unbind("<KeyPress-Right>")
        self.root.unbind("<KeyRelease-Right>")
        self.root.unbind("<space>")

    def press_left(self, event):
        if self.player: self.player.moving_left = True
    def release_left(self, event):
        if self.player: self.player.moving_left = False
    def press_right(self, event):
        if self.player: self.player.moving_right = True
    def release_right(self, event):
        if self.player: self.player.moving_right = False

    def shoot(self, event):
        if self.player and len(self.player_bullets) < PLAYER_MAX_BULLETS:
            self.player.shoot(self.player_bullets)
            self.shoot_sound.play()
            self.shoot_sound.play()

    def toggle_pause(self, event=None):
        pausable_states = ["PLAYING", "BOSS_FIGHT", "STAGE_CLEAR", "BOSS_INTRO"]
        if self.game_state in pausable_states:
            self.decide_sound.play()
            self.old_game_state = self.game_state
            self.game_state = "PAUSED"
            self.pause_text_id = self.canvas.create_text(
                GAME_WIDTH / 2, GAME_HEIGHT / 2, text="PAUSED", fill="cyan", font=TITLE_FONT
            )
            self.unbind_game_keys()
            pygame.mixer.music.pause() # BGMを一時停止
        elif self.game_state == "PAUSED":
            self.decide_sound.play()
            self.game_state = self.old_game_state
            self.canvas.delete(self.pause_text_id)
            self.pause_text_id = None
            self.bind_game_keys()
            pygame.mixer.music.unpause() # BGMを再開

    def update_bgm(self):
        """ゲームの状態に基づいてBGMを管理する"""
        target_bgm = None
        if self.game_state == "START" or self.game_state == "HELP":
            target_bgm = self.title_bgm_path
        elif self.game_state in ["PLAYING"]:
            target_bgm = self.game_bgm_path
        elif self.game_state == "BOSS_FIGHT":
            target_bgm = self.boss_bgm_path
        
        if target_bgm and self.current_bgm_path != target_bgm:
            self.current_bgm_path = target_bgm
            pygame.mixer.music.load(target_bgm)
            pygame.mixer.music.play(-1) # ループ再生
        elif not target_bgm and self.current_bgm_path:
            pygame.mixer.music.stop()
            self.current_bgm_path = None

    # --- メインゲームループ ---
    def game_loop(self):
        self.update_bgm() # BGMの更新
        update_function = self.state_updaters.get(self.game_state)
        if update_function:
            update_function()
        self.root.after(GAME_LOOP_DELAY, self.game_loop)

    # --- 各ステートの更新処理 ---
    def update_playing_state(self):
        if not self.player: return
        self.player.update_movement()
        self.update_bullets_and_items()
        self.update_enemies()
        self.check_collisions()
        self.try_spawn_heal_item()

        if self.game_state != "PLAYING": return

        if not self.enemies:
            self.stage_clear_sound.play() # ステージクリア音を再生
            next_stage = self.current_stage + 1
            self.game_state = "STAGE_CLEAR"
            self.stage_clear_timer = STAGE_CLEAR_DURATION
            if next_stage in ENEMY_CONFIG:
                self.current_stage = next_stage
            else:
                self.current_stage = "BOSS"
            
    def update_stage_clear_state(self):
        self.stage_clear_timer -= 1
        if self.player:
            self.player.y -= 10
            self.player.update_coords()
        if self.stage_clear_timer <= 0:
            if self.current_stage in ENEMY_CONFIG:
                self.setup_stage()
            else:
                # BGMを停止し、地響きを再生
                pygame.mixer.music.stop()
                self.current_bgm_path = None
                self.rumble_sound.play()

                self.game_state = "BOSS_INTRO"
                self.boss_intro_timer = BOSS_INTRO_DURATION
                if self.player:
                    self.player.y = PLAYER_Y_POS
                    self.player.update_coords()
                self.canvas.itemconfig(self.stage_text_id, text="WARNING!")
                
    def update_boss_intro_state(self):
        self.boss_intro_timer -= 1
        
        # 新しい揺れ位置を計算
        shake_x = random.randint(-BOSS_INTRO_SHAKE, BOSS_INTRO_SHAKE)
        shake_y = random.randint(-BOSS_INTRO_SHAKE, BOSS_INTRO_SHAKE)
        
        # 前フレームからの移動量を計算
        dx = shake_x - self.shake_offset[0]
        dy = shake_y - self.shake_offset[1]
        
        # 全てのオブジェクトを移動
        for item_id in self.canvas.find_all():
            self.canvas.move(item_id, dx, dy)
            
        # 現在の揺れオフセットを保存
        self.shake_offset = (shake_x, shake_y)

        if self.boss_intro_timer <= 0:
            # 揺れをリセット
            dx = -self.shake_offset[0]
            dy = -self.shake_offset[1]
            for item_id in self.canvas.find_all():
                self.canvas.move(item_id, dx, dy)
            self.shake_offset = (0, 0)
            
            # 爆発音を再生
            self.explosion_sound.play()

            # ステート変更
            self.game_state = "BOSS_FIGHT"
            self.canvas.itemconfig(self.stage_text_id, text="BOSS")
            self.boss = Boss(self.canvas)
            
    def update_boss_fight_state(self):
        if not self.player: return
        self.player.update_movement()
        self.update_bullets_and_items()
        self.update_enemies()
        if self.boss:
            self.boss.update(self.enemy_bullets, self.enemies)
        self.check_collisions()
        self.try_spawn_heal_item()
            
    def update_bullets_and_items(self):
        self.player_bullets = [b for b in self.player_bullets if not b.move()]
        self.enemy_bullets = [b for b in self.enemy_bullets if not b.move()]
        self.heal_items = [item for item in self.heal_items if not item.move()]

    def try_spawn_heal_item(self):
        # 通常の回復アイテム
        if random.random() < HEAL_ITEM_SPAWN_CHANCE:
            spawn_x = random.randint(30, GAME_WIDTH - 30)
            self.heal_items.append(HealItem(self.canvas, spawn_x, 0))

        # 全回復アイテム (ステージ2以降)
        eligible_for_full_heal = (isinstance(self.current_stage, int) and self.current_stage >= 2) or self.current_stage == "BOSS"
        if eligible_for_full_heal and random.random() < FULL_HEAL_ITEM_SPAWN_CHANCE:
            spawn_x = random.randint(30, GAME_WIDTH - 30)
            self.heal_items.append(HealItem(self.canvas, spawn_x, 0, item_type="FULL", color=FULL_HEAL_ITEM_COLOR))

    def update_enemies(self):
        if not self.enemies: return

        self.enemy_needs_drop = False
        for enemy in self.enemies:
            is_at_wall = (enemy.x > GAME_WIDTH - ENEMY_WALL_MARGIN and self.enemy_direction > 0) or \
                         (enemy.x < ENEMY_WALL_MARGIN and self.enemy_direction < 0)
            if is_at_wall:
                self.enemy_direction *= -1
                if self.game_state == "PLAYING":
                    self.enemy_needs_drop = True
                break
        
        dx = self.enemy_speed * self.enemy_direction
        dy = ENEMY_DROP_SPEED if self.game_state == "PLAYING" and self.enemy_needs_drop else 0
        
        for enemy in self.enemies[:]:
            enemy.move(dx, dy)
            if (self.game_state == "PLAYING" and self.player and enemy.y > (self.player.y - self.player.height / 2)) or \
               (self.game_state == "BOSS_FIGHT" and enemy.y > GAME_HEIGHT):
                if self.game_state == "BOSS_FIGHT":
                    enemy.delete(); self.enemies.remove(enemy)
                else:
                    self.end_game(win=False); return
            
            if random.random() < self.enemy_shoot_chance:
                enemy.shoot(self.enemy_bullets)

    # --- 当たり判定 ---
    def check_collisions(self):
        if not self.player: return
        self._check_bullet_vs_bullet_collisions() # 先に弾同士の衝突を処理
        self._check_player_bullet_collisions()
        if self.game_state in ["GAME_OVER", "WIN"]: return
        self._check_enemy_bullet_collisions()
        if self.game_state in ["GAME_OVER", "WIN"]: return
        self._check_item_collisions()

    def _check_bullet_vs_bullet_collisions(self):
        player_bullets_to_remove = set()
        enemy_bullets_to_remove = set()

        for p_bullet in self.player_bullets:
            p_bbox = p_bullet.get_bbox()
            if not p_bbox: continue
            for e_bullet in self.enemy_bullets:
                e_bbox = e_bullet.get_bbox()
                if not e_bbox: continue
                
                if self.is_colliding(p_bbox, e_bbox):
                    player_bullets_to_remove.add(p_bullet)
                    enemy_bullets_to_remove.add(e_bullet)

        # 衝突した弾を削除
        for bullet in player_bullets_to_remove:
            bullet.delete()
        for bullet in enemy_bullets_to_remove:
            bullet.delete()

        # リストから削除
        self.player_bullets = [b for b in self.player_bullets if b not in player_bullets_to_remove]
        self.enemy_bullets = [b for b in self.enemy_bullets if b not in enemy_bullets_to_remove]


    def _check_player_bullet_collisions(self):
        for bullet in self.player_bullets[:]:
            bullet_bbox = bullet.get_bbox()
            if not bullet_bbox: continue

            # vs ボス
            if self.boss:
                boss_bbox = self.boss.get_bbox()
                if boss_bbox and self.is_colliding(bullet_bbox, boss_bbox):
                    if self.boss.get_hit():
                        self.end_game(win=True)
                        return
                    bullet.delete(); self.player_bullets.remove(bullet); break
            
            if bullet not in self.player_bullets: continue

            # vs 雑魚敵
            for enemy in self.enemies[:]:
                enemy_bbox = enemy.get_bbox()
                if enemy_bbox and self.is_colliding(bullet_bbox, enemy_bbox):
                    if enemy.get_hit():
                        self.enemies.remove(enemy)
                        self.enemy_hit_sound.play() # 敵がヒットしたら音を再生
                    bullet.delete(); self.player_bullets.remove(bullet); break

    def _check_enemy_bullet_collisions(self):
        player_bbox = self.player.get_bbox()
        if not player_bbox: return

        for bullet in self.enemy_bullets[:]:
            bullet_bbox = bullet.get_bbox()
            if bullet_bbox and self.is_colliding(bullet_bbox, player_bbox):
                bullet.delete(); self.enemy_bullets.remove(bullet)
                if self.player.get_hit():
                    self.end_game(win=False)
                    return
    
    def _check_item_collisions(self):
        player_bbox = self.player.get_bbox()
        if not player_bbox: return
        
        for item in self.heal_items[:]:
            item_bbox = item.get_bbox()
            if item_bbox and self.is_colliding(player_bbox, item_bbox):
                healed = False
                if item.item_type == "FULL":
                    healed = self.player.full_heal()
                else:
                    healed = self.player.heal()
                
                if healed:
                    self.heal_sound.play()
                item.delete(); self.heal_items.remove(item)

    def is_colliding(self, bbox1, bbox2):
        return bbox1[0] < bbox2[2] and bbox1[2] > bbox2[0] and \
               bbox1[1] < bbox2[3] and bbox1[3] > bbox2[1]

    # --- ゲーム終了・リスタート処理 ---
    def end_game(self, win):
        if self.game_state in ["GAME_OVER", "WIN"]: return
        
        pygame.mixer.music.stop()
        self.current_bgm_path = None
        
        self.unbind_game_keys()
        self.clear_game_objects()

        if win:
            self.game_state = "WIN"
            text = "YOU WIN!"
            color = "cyan"
            self.victory_sound.play()
        else:
            self.game_state = "GAME_OVER"
            text = "GAME OVER"
            color = "red"
            pygame.mixer.music.load(self.game_over_bgm_path)
            pygame.mixer.music.play()
        
        self.end_text_id = self.canvas.create_text(
            GAME_WIDTH / 2, GAME_HEIGHT / 2 - 50, text=text, fill=color, font=TITLE_FONT
        )
        self.create_end_buttons()
        
    def create_end_buttons(self):
        self.title_button = tk.Button(self.root, text="タイトルへ", font=UI_FONT, bg="gray", fg="white", command=self.return_to_title)
        self.title_button.place(relx=0.5, y=GAME_HEIGHT/2 + 40, anchor="center", width=120, height=50)

    def clear_game_objects(self):
        """プレイヤー、敵、弾、アイテムなど、ゲーム中のオブジェクトをすべて削除"""
        if self.player: self.player.delete(); self.player = None
        if self.boss: self.boss.delete(); self.boss = None
        for entity_list in [self.enemies, self.player_bullets, self.enemy_bullets, self.heal_items]:
            for item in entity_list: item.delete()
            entity_list.clear()

    def clear_ui_elements(self):
        """画面上のテキストやボタンをすべて削除"""
        for text_id in [self.end_text_id, self.pause_text_id, self.start_text_id, self.help_text_id]:
            if text_id: self.canvas.delete(text_id)
        self.end_text_id, self.pause_text_id, self.start_text_id, self.help_text_id = None, None, None, None

        if self.replay_button: self.replay_button.destroy(); self.replay_button = None
        if self.title_button: self.title_button.destroy(); self.title_button = None
        if self.help_button: self.help_button.destroy(); self.help_button = None
        if self.back_button: self.back_button.destroy(); self.back_button = None
        
        self.canvas.itemconfig(self.stage_text_id, text="")

    def restart_game(self):
        self.game_state = "START"
        self.start_game()
        
    def return_to_title(self):
        self.decide_sound.play()
        self._reset_to_title()

    def show_help(self):
        if self.game_state != "START": return
        self.game_state = "HELP"
        self.decide_sound.play()
        self.clear_ui_elements() # Clear "PUSH ENTER" text and help button

        # Create help display
        help_text = """
操作方法

左右の矢印キー: 移動
スペースキー: ショット
ESCキー: 一時停止
"""
        self.help_text_id = self.canvas.create_text(
            GAME_WIDTH / 2, GAME_HEIGHT / 2 - 50,
            text=help_text, fill="white", font=UI_FONT, justify="center"
        )

        # Create back button
        self.back_button = tk.Button(self.root, text="戻る", font=UI_FONT, bg="gray", fg="white", command=self.hide_help)
        self.back_button.place(relx=0.5, y=GAME_HEIGHT/2 + 100, anchor="center", width=120, height=50)

    def hide_help(self):
        if self.game_state != "HELP": return
        self.decide_sound.play()
        # No need to clear, _reset_to_title will do it.
        self._reset_to_title()

    def _reset_to_title(self):
        """全てをクリアし、タイトル画面の状態に戻す"""
        pygame.mixer.stop() # すべてのサウンドエフェクトを停止
        if self.current_bgm_path:
            pygame.mixer.music.stop()
            self.current_bgm_path = None

        self.game_state = "START"
        self.current_stage = 0
        self.unbind_game_keys()
        self.clear_game_objects()
        self.clear_ui_elements()
        self.start_text_id = self.canvas.create_text(
            GAME_WIDTH / 2, GAME_HEIGHT / 2,
            text="PUSH ENTER", fill="yellow", font=TITLE_FONT
        )
        self.help_button = tk.Button(self.root, text="ヘルプ", font=UI_FONT, bg="gray", fg="white", command=self.show_help)
        self.help_button.place(relx=0.5, y=GAME_HEIGHT/2 + 100, anchor="center", width=120, height=50)
# --- メイン処理 ---
if __name__ == "__main__":
    root = tk.Tk()
    game = Game(root)
    root.mainloop()