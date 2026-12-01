import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Dungeons and Vanya",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    #MainMenu, header, footer {visibility: hidden;}
    .stApp {
        background-color: #090a10;
        overflow: hidden;
    }
    .main .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100vw !important;
        width: 100vw !important;
        height: 100vh !important;
    }
    iframe {
        display: block;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

game_html = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <title>Dungeons and Vanya</title>
  <style>
    * {
      box-sizing: border-box;
      user-select: none;
    }
    html, body {
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      background: #090a10;
      color: #f4f1ea;
      font-family: 'Courier New', Courier, monospace;
      overflow: hidden;
    }
    .game-shell {
      position: relative;
      width: 100vw;
      height: 100vh;
      display: flex;
      flex-direction: column;
      background: #121524;
      border: 3px solid #6d532b;
    }
    .game-shell.expanded {
      position: fixed;
      inset: 0;
      z-index: 9999;
      width: 100vw;
      height: 100vh;
    }
    .hud-top {
      height: 46px;
      background: #191c2e;
      border-bottom: 2px solid #8c6a37;
      padding: 0 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      font-weight: bold;
      font-size: 14px;
      flex-shrink: 0;
    }
    .hud-group {
      display: flex;
      align-items: center;
      gap: 12px;
    }
    .hearts {
      font-size: 17px;
      letter-spacing: 2px;
    }
    .loc-label {
      color: #e6b85c;
      text-transform: uppercase;
    }
    .stat-pill {
      background: #0f121f;
      border: 2px solid #5a4628;
      padding: 3px 10px;
      color: #b8e986;
      font-size: 13px;
    }
    .viewport {
      position: relative;
      flex: 1;
      width: 100%;
      background: #0b0d17;
      display: flex;
      justify-content: center;
      align-items: center;
      overflow: hidden;
    }
    canvas {
      width: 100%;
      height: 100%;
      object-fit: contain;
      image-rendering: pixelated;
      image-rendering: crisp-edges;
      outline: none;
    }

    .overlay {
      position: absolute;
      inset: 0;
      background: rgba(9, 11, 18, 0.94);
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      padding: 24px;
      z-index: 20;
    }
    .hidden {
      display: none !important;
    }

    /* Фон главного меню в стиле D&D */
    .dnd-menu-bg {
      background-color: #141118;
      background-image:
        radial-gradient(circle at 50% 42%, rgba(168, 112, 36, 0.22), rgba(20, 17, 24, 0.92) 62%),
        repeating-linear-gradient(
          0deg,
          rgba(255, 220, 150, 0.03) 0px,
          rgba(255, 220, 150, 0.03) 4px,
          transparent 4px,
          transparent 16px
        ),
        repeating-linear-gradient(
          90deg,
          rgba(255, 220, 150, 0.03) 0px,
          rgba(255, 220, 150, 0.03) 4px,
          transparent 4px,
          transparent 16px
        );
      box-shadow: inset 0 0 90px #000000;
    }
    .dnd-crest-line {
      width: min(560px, 80vw);
      height: 4px;
      background: #8c6a37;
      box-shadow: 0 4px 0 #000000;
      margin: 10px 0 26px 0;
    }
    .pixel-title {
      font-size: clamp(30px, 5.4vw, 66px);
      font-weight: 900;
      text-align: center;
      line-height: 1.12;
      letter-spacing: 4px;
      color: #f0be59;
      text-shadow:
        3px 3px 0px #5e1924,
        6px 6px 0px #000000;
      text-transform: uppercase;
      margin: 0;
    }

    .dnd-btn {
      font-family: 'Courier New', Courier, monospace;
      font-weight: bold;
      font-size: 17px;
      letter-spacing: 1px;
      padding: 13px 30px;
      background: #6b1d28;
      color: #f7e3b0;
      border: 3px solid #e6b85c;
      box-shadow: 4px 4px 0px #000000;
      cursor: pointer;
    }
    .dnd-btn:hover {
      background: #8c2735;
      color: #ffffff;
    }
    .dnd-btn:active {
      transform: translate(2px, 2px);
      box-shadow: 1px 1px 0px #000000;
    }
    .dnd-btn:disabled {
      opacity: 0.45;
      cursor: not-allowed;
    }

    .scene-card {
      width: min(860px, 94vw);
      background: #171b2e;
      border: 3px solid #e6b85c;
      box-shadow: 7px 7px 0px #000000;
      padding: 20px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }
    .scene-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #5a4628;
      padding-bottom: 8px;
      color: #e6b85c;
      font-size: 17px;
      font-weight: bold;
    }
    .portrait-stage {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 28px;
      background: #0e111f;
      border: 2px solid #493b26;
      padding: 14px;
      min-height: 185px;
    }
    .portrait-canvas {
      width: 170px;
      height: 170px;
      image-rendering: pixelated;
      image-rendering: crisp-edges;
    }
    .dialogue-box {
      background: #0c0f1c;
      border: 2px solid #8c6a37;
      padding: 14px 16px;
      font-size: 16px;
      line-height: 1.5;
      color: #f4f1ea;
      min-height: 74px;
    }

    .dice-arena {
      display: flex;
      justify-content: space-around;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
      background: #101424;
      border: 2px solid #493b26;
      padding: 12px;
    }
    .dice-box {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
    }
    .d20 {
      width: 66px;
      height: 66px;
      background: #9e2736;
      border: 3px solid #e6b85c;
      display: flex;
      justify-content: center;
      align-items: center;
      font-size: 25px;
      font-weight: 900;
      color: #ffffff;
      clip-path: polygon(50% 0%, 95% 25%, 95% 75%, 50% 100%, 5% 75%, 5% 25%);
    }
    .d20.enemy {
      background: #4b2863;
    }
    .d20.rolling {
      animation: diceShake 0.14s infinite;
    }
    @keyframes diceShake {
      0% { transform: rotate(-10deg) scale(1.06); }
      50% { transform: rotate(10deg) scale(0.96); }
      100% { transform: rotate(-6deg) scale(1.04); }
    }

    .answers-grid {
      display: grid;
      grid-template-columns: 1fr;
      gap: 10px;
    }
    .ans-btn {
      text-align: left;
      padding: 11px 16px;
      font-size: 15px;
    }

    .coupon-box {
      background: #241322;
      border: 3px dashed #e6b85c;
      padding: 16px;
      text-align: center;
      color: #fff3c4;
      box-shadow: 4px 4px 0 #000;
    }
    .coupon-title {
      font-size: 20px;
      font-weight: bold;
      color: #ff7597;
      margin-bottom: 6px;
    }

    .floating-hint {
      position: absolute;
      left: 50%;
      bottom: 16px;
      transform: translateX(-50%);
      background: rgba(14, 17, 29, 0.95);
      border: 2px solid #e6b85c;
      box-shadow: 3px 3px 0 #000;
      color: #fff3c4;
      padding: 8px 16px;
      font-size: 14px;
      font-weight: bold;
      pointer-events: none;
      z-index: 10;
    }
    .hud-bottom {
      height: 56px;
      background: #191c2e;
      border-top: 2px solid #8c6a37;
      padding: 0 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-shrink: 0;
    }
    .log-line {
      font-size: 13px;
      color: #eef3ff;
      flex: 1;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .controls-bar {
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .mini-btn {
      font-family: monospace;
      font-weight: bold;
      font-size: 13px;
      padding: 6px 12px;
      background: #242d4d;
      color: #f7e3b0;
      border: 2px solid #8c6a37;
      box-shadow: 2px 2px 0 #000;
      cursor: pointer;
    }
    .mini-btn:hover {
      background: #364473;
      color: #ffffff;
    }
  </style>
</head>
<body>
  <div class="game-shell" id="gameShell">
    <div class="hud-top">
      <div class="hud-group">
        <span class="loc-label" id="locLabel">DUNGEONS AND VANYA</span>
        <span class="hearts" id="heartsDisplay">❤️❤️❤️</span>
      </div>
      <div class="hud-group">
        <span class="stat-pill" id="hpPill">HP: 100/100</span>
        <span class="stat-pill" id="atkPill">БОНУС АТАКИ: +2</span>
        <button class="mini-btn" id="btnFullscreen" type="button">⛶ Полный экран</button>
      </div>
    </div>

    <div class="viewport" id="viewport">
      <canvas id="gameCanvas" width="240" height="135" tabindex="0"></canvas>
      <div class="floating-hint hidden" id="floatingHint"></div>

      <!-- ГЛАВНОЕ МЕНЮ -->
      <div class="overlay dnd-menu-bg" id="titleOverlay">
        <h1 class="pixel-title">DUNGEONS AND VANYA</h1>
        <div class="dnd-crest-line"></div>
        <button class="dnd-btn" id="btnStartGame" type="button">▶ Начать игру</button>
      </div>

      <!-- КАТ-СЦЕНЫ -->
      <div class="overlay hidden" id="cutsceneOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span id="cutsceneTitle">ПРОЛОГ</span>
            <span id="cutsceneStep">1 / 2</span>
          </div>
          <div class="portrait-stage">
            <canvas class="portrait-canvas" id="cutsceneCanvas" width="96" height="48" style="width: 340px; height: 170px;"></canvas>
          </div>
          <div class="dialogue-box" id="cutsceneText"></div>
          <div id="couponContainer" class="hidden">
            <div class="coupon-box">
              <div class="coupon-title">🎟️ КУПОН НА БЕСКОНЕЧНОЕ КОЛИЧЕСТВО ПОЦЕЛУЕВ 💋</div>
              <div>Выдан отважному Ване за спасение Артёма из лап Злого Колдуна. Действует вечно!</div>
            </div>
          </div>
          <div style="display: flex; justify-content: flex-end;">
            <button class="dnd-btn" id="btnCutsceneNext" type="button">Далее ➔</button>
          </div>
        </div>
      </div>

      <!-- БОЙ D20 -->
      <div class="overlay hidden" id="combatOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span id="combatEnemyName">СХВАТКА</span>
            <span id="combatStatusHp">Враг HP: 34/34 | Жизни: ❤️❤️❤️</span>
          </div>
          <div class="portrait-stage">
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatHeroCanvas" width="48" height="48"></canvas>
              <div style="color: #9be7ff; font-weight: bold; margin-top: 4px;" id="combatHeroHpLabel">Ваня: 100 HP</div>
            </div>
            <div style="font-size: 28px; font-weight: bold; color: #e6b85c;">VS</div>
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatEnemyCanvas" width="48" height="48"></canvas>
              <div style="color: #ff7597; font-weight: bold; margin-top: 4px;" id="combatEnemyHpLabel">Враг: 34 HP</div>
            </div>
          </div>
          <div class="dice-arena">
            <div class="dice-box">
              <div class="d20" id="playerDie">d20</div>
              <span style="font-size: 13px; color: #9be7ff;">Кубик Вани</span>
            </div>
            <button class="dnd-btn" id="btnRollDice" type="button">🎲 Бросить кубик (d20)</button>
            <div class="dice-box">
              <div class="d20 enemy" id="enemyDie">?</div>
              <span style="font-size: 13px; color: #ff7597;">Кубик Врага</span>
            </div>
          </div>
          <div class="dialogue-box" id="combatLog">
            Ваня обнажает меч! Брось кубик d20 для атаки.
          </div>
        </div>
      </div>

      <!-- ЗАГАДКИ -->
      <div class="overlay hidden" id="riddleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>🗿 ЗАГАДКИ РУНИЧЕСКОГО ГОЛЕМА</span>
            <span id="riddleCounter">Загадка 1 из 2</span>
          </div>
          <div class="dialogue-box" id="riddleQuestion"></div>
          <div class="answers-grid" id="riddleAnswers"></div>
        </div>
      </div>
    </div>

    <div class="hud-bottom">
      <div class="log-line" id="bottomLog">
        Стрелки (↑ ↓ ← →) — движение, [E / Space] — действие.
      </div>
      <div class="controls-bar">
        <button class="mini-btn" id="mUp" type="button">↑</button>
        <button class="mini-btn" id="mLeft" type="button">←</button>
        <button class="mini-btn" id="mDown" type="button">↓</button>
        <button class="mini-btn" id="mRight" type="button">→</button>
        <button class="mini-btn" id="mAct" type="button">✨ E</button>
      </div>
    </div>
  </div>

  <script>
    (function() {
      const bottomLog = document.getElementById("bottomLog");
      function setLog(txt) {
        if (bottomLog) bottomLog.textContent = txt;
      }

      window.addEventListener("error", function(e) {
        setLog("Ошибка: " + (e.message || "сбой скрипта"));
      });

      const gameShell = document.getElementById("gameShell");
      const canvas = document.getElementById("gameCanvas");
      const ctx = canvas.getContext("2d");
      ctx.imageSmoothingEnabled = false;

      const W = 240;
      const H = 135;

      const PAL = {
        g: "#2b8a49", G: "#4eb867", d: "#1b5735", sh: "#133622",
        t: "#874f33", T: "#5c3326", p: "#d6b37e", P: "#a88356",
        w: "#226ba6", W: "#5eb8e8", c: "#f4f4f4", b: "#9c6538",
        B: "#6b3e21", s: "#49536e", S: "#7b89ad", k: "#1a1e2e",
        o: "#eb7852", O: "#ffb55e", y: "#ffcd75", Y: "#d99b38",
        r: "#c43648", R: "#8f2232", m: "#833696", M: "#c26ee0",
        b2: "#41a6f6", n: "#382820", lava: "#ff5522", lava2: "#ffaa22",
        hb: "#e3c598", hbd: "#b59367", sk: "#f2c69b", skd: "#c9966b",
        gl: "#9be7ff", glf: "#241916", ear: "#11131a",
        sj: "#565c6e", sjd: "#383d4b", sjl: "#767e94", tie: "#171a24",
        sw: "#e6f2ff", fb: "#5e432c", fbd: "#3a2718", fc: "#181b26",
        fcd: "#2c3145", eye: "#4a6b5d", lip: "#d98282", heart: "#ff4d6d"
      };

      const LOCATIONS = {
        forest:  { name: "1/5: ШЕПЧУЩИЙ ЛЕС",       next: "ruins",   portalX: 218, yMin: 52, yMax: 78 },
        ruins:   { name: "2/5: РУИНЫ ДРЕВНИХ",      next: "bridge",  portalX: 218, yMin: 52, yMax: 78 },
        bridge:  { name: "3/5: МОСТ ЗАБВЕНИЯ",      next: "cavern",  portalX: 218, yMin: 52, yMax: 78 },
        cavern:  { name: "4/5: ЛАВОВЫЕ ПЕЩЕРЫ",    next: "citadel", portalX: 218, yMin: 52, yMax: 78 },
        citadel: { name: "5/5: ТРОННЫЙ ЗАЛ ЦИТАДЕЛИ", next: null,      portalX: null, yMin: 0, yMax: 0 }
      };

      const RIDDLES = [
        {
          q: "Загадка 1: Что Артём сказал тебе в первые минуты вашей встречи?",
          options: ["Видишь я не скуф", "Как дела", "Ты че подстригся?"],
          correct: 2
        },
        {
          q: "Загадка 2: Что Артёму нравится в тебе больше всего?",
          options: ["Глаза", "Живот", "Руки"],
          correct: 1
        }
      ];

      let state = null;
      const keys = new Set();
      let activeOverlay = "title";
      let cutsceneQueue = [];
      let cutsceneIndex = 0;
      let cutsceneMode = "intro";
      let currentEnemy = null;
      let isRolling = false;
      let currentRiddleIdx = 0;

      function resetGame() {
        state = {
          loc: "forest",
          px: 18,
          py: 60,
          lives: 3,
          hp: 100,
          maxHp: 100,
          atkBonus: 2,
          animTime: 0,
          isMoving: false,
          chest1Opened: false,
          chest2Opened: false,
          goblinDefeated: false,
          skeletonDefeated: false,
          riddlesSolved: false,
          demonDefeated: false,
          sorcererDefeated: false,
          artemRescued: false
        };
        updateHud();
      }

      resetGame();

      const locLabel = document.getElementById("locLabel");
      const heartsDisplay = document.getElementById("heartsDisplay");
      const hpPill = document.getElementById("hpPill");
      const atkPill = document.getElementById("atkPill");
      const floatingHint = document.getElementById("floatingHint");

      const titleOverlay = document.getElementById("titleOverlay");
      const cutsceneOverlay = document.getElementById("cutsceneOverlay");
      const combatOverlay = document.getElementById("combatOverlay");
      const riddleOverlay = document.getElementById("riddleOverlay");

      function updateHud() {
        locLabel.textContent = activeOverlay === "title" ? "DUNGEONS AND VANYA" : LOCATIONS[state.loc].name;
        let h = "";
        for (let i = 0; i < 3; i++) h += i < state.lives ? "❤️" : "🖤";
        heartsDisplay.textContent = h;
        hpPill.textContent = "HP: " + Math.max(0, state.hp) + "/" + state.maxHp;
        atkPill.textContent = "БОНУС АТАКИ: +" + state.atkBonus;
      }

      function focusCanvas() {
        try { canvas.focus({ preventScroll: true }); } catch (err) { canvas.focus(); }
      }

      // Полноэкранный режим с fallback-расширением
      document.getElementById("btnFullscreen").addEventListener("click", function() {
        const target = gameShell;
        const isFs = Boolean(document.fullscreenElement || document.webkitFullscreenElement);
        if (!isFs && target.requestFullscreen) {
          target.requestFullscreen().then(function() {
            gameShell.classList.add("expanded");
          }).catch(function() {
            gameShell.classList.toggle("expanded");
          });
        } else if (isFs && document.exitFullscreen) {
          document.exitFullscreen().then(function() {
            gameShell.classList.remove("expanded");
          }).catch(function() {
            gameShell.classList.remove("expanded");
          });
        } else {
          gameShell.classList.toggle("expanded");
        }
        focusCanvas();
      });

      function drawDetailedVanyaPortrait(targetCtx, ox, oy, t, withSword) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        p(10, 29, 28, 18, "sj");
        p(14, 29, 1, 18, "sjl");
        p(19, 29, 1, 18, "sjl");
        p(28, 29, 1, 18, "sjl");
        p(33, 29, 1, 18, "sjl");
        p(10, 29, 2, 18, "sjd");
        p(36, 29, 2, 18, "sjd");
        p(19, 28, 10, 7, "c");
        p(22, 29, 4, 15, "tie");
        p(23, 31, 2, 2, "sjl");
        p(20, 24, 8, 5, "skd");
        p(15, 6, 18, 5, "hb");
        p(14, 8, 20, 4, "hb");
        p(14, 8, 2, 6, "hbd");
        p(32, 8, 2, 6, "hbd");
        p(15, 11, 18, 14, "sk");
        p(15, 19, 2, 5, "skd");
        p(31, 19, 2, 5, "skd");
        p(13, 15, 3, 4, "ear");
        p(14, 16, 1, 2, "sjl");
        p(16, 13, 7, 5, "glf");
        p(17, 14, 5, 3, "gl");
        p(18, 14, 2, 1, "c");
        p(23, 15, 2, 1, "glf");
        p(25, 13, 7, 5, "glf");
        p(26, 14, 5, 3, "gl");
        p(27, 14, 2, 1, "c");
        p(19, 20, 10, 2, "hbd");
        p(20, 22, 8, 3, "hb");
        p(21, 24, 6, 2, "hbd");

        if (withSword) {
          const swBob = (Math.floor(t * 6) % 2) * -1;
          targetCtx.fillStyle = PAL.Y;
          targetCtx.fillRect(ox + 39, oy + 26 + swBob, 6, 2);
          targetCtx.fillStyle = PAL.t;
          targetCtx.fillRect(ox + 41, oy + 28 + swBob, 2, 5);
          targetCtx.fillStyle = PAL.sw;
          targetCtx.fillRect(ox + 41, oy + 8 + swBob, 2, 18);
          targetCtx.fillStyle = PAL.c;
          targetCtx.fillRect(ox + 41, oy + 8 + swBob, 1, 16);
        }
      }

      function drawDetailedArtemPortrait(targetCtx, ox, oy, t) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        p(9, 24, 30, 23, "fc");
        p(12, 22, 24, 7, "fcd");
        p(14, 23, 20, 5, "fc");
        p(11, 25, 3, 18, "fcd");
        p(34, 25, 3, 18, "fcd");
        p(15, 10, 18, 14, "sk");
        p(15, 18, 2, 5, "skd");
        p(31, 18, 2, 5, "skd");
        p(14, 5, 20, 6, "fb");
        p(13, 8, 22, 4, "fb");
        p(15, 10, 6, 3, "fbd");
        p(21, 10, 5, 2, "fb");
        p(27, 10, 5, 2, "fbd");
        p(16, 13, 3, 1, "fbd");
        p(20, 13, 2, 1, "fbd");
        p(26, 13, 6, 1, "fbd");
        p(17, 15, 3, 2, "eye");
        p(18, 15, 1, 1, "c");
        p(28, 15, 3, 2, "eye");
        p(29, 15, 1, 1, "c");
        p(21, 20, 6, 2, "lip");
      }

      function drawEnemyPortrait(targetCtx, type, t) {
        targetCtx.clearRect(0, 0, 48, 48);
        const bob = Math.floor(t * 4) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(x, y + bob, w, h);
        }
        if (type === "goblin") {
          p(14, 10, 20, 16, "g");
          p(8, 14, 6, 4, "G");
          p(34, 14, 6, 4, "G");
          p(17, 15, 4, 3, "r");
          p(27, 15, 4, 3, "r");
          p(18, 21, 12, 2, "c");
          p(12, 26, 24, 18, "t");
        } else if (type === "skeleton") {
          p(15, 8, 18, 15, "c");
          p(17, 13, 4, 4, "k");
          p(27, 13, 4, 4, "k");
          p(18, 21, 12, 3, "S");
          p(14, 25, 20, 18, "S");
          p(18, 28, 12, 2, "c");
          p(18, 33, 12, 2, "c");
        } else if (type === "demon") {
          p(12, 6, 4, 7, "y");
          p(32, 6, 4, 7, "y");
          p(14, 11, 20, 16, "r");
          p(17, 15, 4, 3, "O");
          p(27, 15, 4, 3, "O");
          p(11, 27, 26, 18, "R");
        } else {
          p(16, 4, 16, 8, "m");
          p(12, 10, 24, 3, "M");
          p(15, 13, 18, 13, "skd");
          p(17, 16, 4, 2, "r");
          p(27, 16, 4, 2, "r");
          p(11, 26, 26, 20, "m");
          p(21, 26, 6, 20, "y");
        }
      }

      function startCutscene(mode, slides) {
        cutsceneMode = mode;
        cutsceneQueue = slides;
        cutsceneIndex = 0;
        activeOverlay = "cutscene";
        titleOverlay.classList.add("hidden");
        combatOverlay.classList.add("hidden");
        riddleOverlay.classList.add("hidden");
        cutsceneOverlay.classList.remove("hidden");
        renderCutsceneSlide();
        updateHud();
      }

      function renderCutsceneSlide() {
        const slide = cutsceneQueue[cutsceneIndex];
        document.getElementById("cutsceneTitle").textContent = slide.title;
        document.getElementById("cutsceneStep").textContent = (cutsceneIndex + 1) + " / " + cutsceneQueue.length;
        document.getElementById("cutsceneText").textContent = slide.text;
        const couponEl = document.getElementById("couponContainer");
        if (slide.showCoupon) couponEl.classList.remove("hidden");
        else couponEl.classList.add("hidden");
      }

      document.getElementById("btnCutsceneNext").addEventListener("click", function() {
        cutsceneIndex++;
        if (cutsceneIndex < cutsceneQueue.length) {
          renderCutsceneSlide();
        } else {
          cutsceneOverlay.classList.add("hidden");
          if (cutsceneMode === "intro") {
            activeOverlay = "play";
            updateHud();
            setLog("Путь начался! Двигайся стрелками (↑ ↓ ← →) и нажимай E / Space у объектов.");
            focusCanvas();
          } else if (cutsceneMode === "finale") {
            resetGame();
            activeOverlay = "title";
            updateHud();
            titleOverlay.classList.remove("hidden");
          }
        }
      });

      document.getElementById("btnStartGame").addEventListener("click", function() {
        resetGame();
        startCutscene("intro", [
          {
            title: "ПРОЛОГ",
            scene: "vanya_alone",
            text: "О нет, Артёма похитил злой колдун, я должен спасти его... Ваня поправляет очки и готовится к пути."
          },
          {
            title: "КЛИНОК В РУКЕ",
            scene: "vanya_sword",
            text: "Ваня сжимает меч: «Впереди пять локаций, загадки Голема и броски кубика d20. Я вызволю Артёма!»"
          }
        ]);
      });

      function openCombat(enemyConfig) {
        currentEnemy = Object.assign({}, enemyConfig);
        activeOverlay = "combat";
        combatOverlay.classList.remove("hidden");
        document.getElementById("combatEnemyName").textContent = "СХВАТКА: " + currentEnemy.name.toUpperCase();
        document.getElementById("playerDie").textContent = "d20";
        document.getElementById("enemyDie").textContent = "?";
        document.getElementById("combatLog").textContent = "У Вани в руке меч! Брось кубик d20 для атаки.";
        document.getElementById("btnRollDice").disabled = false;
        updateCombatLabels();
      }

      function updateCombatLabels() {
        if (!currentEnemy) return;
        let h = "";
        for (let i = 0; i < 3; i++) h += i < state.lives ? "❤️" : "🖤";
        document.getElementById("combatStatusHp").textContent =
          "Враг HP: " + Math.max(0, currentEnemy.hp) + "/" + currentEnemy.maxHp + " | Жизни: " + h;
        document.getElementById("combatHeroHpLabel").textContent = "Ваня: " + Math.max(0, state.hp) + " HP";
        document.getElementById("combatEnemyHpLabel").textContent =
          currentEnemy.name + ": " + Math.max(0, currentEnemy.hp) + " HP";
        updateHud();
      }

      document.getElementById("btnRollDice").addEventListener("click", function() {
        if (isRolling || !currentEnemy) return;
        isRolling = true;
        const btn = document.getElementById("btnRollDice");
        const pDieEl = document.getElementById("playerDie");
        const eDieEl = document.getElementById("enemyDie");
        btn.disabled = true;
        pDieEl.classList.add("rolling");
        eDieEl.classList.add("rolling");

        let ticks = 0;
        const timer = setInterval(function() {
          pDieEl.textContent = Math.floor(Math.random() * 20) + 1;
          eDieEl.textContent = Math.floor(Math.random() * 20) + 1;
          ticks++;
          if (ticks >= 10) {
            clearInterval(timer);
            pDieEl.classList.remove("rolling");
            eDieEl.classList.remove("rolling");

            const pRoll = Math.floor(Math.random() * 20) + 1;
            const eRoll = Math.floor(Math.random() * 20) + 1;
            pDieEl.textContent = pRoll;
            eDieEl.textContent = eRoll;

            let pDmg = pRoll + state.atkBonus;
            if (pRoll === 20) pDmg *= 2;
            if (pRoll === 1) pDmg = 3;

            currentEnemy.hp -= pDmg;
            updateCombatLabels();

            if (currentEnemy.hp <= 0) {
              document.getElementById("combatLog").textContent =
                "🎲 Ваня выбросил " + pRoll + " (урон " + pDmg + ") и победил врага: " + currentEnemy.name + "!";
              state[currentEnemy.flag] = true;
              state.atkBonus += 2;
              updateHud();
              setTimeout(function() {
                combatOverlay.classList.add("hidden");
                activeOverlay = "play";
                isRolling = false;
                setLog("Победа! Проходи в портал справа.");
                focusCanvas();
              }, 1000);
              return;
            }

            let eDmg = Math.max(4, Math.floor(eRoll * 0.8) + currentEnemy.atk);
            if (eRoll === 20) eDmg += 8;
            if (eRoll === 1) eDmg = 2;

            state.hp -= eDmg;
            updateCombatLabels();

            if (state.hp <= 0) {
              state.lives -= 1;
              updateCombatLabels();
              if (state.lives > 0) {
                state.hp = state.maxHp;
                updateCombatLabels();
                document.getElementById("combatLog").textContent =
                  "🎲 Ваня нанёс " + pDmg + ", но враг выбросил " + eRoll + " (-" + eDmg +
                  " HP). Потеряна жизнь! Осталось " + state.lives + " ❤️. Бросай кубик снова!";
                btn.disabled = false;
                isRolling = false;
              } else {
                document.getElementById("combatLog").textContent =
                  "💀 Враг выбросил " + eRoll + " и нанёс смертельный удар! Все 3 жизни потеряны — возврат в начало.";
                setTimeout(function() {
                  combatOverlay.classList.add("hidden");
                  isRolling = false;
                  resetGame();
                  activeOverlay = "title";
                  updateHud();
                  titleOverlay.classList.remove("hidden");
                }, 1500);
              }
              return;
            }

            document.getElementById("combatLog").textContent =
              "🎲 Ваня выбросил " + pRoll + " (-" + pDmg + " врагу), враг выбросил " + eRoll + " (-" + eDmg + " тебе).";
            btn.disabled = false;
            isRolling = false;
          }
        }, 65);
      });

      function openRiddleModal() {
        activeOverlay = "riddle";
        currentRiddleIdx = 0;
        riddleOverlay.classList.remove("hidden");
        renderRiddle();
      }

      function renderRiddle() {
        const item = RIDDLES[currentRiddleIdx];
        document.getElementById("riddleCounter").textContent = "Загадка " + (currentRiddleIdx + 1) + " из " + RIDDLES.length;
        document.getElementById("riddleQuestion").textContent = item.q;
        const grid = document.getElementById("riddleAnswers");
        grid.innerHTML = "";
        item.options.forEach(function(opt, idx) {
          const b = document.createElement("button");
          b.type = "button";
          b.className = "dnd-btn ans-btn";
          b.textContent = opt;
          b.addEventListener("click", function() {
            if (idx === item.correct) {
              currentRiddleIdx++;
              if (currentRiddleIdx < RIDDLES.length) {
                renderRiddle();
              } else {
                state.riddlesSolved = true;
                state.atkBonus += 3;
                updateHud();
                riddleOverlay.classList.add("hidden");
                activeOverlay = "play";
                setLog("Обе загадки разгаданы! Путь дальше открыт (+3 к бонусу атаки).");
                focusCanvas();
              }
            } else {
              document.getElementById("riddleQuestion").textContent = "Неверный ответ, попробуй ещё раз! " + item.q;
            }
          });
          grid.appendChild(b);
        });
      }

      window.addEventListener("keydown", function(e) {
        if (activeOverlay !== "play") return;
        const k = e.key;
        if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", " ", "e", "E"].includes(k)) {
          e.preventDefault();
        }
        if ((k === "e" || k === "E" || k === " ") && !e.repeat) {
          handleInteract();
          return;
        }
        keys.add(k);
      });

      window.addEventListener("keyup", function(e) {
        keys.delete(e.key);
      });

      function bindMobileBtn(id, keyName) {
        const el = document.getElementById(id);
        el.addEventListener("pointerdown", function(e) {
          e.preventDefault();
          if (activeOverlay === "play") keys.add(keyName);
        });
        window.addEventListener("pointerup", function() { keys.delete(keyName); });
      }
      bindMobileBtn("mUp", "ArrowUp");
      bindMobileBtn("mDown", "ArrowDown");
      bindMobileBtn("mLeft", "ArrowLeft");
      bindMobileBtn("mRight", "ArrowRight");
      document.getElementById("mAct").addEventListener("click", function() {
        if (activeOverlay === "play") handleInteract();
      });

      function dist(x1, y1, x2, y2) {
        return Math.hypot(x1 - x2, y1 - y2);
      }

      function getHintText() {
        if (activeOverlay !== "play") return "";
        const loc = state.loc;
        const px = state.px;
        const py = state.py;
        if (loc === "forest") {
          if (!state.chest1Opened && dist(px, py, 64, 46) <= 24) return "[E / Space] Открыть сундук (+25 HP, +2 Атака)";
          if (!state.goblinDefeated && dist(px, py, 160, 62) <= 26) return "[E / Space] Бой с Лесным Гоблином (d20)";
          if (state.goblinDefeated && px >= 198) return "Иди правее в портал ➔ Руины Древних";
        } else if (loc === "ruins") {
          if (!state.skeletonDefeated && dist(px, py, 145, 62) <= 26) return "[E / Space] Бой со Скелетом-Стражем (d20)";
          if (state.skeletonDefeated && px >= 198) return "Иди правее в портал ➔ Мост Забвения";
        } else if (loc === "bridge") {
          if (!state.riddlesSolved && dist(px, py, 120, 56) <= 28) return "[E / Space] Ответить на загадки Голема";
          if (state.riddlesSolved && px >= 198) return "Иди правее в портал ➔ Лавовые Пещеры";
        } else if (loc === "cavern") {
          if (!state.chest2Opened && dist(px, py, 76, 44) <= 24) return "[E / Space] Открыть сундук (+40 HP, +3 Атака)";
          if (!state.demonDefeated && dist(px, py, 162, 62) <= 26) return "[E / Space] Бой с Огненным Демоном (d20)";
          if (state.demonDefeated && px >= 198) return "Иди правее в портал ➔ Тронный Зал Цитадели";
        } else if (loc === "citadel") {
          if (!state.sorcererDefeated && dist(px, py, 144, 62) <= 28) return "[E / Space] Битва со Злым Колдуном (d20)";
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 184, 42) <= 32) {
            return "[E / Space] Спасти Артёма!";
          }
        }
        return "";
      }

      function handleInteract() {
        const loc = state.loc;
        const px = state.px;
        const py = state.py;
        if (loc === "forest") {
          if (!state.chest1Opened && dist(px, py, 64, 46) <= 24) {
            state.chest1Opened = true;
            state.hp = Math.min(state.maxHp, state.hp + 25);
            state.atkBonus += 2;
            updateHud();
            setLog("Сундук открыт! +25 HP и +2 к бонусу атаки.");
            return;
          }
          if (!state.goblinDefeated && dist(px, py, 160, 62) <= 26) {
            openCombat({ name: "Лесной Гоблин", type: "goblin", hp: 34, maxHp: 34, atk: 5, flag: "goblinDefeated" });
            return;
          }
        } else if (loc === "ruins") {
          if (!state.skeletonDefeated && dist(px, py, 145, 62) <= 26) {
            openCombat({ name: "Скелет-Страж", type: "skeleton", hp: 48, maxHp: 48, atk: 7, flag: "skeletonDefeated" });
            return;
          }
        } else if (loc === "bridge") {
          if (!state.riddlesSolved && dist(px, py, 120, 56) <= 28) {
            openRiddleModal();
            return;
          }
        } else if (loc === "cavern") {
          if (!state.chest2Opened && dist(px, py, 76, 44) <= 24) {
            state.chest2Opened = true;
            state.hp = Math.min(state.maxHp, state.hp + 40);
            state.atkBonus += 3;
            updateHud();
            setLog("Сундук открыт! +40 HP и +3 к бонусу атаки.");
            return;
          }
          if (!state.demonDefeated && dist(px, py, 162, 62) <= 26) {
            openCombat({ name: "Огненный Демон", type: "demon", hp: 64, maxHp: 64, atk: 9, flag: "demonDefeated" });
            return;
          }
        } else if (loc === "citadel") {
          if (!state.sorcererDefeated && dist(px, py, 144, 62) <= 28) {
            openCombat({ name: "Злой Колдун", type: "sorcerer", hp: 85, maxHp: 85, atk: 11, flag: "sorcererDefeated" });
            return;
          }
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 184, 42) <= 32) {
            state.artemRescued = true;
            startCutscene("finale", [
              {
                title: "СПАСЕНИЕ АРТЁМА",
                scene: "reunion",
                text: "Артём освобождён! Ваня и Артём встречаются в Тронном Зале Цитадели."
              },
              {
                title: "ФИНАЛ",
                scene: "kiss",
                showCoupon: true,
                text: "Ваня и Артём целуют друг друга! Ваня получает купон на бесконечное количество поцелуев."
              }
            ]);
            return;
          }
        }
        setLog("Подойди ближе к объекту или врагу и нажми E / Space.");
      }

      function checkPortal() {
        const info = LOCATIONS[state.loc];
        if (!info.next) return;
        if (state.px >= info.portalX && state.py >= info.yMin && state.py <= info.yMax) {
          if (state.loc === "forest" && !state.goblinDefeated) {
            state.px = info.portalX - 6;
            setLog("Сначала победи Лесного Гоблина!");
            return;
          }
          if (state.loc === "ruins" && !state.skeletonDefeated) {
            state.px = info.portalX - 6;
            setLog("Сначала победи Скелета-Стража!");
            return;
          }
          if (state.loc === "bridge" && !state.riddlesSolved) {
            state.px = info.portalX - 6;
            setLog("Сначала ответь на загадки Голема!");
            return;
          }
          if (state.loc === "cavern" && !state.demonDefeated) {
            state.px = info.portalX - 6;
            setLog("Сначала победи Огненного Демона!");
            return;
          }
          state.loc = info.next;
          state.px = 18;
          state.py = 60;
          updateHud();
          setLog("Локация: " + LOCATIONS[state.loc].name);
        }
      }

      function rect(x, y, w, h, key) {
        ctx.fillStyle = PAL[key] || key;
        ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
      }

      function drawSprite(matrix, gx, gy, bob) {
        const b = bob || 0;
        for (let dy = 0; dy < matrix.length; dy++) {
          const row = matrix[dy];
          for (let dx = 0; dx < row.length; dx++) {
            const ch = row[dx];
            if (ch !== ".") rect(gx + dx, gy + dy + b, 1, 1, ch);
          }
        }
      }

      function drawHeroOnMap(t) {
        const step = state.isMoving ? (Math.floor(t * 11) % 2) : 0;
        const idle = !state.isMoving && (Math.floor(t * 2.4) % 2 === 0) ? 1 : 0;
        const gx = Math.round(state.px);
        const gy = Math.round(state.py) + idle;

        rect(gx + 1, Math.round(state.py) + 14, 10, 2, "k");

        const lLeg = step === 0 ? "sjd" : "k";
        const rLeg = step === 1 ? "sjd" : "k";
        const rows = [
          [".", "hb", "hb", "hb", "hb", "hb", "hb", "hbd", "."],
          [".", "hb", "sk", "sk", "sk", "sk", "sk", "hbd", "."],
          [".", "ear", "glf", "gl", "glf", "sk", "glf", "gl", "glf"],
          [".", "sk", "skd", "sk", "sk", "sk", "sk", "sk", "."],
          [".", "sk", "hb", "hb", "hb", "hb", "sk", "skd", "."],
          [".", ".", "hbd", "hb", "hb", "hbd", ".", ".", "."],
          [".", "c", "c", "tie", "tie", "c", "c", ".", "."],
          ["sj", "sj", "sjl", "tie", "tie", "sjl", "sj", "sj", "."],
          ["sj", "sjl", "sj", "c", "c", "sj", "sjl", "sj", "."],
          ["sk", "sj", "sj", "sjl", "sjl", "sj", "sj", "sk", "."],
          [".", "sjd", "sj", "sj", "sj", "sj", "sjd", ".", "."],
          [".", ".", lLeg, ".", ".", rLeg, ".", ".", "."],
          [".", ".", "n", ".", ".", "n", ".", ".", "."]
        ];
        for (let dy = 0; dy < rows.length; dy++) {
          for (let dx = 0; dx < rows[dy].length; dx++) {
            if (rows[dy][dx] !== ".") rect(gx + dx + 1, gy + dy, 1, 1, rows[dy][dx]);
          }
        }
        rect(gx + 10, gy + 4, 1, 6, "sw");
        rect(gx + 9, gy + 9, 3, 1, "y");
        rect(gx + 10, gy + 10, 1, 2, "t");
      }

      function drawArtemOnMap(gx, gy, bob) {
        const y = Math.round(gy) + bob;
        rect(gx + 1, Math.round(gy) + 13, 10, 2, "k");
        const mat = [
          "..fbffbf..",
          ".fbfbfbfb.",
          ".fbffbfbf.",
          ".sksksksk.",
          ".fbd.sksk.",
          ".sksksksk.",
          "fcd.fcd.fc",
          "fc.fc.fc.f",
          "fcd.fc.fcd",
          "fc.fc.fc.f",
          "..k....k..",
          "..n....n.."
        ];
        drawSprite(mat, gx, y, 0);
      }

      function drawWorld(t) {
        const phase = Math.floor(t * 4) % 4;
        const loc = state.loc;

        if (loc === "forest") {
          rect(0, 0, W, H, "g");
          for (let y = 0; y < H; y += 3) {
            for (let x = 0; x < W; x += 3) {
              if ((x * 7 + y * 11) % 19 === 0) rect(x, y, 2, 1, "G");
              else if ((x + y * 5) % 23 === 0) rect(x, y, 1, 2, "d");
            }
          }
          for (let x = 8; x < W - 12; x++) {
            for (let dy = -8; dy <= 8; dy++) {
              rect(x, 66 + dy, 1, 1, Math.abs(dy) === 8 ? "P" : ((x + dy) % 9 === 0 ? "P" : "p"));
            }
          }
          [[16, 8], [52, 6], [96, 8], [140, 6], [182, 8], [24, 98], [76, 100], [128, 98], [176, 100]].forEach(function(tr, idx) {
            const shift = ((phase + idx) % 4 === 0) ? 1 : 0;
            rect(tr[0] + 4, tr[1] + 10, 6, 9, "t");
            rect(tr[0] + 1, tr[1], 12, 11, "d");
            rect(tr[0] + 2 + shift, tr[1] + 1, 10, 8, "G");
          });
          rect(58, 42, 11, 8, state.chest1Opened ? "P" : "y");
          rect(59, 44, 9, 5, "t");
          if (!state.goblinDefeated) {
            drawSprite([
              "..ggggg..",
              ".ggggggg.",
              "grrrrrrrg",
              ".ggggggg.",
              "tt.b2b.tt",
              "...b2b...",
              "...t.t..."
            ], 156, 58, phase % 2);
          }
        } else if (loc === "ruins") {
          rect(0, 0, W, H, "d");
          for (let x = 8; x < W - 12; x++) {
            for (let dy = -9; dy <= 9; dy++) {
              rect(x, 66 + dy, 1, 1, (x + dy) % 7 === 0 ? "s" : "S");
            }
          }
          [36, 88, 136, 184].forEach(function(cx, i) {
            rect(cx, 16, 10, 22, "S");
            rect(cx + 2, 18, 6, 18, "c");
            rect(cx + 4, 13, 2, 3, (phase + i) % 2 === 0 ? "O" : "y");
            rect(cx, 94, 10, 20, "S");
          });
          if (!state.skeletonDefeated) {
            drawSprite([
              "..ccccc..",
              ".ckccckc.",
              "..ccccc..",
              ".c.SSS.c.",
              "c..SSS..c",
              "...c.c...",
              "...S.S..."
            ], 140, 58, phase % 2);
          }
        } else if (loc === "bridge") {
          rect(0, 0, W, H, "g");
          for (let y = 0; y < H; y++) {
            for (let x = 88; x <= 148; x++) {
              const wv = (y + x + Math.floor(t * 8)) % 8;
              rect(x, y, 1, 1, wv === 0 ? "c" : (wv < 3 ? "W" : "w"));
            }
          }
          for (let x = 8; x < 88; x++) rect(x, 58, 1, 16, "p");
          for (let x = 148; x < W - 12; x++) rect(x, 58, 1, 16, "p");
          for (let x = 86; x <= 150; x++) {
            rect(x, 56, 1, 20, x % 4 === 0 ? "B" : "b");
            rect(x, 56, 1, 2, "T");
            rect(x, 74, 1, 2, "T");
          }
          if (!state.riddlesSolved) {
            drawSprite([
              "..SSSSS..",
              ".SSSSSSS.",
              "SSOOSSOO.",
              "kSSSSSSSk",
              ".SSSyySS.",
              "..k...k.."
            ], 114, 52, phase % 2);
          }
        } else if (loc === "cavern") {
          rect(0, 0, W, H, "T");
          for (let x = 0; x < W; x++) {
            for (let y = 8; y < 26; y++) rect(x, y, 1, 1, (x + y + phase) % 5 === 0 ? "lava2" : "lava");
            for (let y = 104; y < 126; y++) rect(x, y, 1, 1, (x * 2 + y + phase) % 5 === 0 ? "lava2" : "lava");
          }
          for (let x = 8; x < W - 12; x++) {
            for (let dy = -9; dy <= 9; dy++) rect(x, 66 + dy, 1, 1, (x + dy) % 6 === 0 ? "k" : "s");
          }
          rect(70, 40, 11, 8, state.chest2Opened ? "s" : "y");
          rect(71, 42, 9, 5, "r");
          if (!state.demonDefeated) {
            drawSprite([
              "y.......y",
              ".rrrrrrr.",
              "rrOrrrOrr",
              ".RRRRRRR.",
              "rr.RRR.rr",
              "...R.R..."
            ], 158, 58, phase % 2);
          }
        } else if (loc === "citadel") {
          rect(0, 0, W, H, "s");
          for (let y = 0; y < H; y++) {
            for (let x = 0; x < W; x++) {
              if ((x + y) % 8 === 0) rect(x, y, 1, 1, "S");
            }
          }
          for (let x = 10; x < 170; x++) {
            for (let dy = -6; dy <= 6; dy++) {
              rect(x, 66 + dy, 1, 1, Math.abs(dy) === 6 ? "y" : "r");
            }
          }
          rect(176, 32, 26, 24, "k");
          drawArtemOnMap(184, 38, phase % 2);
          for (let x = 176; x <= 202; x++) {
            rect(x, 32, 1, 1, "y");
            rect(x, 56, 1, 1, "y");
            if (!state.artemRescued && x % 5 === 0) {
              for (let y = 33; y < 56; y++) rect(x, y, 1, 1, "S");
            }
          }
          for (let y = 32; y <= 56; y++) {
            rect(176, y, 1, 1, "y");
            rect(202, y, 1, 1, "y");
          }
          if (!state.sorcererDefeated) {
            drawSprite([
              "...mmm...",
              "..mmmmm..",
              ".MMMMMMM.",
              "..r...r..",
              ".mmmmmmm.",
              "m.myyym.m",
              "..m...m.."
            ], 140, 58, phase % 2);
          }
        }

        if (LOCATIONS[loc].next) {
          for (let y = 52; y <= 78; y++) {
            for (let x = W - 18; x < W - 10; x++) {
              rect(x, y, 1, 1, (x + y + phase) % 2 === 0 ? "M" : "m");
            }
          }
        }
      }

      const cutCtx = document.getElementById("cutsceneCanvas").getContext("2d");
      const combatHeroCtx = document.getElementById("combatHeroCanvas").getContext("2d");
      const combatEnemyCtx = document.getElementById("combatEnemyCanvas").getContext("2d");

      function renderOverlayCanvases(t) {
        if (activeOverlay === "cutscene" && cutsceneQueue[cutsceneIndex]) {
          cutCtx.clearRect(0, 0, 96, 48);
          const sc = cutsceneQueue[cutsceneIndex].scene;
          if (sc === "vanya_alone") {
            drawDetailedVanyaPortrait(cutCtx, 24, 0, t, false);
          } else if (sc === "vanya_sword") {
            drawDetailedVanyaPortrait(cutCtx, 24, 0, t, true);
          } else if (sc === "reunion") {
            drawDetailedVanyaPortrait(cutCtx, 6, 0, t, false);
            drawDetailedArtemPortrait(cutCtx, 44, 0, t);
          } else if (sc === "kiss") {
            const lean = Math.floor(t * 2) % 2;
            drawDetailedVanyaPortrait(cutCtx, 13 + lean, 0, t, false);
            drawDetailedArtemPortrait(cutCtx, 37 - lean, 0, t);
            cutCtx.fillStyle = PAL.heart;
            const hy = 3 - (Math.floor(t * 4) % 3);
            cutCtx.fillRect(46, hy, 2, 2);
            cutCtx.fillRect(50, hy, 2, 2);
            cutCtx.fillRect(45, hy + 2, 8, 2);
            cutCtx.fillRect(47, hy + 4, 4, 2);
            cutCtx.fillRect(48, hy + 6, 2, 1);
          }
        } else if (activeOverlay === "combat" && currentEnemy) {
          combatHeroCtx.clearRect(0, 0, 48, 48);
          drawDetailedVanyaPortrait(combatHeroCtx, 0, 0, t, true);
          drawEnemyPortrait(combatEnemyCtx, currentEnemy.type, t);
        }
      }

      let last = performance.now();
      function loop(now) {
        const dt = Math.min(0.05, Math.max(0.001, (now - last) / 1000));
        last = now;
        state.animTime += dt;

        if (activeOverlay === "play") {
          const vx = (keys.has("ArrowRight") ? 1 : 0) - (keys.has("ArrowLeft") ? 1 : 0);
          const vy = (keys.has("ArrowDown") ? 1 : 0) - (keys.has("ArrowUp") ? 1 : 0);
          state.isMoving = vx !== 0 || vy !== 0;

          if (state.isMoving) {
            const speed = 56;
            const nx = Math.max(8, Math.min(W - 18, state.px + vx * speed * dt));
            const ny = Math.max(18, Math.min(H - 22, state.py + vy * speed * dt));
            state.px = nx;
            state.py = ny;
            checkPortal();
          }

          drawWorld(state.animTime);
          drawHeroOnMap(state.animTime);

          const hint = getHintText();
          if (hint) {
            floatingHint.textContent = hint;
            floatingHint.classList.remove("hidden");
          } else {
            floatingHint.classList.add("hidden");
          }
        } else {
          floatingHint.classList.add("hidden");
          renderOverlayCanvases(state.animTime);
        }

        requestAnimationFrame(loop);
      }

      requestAnimationFrame(loop);
    })();
  </script>
</body>
</html>
"""

components.html(game_html, height=900, scrolling=False)
