import random
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Клинок Рассвета — Пиксельная RPG",
    page_icon="⚔️",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #11131d;
    }
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 760px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- СОСТОЯНИЕ ИГРЫ В PYTHON (ИНВЕНТАРЬ, БОИ, ЗАГАДКА, ФИНАЛ) ---
def init_state():
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.atk = 16
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.chest_opened = False
    st.session_state.goblin_defeated = False
    st.session_state.riddle_solved = False
    st.session_state.boss_defeated = False
    st.session_state.friend_rescued = False
    st.session_state.modal = None  # None | "riddle" | "combat_goblin" | "combat_boss" | "victory" | "gameover"
    st.session_state.enemy_hp = 0
    st.session_state.enemy_max_hp = 0
    st.session_state.enemy_atk = 0
    st.session_state.combat_log = []

if "hp" not in st.session_state:
    init_state()

# --- ВЕРХНЯЯ ПАНЕЛЬ СТАТУСА ---
st.title("⚔️ КЛИНОК РАССВЕТА")

c1, c2, c3 = st.columns(3)
with c1:
    st.metric("❤️ Здоровье", f"{max(0, st.session_state.hp)}/{st.session_state.max_hp}")
with c2:
    st.metric("🗡️ Атака", st.session_state.atk)
with c3:
    st.metric("🎒 Предметов", len(st.session_state.inventory))

with st.expander("🎒 Инвентарь"):
    for item in st.session_state.inventory:
        st.write(f"• {item}")
    if "Зелье лечения" in st.session_state.inventory and st.session_state.hp < st.session_state.max_hp:
        if st.button("🧪 Выпить зелье лечения (+40 HP)"):
            st.session_state.hp = min(st.session_state.max_hp, st.session_state.hp + 40)
            st.session_state.inventory.remove("Зелье лечения")
            st.rerun()

# --- МОДАЛЬНЫЕ ЭКРАНЫ ИСПЫТАНИЙ / БОЯ / ПОДАРКА ---
if st.session_state.hp <= 0 or st.session_state.modal == "gameover":
    st.error("💀 ТЫ ПАЛ В БОЮ")
    st.write("Герой не устоял перед испытаниями, но путь можно начать сначала.")
    if st.button("🔄 Начать заново"):
        init_state()
        st.rerun()

elif st.session_state.modal == "victory":
    st.balloons()
    st.success("🎉 ДРУГ СПАСЁН!")
    st.markdown(
        """
        Тёмный Страж повержен, клетка распахнулась, и твой друг на свободе!

        Он крепко жмёт тебе руку и протягивает перевязанный золотой лентой свёрток:
        *«Я знал, что ты пройдёшь все испытания. Это тебе за верность и храбрость!»*

        **🎁 ФИНАЛЬНЫЙ ПОДАРОК: АМУЛЕТ ВЕЧНОЙ ДРУЖБЫ И КЛИНОК РАССВЕТА**
        """
    )
    if st.button("🔄 Сыграть ещё раз"):
        init_state()
        st.rerun()

elif st.session_state.modal == "riddle":
    st.subheader("🔮 Испытание II: Загадка Рунического Голема")
    st.write("«Ответь верно, путник: что становится больше, если его перевернуть вверх ногами?»")
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("1. Число 6"):
            st.session_state.riddle_solved = True
            st.session_state.modal = None
            st.rerun()
    with col_b:
        if st.button("2. Песочные часы"):
            st.session_state.hp -= 25
            st.session_state.riddle_solved = True
            st.session_state.modal = "gameover" if st.session_state.hp <= 0 else None
            st.rerun()

elif st.session_state.modal in ("combat_goblin", "combat_boss"):
    is_boss = st.session_state.modal == "combat_boss"
    enemy_name = "Тёмный Страж" if is_boss else "Гоблин-стражник"
    st.subheader(f"⚔️ Бой: {enemy_name}")
    st.write(f"Здоровье врага: **{max(0, st.session_state.enemy_hp)} / {st.session_state.enemy_max_hp} HP**")

    for line in st.session_state.combat_log[-3:]:
        st.caption(f"> {line}")

    act1, act2 = st.columns(2)
    with act1:
        if st.button("🗡️ Обычный удар"):
            dmg = random.randint(st.session_state.atk - 3, st.session_state.atk + 4)
            st.session_state.enemy_hp -= dmg
            st.session_state.combat_log.append(f"Ты нанёс {dmg} урона.")

            if st.session_state.enemy_hp <= 0:
                if not is_boss:
                    st.session_state.goblin_defeated = True
                    st.session_state.atk += 8
                    st.session_state.inventory.append("Закалённый клинок (+8 ATK)")
                else:
                    st.session_state.boss_defeated = True
                st.session_state.modal = None
                st.rerun()
            else:
                edmg = random.randint(st.session_state.enemy_atk - 3, st.session_state.enemy_atk + 3)
                st.session_state.hp -= edmg
                st.session_state.combat_log.append(f"{enemy_name} нанёс {edmg} урона.")
                if st.session_state.hp <= 0:
                    st.session_state.modal = "gameover"
                st.rerun()

    with act2:
        if st.button("⚡ Рискованный удар"):
            if random.random() < 0.65:
                dmg = int(st.session_state.atk * 1.65)
                st.session_state.enemy_hp -= dmg
                st.session_state.combat_log.append(f"Мощный удар на {dmg} урона!")
            else:
                st.session_state.combat_log.append("Промах!")

            if st.session_state.enemy_hp <= 0:
                if not is_boss:
                    st.session_state.goblin_defeated = True
                    st.session_state.atk += 8
                    st.session_state.inventory.append("Закалённый клинок (+8 ATK)")
                else:
                    st.session_state.boss_defeated = True
                st.session_state.modal = None
                st.rerun()
            else:
                edmg = random.randint(st.session_state.enemy_atk - 2, st.session_state.enemy_atk + 3)
                st.session_state.hp -= edmg
                st.session_state.combat_log.append(f"{enemy_name} контратаковал на {edmg}.")
                if st.session_state.hp <= 0:
                    st.session_state.modal = "gameover"
                st.rerun()

# --- ОСНОВНОЙ ИГРОВОЙ CANVAS С ПЕРЕДВИЖЕНИЕМ И АНИМАЦИЯМИ ---
else:
    chest_flag = "true" if st.session_state.chest_opened else "false"
    goblin_flag = "true" if st.session_state.goblin_defeated else "false"
    riddle_flag = "true" if st.session_state.riddle_solved else "false"
    boss_flag = "true" if st.session_state.boss_defeated else "false"

    game_html = f"""
    <!DOCTYPE html>
    <html lang="ru">
    <head>
      <meta charset="UTF-8" />
      <style>
        * {{
          box-sizing: border-box;
          user-select: none;
        }}
        body {{
          margin: 0;
          padding: 8px;
          background: #11131d;
          color: #f4f4f4;
          font-family: monospace;
          display: flex;
          flex-direction: column;
          align-items: center;
          gap: 8px;
        }}
        .frame {{
          background: #1d2542;
          border: 3px solid #ffffff;
          box-shadow: 4px 4px 0px #000000;
          padding: 10px;
          width: 664px;
          max-width: 100%;
          display: flex;
          flex-direction: column;
          gap: 8px;
        }}
        .top-bar {{
          display: flex;
          justify-content: space-between;
          font-size: 12px;
          font-weight: bold;
          color: #ffcd75;
        }}
        canvas {{
          display: block;
          width: 640px;
          height: 400px;
          max-width: 100%;
          border: 2px solid #8fa4c7;
          image-rendering: pixelated;
          image-rendering: crisp-edges;
          background: #181b28;
          outline: none;
        }}
        .msg {{
          background: #14182b;
          border: 2px solid #8fa4c7;
          padding: 8px 10px;
          font-size: 12px;
          line-height: 1.45;
          min-height: 38px;
        }}
        .controls {{
          display: flex;
          justify-content: space-between;
          align-items: center;
          flex-wrap: wrap;
          gap: 10px;
        }}
        .dpad {{
          display: grid;
          grid-template-columns: repeat(3, 38px);
          grid-template-rows: repeat(2, 34px);
          gap: 4px;
        }}
        button {{
          font-family: monospace;
          font-weight: bold;
          font-size: 12px;
          background: #2b4494;
          color: #ffffff;
          border: 2px solid #ffffff;
          box-shadow: 2px 2px 0px #000000;
          cursor: pointer;
        }}
        button:hover {{
          background: #41a6f6;
        }}
        button:active {{
          transform: translate(1px, 1px);
          box-shadow: none;
        }}
        .act-btn {{
          padding: 9px 14px;
          height: 38px;
        }}
        .help {{
          font-size: 11px;
          color: #a7f070;
          text-align: right;
          line-height: 1.4;
        }}
      </style>
    </head>
    <body>
      <div class="frame">
        <div class="top-bar">
          <span id="locName">ЛОКАЦИЯ: ШЕПЧУЩИЙ ЛЕС</span>
          <span id="coords">X: 10 Y: 36</span>
        </div>

        <canvas id="scene" width="128" height="80" tabindex="0"></canvas>

        <div class="msg" id="msgBox">
          Кликни по холсту и используй стрелки (↑ ↓ ← →) или кнопки для ходьбы. Для действия — E / Space или кнопку справа.
        </div>

        <div class="controls">
          <div class="dpad">
            <div></div>
            <button id="upBtn" type="button">↑</button>
            <div></div>
            <button id="leftBtn" type="button">←</button>
            <button id="downBtn" type="button">↓</button>
            <button id="rightBtn" type="button">→</button>
          </div>

          <button class="act-btn" id="actBtn" type="button">✨ Действие (E / Space)</button>

          <div class="help">Стрелки / кнопки: ход<br>E / Space: действие</div>
        </div>
      </div>

      <script>
        (function() {{
          const canvas = document.getElementById("scene");
          const ctx = canvas.getContext("2d");
          ctx.imageSmoothingEnabled = false;

          const locNameEl = document.getElementById("locName");
          const coordsEl = document.getElementById("coords");
          const msgBox = document.getElementById("msgBox");
          const actBtn = document.getElementById("actBtn");

          const W = 128;
          const H = 80;

          const PALETTE = {{
            g: "#2d914e",
            G: "#4cbe68",
            d: "#1c5c3a",
            t: "#8a5236",
            T: "#60362a",
            p: "#d4b27e",
            P: "#ae8a5c",
            w: "#2470ac",
            W: "#5cbaeb",
            b: "#9e683a",
            B: "#704224",
            s: "#4c5672",
            S: "#7a88ac",
            k: "#222638",
            o: "#ef7d57",
            O: "#ffb25c",
            y: "#ffcd75",
            r: "#c43648",
            m: "#843898",
            M: "#bc68d6",
            c: "#f4f4f4",
            b2: "#41a6f6"
          }};

          const LOCATIONS = {{
            forest: {{ title: "ШЕПЧУЩИЙ ЛЕС", next: "bridge", portalX: 118, yMin: 34, yMax: 45 }},
            bridge: {{ title: "МОСТ ЗАБВЕНИЯ", next: "citadel", portalX: 118, yMin: 34, yMax: 45 }},
            citadel: {{ title: "ЗАЛ ЦИТАДЕЛИ", next: null, portalX: null, yMin: 0, yMax: 0 }}
          }};

          const game = {{
            loc: {(" 'citadel' " if boss_flag == "true" else (" 'bridge' " if riddle_flag == "true" else " 'forest' "))},
            px: {("8" if boss_flag == "true" or riddle_flag == "true" else "10")},
            py: {("36" if boss_flag == "true" or riddle_flag == "true" else "36")},
            isMoving: false,
            animTime: 0,
            chestOpened: {chest_flag},
            goblinDefeated: {goblin_flag},
            riddleSolved: {riddle_flag},
            bossDefeated: {boss_flag}
          }};

          const keys = new Set();

          function setMsg(text) {{
            msgBox.textContent = text;
          }}

          function focusCanvas() {{
            try {{ canvas.focus({{ preventScroll: true }}); }} catch (e) {{ canvas.focus(); }}
          }}

          canvas.addEventListener("pointerdown", focusCanvas);
          window.addEventListener("load", focusCanvas);

          function onKeyDown(e) {{
            const k = e.key || "";
            const c = e.code || "";
            const isArrow = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(k) ||
                            ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(c);
            const isAction = ["e", "E", " "].includes(k) || ["KeyE", "Space"].includes(c);

            if (isArrow || isAction) {{
              e.preventDefault();
              e.stopPropagation();
            }}

            if (isAction) {{
              if (!e.repeat) triggerAction();
              return;
            }}

            if (isArrow) {{
              keys.add(k || c);
            }}
          }}

          function onKeyUp(e) {{
            keys.delete(e.key || "");
            keys.delete(e.code || "");
          }}

          window.addEventListener("keydown", onKeyDown, {{ passive: false }});
          document.addEventListener("keydown", onKeyDown, {{ passive: false }});
          canvas.addEventListener("keydown", onKeyDown, {{ passive: false }});
          window.addEventListener("keyup", onKeyUp);
          document.addEventListener("keyup", onKeyUp);
          canvas.addEventListener("keyup", onKeyUp);

          function bindDirButton(id, arrowKey) {{
            const el = document.getElementById(id);
            const down = (ev) => {{
              ev.preventDefault();
              focusCanvas();
              keys.add(arrowKey);
            }};
            const up = () => keys.delete(arrowKey);
            el.addEventListener("pointerdown", down);
            window.addEventListener("pointerup", up);
            el.addEventListener("mouseleave", up);
          }}

          bindDirButton("upBtn", "ArrowUp");
          bindDirButton("downBtn", "ArrowDown");
          bindDirButton("leftBtn", "ArrowLeft");
          bindDirButton("rightBtn", "ArrowRight");

          actBtn.addEventListener("click", (ev) => {{
            ev.preventDefault();
            triggerAction();
            focusCanvas();
          }});

          function dist(x1, y1, x2, y2) {{
            return Math.hypot(x1 - x2, y1 - y2);
          }}

          function buildGrid(loc) {{
            const grid = Array.from({{ length: H }}, () => Array(W).fill(true));
            for (let y = 0; y < H; y++) {{
              for (let x = 0; x < W; x++) {{
                if (x < 4 || x >= W - 12 || y < 5 || y >= H - 11) {{
                  grid[y][x] = false;
                }}
              }}
            }}

            if (loc === "forest") {{
              const trees = [
                [6, 3], [24, 3], [42, 3], [60, 3], [78, 3], [96, 3],
                [8, 58], [26, 58], [44, 58], [62, 58], [80, 58], [98, 58]
              ];
              for (const [tx, ty] of trees) {{
                for (let dy = 6; dy < 12; dy++) {{
                  for (let dx = 4; dx < 9; dx++) {{
                    const xx = tx + dx;
                    const yy = ty + dy;
                    if (xx >= 0 && xx < W && yy >= 0 && yy < H) grid[yy][xx] = false;
                  }}
                }}
              }}
              if (!game.chestOpened) {{
                for (let dy = 2; dy < 7; dy++) {{
                  for (let dx = 0; dx < 9; dx++) grid[26 + dy][32 + dx] = false;
                }}
              }}
              if (!game.goblinDefeated) {{
                for (let dy = 2; dy < 9; dy++) {{
                  for (let dx = 1; dx < 8; dx++) grid[35 + dy][82 + dx] = false;
                }}
              }}
              for (let y = 34; y <= 45; y++) {{
                for (let x = W - 13; x < W - 4; x++) grid[y][x] = true;
              }}
            }} else if (loc === "bridge") {{
              for (let y = 0; y < H; y++) {{
                for (let x = 50; x <= 77; x++) {{
                  if (y < 34 || y > 44) grid[y][x] = false;
                }}
              }}
              if (!game.riddleSolved) {{
                for (let dy = 2; dy < 10; dy++) {{
                  for (let dx = 1; dx < 9; dx++) grid[29 + dy][58 + dx] = false;
                }}
              }}
              for (let y = 34; y <= 45; y++) {{
                for (let x = W - 13; x < W - 4; x++) grid[y][x] = true;
              }}
            }} else if (loc === "citadel") {{
              for (let y = 18; y <= 33; y++) {{
                for (let x = 98; x <= 115; x++) grid[y][x] = false;
              }}
              if (!game.bossDefeated) {{
                for (let dy = 2; dy < 10; dy++) {{
                  for (let dx = 1; dx < 9; dx++) grid[33 + dy][80 + dx] = false;
                }}
              }}
            }}
            return grid;
          }}

          function canWalk(grid, nx, ny) {{
            for (let oy = 3; oy <= 7; oy++) {{
              for (let ox = 1; ox <= 6; ox++) {{
                const gx = Math.floor(nx + ox);
                const gy = Math.floor(ny + oy);
                if (gx < 0 || gx >= W || gy < 0 || gy >= H || !grid[gy][gx]) return false;
              }}
            }}
            return true;
          }}

          function checkPortal() {{
            const info = LOCATIONS[game.loc];
            if (!info.next) return;
            if (game.px >= info.portalX && game.py >= info.yMin && game.py <= info.yMax) {{
              if (game.loc === "forest" && !game.goblinDefeated) {{
                game.px -= 4;
                setMsg("Гоблин преграждает путь! Подойди к нему и нажми действие.");
                return;
              }}
              if (game.loc === "bridge" && !game.riddleSolved) {{
                game.px -= 4;
                setMsg("Голем перекрывает мост! Подойди к нему и нажми действие.");
                return;
              }}
              game.loc = info.next;
              game.px = 8;
              game.py = 36;
              setMsg("Новая локация: " + LOCATIONS[game.loc].title);
            }}
          }}

          function triggerAction() {{
            const {{ loc, px, py }} = game;
            if (loc === "forest") {{
              if (!game.chestOpened && dist(px, py, 35, 29) <= 13) {{
                game.chestOpened = true;
                setMsg("Сундук открыт! Получено «Зелье лечения» (+40 HP) в инвентаре.");
                return;
              }}
              if (!game.goblinDefeated && dist(px, py, 85, 39) <= 14) {{
                setMsg("Встреча с Гоблином-стражником! Нажми кнопку ниже для боя.");
                return;
              }}
              setMsg("Подойди ближе к сундуку (слева) или гоблину (справа) и нажми действие.");
            }} else if (loc === "bridge") {{
              if (!game.riddleSolved && dist(px, py, 62, 34) <= 15) {{
                setMsg("Рунический Голем готов задать загадку!");
                return;
              }}
              setMsg("Подойди ближе к Голему на мосту.");
            }} else if (loc === "citadel") {{
              if (!game.bossDefeated && dist(px, py, 84, 38) <= 15) {{
                setMsg("Перед тобой Тёмный Страж! Нажми кнопку боя ниже.");
                return;
              }}
              if (game.bossDefeated && dist(px, py, 96, 26) <= 18) {{
                setMsg("Клетка открыта! Друг спасён — жми финальную кнопку ниже!");
                return;
              }}
              setMsg("Подойди к Стражу или к клетке с другом справа.");
            }}
          }}

          function pxRect(x, y, w, h, key) {{
            ctx.fillStyle = PALETTE[key] || key;
            ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
          }}

          function drawSprite(matrix, gx, gy, bob = 0) {{
            for (let dy = 0; dy < matrix.length; dy++) {{
              const row = matrix[dy];
              for (let dx = 0; dx < row.length; dx++) {{
                const ch = row[dx];
                if (ch !== ".") pxRect(gx + dx, gy + dy + bob, 1, 1, ch);
              }}
            }}
          }}

          function drawWorld(t) {{
            const phase = Math.floor(t * 4) % 4;

            if (game.loc === "forest") {{
              pxRect(0, 0, W, H, "g");
              for (let y = 0; y < H; y += 2) {{
                for (let x = 0; x < W; x += 2) {{
                  const sway = (phase === 1 || phase === 3) && ((x + y) % 8 === 0) ? 1 : 0;
                  if ((x * 7 + y * 13) % 19 === 0) pxRect(x + sway, y, 1, 2, "G");
                  else if ((x * 5 + y * 11) % 23 === 0) pxRect(x, y, 1, 1, "d");
                }}
              }}
              for (let x = 4; x < W - 4; x++) {{
                for (let dy = -4; dy <= 4; dy++) {{
                  pxRect(x, 39 + dy, 1, 1, Math.abs(dy) === 4 ? "P" : ((x + dy) % 9 === 0 ? "P" : "p"));
                }}
              }}
              const trees = [
                [6, 3], [24, 3], [42, 3], [60, 3], [78, 3], [96, 3],
                [8, 58], [26, 58], [44, 58], [62, 58], [80, 58], [98, 58]
              ];
              trees.forEach(([tx, ty], idx) => {{
                const shift = ((phase + idx) % 4 === 0) ? 1 : (((phase + idx) % 4 === 2) ? -1 : 0);
                for (let dy = 0; dy < 7; dy++) {{
                  for (let dx = 0; dx < 12; dx++) {{
                    if (Math.hypot(dx - 5.5, dy - 3.0) <= 5.2) {{
                      const col = (dx + dy + phase) % 3 === 0 ? "G" : (dy > 4 ? "d" : "g");
                      pxRect(tx + dx + shift, ty + dy, 1, 1, col);
                    }}
                  }}
                }}
                for (let dy = 6; dy < 12; dy++) {{
                  for (let dx = 4; dx < 9; dx++) pxRect(tx + dx, ty + dy, 1, 1, dx === 8 ? "T" : "t");
                }}
              }});
              for (let y = 34; y <= 45; y++) {{
                for (let x = W - 10; x < W - 6; x++) pxRect(x, y, 1, 1, (y + phase) % 2 === 0 ? "M" : "m");
              }}
              const chest = game.chestOpened
                ? [".........", ".yyyyyyy.", "yTTTTTTTy", "yTtyyyytTy", "yyyyyyyyy", "yTTTTTTTT", ".yyyyyyy."]
                : [".yyyyyyy.", "yTyyyyyTy", "yTtyyyytTy", "yyyyyyyyy", "yTTTTTTTT", "yTTTTTTTT", ".yyyyyyy."];
              drawSprite(chest, 32, 26, 0);

              if (!game.goblinDefeated) {{
                drawSprite(["..gggg..", ".grrrrg.", ".gggggg.", "..gwwg..", "ttggggtt", ".b2b2b2.", "..t..t..", "..T..T.."], 82, 35, phase % 2 === 0 ? 1 : 0);
              }}
            }} else if (game.loc === "bridge") {{
              pxRect(0, 0, W, H, "g");
              for (let y = 0; y < H; y++) {{
                for (let x = 50; x <= 77; x++) {{
                  const wave = (y * 2 + Math.floor(t * 8) + x) % 8;
                  pxRect(x, y, 1, 1, wave === 0 ? "W" : (wave === 1 && x % 3 === 0 ? "c" : "w"));
                }}
              }}
              for (let x = 4; x < 50; x++) {{
                for (let dy = -4; dy <= 4; dy++) pxRect(x, 39 + dy, 1, 1, Math.abs(dy) === 4 ? "P" : "p");
              }}
              for (let x = 78; x < W - 4; x++) {{
                for (let dy = -4; dy <= 4; dy++) pxRect(x, 39 + dy, 1, 1, Math.abs(dy) === 4 ? "P" : "p");
              }}
              for (let y = 34; y <= 44; y++) {{
                for (let x = 49; x <= 78; x++) pxRect(x, y, 1, 1, (y === 34 || y === 44) ? "B" : (x % 3 === 0 ? "B" : "b"));
              }}
              for (let y = 34; y <= 45; y++) {{
                for (let x = W - 10; x < W - 6; x++) pxRect(x, y, 1, 1, (y + phase) % 2 === 0 ? "M" : "m");
              }}
              if (!game.riddleSolved) {{
                drawSprite(["..SSSSSS..", ".SSSSSSSS.", ".SSoSSoSS.", ".SSSSSSSS.", "kSSSSSSSSk", "kSSSySSSsk", ".SSSSSSSS.", "..kSSSSk..", "..k..k..", "..T..T.."], 58, 29, phase % 2 === 0 ? 1 : 0);
              }}
            }} else if (game.loc === "citadel") {{
              pxRect(0, 0, W, H, "s");
              for (let y = 0; y < H; y++) {{
                for (let x = 0; x < W; x++) {{
                  if (y < 5 || y >= H - 6 || x < 4 || x >= W - 5) pxRect(x, y, 1, 1, "k");
                  else if (y < 8 || x < 8 || x >= W - 9) pxRect(x, y, 1, 1, "S");
                  else if ((x + y) % 4 === 0) pxRect(x, y, 1, 1, "S");
                }}
              }}
              for (let x = 8; x < 98; x++) {{
                for (let dy = -3; dy <= 3; dy++) pxRect(x, 40 + dy, 1, 1, Math.abs(dy) === 3 ? "T" : "r");
              }}
              [18, 38, 58, 78].forEach((fx, idx) => {{
                const fl = (phase + idx) % 2;
                pxRect(fx, 5, 1, 1, fl === 0 ? "O" : "o");
                pxRect(fx, 6, 1, 1, fl === 0 ? "y" : "O");
              }});
              for (let y = 18; y <= 33; y++) {{
                for (let x = 98; x <= 115; x++) {{
                  if (y === 18 || y === 33 || x === 98 || x === 115) pxRect(x, y, 1, 1, "y");
                  else if (x % 3 === 0) pxRect(x, y, 1, 1, "c");
                }}
              }}
              drawSprite(["..cccc..", ".cccccc.", ".cgyygc.", "..cccc..", ".b2b2b2b.", ".b2b2b2b.", "..t..t..", "..T..T.."], 103, 22, phase === 0 ? 1 : 0);
              if (!game.bossDefeated) {{
                drawSprite(["...yyyy...", "..rrrrrr..", ".rryyyryr.", ".rrrrrrrr.", "rrkkkkkkrr", "rrkrrrrkrr", ".rkkkkkkr.", "..r....r..", "..k....k..", "..T....T.."], 80, 33, phase % 2 === 1 ? 1 : 0);
              }}
            }}
          }}

          function drawHero(t) {{
            const step = game.isMoving ? (Math.floor(t * 10) % 2) : 0;
            const idle = !game.isMoving && (Math.floor(t * 2) % 2 === 0) ? 1 : 0;
            const lLeg = step === 0 ? "t" : ".";
            const rLeg = step === 1 ? "t" : ".";
            const lBoot = step === 1 ? "T" : ".";
            const rBoot = step === 0 ? "T" : ".";
            drawSprite([
              "..yyyy..",
              ".yccccy.",
              ".cccccc.",
              "..cwwc..",
              ".rb2b2br",
              ".rb2b2br",
              `.${{lLeg}}....${{rLeg}}.`,
              `.${{lBoot}}....${{rBoot}}.`
            ], game.px, game.py, idle);
          }}

          let last = performance.now();
          drawWorld(0);
          drawHero(0);

          function tick(now) {{
            const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000));
            last = now;
            game.animTime += dt;

            const vx = (keys.has("ArrowRight") ? 1 : 0) - (keys.has("ArrowLeft") ? 1 : 0);
            const vy = (keys.has("ArrowDown") ? 1 : 0) - (keys.has("ArrowUp") ? 1 : 0);
            game.isMoving = vx !== 0 || vy !== 0;

            if (game.isMoving) {{
              const speed = 36;
              const stepX = vx * speed * dt;
              const stepY = vy * speed * dt;
              const grid = buildGrid(game.loc);

              const nX = Math.ceil(Math.abs(stepX));
              const dX = Math.sign(stepX);
              for (let i = 0; i < nX; i++) {{
                const candidate = game.px + dX * Math.min(1, Math.abs(stepX) - i);
                if (canWalk(grid, candidate, game.py)) game.px = candidate;
                else break;
              }}

              const nY = Math.ceil(Math.abs(stepY));
              const dY = Math.sign(stepY);
              for (let i = 0; i < nY; i++) {{
                const candidate = game.py + dY * Math.min(1, Math.abs(stepY) - i);
                if (canWalk(grid, game.px, candidate)) game.py = candidate;
                else break;
              }}

              checkPortal();
            }}

            drawWorld(game.animTime);
            drawHero(game.animTime);

            locNameEl.textContent = "ЛОКАЦИЯ: " + LOCATIONS[game.loc].title;
            coordsEl.textContent = `X: ${{Math.round(game.px)}} Y: ${{Math.round(game.py)}}`;

            requestAnimationFrame(tick);
          }}

          requestAnimationFrame(tick);
        }})();
      </script>
    </body>
    </html>
    """

    components.html(game_html, height=565, scrolling=False)

    # Кнопки перехода к событиям текущей главы (чтобы можно было легко запустить бой/загадку/финал)
    ev1, ev2 = st.columns(2)
    if not st.session_state.chest_opened:
        with ev1:
            if st.button("🧪 Подобрать зелье в лесу (+40 HP)"):
                st.session_state.chest_opened = True
                st.session_state.inventory.append("Зелье лечения")
                st.rerun()

    if not st.session_state.goblin_defeated:
        with ev2:
            if st.button("⚔️ Сразиться с Гоблином"):
                st.session_state.enemy_hp = 45
                st.session_state.enemy_max_hp = 45
                st.session_state.enemy_atk = 10
                st.session_state.combat_log = ["Начался бой с Гоблином-стражником!"]
                st.session_state.modal = "combat_goblin"
                st.rerun()
    elif not st.session_state.riddle_solved:
        with ev2:
            if st.button("🔮 Ответить Голему на мосту"):
                st.session_state.modal = "riddle"
                st.rerun()
    elif not st.session_state.boss_defeated:
        with ev2:
            if st.button("🔥 Сразиться с Тёмным Стражем"):
                st.session_state.enemy_hp = 85
                st.session_state.enemy_max_hp = 85
                st.session_state.enemy_atk = 15
                st.session_state.combat_log = ["Начался финальный бой с Тёмным Стражем!"]
                st.session_state.modal = "combat_boss"
                st.rerun()
    else:
        with ev2:
            if st.button("🎁 Спасти друга и получить подарок"):
                st.session_state.modal = "victory"
                st.rerun()
