import streamlit as st
from PIL import Image, ImageDraw
import random

st.set_page_config(
    page_title="Клинок Рассвета — Пиксельная RPG",
    page_icon="⚔️",
    layout="centered"
)

# --- СТИЛИЗАЦИЯ ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

html, body, [class*="css"] {
    font-family: 'Press Start 2P', monospace !important;
    background-color: #141622;
    color: #f4f4f4;
}

.stApp {
    background-color: #141622;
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
    padding: 10px 12px !important;
    width: 100%;
}

.stButton > button:hover {
    background-color: #41a6f6 !important;
}

.panel-box {
    background-color: #202847;
    border: 3px solid #ffffff;
    padding: 16px;
    box-shadow: 5px 5px 0px #000000;
    margin-bottom: 14px;
}

.stat-card {
    background-color: #28314f;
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
</style>
""", unsafe_allow_html=True)

# --- ПАЛИТРА (48x30 ПИКСЕЛЕЙ НА ЛОКАЦИЮ) ---
PALETTE = {
    '.': (24, 27, 40),      # Тёмный фон / пустота
    'g': (46, 148, 82),     # Трава основная
    'G': (72, 186, 102),    # Светлая трава / блик
    'd': (30, 96, 62),      # Тёмная трава / тень
    't': (143, 86, 59),     # Ствол дерева / земля
    'T': (102, 57, 49),     # Тёмная земля / тропа
    'p': (210, 178, 128),   # Песчаная тропинка
    'w': (41, 120, 178),    # Вода
    'W': (86, 176, 224),    # Блики воды
    'b': (156, 102, 58),    # Доски моста
    'B': (115, 68, 38),     # Тёмные доски моста
    's': (78, 88, 118),     # Каменный пол / стены
    'S': (118, 130, 166),   # Светлый камень
    'k': (38, 42, 62),      # Глубокая тень / обрыв
    'o': (239, 125, 87),    # Огонь / факел
    'y': (255, 205, 117),   # Золото / свет
    'r': (196, 54, 72),     # Красный / клетка / враг
    'm': (118, 52, 132),    # Магия / портал
    'c': (244, 244, 244),   # Белый / кости / блики
}

WIDTH = 48
HEIGHT = 30
TILE = 8  # Каждый логический пиксель рисуем квадратом 8x8 -> итого 384x240

def make_base_map(mode: str) -> list[list[str]]:
    grid = [['g' for _ in range(WIDTH)] for _ in range(HEIGHT)]

    if mode == "forest":
        # Лёгкая фактура травы
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if (x * 7 + y * 13) % 11 == 0:
                    grid[y][x] = 'G'
                elif (x * 3 + y * 17) % 13 == 0:
                    grid[y][x] = 'd'

        # Рамка деревьев по краям (кроме прохода справа к мосту)
        tree_tops = [
            (2, 1), (10, 1), (18, 1), (26, 1), (34, 1), (41, 1),
            (2, 22), (11, 22), (20, 22), (29, 22), (38, 22)
        ]
        for tx, ty in tree_tops:
            for dy in range(5):
                for dx in range(5):
                    xx, yy = tx + dx, ty + dy
                    if 0 <= xx < WIDTH and 0 <= yy < HEIGHT:
                        if dy < 3:
                            grid[yy][xx] = 'G' if (dx + dy) % 2 == 0 else 'g'
                        else:
                            if 1 <= dx <= 3:
                                grid[yy][xx] = 't'

        # Тропинка от старта слева направо к выходу
        for x in range(4, 46):
            for dy in (-1, 0, 1):
                yy = 14 + dy
                if 0 <= yy < HEIGHT:
                    grid[yy][x] = 'p' if dy == 0 else 'T'

        # Проход вправо (портал в следующую локацию)
        for y in range(12, 17):
            grid[y][46] = 'm'
            grid[y][47] = 'm'

    elif mode == "bridge":
        # Берега и широкая река посередине
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if (x + y * 5) % 9 == 0:
                    grid[y][x] = 'G'
                if 18 <= x <= 29:
                    grid[y][x] = 'W' if (y + x // 2) % 4 == 0 else 'w'

        # Тропинка к мосту и от моста
        for x in range(2, 18):
            for dy in (-1, 0, 1):
                grid[14 + dy][x] = 'p' if dy == 0 else 'T'
        for x in range(30, 46):
            for dy in (-1, 0, 1):
                grid[14 + dy][x] = 'p' if dy == 0 else 'T'

        # Деревянный мост через реку
        for x in range(17, 31):
            for y in range(12, 17):
                grid[y][x] = 'B' if y in (12, 16) else 'b'

        # Выход в Цитадель справа
        for y in range(12, 17):
            grid[y][46] = 'm'
            grid[y][47] = 'm'

    elif mode == "citadel":
        # Каменный зал цитадели
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if y < 3 or y >= HEIGHT - 3 or x < 2 or x >= WIDTH - 2:
                    grid[y][x] = 'k'
                elif y < 5 or x < 4 or x >= WIDTH - 4:
                    grid[y][x] = 'S'
                else:
                    grid[y][x] = 's' if (x + y) % 2 == 0 else 'S'

        # Ковёр/дорожка к клетке друга и стражу
        for x in range(4, 44):
            for dy in (-1, 0, 1):
                grid[15 + dy][x] = 'r' if dy == 0 else 'T'

        # Факелы на стенах
        for fx in [8, 20, 32, 40]:
            grid[3][fx] = 'o'
            grid[4][fx] = 'y'

        # Клетка с другом в правом верхнем углу зала
        for y in range(7, 13):
            for x in range(37, 44):
                if y in (7, 12) or x in (37, 43):
                    grid[y][x] = 'y'
                elif x % 2 == 0:
                    grid[y][x] = 'c'

    return grid

# Спрайты (маленькие матрицы, рисуемые поверх карты)
HERO_SPRITE = [
    ".yy.",
    "cccc",
    "rrrr",
    ".yy."
]

GOBLIN_SPRITE = [
    ".gg.",
    "grrg",
    "gggg",
    ".tt."
]

GOLEM_SPRITE = [
    "SSSS",
    "SooS",
    "SSSS",
    "k..k"
]

BOSS_SPRITE = [
    ".yy.",
    "rrrr",
    "rYYr",
    "k..k"
]

CHEST_SPRITE = [
    "yyyy",
    "yTty",
    "yyyy"
]

FRIEND_SPRITE = [
    ".cc.",
    "bbbb",
    "bbbb",
    ".tt."
]

def draw_sprite(draw: ImageDraw.ImageDraw, sprite: list[str], gx: int, gy: int, scale: int):
    for dy, row in enumerate(sprite):
        for dx, ch in enumerate(row):
            if ch != '.':
                color = PALETTE.get(ch, (255, 255, 255))
                px = (gx + dx) * TILE * scale
                py = (gy + dy) * TILE * scale
                draw.rectangle([px, py, px + TILE * scale, py + TILE * scale], fill=color)

def is_walkable(loc: str, x: int, y: int) -> bool:
    if not (1 <= x <= WIDTH - 5 and 2 <= y <= HEIGHT - 5):
        return False
    if loc == "bridge":
        # Нельзя заходить в воду (x от 18 до 29), кроме моста (y от 12 до 15)
        if 18 <= x <= 29 and not (12 <= y <= 15):
            return False
    return True

def render_world(loc: str, px: int, py: int, state: dict, scale: int = 2) -> Image.Image:
    grid = make_base_map(loc)
    img = Image.new("RGB", (WIDTH * TILE * scale, HEIGHT * TILE * scale))
    draw = ImageDraw.Draw(img)

    for y in range(HEIGHT):
        for x in range(WIDTH):
            color = PALETTE.get(grid[y][x], (20, 20, 30))
            rx = x * TILE * scale
            ry = y * TILE * scale
            draw.rectangle([rx, ry, rx + TILE * scale, ry + TILE * scale], fill=color)

    # Интерактивные объекты на локации
    if loc == "forest":
        if not state["chest_opened"]:
            draw_sprite(draw, CHEST_SPRITE, 14, 10, scale)
        if not state["goblin_defeated"]:
            draw_sprite(draw, GOBLIN_SPRITE, 30, 13, scale)

    elif loc == "bridge":
        if not state["riddle_solved"]:
            draw_sprite(draw, GOLEM_SPRITE, 22, 9, scale)

    elif loc == "citadel":
        # Спасённый или пленённый друг в клетке
        draw_sprite(draw, FRIEND_SPRITE, 39, 8, scale)
        if not state["boss_defeated"]:
            draw_sprite(draw, BOSS_SPRITE, 31, 13, scale)

    # Главный герой
    draw_sprite(draw, HERO_SPRITE, px, py, scale)
    return img

# --- СОСТОЯНИЕ ИГРЫ ---
def init_game():
    st.session_state.loc = "forest"
    st.session_state.px = 5
    st.session_state.py = 13
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.atk = 15
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.chest_opened = False
    st.session_state.goblin_defeated = False
    st.session_state.riddle_solved = False
    st.session_state.boss_defeated = False
    st.session_state.mode = "explore"  # explore | riddle | combat | victory | gameover
    st.session_state.msg = "Исследуй Шепчущий лес! Подойди к сундуку или гоблину и нажми «Взаимодействовать». Путь к мосту — справа (фиолетовый портал)."
    st.session_state.enemy = None
    st.session_state.combat_log = []

if "loc" not in st.session_state:
    init_game()

def move_player(dx: int, dy: int):
    if st.session_state.mode != "explore":
        return
    nx = st.session_state.px + dx
    ny = st.session_state.py + dy
    if is_walkable(st.session_state.loc, nx, ny):
        st.session_state.px = nx
        st.session_state.py = ny

        # Переход между локациями при достижении правого края
        if st.session_state.loc == "forest" and nx >= WIDTH - 6 and 11 <= ny <= 16:
            if not st.session_state.goblin_defeated:
                st.session_state.msg = "Гоблин-стражник не пускает дальше! Победи его справа на тропе."
                st.session_state.px = nx - 2
            else:
                st.session_state.loc = "bridge"
                st.session_state.px = 3
                st.session_state.py = 13
                st.session_state.msg = "Ты вышел к Реке Забвения. В центре моста стоит Рунический Голем."

        elif st.session_state.loc == "bridge" and nx >= WIDTH - 6 and 11 <= ny <= 16:
            if not st.session_state.riddle_solved:
                st.session_state.msg = "Мост перекрыт! Подойди к Руническому Голему и ответь на загадку."
                st.session_state.px = nx - 2
            else:
                st.session_state.loc = "citadel"
                st.session_state.px = 4
                st.session_state.py = 14
                st.session_state.msg = "Ты вошёл в Зал Цитадели! Впереди — Тёмный Страж, а в клетке справа — твой друг."
    else:
        st.session_state.msg = "Туда не пройти — преграда!"

def dist(x1: int, y1: int, x2: int, y2: int) -> float:
    return ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5

def start_combat(name: str, hp: int, atk: int, victory_tag: str):
    st.session_state.mode = "combat"
    st.session_state.enemy = {"name": name, "hp": hp, "max_hp": hp, "atk": atk, "tag": victory_tag}
    st.session_state.combat_log = [f"Начался бой против: {name}!"]

def interact():
    loc = st.session_state.loc
    px, py = st.session_state.px, st.session_state.py

    if loc == "forest":
        if not st.session_state.chest_opened and dist(px, py, 14, 10) <= 5:
            st.session_state.chest_opened = True
            st.session_state.inventory.append("Зелье лечения")
            st.session_state.msg = "Ты открыл сундук и нашёл «Зелье лечения» (+40 HP)!"
        elif not st.session_state.goblin_defeated and dist(px, py, 30, 13) <= 5:
            start_combat("Гоблин-стражник", hp=45, atk=10, victory_tag="goblin")
        else:
            st.session_state.msg = "Рядом нет активных объектов. Подойди ближе к сундуку (левее) или гоблину (правее)."

    elif loc == "bridge":
        if not st.session_state.riddle_solved and dist(px, py, 22, 9) <= 6:
            st.session_state.mode = "riddle"
            st.session_state.msg = "Рунический Голем задаёт загадку..."
        else:
            st.session_state.msg = "Подойди ближе к Голему на мосту."

    elif loc == "citadel":
        if not st.session_state.boss_defeated and dist(px, py, 31, 13) <= 6:
            start_combat("Тёмный Страж", hp=85, atk=15, victory_tag="boss")
        elif st.session_state.boss_defeated and dist(px, py, 39, 8) <= 6:
            st.session_state.mode = "victory"
        else:
            st.session_state.msg = "Подойди к Тёмному Стражу, чтобы освободить друга!"

# --- ИНТЕРФЕЙС ---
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

# --- РЕЖИМ ПОРАЖЕНИЯ ---
if st.session_state.hp <= 0 or st.session_state.mode == "gameover":
    st.markdown("<div class='panel-box'><h3>💀 ПОРАЖЕНИЕ</h3>Герой пал в пути, но приключение можно начать заново.</div>", unsafe_allow_html=True)
    if st.button("🔄 Начать заново"):
        init_game()
        st.rerun()

# --- РЕЖИМ ПОБЕДЫ И ПОДАРКА ---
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

# --- РЕЖИМ ЗАГАДКИ ---
elif st.session_state.mode == "riddle":
    st.image(render_world("bridge", st.session_state.px, st.session_state.py, st.session_state), use_container_width=True)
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

# --- РЕЖИМ БОЯ ---
elif st.session_state.mode == "combat" and st.session_state.enemy:
    en = st.session_state.enemy
    st.image(render_world(st.session_state.loc, st.session_state.px, st.session_state.py, st.session_state), use_container_width=True)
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
                    st.session_state.msg = "Тёмный Страж повержен! Подойди к клетке справа, чтобы забрать друга и подарок!"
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
                    st.session_state.msg = "Тёмный Страж повержен! Подойди к клетке справа, чтобы забрать друга и подарок!"
                st.session_state.mode = "explore"
                st.session_state.enemy = None
                st.rerun()
            else:
                edmg = random.randint(en["atk"] - 2, en["atk"] + 3)
                st.session_state.hp -= edmg
                st.session_state.combat_log.append(f"{en['name']} контратаковал на {edmg}.")
                st.rerun()

# --- ОСНОВНОЙ РЕЖИМ ИССЛЕДОВАНИЯ И ПЕРЕДВИЖЕНИЯ ---
else:
    loc_names = {
        "forest": "🌲 Шепчущий лес",
        "bridge": "🌉 Мост Забвения",
        "citadel": "🏰 Зал Цитадели"
    }
    st.subheader(loc_names.get(st.session_state.loc, "Локация"))
    st.image(
        render_world(st.session_state.loc, st.session_state.px, st.session_state.py, st.session_state),
        use_container_width=True
    )

    st.markdown(f"<div class='panel-box'>{st.session_state.msg}</div>", unsafe_allow_html=True)

    # Крестовина управления шагом (шаг по 2 логических пикселя для бодрой ходьбы)
    step = 2
    _, up_col, _ = st.columns([1, 1, 1])
    with up_col:
        if st.button("⬆️ Вверх"):
            move_player(0, -step)
            st.rerun()

    l_col, act_col, r_col = st.columns([1, 1, 1])
    with l_col:
        if st.button("⬅️ Влево"):
            move_player(-step, 0)
            st.rerun()
    with act_col:
        if st.button("✨ Действие"):
            interact()
            st.rerun()
    with r_col:
        if st.button("➡️ Вправо"):
            move_player(step, 0)
            st.rerun()

    _, dn_col, _ = st.columns([1, 1, 1])
    with dn_col:
        if st.button("⬇️ Вниз"):
            move_player(0, step)
            st.rerun()
