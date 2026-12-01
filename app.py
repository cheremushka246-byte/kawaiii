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
    st.session_state.atk = 14
    st.session_state.inventory = ["Ржавый меч"]
    st.session_state.victory_screen = False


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

if st.session_state.victory_screen:
    st.balloons()
    st.success("🎉 ДРУГ СПАСЁН!")
    st.markdown(
        """
        Тёмный Страж повержен, клетка распахнулась, и твой друг наконец на свободе!

        Он крепко жмёт тебе руку и протягивает перевязанный золотой лентой свёрток:
        *«Я знал, что ты дойдёшь. Этот подарок хранился для тебя с самого начала пути!»*

        **🎁 ФИНАЛЬНЫЙ ПОДАРОК: АМУЛЕТ ВЕЧНОЙ ДРУЖБЫ И КЛИНОК РАССВЕТА**
        """
    )
    if st.button("🔄 Сыграть ещё раз"):
        init_state()
        st.rerun()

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
      flex-wrap: wrap;
    }}
    .hud-stats {{
      display: flex;
      gap: 12px;
      font-size: 12px;
      color: #eef3ff;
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
    .floating-hint {{
      position: absolute;
      left: 50%;
      bottom: 14px;
      transform: translate(-50%, 8px);
      opacity: 0;
      pointer-events: none;
      background: rgba(16, 20, 36, 0.95);
      border: 2px solid #ffcd75;
      box-shadow: 3px 3px 0px #000000;
      color: #fff3c4;
      font-size: 12px;
      font-weight: bold;
      padding: 7px 14px;
      white-space: nowrap;
      transition: opacity 0.25s ease, transform 0.25s cubic-bezier(0.22, 1, 0.36, 1);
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
      min-height: 42px;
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
      <div class="hud-stats" id="hudStats">HP: 100/100 | ATK: 14</div>
      <span class="focus-badge" id="focusBadge">ФОКУС: КЛИКНИ ПО ЭКРАНУ</span>
      <span id="posInfo">X: 14 Y: 54</span>
    </div>

    <div class="canvas-wrap" id="canvasWrap">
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

      <div class="keys-note">↑ ↓ ← → : движение<br>E / Space : действие / удар</div>
    </div>
  </div>

  <script>
    (function() {{
      const canvas = document.getElementById("gameCanvas");
      const wrap = document.getElementById("canvasWrap");
      const ctx = canvas.getContext("2d");
      ctx.imageSmoothingEnabled = false;

      const locTitle = document.getElementById("locTitle");
      const hudStats = document.getElementById("hudStats");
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
        Y: "#d99b38",
        r: "#c43648",
        R: "#8f2232",
        m: "#833696",
        M: "#c26ee0",
        b2: "#41a6f6",
        n: "#382820",
        // Цвета главного героя
        hb: "#e3c598",     // светло-русые волосы и борода
        hbd: "#b59367",    // тень волос / бороды
        sk: "#f2c69b",     // кожа лица и рук
        skd: "#c9966b",    // тень лица
        gl: "#9be7ff",     // блик в линзах очков
        glf: "#241916",    // оправа очков
        ear: "#11131a",    // чёрный наушник
        sj: "#565c6e",     // тёмно-серый пиджак
        sjd: "#383d4b",    // складки / тень костюма
        sjl: "#767e94",    // тонкая полоска на костюме
        tie: "#171a24",    // тёмный галстук
        // Цвета друга
        fb: "#5e432c",     // тёмно-русые волосы друга
        fbd: "#3d2a1b",    // тень волос / бровь друга
        fc: "#1b1e2b",     // тёмный воротник и куртка друга
        fcd: "#2c3145",    // объём/блик на воротнике друга
        gift: "#ff5c77"    // ленточка финального подарка
      }};

      const LOCS = {{
        forest: {{ title: "ШЕПЧУЩИЙ ЛЕС", next: "bridge", portalX: 172, yMin: 48, yMax: 68 }},
        bridge: {{ title: "МОСТ ЗАБВЕНИЯ", next: "citadel", portalX: 172, yMin: 48, yMax: 68 }},
        citadel: {{ title: "ЗАЛ ЦИТАДЕЛИ", next: null, portalX: null, yMin: 0, yMax: 0 }}
      }};

      function createFreshState() {{
        return {{
          loc: "forest",
          px: 14,
          py: 52,
          facing: "right",
          hp: 100,
          maxHp: 100,
          atk: 14,
          animTime: 0,
          isMoving: false,
          hitFlash: 0,
          chestOpened: false,
          goblinHp: 42,
          goblinMaxHp: 42,
          goblinAtk: 11,
          goblinDefeated: false,
          riddleSolved: false,
          riddleStep: 0,
          bossHp: 78,
          bossMaxHp: 78,
          bossAtk: 15,
          bossDefeated: false,
          friendRescued: false,
          gameOver: false
        }};
      }}

      let state = createFreshState();
      const keys = new Set();
      let lastHintText = "";

      function updateHud() {{
        hudStats.textContent = `HP: ${{Math.max(0, state.hp)}}/${{state.maxHp}} | ATK: ${{state.atk}}`;
      }}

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
        updateHud();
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

      function attackEnemy(enemyName, hpKey, maxHpKey, atkKey, defeatedKey) {{
        const dealt = state.atk + Math.floor(Math.random() * 5) - 2;
        state[hpKey] -= dealt;
        state.hitFlash = 0.25;

        if (state[hpKey] <= 0) {{
          state[hpKey] = 0;
          state[defeatedKey] = true;
          state.atk += enemyName === "Гоблин-стражник" ? 6 : 10;
          updateHud();
          setLog(`Ты нанёс ${{dealt}} урона и победил ${{enemyName}}! Атака выросла до ${{state.atk}}. Путь открыт!`);
          return;
        }}

        const taken = Math.max(4, state[atkKey] + Math.floor(Math.random() * 5) - 2);
        state.hp -= taken;
        updateHud();

        if (state.hp <= 0) {{
          state.hp = 0;
          state.gameOver = true;
          setLog(`Ты нанёс ${{dealt}} урона, но ${{enemyName}} ударил на ${{taken}} и одолел тебя! Нажми E / Space для рестарта.`);
          return;
        }}

        setLog(`Ты ударил ${{enemyName}} на ${{dealt}} урона (у него ${{state[hpKey]}}/${{state[maxHpKey]}} HP). Враг ответил на ${{taken}} урона (у тебя ${{state.hp}} HP). Жми E / Space для нового удара!`);
      }}

      function getNearbyPrompt() {{
        if (state.gameOver) {{
          return "[E / Space] Начать приключение заново";
        }}
        if (state.friendRescued) {{
          return "🎁 Друг рядом! Подарок вручён: Амулет Дружбы и Клинок Рассвета!";
        }}

        const {{ loc, px, py }} = state;
        if (loc === "forest") {{
          if (!state.chestOpened && dist(px, py, 52, 44) <= 22) {{
            return "[E / Space] Открыть сундук (+35 HP, +3 ATK)";
          }}
          if (!state.goblinDefeated && dist(px, py, 127, 54) <= 24) {{
            return `[E / Space] Ударить Гоблина (HP: ${{state.goblinHp}}/${{state.goblinMaxHp}})`;
          }}
          if (state.goblinDefeated && px >= 156) {{
            return "Иди правее в фиолетовый портал — переход на Мост Забвения";
          }}
        }} else if (loc === "bridge") {{
          if (!state.riddleSolved && dist(px, py, 93, 48) <= 25) {{
            if (state.riddleStep === 0) return "[E / Space] Выслушать загадку Рунического Голема";
            return "[E / Space] Ответить: «Число 6 (перевёрнутое — 9)»";
          }}
          if (state.riddleSolved && px >= 156) {{
            return "Иди правее в фиолетовый портал — переход в Зал Цитадели";
          }}
        }} else if (loc === "citadel") {{
          if (!state.bossDefeated && dist(px, py, 123, 52) <= 25) {{
            return `[E / Space] Ударить Тёмного Стража (HP: ${{state.bossHp}}/${{state.bossMaxHp}})`;
          }}
          if (state.bossDefeated && !state.friendRescued && dist(px, py, 148, 36) <= 28) {{
            return "[E / Space] Освободить друга и получить подарок!";
          }}
        }}
        return "";
      }}

      function doInteract() {{
        if (state.gameOver) {{
          state = createFreshState();
          updateHud();
          setLog("Новое приключение началось! Иди вперёд через Шепчущий Лес.");
          return;
        }}
        if (state.friendRescued) {{
          setLog("🎁 Друг стоит рядом и улыбается: «Путь пройден, а подарок уже твой!»");
          return;
        }}

        const {{ loc, px, py }} = state;
        if (loc === "forest") {{
          if (!state.chestOpened && dist(px, py, 52, 44) <= 22) {{
            state.chestOpened = true;
            state.hp = Math.min(state.maxHp, state.hp + 35);
            state.atk += 3;
            updateHud();
            setLog("Сундук открыт! Восстановлено +35 HP и получено +3 ATK. Впереди ждёт Гоблин-стражник!");
            return;
          }}
          if (!state.goblinDefeated && dist(px, py, 127, 54) <= 24) {{
            attackEnemy("Гоблин-стражник", "goblinHp", "goblinMaxHp", "goblinAtk", "goblinDefeated");
            return;
          }}
          setLog("Подойди ближе к сундуку (слева сверху) или к Гоблину (справа на тропе) и нажми E / Space.");
        }} else if (loc === "bridge") {{
          if (!state.riddleSolved && dist(px, py, 93, 48) <= 25) {{
            if (state.riddleStep === 0) {{
              state.riddleStep = 1;
              setLog("Голем: «Что становится больше, если его перевернуть вверх ногами?» Нажми E / Space для ответа.");
            }} else {{
              state.riddleSolved = true;
              state.atk += 5;
              updateHud();
              setLog("Голем: «Верно — число 6 превращается в 9! Проходи в портал справа (+5 ATK)».");
            }}
            return;
          }}
          setLog("Подойди ближе к Руническому Голему на мосту.");
        }} else if (loc === "citadel") {{
          if (!state.bossDefeated && dist(px, py, 123, 52) <= 25) {{
            attackEnemy("Тёмный Страж", "bossHp", "bossMaxHp", "bossAtk", "bossDefeated");
            return;
          }}
          if (state.bossDefeated && !state.friendRescued && dist(px, py, 148, 36) <= 28) {{
            state.friendRescued = true;
            setLog("🎉 Друг освобождён! Он выходит из клетки и дарит тебе свёрток с подарком!");
            return;
          }}
          setLog("Подойди к Тёмному Стражу или к клетке справа, чтобы освободить друга.");
        }}
      }}

      function buildCollisions(loc) {{
        const grid = Array.from({{ length: H }}, () => Array(W).fill(true));
        for (let y = 0; y < H; y++) {{
          for (let x = 0; x < W; x++) {{
            if (x < 6 || x >= W - 12 || y < 8 || y >= H - 16) {{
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
          for (let y = 48; y <= 68; y++) {{
            for (let x = W - 24; x < W - 8; x++) grid[y][x] = true;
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
          for (let y = 48; y <= 68; y++) {{
            for (let x = W - 24; x < W - 8; x++) grid[y][x] = true;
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
        for (let oy = 7; oy <= 14; oy++) {{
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
            state.px = info.portalX - 5;
            setLog("Гоблин-стражник ещё не побеждён! Подойди к нему и нажми E / Space.");
            return;
          }}
          if (state.loc === "bridge" && !state.riddleSolved) {{
            state.px = info.portalX - 5;
            setLog("Рунический Голем ещё не пропустил тебя! Подойди к нему и нажми E / Space.");
            return;
          }}
          state.loc = info.next;
          state.px = 14;
          state.py = 52;
          setLog("Портал перенёс тебя в локацию: «" + LOCS[state.loc].title + "»!");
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

      function drawHpBar(gx, gy, hp, maxHp) {{
        if (hp <= 0 || hp >= maxHp) return;
        const w = 12;
        const fill = Math.max(1, Math.round((hp / maxHp) * (w - 2)));
        rect(gx, gy - 4, w, 3, "k");
        rect(gx + 1, gy - 3, fill, 1, "r");
      }}

      // Детализированный спрайт главного героя (12x16):
      // светлые короткие волосы, круглые очки, чёрный наушник, бородка, серый пиджак в полоску, рубашка и галстук
      function drawMainHero(t) {{
        if (state.gameOver) return;
        const step = state.isMoving ? (Math.floor(t * 11) % 2) : 0;
        const idle = !state.isMoving && (Math.floor(t * 2.4) % 2 === 0) ? 1 : 0;

        const lLeg = step === 0 ? "sjd" : "k";
        const rLeg = step === 1 ? "sjd" : "k";
        const lShoe = step === 1 ? "k" : "n";
        const rShoe = step === 0 ? "k" : "n";
        const jacketColor = state.hitFlash > 0 ? "r" : "sj";
        const stripeColor = state.hitFlash > 0 ? "R" : "sjl";

        const gx = Math.round(state.px);
        const gy = Math.round(state.py) + idle;

        // Тень под героем
        rect(gx + 1, Math.round(state.py) + 14, 10, 2, "sh");

        const rows = [
          ["...", "hb", "hb", "hb", "hb", "hb", "hb", "hbd", "..."],
          ["..", "hb", "sk", "sk", "sk", "sk", "sk", "hbd", ".."],
          ["..", "ear", "glf", "gl", "glf", "sk", "glf", "gl", "glf"],
          ["..", "sk", "skd", "sk", "sk", "sk", "sk", "sk", ".."],
          ["..", "sk", "hb", "hb", "hb", "hb", "sk", "skd", ".."],
          ["..", "..", "hbd", "hb", "hb", "hbd", "..", "..", ".."],
          ["..", "c", "c", "tie", "tie", "c", "c", "..", ".."],
          [jacketColor, jacketColor, stripeColor, tie, tie, stripeColor, jacketColor, jacketColor, ".."],
          [jacketColor, stripeColor, jacketColor, "c", "c", jacketColor, stripeColor, jacketColor, ".."],
          ["sk", jacketColor, jacketColor, stripeColor, stripeColor, jacketColor, jacketColor, "sk", ".."],
          ["..", sjd, jacketColor, jacketColor, jacketColor, jacketColor, sjd, "..", ".."],
          ["..", "..", sjd, sjd, sjd, sjd, "..", "..", ".."],
          ["..", "..", lLeg, ".", ".", rLeg, "..", "..", ".."],
          ["..", "..", lShoe, ".", ".", rShoe, "..", "..", ".."]
        ];

        for (let dy = 0; dy < rows.length; dy++) {{
          for (let dx = 0; dx < rows[dy].length; dx++) {{
            const code = rows[dy][dx];
            if (code !== ".") {{
              rect(gx + dx + 1, gy + dy, 1, 1, code);
            }}
          }}
        }}
      }}

      // Детализированный спрайт друга (12x15):
      // тёмно-русые волосы с чёлкой, надрез на правой брови, высокий тёмный воротник и куртка
      function drawFriend(gx, gy, bob = 0, withGift = false) {{
        const y = Math.round(gy) + bob;
        rect(gx + 1, Math.round(gy) + 13, 10, 2, state.loc === "citadel" ? "k" : "sh");

        const friendMatrix = [
          "...fbffb....",
          "..fbfbfb....",
          "..fbffbfb...",
          "..sksksk....",
          "..fbd.sk....",
          "..sksksk....",
          "..skskd.....",
          ".fcd.fcd.fcd",
          ".fc.fc.fc.fc",
          "fcd.fc.fc.fcd",
          ".fc.fc.fc.fc",
          "..t....t....",
          "..T....T...."
        ];
        drawSprite(friendMatrix, gx, y, 0);

        // Свёрток с подарком в руках после спасения
        if (withGift) {{
          rect(gx + 9, y + 8, 4, 4, "y");
          rect(gx + 10, y + 8, 2, 4, "gift");
        }}
      }}

      function drawScene(t) {{
        const phase = Math.floor(t * 4) % 4;

        if (state.loc === "forest") {{
          rect(0, 0, W, H, "g");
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
          [[22, 26], [74, 30], [104, 24], [54, 78], [134, 76]].forEach(([rx, ry]) => {{
            rect(rx, ry, 3, 2, "S");
            rect(rx, ry, 2, 1, "c");
          }});
          for (let x = 6; x < W - 12; x++) {{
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
          const trees = [
            [10, 4], [36, 4], [62, 4], [88, 4], [114, 4], [140, 4],
            [12, 86], [38, 86], [64, 86], [90, 86], [116, 86], [142, 86]
          ];
          trees.forEach(([tx, ty], idx) => {{
            const shift = ((phase + idx) % 4 === 0) ? 1 : (((phase + idx) % 4 === 2) ? -1 : 0);
            rect(tx + 3, ty + 16, 14, 3, "sh");
            for (let dy = 9; dy < 18; dy++) {{
              for (let dx = 6; dx < 14; dx++) {{
                rect(tx + dx, ty + dy, 1, 1, dx >= 12 ? "T" : (dx === 6 ? "n" : "t"));
              }}
            }}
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
          for (let y = 48; y <= 68; y++) {{
            for (let x = W - 18; x < W - 12; x++) {{
              rect(x, y, 1, 1, (y + x + phase) % 2 === 0 ? "M" : "m");
            }}
          }}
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

          if (!state.goblinDefeated) {{
            rect(121, 64, 13, 2, "sh");
            const bob = phase % 2 === 0 ? 1 : 0;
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
            drawSprite(goblin, 122, 52, bob);
            drawHpBar(122, 50 + bob, state.goblinHp, state.goblinMaxHp);
          }}

        }} else if (state.loc === "bridge") {{
          rect(0, 0, W, H, "g");
          for (let y = 0; y < H; y += 2) {{
            for (let x = 0; x < W; x += 2) {{
              if ((x + y * 3) % 17 === 0) rect(x, y, 2, 1, "G");
              else if ((x * 3 + y) % 21 === 0) rect(x, y, 1, 2, "d");
            }}
          }}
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
          for (let x = 6; x < 76; x++) {{
            for (let dy = -6; dy <= 6; dy++) {{
              rect(x, 59 + dy, 1, 1, Math.abs(dy) === 6 ? "P" : ((x + dy) % 11 === 0 ? "P" : "p"));
            }}
          }}
          for (let x = 116; x < W - 12; x++) {{
            for (let dy = -6; dy <= 6; dy++) {{
              rect(x, 59 + dy, 1, 1, Math.abs(dy) === 6 ? "P" : ((x + dy) % 11 === 0 ? "P" : "p"));
            }}
          }}
          for (let y = 50; y <= 66; y++) {{
            for (let x = 74; x <= 117; x++) {{
              const rail = y === 50 || y === 66;
              rect(x, y, 1, 1, rail ? "B" : (x % 4 === 0 ? "B" : "b"));
            }}
          }}
          for (let y = 48; y <= 68; y++) {{
            for (let x = W - 18; x < W - 12; x++) {{
              rect(x, y, 1, 1, (y + x + phase) % 2 === 0 ? "M" : "m");
            }}
          }}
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
          for (let x = 12; x < 146; x++) {{
            for (let dy = -5; dy <= 5; dy++) {{
              const yy = 60 + dy;
              rect(x, yy, 1, 1, Math.abs(dy) === 5 ? "y" : (Math.abs(dy) === 4 ? "R" : "r"));
            }}
          }}
          [26, 56, 86, 116, 140].forEach((fx, idx) => {{
            const fl = (phase + idx) % 2;
            rect(fx - 1, 10, 3, 2, "T");
            rect(fx, 8, 1, 2, fl === 0 ? "O" : "o");
            rect(fx, 7, 1, 1, fl === 0 ? "y" : "O");
          }});

          // Клетка в Зале Цитадели (прутья открываются после спасения друга)
          for (let y = 26; y <= 50; y++) {{
            for (let x = 146; x <= 172; x++) {{
              if (y === 26 || y === 50 || x === 146 || x === 172) {{
                rect(x, y, 1, 1, "y");
              }} else if (!state.friendRescued && x % 4 === 0) {{
                rect(x, y, 1, 1, "c");
              }}
            }}
          }}

          const friendBob = phase % 2 === 0 ? 1 : 0;
          if (!state.friendRescued) {{
            drawFriend(154, 34, friendBob, false);
          }} else {{
            drawFriend(136, 48, friendBob, true);
          }}

          if (!state.bossDefeated) {{
            rect(117, 62, 15, 2, "k");
            const bob = phase % 2 === 1 ? 1 : 0;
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
            drawSprite(boss, 118, 49, bob);
            drawHpBar(118, 47 + bob, state.bossHp, state.bossMaxHp);
          }}
        }}
      }}

      let last = performance.now();
      drawScene(0);
      drawMainHero(0);

      function frame(now) {{
        const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000));
        last = now;
        state.animTime += dt;
        if (state.hitFlash > 0) state.hitFlash = Math.max(0, state.hitFlash - dt);

        const up = keys.has("ArrowUp");
        const down = keys.has("ArrowDown");
        const left = keys.has("ArrowLeft");
        const right = keys.has("ArrowRight");

        const vx = (right ? 1 : 0) - (left ? 1 : 0);
        const vy = (down ? 1 : 0) - (up ? 1 : 0);
        state.isMoving = !state.gameOver && (vx !== 0 || vy !== 0);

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
        drawMainHero(state.animTime);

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
