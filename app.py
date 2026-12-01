import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageDraw
import random

st.set_page_config(
    page_title="Клинок Рассвета — Пиксельная RPG",
    page_icon="⚔️",
    layout="wide"
)

# --- СТИЛИ ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

html, body, [class*="css"] {
    font-family: 'Press Start 2P', monospace !important;
    background-color: #11131d;
    color: #f4f4f4;
}

.stApp {
    background-color: #11131d;
}

.main .block-container {
    max-width: 1020px;
    padding-top: 1.2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #ffcd75 !important;
    text-shadow: 2px 2px #000000;
    line-height: 1.5 !important;
}

p, div, span, label {
    font-size: 12px !important;
    line-height: 1.75 !important;
}

.stButton > button {
    font-family: 'Press Start 2P', monospace !important;
    font-size: 11px !important;
    background-color: #2b4494 !important;
    color: #ffffff !important;
    border: 2px solid #ffffff !important;
    border-radius: 0px !important;
    box-shadow: 3px 3px 0px #000000 !important;
    padding: 10px 14px !important;
    width: 100%;
}

.stButton > button:hover {
    background-color: #41a6f6 !important;
}

.panel-box {
    background-color: #1d2542;
    border: 3px solid #ffffff;
    padding: 14px 16px;
    box-shadow: 5px 5px 0px #000000;
    margin-bottom: 14px;
}

.stat-card {
    background-color: #242e4d;
    border: 2px solid #8fa4c7;
    padding: 8px;
    text-align: center;
    margin-bottom: 10px;
}

.gift-panel {
    background-color: #4a1e4a;
    border: 3px solid #ffcd75;
    padding: 18px;
    box-shadow: 5px 5px 0px #000000;
    text-align: center;
}

.hint-text {
    color: #a7f070;
    font-size: 11px !important;
}
</style>
""", unsafe_allow_html=True)

# --- ПАЛИТРА И РАЗРЕШЕНИЕ (96x60 ПИКСЕЛЕЙ НА ЛОКАЦИЮ) ---
PALETTE = {
    '.': (17, 19, 29),
    'g': (45, 145, 78),     # Трава
    'G': (76, 190, 104),    # Светлая трава / блик
    'd': (28, 92, 58),      # Тёмная трава / тень
    't': (138, 82, 54),     # Ствол / дерево
    'T': (96, 54, 42),      # Тёмное дерево / земля
    'p': (212, 178, 126),   # Песчаная тропа
    'P': (174, 138, 92),    # Кромка тропы
    'w': (36, 112, 172),    # Вода
    'W': (92, 186, 235),    # Блики воды
    'b': (158, 104, 58),    # Доски моста
    'B': (112, 66, 36),     # Тёмные доски
    's': (76, 86, 114),     # Каменный пол
    'S': (122, 136, 172),   # Светлый камень
    'k': (34, 38, 56),      # Стены / обрыв
    'o': (239, 125, 87),    # Огонь
    'O': (255, 178, 92),    # Яркий огонь
    'y': (255, 205, 117),   # Золото
    'r': (196, 54, 72),     # Красный / клетка / страж
    'm': (132, 56, 152),    # Портал
    'M': (188, 104, 214),   # Свет портала
    'c': (244, 244, 244),   # Белый / блики
    'B2': (65, 166, 246),   # Плащ / одежда
}

W_GRID = 96
H_GRID = 60
PIXEL_PX = 8  # Итоговый размер изображения 768x480

# --- КОЛЛИЗИИ (СЕТКА ПРОХОДИМОСТИ 96x60) ---
def build_collision_map(loc: str) -> list[list[bool]]:
    walkable = [[True for _ in range(W_GRID)] for _ in range(H_GRID)]

    # Внешние границы
    for y in range(H_GRID):
        for x in range(W_GRID):
            if x < 3 or x >= W_GRID - 6 or y < 4 or y >= H_GRID - 6:
                walkable[y][x] = False

    if loc == "forest":
        # Стволы деревьев — непроходимы
        tree_tops = [
            (4, 2), (18, 2), (32, 2), (46, 2), (60, 2), (74, 2),
            (6, 44), (20, 44), (34, 44), (48, 44), (62, 44), (76, 44)
        ]
        for tx, ty in tree_tops:
            for dy in range(5, 9):
                for dx in range(3, 7):
                    xx, yy = tx + dx, ty + dy
                    if 0 <= xx < W_GRID and 0 <= yy < H_GRID:
                        walkable[yy][xx] = False

        # Разрешаем проход у правого портала (y от 25 до 33)
        for y in range(25, 34):
            for x in range(W_GRID - 8, W_GRID - 2):
                walkable[y][x] = True

    elif loc == "bridge":
        # Вода (x от 38 до 57) непроходима, кроме моста (y от 25 до 32)
        for y in range(H_GRID):
            for x in range(38, 58):
                if not (25 <= y <= 32):
                    walkable[y][x] = False

        for y in range(25, 34):
            for x in range(W_GRID - 8, W_GRID - 2):
                walkable[y][x] = True

    elif loc == "citadel":
        # Стены по периметру и клетка справа (x 74..86, y 14..25)
        for y in range(14, 26):
            for x in range(74, 87):
                walkable[y][x] = False

    return walkable

# --- ОТРИСОВКА ЛОКАЦИЙ С ЦИКЛИЧНОЙ АНИМАЦИЕЙ ---
def render_scene(loc: str, px: int, py: int, state: dict, tick: int) -> Image.Image:
    grid = [['g' for _ in range(W_GRID)] for _ in range(H_GRID)]
    phase = tick % 4

    if loc == "forest":
        for y in range(H_GRID):
            for x in range(W_GRID):
                sway = 1 if (phase in (1, 3) and (x + y) % 5 == 0) else 0
                if ((x + sway) * 7 + y * 13) % 13 == 0:
                    grid[y][x] = 'G'
                elif (x * 5 + y * 11) % 17 == 0:
                    grid[y][x] = 'd'

        # Тропинка с кромкой
        for x in range(4, W_GRID - 4):
            for dy in range(-3, 4):
                yy = 29 + dy
                if 0 <= yy < H_GRID:
                    if abs(dy) == 3:
                        grid[yy][x] = 'P'
                    else:
                        grid[yy][x] = 'p' if (x + dy) % 6 != 0 else 'P'

        # Деревья с лёгким покачиванием кроны
        tree_tops = [
            (4, 2), (18, 2), (32, 2), (46, 2), (60, 2), (74, 2),
            (6, 44), (20, 44), (34, 44), (48, 44), (62, 44), (76, 44)
        ]
        for idx, (tx, ty) in enumerate(tree_tops):
            shift = 1 if ((tick + idx) % 4 == 0) else (-1 if (tick + idx) % 4 == 2 else 0)
            for dy in range(9):
                for dx in range(10):
                    xx = tx + dx + (shift if dy < 5 else 0)
                    yy = ty + dy
                    if 0 <= xx < W_GRID and 0 <= yy < H_GRID:
                        if dy < 5:
                            if (dx - 4.5) ** 2 + (dy - 2.2) ** 2 <= 16:
                                grid[yy][xx] = 'G' if (dx + dy + tick) % 3 == 0 else ('d' if dy > 3 else 'g')
                        else:
                            if 3 <= dx <= 6:
                                grid[yy][xx] = 'T' if dx == 6 else 't'

        # Портал справа
        for y in range(25, 34):
            for x in range(W_GRID - 6, W_GRID - 3):
                grid[y][x] = 'M' if (y + tick) % 2 == 0 else 'm'

    elif loc == "bridge":
        for y in range(H_GRID):
            for x in range(W_GRID):
                if (x + y * 3) % 11 == 0:
                    grid[y][x] = 'G'
                elif (x * 3 + y) % 15 == 0:
                    grid[y][x] = 'd'

        # Река с анимированными бликами
        for y in range(H_GRID):
            for x in range(38, 58):
                wave_pos = (y * 3 + tick * 2 + x) % 8
                grid[y][x] = 'W' if wave_pos == 0 else ('c' if wave_pos == 1 and x % 3 == 0 else 'w')

        # Тропинки к мосту и от моста
        for x in range(4, 38):
            for dy in range(-3, 4):
                yy = 29 + dy
                grid[yy][x] = 'P' if abs(dy) == 3 else 'p'
        for x in range(58, W_GRID - 4):
            for dy in range(-3, 4):
                yy = 29 + dy
                grid[yy][x] = 'P' if abs(dy) == 3 else 'p'

        # Деревянный мост
        for y in range(25, 34):
            for x in range(37, 59):
                if y in (25, 33):
                    grid[y][x] = 'B'
                else:
                    grid[y][x] = 'B' if x % 3 == 0 else 'b'

        # Портал в цитадель справа
        for y in range(25, 34):
            for x in range(W_GRID - 6, W_GRID - 3):
                grid[y][x] = 'M' if (y + tick) % 2 == 0 else 'm'

    elif loc == "citadel":
        for y in range(H_GRID):
            for x in range(W_GRID):
                if y < 4 or y >= H_GRID - 5 or x < 3 or x >= W_GRID - 4:
                    grid[y][x] = 'k'
                elif y < 7 or x < 6 or x >= W_GRID - 7:
                    grid[y][x] = 'S'
                else:
                    grid[y][x] = 's' if (x + y) % 2 == 0 else 'S'

        # Красная дорожка
        for x in range(6, 74):
            for dy in range(-2, 3):
                yy = 30 + dy
                grid[yy][x] = 'r' if abs(dy) < 2 else 'T'

        # Мерцающие факелы на стенах
        for idx, fx in enumerate([14, 30, 46, 62]):
            flicker = (tick + idx) % 2
            grid[4][fx] = 'O' if flicker == 0 else 'o'
            grid[5][fx] = 'y' if flicker == 0 else 'O'

        # Клетка с другом справа
        for y in range(14, 26):
            for x in range(74, 87):
                if y in (14, 25) or x in (74, 86):
                    grid[y][x] = 'y'
                elif x % 2 == 0:
                    grid[y][x] = 'c'

    img = Image.new("RGB", (W_GRID * PIXEL_PX, H_GRID * PIXEL_PX))
    draw = ImageDraw.Draw(img)

    for y in range(H_GRID):
        for x in range(W_GRID):
            col = PALETTE.get(grid[y][x], (20, 20, 30))
            rx = x * PIXEL_PX
            ry = y * PIXEL_PX
            draw.rectangle([rx, ry, rx + PIXEL_PX, ry + PIXEL_PX], fill=col)

    def draw_block_sprite(sprite: list[str], gx: int, gy: int, bob: int = 0):
        for dy, row in enumerate(sprite):
            for dx, ch in enumerate(row):
                if ch != '.':
                    color = PALETTE.get(ch, (255, 255, 255))
                    px0 = (gx + dx) * PIXEL_PX
                    py0 = (gy + dy + bob) * PIXEL_PX
                    draw.rectangle([px0, py0, px0 + PIXEL_PX, py0 + PIXEL_PX], fill=color)

    # Сундук (8x6)
    chest_sprite = [
        ".yyyyyy.",
        "yTyyyyTy",
        "yTtyytTy",
        "yyyyyyyy",
        "yTTTTTTTT",
        ".yyyyyy."
    ]
    # Гоблин (8x8)
    goblin_sprite = [
        "..gggg..",
        ".grrrrg.",
        ".gggggg.",
        "..gwwg..",
        "ttggggtt",
        ".B2B2B2.",
        "..t..t..",
        "..T..T.."
    ]
    # Голем (10x10)
    golem_sprite = [
        "..SSSSSS..",
        ".SSSSSSSS.",
        ".SSoSSoSS.",
        ".SSSSSSSS.",
        "kSSSSSSSSk",
        "kSSSySSSsk",
        ".SSSSSSSS.",
        "..kSSSSk..",
        "..k..k..",
        "..T..T.."
    ]
    # Тёмный Страж (10x10)
    boss_sprite = [
        "...yyyy...",
        "..rrrrrr..",
        ".rryyyryr.",
        ".rrrrrrrr.",
        "rrkkkkkkrr",
        "rrkrrrrkrr",
        ".rkkkkkkr.",
        "..r....r..",
        "..k....k..",
        "..T....T.."
    ]
    # Друг (8x8)
    friend_sprite = [
        "..cccc..",
        ".cccccc.",
        ".cgyygc.",
        "..cccc..",
        ".B2B2B2B.",
        ".B2B2B2B.",
        "..t..t..",
        "..T..T.."
    ]
    # Герой (8x8) с цикличным шагом/дыханием
    leg_offset = 1 if (phase in (1, 3)) else 0
    hero_sprite = [
        "..yyyy..",
        ".yccccy.",
        ".cccccc.",
        "..cwwc..",
        ".rB2B2Br",
        ".rB2B2Br",
        f".{'t' if leg_offset == 0 else '.'}....{'t' if leg_offset == 1 else '.'}.",
        f".{'T' if leg_offset == 1 else '.'}....{'T' if leg_offset == 0 else '.'}."
    ]

    if loc == "forest":
        if not state["chest_opened"]:
            draw_block_sprite(chest_sprite, 24, 20, bob=0)
        if not state["goblin_defeated"]:
            draw_block_sprite(goblin_sprite, 62, 26, bob=1 if phase % 2 == 0 else 0)

    elif loc == "bridge":
        if not state["riddle_solved"]:
            draw_block_sprite(golem_sprite, 43, 21, bob=1 if phase in (0, 2) else 0)

    elif loc == "citadel":
        draw_block_sprite(friend_sprite, 77, 17, bob=1 if phase == 0 else 0)
        if not state["boss_defeated"]:
            draw_block_sprite(boss_sprite, 60, 25, bob=1 if phase % 2 == 1 else 0)

    draw_block_sprite(hero_sprite, px, py, bob=0)
    return img

# --- СОСТОЯНИЕ ИГРЫ ---
def init_game():
    st.session_state.loc = "forest"
    st.session_state.px = 8
    st.session_state.py = 26
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.atk = 16
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.chest_opened = False
    st.session_state.goblin_defeated = False
    st.session_state.riddle_solved = False
    st.session_state.boss_defeated = False
    st.session_state.mode = "explore"
    st.session_state.tick = 0
    st.session_state.msg = "Управляй стрелками (↑ ↓ ← →), нажимай E / Space для действия. Подойди к сундуку или гоблину и нажми действие."
    st.session_state.enemy = None
    st.session_state.combat_log = []
    st.session_state.last_key_seq = 0

if "loc" not in st.session_state:
    init_game()

def dist(x1: int, y1: int, x2: int, y2: int) -> float:
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5

def move_player(dx: int, dy: int):
    st.session_state.tick += 1
    if st.session_state.mode != "explore":
        return

    walkable = build_collision_map(st.session_state.loc)
    step = 3
    cur_x, cur_y = st.session_state.px, st.session_state.py

    # Проверяем шаги по 1 клетке для аккуратной коллизии
    steps_n = abs(dx) if dx != 0 else abs(dy)
    sx = 1 if dx > 0 else (-1 if dx < 0 else 0)
    sy = 1 if dy > 0 else (-1 if dy < 0 else 0)

    for _ in range(steps_n):
        tx = cur_x + sx
        ty = cur_y + sy
        # Проверяем область спрайта героя (примерно 6x6 нижняя часть)
        blocked = False
        for oy in range(2, 8):
            for ox in range(1, 7):
                gx, gy = tx + ox, ty + oy
                if not (0 <= gx < W_GRID and 0 <= gy < H_GRID) or not walkable[gy][gx]:
                    blocked = True
                    break
            if blocked:
                break
        if blocked:
            st.session_state.msg = "Путь преграждён! Обойди препятствие."
            break
        cur_x, cur_y = tx, ty

    st.session_state.px = cur_x
    st.session_state.py = cur_y

    # Переходы через правый край
    if st.session_state.loc == "forest" and cur_x >= W_GRID - 12 and 23 <= cur_y <= 32:
        if not st.session_state.goblin_defeated:
            st.session_state.msg = "Гоблин-стражник преграждает путь! Победи его справа на тропе."
            st.session_state.px = cur_x - 4
        else:
            st.session_state.loc = "bridge"
            st.session_state.px = 6
            st.session_state.py = 26
            st.session_state.msg = "Ты вышел к Реке Забвения. В центре моста ждёт Рунический Голем."

    elif st.session_state.loc == "bridge" and cur_x >= W_GRID - 12 and 23 <= cur_y <= 32:
        if not st.session_state.riddle_solved:
            st.session_state.msg = "Голем не пропускает через мост! Подойди к нему и нажми действие."
            st.session_state.px = cur_x - 4
        else:
            st.session_state.loc = "citadel"
            st.session_state.px = 8
            st.session_state.py = 27
            st.session_state.msg = "Ты в Зале Цитадели! Впереди — Тёмный Страж, а в клетке справа — твой друг."

def start_combat(name: str, hp: int, atk: int, tag: str):
    st.session_state.mode = "combat"
    st.session_state.enemy = {"name": name, "hp": hp, "max_hp": hp, "atk": atk, "tag": tag}
    st.session_state.combat_log = [f"Начался бой против: {name}!"]

def interact():
    st.session_state.tick += 1
    loc = st.session_state.loc
    px, py = st.session_state.px, st.session_state.py

    if loc == "forest":
        if not st.session_state.chest_opened and dist(px, py, 24, 20) <= 10:
            st.session_state.chest_opened = True
            st.session_state.inventory.append("Зелье лечения")
            st.session_state.msg = "Сундук открыт! Найдено «Зелье лечения» (+40 HP)."
        elif not st.session_state.goblin_defeated and dist(px, py, 62, 26) <= 11:
            start_combat("Гоблин-стражник", hp=45, atk=10, tag="goblin")
        else:
            st.session_state.msg = "Подойди ближе к сундуку или гоблину и нажми действие (E / Space)."

    elif loc == "bridge":
        if not st.session_state.riddle_solved and dist(px, py, 43, 21) <= 12:
            st.session_state.mode = "riddle"
            st.session_state.msg = "Рунический Голем задаёт загадку..."
        else:
            st.session_state.msg = "Подойди ближе к Голему в центре моста."

    elif loc == "citadel":
        if not st.session_state.boss_defeated and dist(px, py, 60, 25) <= 12:
            start_combat("Тёмный Страж", hp=85, atk=15, tag="boss")
        elif st.session_state.boss_defeated and dist(px, py, 73, 18) <= 14:
            st.session_state.mode = "victory"
        else:
            st.session_state.msg = "Подойди к Тёмному Стражу, чтобы освободить друга!"

# --- ПЕРЕХВАТ КЛАВИАТУРЫ (СТРЕЛКИ + E / SPACE) ---
key_val = st.query_params.get("k", "")
seq_val = int(st.query_params.get("seq", "0") or "0")

if seq_val > st.session_state.last_key_seq and key_val:
    st.session_state.last_key_seq = seq_val
    if key_val == "ArrowUp":
        move_player(0, -3)
    elif key_val == "ArrowDown":
        move_player(0, 3)
    elif key_val == "ArrowLeft":
        move_player(-3, 0)
    elif key_val == "ArrowRight":
        move_player(3, 0)
    elif key_val in ("KeyE", "Space", "e", "E", " "):
        interact()

# --- ШАПКА И СТАТУС ---
st.title("⚔️ КЛИНОК РАССВЕТА")

s1, s2, s3 = st.columns(3)
with s1:
    st.markdown(f"<div class='stat-card'>❤️ HP<br>{st.session_state.hp}/{st.session_state.max_hp}</div>", unsafe_allow_html=True)
with s2:
    st.markdown(f"<div class='stat-card'>⚔️ АТАКА<br>{st.session_state.atk}</div>", unsafe_allow_html=True)
with s3:
    st.markdown(f"<div class='stat-card'>🎒 СУМКА<br>{len(st.session_state.inventory)} шт.</div>", unsafe_allow_html=True)

with st.expander("Инвентарь"):
    for item in st.session_state.inventory:
        st.write(f"• {item}")
    if "Зелье лечения" in st.session_state.inventory and st.session_state.hp < st.session_state.max_hp:
        if st.button("🧪 Выпить зелье (+40 HP)"):
            st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + 40)
            st.session_state.inventory.remove("Зелье лечения")
            st.session_state.msg = "Здоровье восстановлено!"
            st.rerun()

# --- ЭКРАНЫ ---
if st.session_state.hp <= 0 or st.session_state.mode == "gameover":
    st.markdown("<div class='panel-box'><h3>💀 ПОРАЖЕНИЕ</h3>Герой пал в бою, но приключение можно начать заново.</div>", unsafe_allow_html=True)
    if st.button("🔄 Начать заново"):
        init_game()
        st.rerun()

elif st.session_state.mode == "victory":
    st.balloons()
    st.markdown("""
    <div class='gift-panel'>
    <h3>🎉 ДРУГ СПАСЁН!</h3>
    Тёмный Страж повержен, клетка открыта, и твой друг на свободе!<br><br>
    Он улыбается и протягивает тебе подарок за пройденный путь:<br>
    <b>🎁 АМУЛЕТ ВЕЧНОЙ ДРУЖБЫ И КЛИНОК РАССВЕТА</b>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Сыграть ещё раз"):
        init_game()
        st.rerun()

elif st.session_state.mode == "riddle":
    st.image(render_scene("bridge", st.session_state.px, st.session_state.py, st.session_state, st.session_state.tick), use_container_width=True)
    st.markdown("""
    <div class='panel-box'>
    <h3>🔮 ЗАГАДКА ГОЛЕМА</h3>
    «Что становится больше, если его перевернуть вверх ногами?»
    </div>
    """, unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Число 6"):
            st.session_state.riddle_solved = True
            st.session_state.mode = "explore"
            st.session_state.msg = "Верно! Голем расступился — иди в правый портал в Цитадель."
            st.rerun()
    with c2:
        if st.button("Песочные часы"):
            st.session_state.hp -= 25
            st.session_state.riddle_solved = True
            st.session_state.mode = "explore"
            st.session_state.msg = "Неверно! Голем ударил магией (-25 HP), но проход открыт."
            st.rerun()

elif st.session_state.mode == "combat" and st.session_state.enemy:
    en = st.session_state.enemy
    st.image(render_scene(st.session_state.loc, st.session_state.px, st.session_state.py, st.session_state, st.session_state.tick), use_container_width=True)
    st.markdown(f"""
    <div class='panel-box'>
    <h3>⚔️ БОЙ: {en['name']}</h3>
    Враг HP: <b>{max(0, en['hp'])} / {en['max_hp']}</b>
    </div>
    """, unsafe_allow_html=True)

    for line in st.session_state.combat_log[-3:]:
        st.write(f"> {line}")

    b1, b2 = st.columns(2)
    with b1:
        if st.button("🗡️ Атаковать"):
            dmg = random.randint(st.session_state.atk - 3, st.session_state.atk + 4)
            en["hp"] -= dmg
            st.session_state.combat_log.append(f"Ты нанёс {dmg} урона.")
            if en["hp"] <= 0:
                if en["tag"] == "goblin":
                    st.session_state.goblin_defeated = True
                    st.session_state.atk += 8
                    st.session_state.inventory.append("Острый клинок (+8 ATK)")
                    st.session_state.msg = "Гоблин побеждён! Ты получил Острый клинок. Иди в правый портал!"
                elif en["tag"] == "boss":
                    st.session_state.boss_defeated = True
                    st.session_state.msg = "Тёмный Страж повержен! Подойди к клетке справа, чтобы спасти друга!"
                st.session_state.mode = "explore"
                st.session_state.enemy = None
                st.rerun()
            else:
                edmg = random.randint(en["atk"] - 3, en["atk"] + 3)
                st.session_state.hp -= edmg
                st.session_state.combat_log.append(f"{en['name']} нанёс {edmg} урона.")
                st.rerun()

    with b2:
        if st.button("⚡ Рискованный удар"):
            if random.random() < 0.65:
                dmg = int(st.session_state.atk * 1.65)
                en["hp"] -= dmg
                st.session_state.combat_log.append(f"Мощный удар на {dmg} урона!")
            else:
                st.session_state.combat_log.append("Промах!")

            if en["hp"] <= 0:
                if en["tag"] == "goblin":
                    st.session_state.goblin_defeated = True
                    st.session_state.atk += 8
                    st.session_state.inventory.append("Острый клинок (+8 ATK)")
                    st.session_state.msg = "Гоблин побеждён! Ты получил Острый клинок. Иди в правый портал!"
                elif en["tag"] == "boss":
                    st.session_state.boss_defeated = True
                    st.session_state.msg = "Тёмный Страж повержен! Подойди к клетке справа, чтобы спасти друга!"
                st.session_state.mode = "explore"
                st.session_state.enemy = None
                st.rerun()
            else:
                edmg = random.randint(en["atk"] - 2, en["atk"] + 3)
                st.session_state.hp -= edmg
                st.session_state.combat_log.append(f"{en['name']} контратаковал на {edmg}.")
                st.rerun()

else:
    loc_names = {
        "forest": "🌲 Шепчущий лес",
        "bridge": "🌉 Мост Забвения",
        "citadel": "🏰 Зал Цитадели"
    }
    st.subheader(loc_names.get(st.session_state.loc, "Локация"))

    st.image(
        render_scene(
            st.session_state.loc,
            st.session_state.px,
            st.session_state.py,
            st.session_state,
            st.session_state.tick
        ),
        use_container_width=True
    )

    st.markdown(f"""
    <div class='panel-box'>
        {st.session_state.msg}<br><br>
        <span class='hint-text'>Клавиши: ↑ ↓ ← → — движение, E / Space — взаимодействие</span>
    </div>
    """, unsafe_allow_html=True)

    # Кнопка взаимодействия для удобства
    if st.button("✨ Взаимодействовать (E / Space)"):
        interact()
        st.rerun()

    # Слушатель клавиатуры в родительском документе
    components.html("""
    <script>
    (function() {
        const doc = window.parent.document;
        if (window.__questKeyBound) return;
        window.__questKeyBound = true;
        let seq = Date.now() % 100000;

        doc.addEventListener("keydown", function(e) {
            const keys = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "KeyE", "Space", "e", "E", " "];
            if (!keys.includes(e.code) && !keys.includes(e.key)) return;
            const tag = (doc.activeElement && doc.activeElement.tagName) || "";
            if (["INPUT", "TEXTAREA"].includes(tag)) return;

            e.preventDefault();
            seq += 1;
            const codeVal = e.code || e.key;
            const url = new URL(window.parent.location.href);
            url.searchParams.set("k", codeVal);
            url.searchParams.set("seq", String(seq));
            window.parent.history.replaceState({}, "", url.toString());
            window.parent.location.assign(url.toString());
        }, { passive: false });
    })();
    </script>
    """, height=0)
