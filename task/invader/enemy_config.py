
# --- 敵の基本設定 ---
ENEMY_GRID_START_X = 80
ENEMY_GRID_START_Y = 100
ENEMY_GRID_SPACING_X = 60
ENEMY_GRID_SPACING_Y = 50
ENEMY_WALL_MARGIN = 30
ENEMY_DROP_SPEED = 10

# --- ステージごとの設定 ---
ENEMY_CONFIG = {
    1: {"rows": 3, "cols": 8, "speed": 0.5, "shoot_chance": 0.0012, "hp": 1},
    2: {"rows": 4, "cols": 9, "speed": 1.0, "shoot_chance": 0.0015, "hp": 2},
}

# --- ボスの設定 ---
BOSS_Y_POS = 150
BOSS_WIDTH = 100
BOSS_HEIGHT = 60
BOSS_HP = 10
BOSS_SPEED = 2
BOSS_SHOOT_CHANCE = 0.02
BOSS_SPAWN_CHANCE = 0.01
BOSS_SPAWN_Y = 50
BOSS_SPAWN_MARGIN = 50
