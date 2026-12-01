import json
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
        background-color: #0e1018;
    }
    .main .block-container {
        padding-top: 0.9rem;
        padding-bottom: 1.5rem;
        max-width: 860px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def init_state():
    st.session_state.hp = 100
    st.session_state.max_hp = 100
    st.session_state.atk = 16
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.chest_opened = False
    st.session_state.goblin_defeated = False
    st.session_state.riddle_solved = False
    st.session_state.boss_defeated = False
    st.session_state.modal = None  # None | "riddle" | "combat_goblin" | "combat_boss" | "victory" | "gameover"
    st.session_state.enemy_hp = 0
    st.session_state.enemy_max_hp = 0
    st.session_state.enemy_atk = 0
    st.session_state.combat_log = []


if "hp" not in st.session_state:
    init_state()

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

# --- ЭКРАНЫ ИСПЫТАНИЙ / БОЯ / ПОДАРКА ---
if st.session_state.hp <= 0 or st.session_state.modal == "gameover":
    st.error("💀 ТЫ ПАЛ В БОЮ")
    st.write("Герой пал в пути, но приключение можно начать заново.")
    if st.button("🔄 Начать заново"):
        init_state()
        st.rerun()

elif st.session_state.modal == "victory":
    st.balloons()
    st.success("🎉 ДРУГ СПАСЁН!")
    st.markdown(
        """
        Тёмный Страж повержен, магическая клетка открыта, и твой друг наконец на свободе!

        Он обнимает тебя и протягивает перевязанный золотой лентой свёрток:
        *«Я знал, что ты дойдёшь. Этот подарок хранился для тебя с самого начала пути!»*

        **🎁 ПОЛУЧЕН ПОДАРОК: АМУЛЕТ ВЕЧНОЙ ДРУЖБЫ И КЛИНОК РАССВЕТА**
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

# --- ОСНОВНОЙ ИГРОВОЙ ЭКРАН (192x120 ПИКСЕЛЕЙ, УВЕЛИЧЕННЫЙ ХОЛСТ, ПЛАВНЫЕ ПОДСКАЗКИ) ---
else:
    world_state_json = json.dumps(
        {
            "chestOpened": st.session_state.chest_opened,
            "goblinDefeated": st.session_state.goblin_defeated,
            "riddleSolved": st.session_state.riddle_solved,
            "bossDefeated": st.session_state.boss_defeated,
            "startLoc": "citadel"
            if st.session_state.boss_defeated
            else ("bridge" if st.session_state.riddle_solved else "forest"),
        }
    )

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
          background: #0e1018;
          color: #f4f4f4;
          font-family: monospace;
          display: flex;
          flex-direction: column;
          align-items: center;
        }}
        .frame {{
          background: #1b223c;
          border: 3px solid #ffffff;
          box-shadow: 5px 5px 0px #000000;
          padding: 12px;
          width: 796px;
          max-width: 100%;
          display: flex;
          flex-direction: column;
          gap: 10px;
        }}
        .top-bar {{
          display: flex;
          justify-content: space-between;
          align-items: center;
          gap: 8px;
          font-size: 13px;
          font-weight: bold;
          color: #ffcd75;
        }}
        .focus-badge {{
          font-size: 11px;
          padding: 3px 8px;
          border: 1px solid #8fa4c7;
          background: #13182b;
          color: #a7f070;
        }}
        .canvas-wrap {{
          position: relative;
          width: 768px;
          height: 480px;
          max-width: 100%;
          border: 2px solid #96aad0;
          background: #141724;
          overflow: hidden;
        }}
        canvas {{
          display: block;
          width: 100%;
          height: 100%;
          image-rendering: pixelated;
          image-rendering: crisp-edges;
          outline: none;
        }}
        /* Плавная анимированная подсказка над объектом / сценой */
        .floating-hint {{
          position: absolute;
          left: 50%;
          bottom: 14px;
          transform: translate(-50%, 8px);
          opacity: 0;
          pointer-events: none;
          background: rgba(16, 20, 36, 0.94);
          border: 2px solid #ffcd75;
          box-shadow: 3px 3px 0px #000000;
          color: #fff3c4;
          font-size: 12px;
          font-weight: bold;
          padding: 7px 14px;
          white-space: nowrap;
          transition: opacity 0.28s ease, transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
        }}
        .floating-hint.visible {{
          opacity: 1;
          transform: translate(-50%, 0px);
          animation: hintFloat 1.8s ease-in-out infinite;
        }}
        @keyframes hintFloat {{
          0%, 100% {{ transform: translate(-50%, 0px); }}
          50% {{ transform: translate(-50%, -4px); }}
        }}
        .log-box {{
          background: #121626;
          border: 2px solid #7d91b8;
          padding: 9px 12px;
          font-size: 12px;
          line-height: 1.45;
          min-height: 40px;
          color: #eef3ff;
        }}
        .bottom-bar {{
          display: flex;
          justify-content: space-between;
          align-items: center;
          flex-wrap: wrap;
          gap: 12px;
        }}
        .dpad {{
          display: grid;
          grid-template-columns: repeat(3, 40px);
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
        .interact-btn {{
          padding: 10px 16px;
          height: 40px;
          background: #3657b8;
        }}
        .keys-note {{
          font-size: 11px;
          color: #a7f070;
          text-align: right;
          line-height: 1.45;
        }}
      </style>
    </head>
    <body>
      <div class="frame">
        <div class="top-bar">
          <span id="locTitle">ЛОКАЦИЯ: ШЕПЧУЩИЙ ЛЕС</span>
          <span class="focus-badge" id="focusBadge">ФОКУС: КЛИКНИ ПО ЭКРАНУ</span>
          <span id="posInfo">X: 14 Y: 54</span>
        </div>

        <div class="canvas-wrap" id="canvasWrap">
          <!-- Высокое разрешение 192x120 для детального пиксель-арта -->
          <canvas id="gameCanvas" width="192" height="120" tabindex="0"></canvas>
          <div class="floating-hint" id="floatingHint"></div>
        </div>

        <div class="log-box" id="logBox">
          Кликни по экрану игры и иди стрелками (↑ ↓ ← →). Подойди к объекту и нажми E / Space или кнопку действия.
        </div>

        <div class="bottom-bar">
          <div class="dpad">
            <div></div>
            <button id="btnUp" type="button">↑</button>
            <div></div>
            <button id="btnLeft" type="button">←</button>
            <button id="btnDown" type="button">↓</button>
            <button id="btnRight" type="button">→</button>
          </div>

          <button class="interact-btn" id="btnInteract" type="button">✨ Действие (E / Space)</button>

          <div class="keys-note">↑ ↓ ← → : движение<br>E / Space : взаимодействие</div>
        </div>
      </div>

      <script>
        (function() {{
          const initData = {world_state_json};

          const canvas = document.getElementById("gameCanvas");
          const wrap = document.getElementById("canvasWrap");
          const ctx = canvas.getContext("2d");
          ctx.imageSmoothingEnabled = false;

          const locTitle = document.getElementById("locTitle");
          const posInfo = document.getElementById("posInfo");
          const focusBadge = document.getElementById("focusBadge");
          const floatingHint = document.getElementById("floatingHint");
          const logBox = document.getElementById("logBox");
          const btnInteract = document.getElementById("btnInteract");

          const W = 192;
          const H = 120;

          const PAL = {{
            g: "#2b8a49",
            G: "#4eb867",
            d: "#1b5735",
            sh: "#143d26",
            t: "#874f33",
            T: "#5c3326",
            p: "#d6b37e",
            P: "#a88356",
            w: "#226ba6",
            W: "#5eb8e8",
            c: "#f4f4f4",
            b: "#9c6538",
            B: "#6b3e21",
            s: "#49536e",
            S: "#7b89ad",
            k: "#1e2233",
            o: "#eb7852",
            O: "#ffb55e",
            y: "#ffcd75",
            r: "#c43648",
            R: "#8f2232",
            m: "#833696",
            M: "#c26ee0",
            b2: "#41a6f6",
            n: "#382820"
          }};

          const LOCS = {{
            forest: {{ title: "ШЕПЧУЩИЙ ЛЕС", next: "bridge", portalX: 177, yMin: 50, yMax: 68 }},
            bridge: {{ title: "МОСТ ЗАБВЕНИЯ", next: "citadel", portalX: 177, yMin: 50, yMax: 68 }},
            citadel: {{ title: "ЗАЛ ЦИТАДЕЛИ", next: null, portalX: null, yMin: 0, yMax: 0 }}
          }};

          const state = {{
            loc: initData.startLoc || "forest",
            px: 14,
            py: 54,
            animTime: 0,
            isMoving: false,
            chestOpened: Boolean(initData.chestOpened),
            goblinDefeated: Boolean(initData.goblinDefeated),
            riddleSolved: Boolean(initData.riddleSolved),
            bossDefeated: Boolean(initData.bossDefeated),
            pendingHint: ""
          }};

          const keys = new Set();
          let lastHintText = "";

          function updateFocusBadge() {{
            const focused = document.activeElement === canvas;
            focusBadge.textContent = focused ? "ФОКУС: КЛАВИШИ АКТИВНЫ" : "ФОКУС: КЛИКНИ ПО ЭКРАНУ";
            focusBadge.style.color = focused ? "#a7f070" : "#ffcd75";
          }}

          function focusGame() {{
            try {{ canvas.focus({{ preventScroll: true }}); }} catch (e) {{ canvas.focus(); }}
            updateFocusBadge();
          }}

          canvas.addEventListener("focus", updateFocusBadge);
          canvas.addEventListener("blur", updateFocusBadge);
          wrap.addEventListener("pointerdown", focusGame);
          window.addEventListener("load", () => {{
            focusGame();
            updateFocusBadge();
          }});

          function onKeyDown(e) {{
            const k = e.key || "";
            const c = e.code || "";
            const arrow = ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(k) ||
                          ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight"].includes(c);
            const action = ["e", "E", " "].includes(k) || ["KeyE", "Space"].includes(c);

            if (arrow || action) {{
              e.preventDefault();
              e.stopPropagation();
              focusGame();
            }}

            if (action) {{
              if (!e.repeat) {{
                doInteract();
              }}
              return;
            }}

            if (arrow) {{
              keys.add(c || k);
              keys.add(k);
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

          function bindHold(btnId, keyName) {{
            const el = document.getElementById(btnId);
            const press = (ev) => {{
              ev.preventDefault();
              focusGame();
              keys.add(keyName);
            }};
            const release = () => keys.delete(keyName);
            el.addEventListener("pointerdown", press);
            window.addEventListener("pointerup", release);
            el.addEventListener("mouseleave", release);
          }}

          bindHold("btnUp", "ArrowUp");
          bindHold("btnDown", "ArrowDown");
          bindHold("btnLeft", "ArrowLeft");
          bindHold("btnRight", "ArrowRight");

          btnInteract.addEventListener("click", (ev) => {{
            ev.preventDefault();
            focusGame();
            doInteract();
          }});

          function setLog(text) {{
            logBox.textContent = text;
          }}

          function setFloatingHint(text) {{
            if (text === lastHintText) return;
            lastHintText = text;
            if (text) {{
              floatingHint.textContent = text;
              floatingHint.classList.add("visible");
            }} else {{
              floatingHint.classList.remove("visible");
            }}
          }}

          function dist(x1, y1, x2, y2) {{
            return Math.hypot(x1 - x2, y1 - y2);
          }}

          function getNearbyPrompt() {{
            const {{ loc, px, py }} = state;
            if (loc === "forest") {{
              if (!state.chestOpened && dist(px, py, 50, 42) <= 18) {{
                return "[E / Space] Открыть сундук с зельем";
              }}
              if (!state.goblinDefeated && dist(px, py, 126, 56) <= 20) {{
                return "[E / Space] Сразиться с Гоблином-стражником";
              }}
              if (state.goblinDefeated && px >= 158) {{
                return "Иди правее в портал — путь к Мосту Забвения открыт";
              }}
            }} else if (loc === "bridge") {{
              if (!state.riddleSolved && dist(px, py, 92, 48) <= 22) {{
                return "[E / Space] Поговорить с Руническим Големом";
              }}
              if (state.riddleSolved && px >= 158) {{
                return "Иди правее в портал — путь в Зал Цитадели открыт";
              }}
            }} else if (loc === "citadel") {{
              if (!state.bossDefeated && dist(px, py, 122, 54) <= 22) {{
                return "[E / Space] Сразиться с Тёмным Стражем";
              }}
              if (state.bossDefeated && dist(px, py, 148, 38) <= 24) {{
                return "[E / Space] Освободить друга и забрать подарок!";
              }}
            }}
            return "";
          }}

          function doInteract() {{
            const {{ loc, px, py }} = state;
            if (loc === "forest") {{
              if (!state.chestOpened && dist(px, py, 50, 42) <= 18) {{
                state.chestOpened = true;
                setLog("Сундук открыт! Найдено зелье лечения (+40 HP) — отметь его в инвентаре или иди к Гоблину справа.");
                return;
              }}
              if (!state.goblinDefeated && dist(px, py, 126, 56) <= 20) {{
                state.goblinDefeated = true;
                setLog("Гоблин повержен! Тропа к порталу справа свободна.");
                return;
              }}
              setLog("Подойди ближе к сундуку или Гоблину-стражнику и нажми E / Space.");
            }} else if (loc === "bridge") {{
              if (!state.riddleSolved && dist(px, py, 92, 48) <= 22) {{
                state.riddleSolved = true;
                setLog("Голем пропустил тебя через мост! Иди в правый портал к Цитадели.");
                return;
              }}
              setLog("Подойди ближе к Руническому Голему на мосту.");
            }} else if (loc === "citadel") {{
              if (!state.bossDefeated && dist(px, py, 122, 54) <= 22) {{
                state.bossDefeated = true;
                setLog("Тёмный Страж повержен! Подойди к клетке справа, чтобы освободить друга.");
                return;
              }}
              if (state.bossDefeated && dist(px, py, 148, 38) <= 24) {{
                setLog("🎉 Друг спасён! Финальный подарок получен!");
                return;
              }}
              setLog("Подойди к Тёмному Стражу впереди или к клетке с другом справа.");
            }}
          }}

          function buildCollisions(loc) {{
            const grid = Array.from({{ length: H }}, () => Array(W).fill(true));
            for (let y = 0; y < H; y++) {{
              for (let x = 0; x < W; x++) {{
                if (x < 6 || x >= W - 18 || y < 8 || y >= H - 16) {{
                  grid[y][x] = false;
                }}
              }}
            }}

            if (loc === "forest") {{
              const trees = [
                [10, 4], [36, 4], [62, 4], [88, 4], [114, 4], [140, 4],
                [12, 86], [38, 86], [64, 86], [90, 86], [116, 86], [142, 86]
              ];
              for (const [tx, ty] of trees) {{
                for (let dy = 9; dy < 18; dy++) {{
                  for (let dx = 6; dx < 14; dx++) {{
                    const xx = tx + dx;
                    const yy = ty + dy;
                    if (xx >= 0 && xx < W && yy >= 0 && yy < H) grid[yy][xx] = false;
                  }}
                }}
              }}
              if (!state.chestOpened) {{
                for (let dy = 3; dy < 10; dy++) {{
                  for (let dx = 0; dx < 13; dx++) grid[39 + dy][46 + dx] = false;
                }}
              }}
              if (!state.goblinDefeated) {{
                for (let dy = 3; dy < 13; dy++) {{
                  for (let dx = 1; dx < 11; dx++) grid[52 + dy][122 + dx] = false;
                }}
              }}
              for (let y = 50; y <= 68; y++) {{
                for (let x = W - 19; x < W - 6; x++) grid[y][x] = true;
              }}
            }} else if (loc === "bridge") {{
              for (let y = 0; y < H; y++) {{
                for (let x = 76; x <= 115; x++) {{
                  if (y < 50 || y > 66) grid[y][x] = false;
                }}
              }}
              if (!state.riddleSolved) {{
                for (let dy = 3; dy < 14; dy++) {{
                  for (let dx = 1; dx < 13; dx++) grid[43 + dy][87 + dx] = false;
                }}
              }}
              for (let y = 50; y <= 68; y++) {{
                for (let x = W - 19; x < W - 6; x++) grid[y][x] = true;
              }}
            }} else if (loc === "citadel") {{
              for (let y = 26; y <= 50; y++) {{
                for (let x = 146; x <= 172; x++) grid[y][x] = false;
              }}
              if (!state.bossDefeated) {{
                for (let dy = 3; dy < 14; dy++) {{
                  for (let dx = 1; dx < 13; dx++) grid[49 + dy][118 + dx] = false;
                }}
              }}
            }}
            return grid;
          }}

          function canWalk(grid, nx, ny) {{
            for (let oy = 5; oy <= 11; oy++) {{
              for (let ox = 2; ox <= 9; ox++) {{
                const gx = Math.floor(nx + ox);
                const gy = Math.floor(ny + oy);
                if (gx < 0 || gx >= W || gy < 0 || gy >= H || !grid[gy][gx]) return false;
              }}
            }}
            return true;
          }}

          function checkPortal() {{
            const info = LOCS[state.loc];
            if (!info.next) return;
            if (state.px >= info.portalX && state.py >= info.yMin && state.py <= info.yMax) {{
              if (state.loc === "forest" && !state.goblinDefeated) {{
                state.px -= 6;
                setLog("Гоблин-стражник не пускает дальше! Подойди к нему и нажми E / Space.");
                return;
              }}
              if (state.loc === "bridge" && !state.riddleSolved) {{
                state.px -= 6;
                setLog("Рунический Голем закрыл проход! Подойди к нему и нажми E / Space.");
                return;
              }}
              state.loc = info.next;
              state.px = 12;
              state.py = 54;
              setLog("Ты вошёл в локацию: " + LOCS[state.loc].title + ".");
            }}
          }}

          function rect(x, y, w, h, key) {{
            ctx.fillStyle = PAL[key] || key;
            ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
          }}

          function drawSprite(matrix, gx, gy, bob = 0) {{
            for (let dy = 0; dy < matrix.length; dy++) {{
              const row = matrix[dy];
              for (let dx = 0; dx < row.length; dx++) {{
                const ch = row[dx];
                if (ch !== ".") rect(gx + dx, gy + dy + bob, 1, 1, ch);
              }}
            }}
          }}

          function drawScene(t) {{
            const phase = Math.floor(t * 4) % 4;

            if (state.loc === "forest") {{
              rect(0, 0, W, H, "g");

              // Детальная фактура травы, кустиков и камней
              for (let y = 0; y < H; y += 2) {{
                for (let x = 0; x < W; x += 2) {{
                  const sway = (phase === 1 || phase === 3) && ((x + y) % 10 === 0) ? 1 : 0;
                  if ((x * 7 + y * 13) % 17 === 0) {{
                    rect(x + sway, y, 1, 2, "G");
                    rect(x + 1 + sway, y + 1, 1, 1, "d");
                  }} else if ((x * 5 + y * 11) % 23 === 0) {{
                    rect(x, y, 2, 1, "d");
                  }}
                }}
              }}

              // Маленькие камешки и цветочки по поляне
              [[22, 26], [74, 30], [104, 24], [54, 78], [134, 76]].forEach(([rx, ry]) => {{
                rect(rx, ry, 3, 2, "S");
                rect(rx, ry, 2, 1, "c");
              }});

              // Лесная тропа с тенью и кромкой
              for (let x = 6; x < W - 8; x++) {{
                for (let dy = -6; dy <= 6; dy++) {{
                  const yy = 59 + dy;
                  let col = "p";
                  if (dy === -6) col = "P";
                  else if (dy === 6) col = "T";
                  else if ((x * 3 + dy * 7) % 13 === 0) col = "P";
                  else if ((x + dy * 5) % 19 === 0) col = "t";
                  rect(x, yy, 1, 1, col);
                }}
              }}

              // Деревья с тенью, фактурной кроной и покачиванием
              const trees = [
                [10, 4], [36, 4], [62, 4], [88, 4], [114, 4], [140, 4],
                [12, 86], [38, 86], [64, 86], [90, 86], [116, 86], [142, 86]
              ];
              trees.forEach(([tx, ty], idx) => {{
                const shift = ((phase + idx) % 4 === 0) ? 1 : (((phase + idx) % 4 === 2) ? -1 : 0);
                // Тень под деревом
                rect(tx + 3, ty + 16, 14, 3, "sh");
                // Ствол
                for (let dy = 9; dy < 18; dy++) {{
                  for (let dx = 6; dx < 14; dx++) {{
                    rect(tx + dx, ty + dy, 1, 1, dx >= 12 ? "T" : (dx === 6 ? "n" : "t"));
                  }}
                }}
                // Объёмная крона
                for (let dy = 0; dy < 11; dy++) {{
                  for (let dx = 0; dx < 18; dx++) {{
                    if (Math.hypot(dx - 8.5, dy - 4.8) <= 7.8) {{
                      let col = "g";
                      if (dy < 3 && dx < 12) col = "G";
                      else if ((dx + dy + phase) % 4 === 0) col = "G";
                      else if (dy > 7) col = "d";
                      rect(tx + dx + shift, ty + dy, 1, 1, col);
                    }}
                  }}
                }}
              }});

              // Портал справа
              for (let y = 50; y <= 68; y++) {{
                for (let x = W - 15; x < W - 9; x++) {{
                  rect(x, y, 1, 1, (y + x + phase) % 2 === 0 ? "M" : "m");
                }}
              }}

              // Сундук (13x10)
              rect(45, 48, 15, 2, "sh");
              const chest = state.chestOpened
                ? [
                    ".............",
                    "..yyyyyyyyy..",
                    ".yTTTTTTTTTy.",
                    "yTtyyyyyyytTy",
                    "yTtyyyOyyytTy",
                    "yyyyyyyyyyyyy",
                    "yTTTTTTTTTTTy",
                    "yTTTTTTTTTTTy",
                    "yTTTTTTTTTTTy",
                    ".yyyyyyyyyyy."
                  ]
                : [
                    "..yyyyyyyyy..",
                    ".yTyyyyyyyTy.",
                    "yTtyyyyyyytTy",
                    "yyyyyyyyyyyyy",
                    "yTTTTTyyTTTTy",
                    "yTTTTTyyTTTTy",
                    "yTTTTTTTTTTTy",
                    "yTTTTTTTTTTTy",
                    "yTTTTTTTTTTTy",
                    ".yyyyyyyyyyy."
                  ];
              drawSprite(chest, 46, 39, 0);

              // Гоблин (11x13)
              if (!state.goblinDefeated) {{
                rect(121, 64, 13, 2, "sh");
                const goblin = [
                  "...ggggg...",
                  "..ggggggg..",
                  ".grrrrrrrg.",
                  ".ggggggggg.",
                  "..ggwwgg...",
                  ".ttgggggtt.",
                  "tt.b2b2b2.tt",
                  "...b2b2b2..",
                  "....t..t...",
                  "....T..T...",
                  "....n..n..."
                ];
                drawSprite(goblin, 122, 52, phase % 2 === 0 ? 1 : 0);
              }}

            }} else if (state.loc === "bridge") {{
              rect(0, 0, W, H, "g");
              for (let y = 0; y < H; y += 2) {{
                for (let x = 0; x < W; x += 2) {{
                  if ((x + y * 3) % 17 === 0) rect(x, y, 2, 1, "G");
                  else if ((x * 3 + y) % 21 === 0) rect(x, y, 1, 2, "d");
                }}
              }}

              // Река с многослойными волнами и бликами
              for (let y = 0; y < H; y++) {{
                for (let x = 76; x <= 115; x++) {{
                  const wave = (y * 2 + Math.floor(t * 9) + x) % 10;
                  let col = "w";
                  if (wave === 0) col = "W";
                  else if (wave === 1 && x % 3 === 0) col = "c";
                  else if ((x + y) % 7 === 0) col = "W";
                  rect(x, y, 1, 1, col);
                }}
              }}

              // Тропы к мосту и от моста
              for (let x = 6; x < 76; x++) {{
                for (let dy = -6; dy <= 6; dy++) {{
                  rect(x, 59 + dy, 1, 1, Math.abs(dy) === 6 ? "P" : ((x + dy) % 11 === 0 ? "P" : "p"));
                }}
              }}
              for (let x = 116; x < W - 8; x++) {{
                for (let dy = -6; dy <= 6; dy++) {{
                  rect(x, 59 + dy, 1, 1, Math.abs(dy) === 6 ? "P" : ((x + dy) % 11 === 0 ? "P" : "p"));
                }}
              }}

              // Мост с перилами и досками
              for (let y = 50; y <= 66; y++) {{
                for (let x = 74; x <= 117; x++) {{
                  const rail = y === 50 || y === 66;
                  rect(x, y, 1, 1, rail ? "B" : (x % 4 === 0 ? "B" : "b"));
                }}
              }}

              // Портал справа
              for (let y = 50; y <= 68; y++) {{
                for (let x = W - 15; x < W - 9; x++) {{
                  rect(x, y, 1, 1, (y + x + phase) % 2 === 0 ? "M" : "m");
                }}
              }}

              // Рунический Голем (13x14)
              if (!state.riddleSolved) {{
                rect(86, 56, 15, 2, "sh");
                const golem = [
                  "...SSSSSSS...",
                  "..SSSSSSSSS..",
                  ".SSSSSSSSSSS.",
                  ".SSOOSSOOSSs.",
                  ".SSSSSSSSSSS.",
                  "kSSSSSSSSSSSk",
                  "kSSSSyySSSSSk",
                  ".SSSSSSSSSSS.",
                  "..kSSSSSSSk..",
                  "...k.....k...",
                  "...T.....T..."
                ];
                drawSprite(golem, 87, 43, phase % 2 === 0 ? 1 : 0);
              }}

            }} else if (state.loc === "citadel") {{
              rect(0, 0, W, H, "s");
              for (let y = 0; y < H; y++) {{
                for (let x = 0; x < W; x++) {{
                  if (y < 8 || y >= H - 10 || x < 6 || x >= W - 8) {{
                    rect(x, y, 1, 1, "k");
                  }} else if (y < 12 || x < 12 || x >= W - 14) {{
                    rect(x, y, 1, 1, "S");
                  }} else if ((x + y) % 6 === 0) {{
                    rect(x, y, 1, 1, "S");
                  }} else if ((x * 3 + y) % 11 === 0) {{
                    rect(x, y, 1, 1, "k");
                  }}
                }}
              }}

              // Красная дорожка с золотой каймой
              for (let x = 12; x < 146; x++) {{
                for (let dy = -5; dy <= 5; dy++) {{
                  const yy = 60 + dy;
                  rect(x, yy, 1, 1, Math.abs(dy) === 5 ? "y" : (Math.abs(dy) === 4 ? "R" : "r"));
                }}
              }}

              // Мерцающие факелы
              [26, 56, 86, 116, 140].forEach((fx, idx) => {{
                const fl = (phase + idx) % 2;
                rect(fx - 1, 10, 3, 2, "T");
                rect(fx, 8, 1, 2, fl === 0 ? "O" : "o");
                rect(fx, 7, 1, 1, fl === 0 ? "y" : "O");
              }});

              // Клетка с другом справа
              for (let y = 26; y <= 50; y++) {{
                for (let x = 146; x <= 172; x++) {{
                  if (y === 26 || y === 50 || x === 146 || x === 172) {{
                    rect(x, y, 1, 1, "y");
                  }} else if (x % 4 === 0) {{
                    rect(x, y, 1, 1, "c");
                  }}
                }}
              }}

              const friend = [
                "...ccccc...",
                "..ccccccc..",
                "..cgyyygc..",
                "...ccccc...",
                "..b2b2b2b..",
                "..b2b2b2b..",
                "...t...t...",
                "...T...T..."
              ];
              drawSprite(friend, 155, 34, phase === 0 ? 1 : 0);

              if (!state.bossDefeated) {{
                rect(117, 62, 15, 2, "k");
                const boss = [
                  "....yyyy....",
                  "...rrrrrr...",
                  "..rryyyryr..",
                  "..rrrrrrrr..",
                  ".rrkkkkkkrr.",
                  ".rrkrrrrkrr.",
                  "..rkkkkkkr..",
                  "...r....r...",
                  "...k....k...",
                  "...T....T..."
                ];
                drawSprite(boss, 118, 49, phase % 2 === 1 ? 1 : 0);
              }}
            }}
          }}

          function drawHero(t) {{
            const step = state.isMoving ? (Math.floor(t * 11) % 2) : 0;
            const idle = !state.isMoving && (Math.floor(t * 2.5) % 2 === 0) ? 1 : 0;
            const lLeg = step === 0 ? "t" : ".";
            const rLeg = step === 1 ? "t" : ".";
            const lBoot = step === 1 ? "T" : ".";
            const rBoot = step === 0 ? "T" : ".";

            // Тень под героем
            rect(state.px + 1, state.py + 11, 8, 2, "sh");

            const hero = [
              "...yyyy...",
              "..yccccy..",
              "..cccccc..",
              "...cwwc...",
              "..rb2b2br.",
              "..rb2b2br.",
              `..${{lLeg}}....${{rLeg}}..`,
              `..${{lBoot}}....${{rBoot}}..`
            ];
            drawSprite(hero, state.px, state.py, idle);
          }}

          let last = performance.now();
          drawScene(0);
          drawHero(0);

          function frame(now) {{
            const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000));
            last = now;
            state.animTime += dt;

            const up = keys.has("ArrowUp");
            const down = keys.has("ArrowDown");
            const left = keys.has("ArrowLeft");
            const right = keys.has("ArrowRight");

            const vx = (right ? 1 : 0) - (left ? 1 : 0);
            const vy = (down ? 1 : 0) - (up ? 1 : 0);
            state.isMoving = vx !== 0 || vy !== 0;

            if (state.isMoving) {{
              const speed = 44;
              const stepX = vx * speed * dt;
              const stepY = vy * speed * dt;
              const grid = buildCollisions(state.loc);

              const nX = Math.ceil(Math.abs(stepX));
              const dX = Math.sign(stepX);
              for (let i = 0; i < nX; i++) {{
                const cand = state.px + dX * Math.min(1, Math.abs(stepX) - i);
                if (canWalk(grid, cand, state.py)) state.px = cand;
                else break;
              }}

              const nY = Math.ceil(Math.abs(stepY));
              const dY = Math.sign(stepY);
              for (let i = 0; i < nY; i++) {{
                const cand = state.py + dY * Math.min(1, Math.abs(stepY) - i);
                if (canWalk(grid, state.px, cand)) state.py = cand;
                else break;
              }}

              checkPortal();
            }}

            drawScene(state.animTime);
            drawHero(state.animTime);

            setFloatingHint(getNearbyPrompt());
            locTitle.textContent = "ЛОКАЦИЯ: " + LOCS[state.loc].title;
            posInfo.textContent = `X: ${{Math.round(state.px)}} Y: ${{Math.round(state.py)}}`;

            requestAnimationFrame(frame);
          }}

          requestAnimationFrame(frame);
        }})();
      </script>
    </body>
    </html>
    """

    components.html(game_html, height=665, scrolling=False)
