import streamlit as st
from PIL import Image, ImageDraw
import random

# --- НАСТРОЙКА СТРАНИЦЫ ---
st.set_page_config(
    page_title="Пиксельный Квест: Путь Героя",
    page_icon="⚔️",
    layout="centered"
)

# --- ПИКСЕЛЬНЫЙ CSS ---
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap');

html, body, [class*="css"] {
    font-family: 'Press Start 2P', monospace !important;
    background-color: #1a1c2c;
    color: #f4f4f4;
}

.stApp {
    background-color: #1a1c2c;
}

h1, h2, h3 {
    color: #ffcd75 !important;
    text-shadow: 2px 2px #000000;
    line-height: 1.5 !important;
}

p, div, span, label {
    font-size: 13px !important;
    line-height: 1.8 !important;
}

.stButton > button {
    font-family: 'Press Start 2P', monospace !important;
    font-size: 11px !important;
    background-color: #3b5dc9 !important;
    color: #ffffff !important;
    border: 3px solid #ffffff !important;
    border-radius: 0px !important;
    box-shadow: 4px 4px 0px #000000 !important;
    padding: 12px 16px !important;
    width: 100%;
    text-align: left;
    transition: transform 0.05s;
}

.stButton > button:hover {
    background-color: #41a6f6 !important;
    transform: translate(2px, 2px);
    box-shadow: 2px 2px 0px #000000 !important;
}

.dialog-box {
    background-color: #29366f;
    border: 4px solid #ffffff;
    padding: 20px;
    box-shadow: 6px 6px 0px #000000;
    margin-bottom: 20px;
}

.stat-box {
    background-color: #333c57;
    border: 3px solid #94b0c2;
    padding: 10px;
    text-align: center;
    margin-bottom: 15px;
}

.gift-box {
    background-color: #5d275d;
    border: 4px solid #ffcd75;
    padding: 20px;
    box-shadow: 6px 6px 0px #000000;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# --- ГЕНЕРАТОР ПИКСЕЛЬ-АРТА ---
PALETTE = {
    '.': (26, 28, 44),      # Фон тёмный
    'S': (51, 60, 87),      # Небо / стены
    'G': (56, 183, 100),    # Трава / зелень
    'D': (37, 113, 121),    # Тёмная зелень / вода
    'B': (167, 240, 112),   # Светлый блик
    'W': (244, 244, 244),   # Белый / кости / снег
    'R': (177, 62, 83),     # Красный / огонь / кровь
    'O': (239, 125, 87),    # Оранжевый / факел
    'Y': (255, 205, 117),   # Золото / свет
    'K': (41, 54, 111),     # Синий / доспехи
    'L': (65, 166, 246),    # Голубой / магия
    'M': (93, 39, 93),      # Фиолетовый / тьма
    'E': (162, 38, 51),     # Тёмно-красный
    'T': (177, 110, 74),    # Дерево / земля
}

SCENES = {
    "forest": [
        "SSSSSSSSSSSSSSSS",
        "SSGSSSSGSSSSGSSS",
        "SGGGSSGGGSSGGGSS",
        "GGGGGGGGGGGGGGGG",
        "SGGGSGGGSGGGSGGS",
        "SSTSSSTSSSTSSSTS",
        "SSTSSSTSSSTSSSTS",
        "GGGGGGGGGGGGGGGG",
        "GGGGGYGGGGGGGGGG",
        "GGGGGGGGGGGGGGGG"
    ],
    "goblin": [
        "SSSSSSSSSSSSSSSS",
        "SSSSSSGGGGSSSSSS",
        "SSSSSGRGGRGSSSSS",
        "SSSSSGGGGGGSSSSS",
        "SSSSSSGWWGSSSSSS",
        "SSSSKGGGGGGKSSSS",
        "SSSWKGGGGGGKWSSS",
        "SSSSSGGSSGGSSSSS",
        "TTTTTGGTTGGTTTTT",
        "TTTTTTTTTTTTTTTT"
    ],
    "bridge": [
        "SSSSSSSSSSSSSSSS",
        "SSSSSSWWWWSSSSSS",
        "SSSSSWLLLLWSSSSS",
        "SSSSSWLWWLWSSSSS",
        "SSSSSWLLLLWSSSSS",
        "TTTTTTWWWWTTTTTT",
        "DDDDDDDDDDDDDDDD",
        "DDDLLDDDDDLLDDDD",
        "DDDDDDDDDDDDDDDD",
        "DDDDDDDDDDDDDDDD"
    ],
    "dungeon": [
        "MMMMMMMMMMMMMMMM",
        "MSSSSSSSSSSSSSSM",
        "MSSSOSSSSSSOSSSM",
        "MSSSYSSSSSSYSSSM",
        "MSSSSSYYYYSSSSSM",
        "MSSSSYWWWWYSSSSM",
        "MSSSSYWMMWYSSSSM",
        "MSSSSYWWWWYSSSSM",
        "TTTTTTTTTTTTTTTT",
        "TTTTTTTTTTTTTTTT"
    ],
    "boss": [
        "EEEEEEEEEEEEEEEE",
        "ERRRRMMMMMMRRRRE",
        "ERYYRMMMMMMRYYRE",
        "ERRRRMMMMMMRRRRE",
        "MMMMMWWWWWWWMMMM",
        "MMMWWMMMMMMMWWMM",
        "MMWMMMMMMMMMMWMM",
        "RRRRRRRRRRRRRRRR",
        "EOEOEOEOEOEOEOEO",
        "EEEEEEEEEEEEEEEE"
    ],
    "gift": [
        "SSSSSSSSSSSSSSSS",
        "SSYSSSSSSSSSSYSS",
        "SSSSSSRRRRSSSSSS",
        "SSSSSRYYYYRSSSSS",
        "SSSSYYYYYYYYSSSS",
        "SSSSYRRYYRRYSSSS",
        "SSSSYRRYYRRYSSSS",
        "SSSSYYYYYYYYSSSS",
        "GGGGGGGGGGGGGGGG",
        "GGGGGGGGGGGGGGGG"
    ]
}

def render_pixel_scene(scene_key: str, scale: int = 28) -> Image.Image:
    grid = SCENES.get(scene_key, SCENES["forest"])
    height = len(grid)
    width = len(grid[0])
    img = Image.new("RGB", (width * scale, height * scale))
    draw = ImageDraw.Draw(img)

    for y, row in enumerate(grid):
        for x, char in enumerate(row):
            color = PALETTE.get(char, (0, 0, 0))
            draw.rectangle(
                [x * scale, y * scale, (x + 1) * scale, (y + 1) * scale],
                fill=color
            )
    return img

# --- ИНИЦИАЛИЗАЦИЯ СОСТОЯНИЯ ИГРЫ ---
def init_game():
    st.session_state.scene = "start"
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.atk = 15
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.enemy_hp = 0
    st.session_state.enemy_max_hp = 0
    st.session_state.enemy_name = ""
    st.session_state.enemy_atk = 0
    st.session_state.combat_log = []
    st.session_state.has_key = False

if "scene" not in st.session_state:
    init_game()

def start_combat(name: str, hp: int, atk: int, next_scene: str):
    st.session_state.enemy_name = name
    st.session_state.enemy_hp = hp
    st.session_state.enemy_max_hp = hp
    st.session_state.enemy_atk = atk
    st.session_state.next_scene = next_scene
    st.session_state.combat_log = [f"На вас напал {name}!"]
    st.session_state.scene = "combat"

# --- ШАПКА И СТАТУС ГЕРОЯ ---
st.title("⚔️ КЛИНОК РАССВЕТА")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"<div class='stat-box'>❤️ HP<br>{st.session_state.hp}/{st.session_state.max_hp}</div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='stat-box'>⚔️ АТАКА<br>{st.session_state.atk}</div>", unsafe_allow_html=True)
with col3:
    inv_str = ", ".join(st.session_state.inventory) if st.session_state.inventory else "Пусто"
    st.markdown(f"<div class='stat-box'>🎒 СУМКА<br>{len(st.session_state.inventory)} предм.</div>", unsafe_allow_html=True)

with st.expander("Открыть инвентарь"):
    for item in st.session_state.inventory:
        st.write(f"• {item}")
    if "Зелье лечения" in st.session_state.inventory and st.session_state.hp < st.session_state.max_hp:
        if st.button("🧪 Выпить зелье лечения (+40 HP)"):
            st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + 40)
            st.session_state.inventory.remove("Зелье лечения")
            st.rerun()

# --- ЛОГИКА СЦЕН И ИСПЫТАНИЙ ---
scene = st.session_state.scene

# 0. ПОРАЖЕНИЕ
if st.session_state.hp <= 0 or scene == "game_over":
    st.image(render_pixel_scene("boss"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>💀 ТЫ ПАЛ В БОЮ</h3>
    Тьма поглотила лес, а твой верный друг остался в плену в Цитадели Теней. Но легенды гласят, что герой может попытаться снова...
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Начать приключение заново"):
        init_game()
        st.rerun()

# 1. СТАРТОВАЯ СЦЕНА
elif scene == "start":
    st.image(render_pixel_scene("forest"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>🌲 ШЕПЧУЩИЙ ЛЕС</h3>
    Твоего лучшего друга похитил Тёмный Страж и увёл в Цитадель Пепла. Впереди три суровых испытания. 
    На опушке ты замечаешь старый пень с воткнутым клинком и сундук у корней.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🗡️ Осмотреть сундук у корней"):
        st.session_state.inventory.append("Зелье лечения")
        st.session_state.scene = "trial_1"
        st.toast("Получено: Зелье лечения!")
        st.rerun()
    if st.button("🏃 Не терять времени и бежать в чащу"):
        st.session_state.scene = "trial_1"
        st.rerun()

# 2. ИСПЫТАНИЕ 1: БОЙ С ГОБЛИНОМ-РАЗВЕДЧИКОМ
elif scene == "trial_1":
    st.image(render_pixel_scene("goblin"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>👺 ИСПЫТАНИЕ I: ЗАСАДА НА ТРОПЕ</h3>
    Путь преграждает Гоблин-стражник с кривым ятаганом. На его поясе блестит серебряный ключ от ворот.
    </div>
    """, unsafe_allow_html=True)

    if st.button("⚔️ Вступить в бой!"):
        start_combat("Гоблин-стражник", hp=45, atk=10, next_scene="after_goblin")
        st.rerun()

# ПОСЛЕ ПЕРВОГО БОЯ
elif scene == "after_goblin":
    st.image(render_pixel_scene("forest"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>✨ ПОБЕДА!</h3>
    Гоблин повержен! Ты забираешь с его пояса <b>Серебряный ключ</b> и находишь <b>Закалённый клинок</b> (+10 к атаке).
    </div>
    """, unsafe_allow_html=True)

    if st.button("➡️ Двигаться дальше к Реке Забвения"):
        if "Серебряный ключ" not in st.session_state.inventory:
            st.session_state.inventory.append("Серебряный ключ")
            st.session_state.inventory.append("Закалённый клинок")
            st.session_state.atk += 10
        st.session_state.scene = "trial_2"
        st.rerun()

# 3. ИСПЫТАНИЕ 2: ЗАГАДКА ДРЕВНЕГО МОСТА
elif scene == "trial_2":
    st.image(render_pixel_scene("bridge"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>🔮 ИСПЫТАНИЕ II: МОСТ МУДРОСТИ</h3>
    Рунический голем преграждает мост через бездну. Его каменный голос гремит:<br><br>
    <i>«Ответь верно, путник, или заплати кровью: что становится больше, если его перевернуть вверх ногами?»</i>
    </div>
    """, unsafe_allow_html=True)

    if st.button("1. Число 6"):
        st.session_state.scene = "trial_3"
        st.toast("Верно! Голем отступил.")
        st.rerun()
    if st.button("2. Песочные часы"):
        st.session_state.hp -= 25
        st.toast("Неверно! Магический разряд отнял 25 HP.")
        st.session_state.scene = "trial_3"
        st.rerun()
    if st.button("3. Попробовать прорваться силой"):
        st.session_state.hp -= 35
        st.toast("Голем задел тебя каменным кулаком (-35 HP), но ты проскочил!")
        st.session_state.scene = "trial_3"
        st.rerun()

# 4. ИСПЫТАНИЕ 3: БОСС В ЦИТАДЕЛИ
elif scene == "trial_3":
    st.image(render_pixel_scene("dungeon"), use_container_width=True)
    st.markdown("""
    <div class='dialog-box'>
    <h3>🏰 ИСПЫТАНИЕ III: ЗАЛ ТЁМНОГО СТРАЖА</h3>
    Ты открываешь массивные врата Серебряным ключом. В глубине зала в магической клетке томится твой друг! 
    Путь к клетке перекрывает сам <b>Тёмный Страж</b> в пылающих доспехах.
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔥 Сразиться с Тёмным Стражем!"):
        start_combat("Тёмный Страж", hp=90, atk=16, next_scene="victory")
        st.rerun()

# 5. ПОШАГОВАЯ БОЕВАЯ СИСТЕМА
elif scene == "combat":
    img_key = "boss" if "Страж" in st.session_state.enemy_name else "goblin"
    st.image(render_pixel_scene(img_key), use_container_width=True)

    st.markdown(f"""
    <div class='dialog-box'>
    <h3>⚔️ БОЙ: {st.session_state.enemy_name}</h3>
    Здоровье врага: <b>{max(0, st.session_state.enemy_hp)} / {st.session_state.enemy_max_hp} HP</b>
    </div>
    """, unsafe_allow_html=True)

    for line in st.session_state.combat_log[-3:]:
        st.write(f"> {line}")

    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗡️ Обычный удар"):
            dmg = random.randint(st.session_state.atk - 3, st.session_state.atk + 4)
            st.session_state.enemy_hp -= dmg
            st.session_state.combat_log.append(f"Ты нанёс {dmg} урона!")

            if st.session_state.enemy_hp <= 0:
                st.session_state.scene = st.session_state.next_scene
                st.rerun()
            else:
                e_dmg = random.randint(st.session_state.enemy_atk - 3, st.session_state.enemy_atk + 3)
                st.session_state.hp -= e_dmg
                st.session_state.combat_log.append(f"{st.session_state.enemy_name} ударил на {e_dmg} урона!")
                st.rerun()

    with c2:
        if st.button("⚡ Мощный выпад (риск)"):
            if random.random() > 0.35:
                dmg = int(st.session_state.atk * 1.7)
                st.session_state.enemy_hp -= dmg
                st.session_state.combat_log.append(f"КРИТ! Ты нанёс {dmg} урона!")
            else:
                st.session_state.combat_log.append("Ты промахнулся мощным выпадом!")

            if st.session_state.enemy_hp <= 0:
                st.session_state.scene = st.session_state.next_scene
                st.rerun()
            else:
                e_dmg = random.randint(st.session_state.enemy_atk - 2, st.session_state.enemy_atk + 4)
                st.session_state.hp -= e_dmg
                st.session_state.combat_log.append(f"{st.session_state.enemy_name} контратаковал на {e_dmg}!")
                st.rerun()

# 6. ФИНАЛ: СПАСЕНИЕ И ПОДАРОК
elif scene == "victory":
    st.image(render_pixel_scene("gift"), use_container_width=True)
    st.balloons()
    st.markdown("""
    <div class='gift-box'>
    <h3>🎉 ДРУГ СПАСЁН!</h3>
    Тёмный Страж повержен, а магическая клетка рассыпалась в прах! <br><br>
    Твой друг крепко обнимает тебя и протягивает перевязанный золотой лентой свёрток:<br>
    <i>«Я знал, что ты придёшь. Я хранил это для тебя с самого начала нашего пути...»</i><br><br>
    🎁 <b>ПОЛУЧЕН ПОДАРОК: АМУЛЕТ ВЕЧНОЙ ДРУЖБЫ И КОРОНА РАССВЕТА!</b>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    if st.button("🔄 Сыграть ещё раз"):
        init_game()
        st.rerun()
