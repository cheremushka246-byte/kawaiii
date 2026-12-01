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
    #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
        display: none !important;
    }
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #090a10 !important;
        overflow: hidden !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    .main .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100vw !important;
        width: 100vw !important;
        height: 100vh !important;
    }
    iframe {
        display: block !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        position: fixed !important;
        inset: 0 !important;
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
      width: 100vw;
      height: 100vh;
      background: #090a10;
      color: #f4f1ea;
      font-family: 'Courier New', Courier, monospace;
      overflow: hidden;
    }
    .game-shell {
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      display: flex;
      flex-direction: column;
      background: #121524;
      border: 3px solid #6d532b;
      z-index: 9999;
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
      padding: 20px;
      z-index: 20;
    }
    .hidden {
      display: none !important;
    }

    /* Фон главного меню в стиле D&D */
    .dnd-menu-bg {
      background-color: #141118;
      background-image:
        radial-gradient(circle at 50% 42%, rgba(168, 112, 36, 0.22), rgba(20, 17, 24, 0.94) 62%),
        repeating-linear-gradient(
          0deg,
          rgba(255, 220, 150, 0.035) 0px,
          rgba(255, 220, 150, 0.035) 4px,
          transparent 4px,
          transparent 16px
        ),
        repeating-linear-gradient(
          90deg,
          rgba(255, 220, 150, 0.035) 0px,
          rgba(255, 220, 150, 0.035) 4px,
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
      margin: 12px 0 28px 0;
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
      font-size: 15px;
      letter-spacing: 1px;
      padding: 11px 22px;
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
    .dnd-btn.alt {
      background: #22325c;
    }
    .dnd-btn.alt:hover {
      background: #314882;
    }
    .dnd-btn.heal {
      background: #1f5939;
    }
    .dnd-btn.heal:hover {
      background: #2a784d;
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
      width: min(900px, 95vw);
      background: #171b2e;
      border: 3px solid #e6b85c;
      box-shadow: 7px 7px 0px #000000;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }
    .scene-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #5a4628;
      padding-bottom: 8px;
      color: #e6b85c;
      font-size: 16px;
      font-weight: bold;
    }
    .portrait-stage {
      display: flex;
      justify-content: center;
      align-items: center;
      gap: 28px;
      background: #0e111f;
      border: 2px solid #493b26;
      padding: 12px;
      min-height: 180px;
    }
    .portrait-canvas {
      width: 168px;
      height: 168px;
      image-rendering: pixelated;
      image-rendering: crisp-edges;
    }
    .dialogue-box {
      background: #0c0f1c;
      border: 2px solid #8c6a37;
      padding: 12px 15px;
      font-size: 15px;
      line-height: 1.48;
      color: #f4f1ea;
      min-height: 68px;
    }

    .dice-arena {
      display: flex;
      justify-content: space-around;
      align-items: center;
      flex-wrap: wrap;
      gap: 14px;
      background: #101424;
      border: 2px solid #493b26;
      padding: 10px;
    }
    .dice-box {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 5px;
    }
    .d20 {
      width: 62px;
      height: 62px;
      background: #9e2736;
      border: 3px solid #e6b85c;
      display: flex;
      justify-content: center;
      align-items: center;
      font-size: 23px;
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

    .combat-actions {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 10px;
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

    .puzzle-row {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 12px;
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
      height: 54px;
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
        <button class="mini-btn" id="btnFullscreen" type="button">⛶ Экран</button>
      </div>
    </div>

    <div class="viewport" id="viewport">
      <canvas id="gameCanvas" width="480" height="270" tabindex="0"></canvas>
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
            <canvas class="portrait-canvas" id="cutsceneCanvas" width="96" height="48" style="width: 336px; height: 168px;"></canvas>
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
            <span id="combatStatusHp">Враг HP: 36/36 | Жизни: ❤️❤️❤️</span>
          </div>
          <div class="portrait-stage">
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatHeroCanvas" width="48" height="48"></canvas>
              <div style="color: #9be7ff; font-weight: bold; margin-top: 4px;" id="combatHeroHpLabel">Ваня: 100 HP</div>
            </div>
            <div style="font-size: 28px; font-weight: bold; color: #e6b85c;">VS</div>
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatEnemyCanvas" width="48" height="48"></canvas>
              <div style="color: #ff7597; font-weight: bold; margin-top: 4px;" id="combatEnemyHpLabel">Враг: 36 HP</div>
            </div>
          </div>
          <div class="dice-arena">
            <div class="dice-box">
              <div class="d20" id="playerDie">d20</div>
              <span style="font-size: 13px; color: #9be7ff;">Кубик Вани</span>
            </div>
            <div class="combat-actions">
              <button class="dnd-btn" id="btnRollDice" type="button">🎲 Атака (d20)</button>
              <button class="dnd-btn alt" id="btnParryDice" type="button">🛡️ Парировать (+d20)</button>
              <button class="dnd-btn heal" id="btnPotionDice" type="button">🧪 Зелье (2)</button>
            </div>
            <div class="dice-box">
              <div class="d20 enemy" id="enemyDie">?</div>
              <span style="font-size: 13px; color: #ff7597;">Кубик Врага</span>
            </div>
          </div>
          <div class="dialogue-box" id="combatLog">
            У Вани в руке меч! Выбери действие в бою.
          </div>
        </div>
      </div>

      <!-- ЗАГАДКИ ГОЛЕМА -->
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

      <!-- ГОЛОВОЛОМКА 1: ХРУСТАЛЬНЫЕ КРИСТАЛЛЫ -->
      <div class="overlay hidden" id="crystalPuzzleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>💎 ГОЛОВОЛОМКА КРИСТАЛЛОВ</span>
            <span id="crystalProgress">Порядок: —</span>
          </div>
          <div class="dialogue-box" id="crystalPrompt">
            Надпись на стене: «Сначала просыпается Рассвет (I), затем Глубина (III), и завершает круг Пламя (II)». Активируй кристаллы в нужном порядке!
          </div>
          <div class="puzzle-row">
            <button class="dnd-btn alt" id="crys1" type="button">💎 Кристалл I (Рассвет)</button>
            <button class="dnd-btn" id="crys2" type="button">🔥 Кристалл II (Пламя)</button>
            <button class="dnd-btn heal" id="crys3" type="button">🌊 Кристалл III (Глубина)</button>
          </div>
        </div>
      </div>

      <!-- ГОЛОВОЛОМКА 2: РЫЧАГИ ЛАБИРИНТА -->
      <div class="overlay hidden" id="leverPuzzleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>⚙️ ГОЛОВОЛОМКА ДРЕВНИХ РЫЧАГОВ</span>
            <span>Цель: ВВЕРХ / ВНИЗ / ВВЕРХ</span>
          </div>
          <div class="dialogue-box" id="leverStateText">
            Выставь рычаги ворот: первый ВВЕРХ, второй ВНИЗ, третий ВВЕРХ.
          </div>
          <div class="puzzle-row">
            <button class="dnd-btn alt" id="levBtn1" type="button">Рычаг 1: ВНИЗ</button>
            <button class="dnd-btn alt" id="levBtn2" type="button">Рычаг 2: ВВЕРХ</button>
            <button class="dnd-btn alt" id="levBtn3" type="button">Рычаг 3: ВНИЗ</button>
            <button class="dnd-btn" id="levConfirm" type="button">🔓 Открыть врата</button>
          </div>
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

      const locLabel = document.getElementById("locLabel");
      const heartsDisplay = document.getElementById("heartsDisplay");
      const hpPill = document.getElementById("hpPill");
      const atkPill = document.getElementById("atkPill");
      const floatingHint = document.getElementById("floatingHint");

      const titleOverlay = document.getElementById("titleOverlay");
      const cutsceneOverlay = document.getElementById("cutsceneOverlay");
      const combatOverlay = document.getElementById("combatOverlay");
      const riddleOverlay = document.getElementById("riddleOverlay");
      const crystalPuzzleOverlay = document.getElementById("crystalPuzzleOverlay");
      const leverPuzzleOverlay = document.getElementById("leverPuzzleOverlay");

      // Высокое пиксельное разрешение 480x270 для детальных локаций
      const W = 480;
      const H = 270;

      const PAL = {
        g: "#298246", G: "#52bd6b", d: "#184f30", sh: "#10301e",
        t: "#874f33", T: "#5c3326", p: "#d6b37e", P: "#a88356",
        w: "#226ba6", W: "#66c2f0", c: "#f4f4f4", b: "#9c6538",
        B: "#6b3e21", s: "#46506b", S: "#7a89ad", k: "#181c2b",
        o: "#eb7852", O: "#ffb55e", y: "#ffcd75", Y: "#d99b38",
        r: "#c43648", R: "#8f2232", m: "#833696", M: "#c26ee0",
        b2: "#41a6f6", n: "#382820", lava: "#ff5522", lava2: "#ffaa22",
        cr: "#4fe3c1", cr2: "#a8ffea",
        // Ваня (короткие светлые волосы по всей макушке)
        hb: "#e3c598", hbd: "#b59367", sk: "#f2c69b", skd: "#c9966b",
        gl: "#9be7ff", glf: "#241916", ear: "#11131a",
        sj: "#565c6e", sjd: "#383d4b", sjl: "#767e94", tie: "#171a24",
        sw: "#e6f2ff",
        // Артём
        fb: "#5e432c", fbd: "#3a2718", fc: "#181b26", fcd: "#2c3145",
        eye: "#4a6b5d", lip: "#d98282", heart: "#ff4d6d"
      };

      const LOCATIONS = {
        forest:  { name: "1/7: ШЕПЧУЩИЙ ЛЕС",        next: "ruins",   portalX: 438, yMin: 106, yMax: 160 },
        ruins:   { name: "2/7: РУИНЫ ДРЕВНИХ",       next: "bridge",  portalX: 438, yMin: 106, yMax: 160 },
        bridge:  { name: "3/7: МОСТ ЗАБВЕНИЯ",       next: "crystal", portalX: 438, yMin: 106, yMax: 160 },
        crystal: { name: "4/7: ЗАЛ КРИСТАЛЛОВ",       next: "cavern",  portalX: 438, yMin: 106, yMax: 160 },
        cavern:  { name: "5/7: ЛАВОВЫЕ ПЕЩЕРЫ",     next: "labyrinth", portalX: 438, yMin: 106, yMax: 160 },
        labyrinth:{ name: "6/7: ВРАТА ЛАБИРИНТА",    next: "citadel", portalX: 438, yMin: 106, yMax: 160 },
        citadel: { name: "7/7: ТРОННЫЙ ЗАЛ ЦИТАДЕЛИ",next: null,      portalX: null, yMin: 0, yMax: 0 }
      };

      const ENEMY_THREATS = {
        goblin: {
          title: "ВСТРЕЧА: ЛЕСНОЙ ГОБЛИН",
          text: "Лесной Гоблин скалит зубы и размахивает зазубренным ножом: «Хе-хе! Артём теперь наш пленник, а тебя я изрежу на мелкие кусочки и не отдам его!»"
        },
        skeleton: {
          title: "ВСТРЕЧА: СКЕЛЕТ-СТРАЖ",
          text: "Скелет-Страж с лязгом поднимает древний топор: «Никто не пройдёт через руины к Артёму! Я раздроблю твои кости и запру его навечно!»"
        },
        demon: {
          title: "ВСТРЕЧА: ОГНЕННЫЙ ДЕМОН",
          text: "Из раскалённого пламени шагает Огненный Демон: «Я испепелю тебя в лаве, герой! Артём останется в Цитадели, а ты сгоришь дотла!»"
        },
        sorcerer: {
          title: "ФИНАЛ: ЗЛОЙ КОЛДУН",
          text: "Злой Колдун усмехается в тени трона: «Ты добрался сюда зря! Сейчас тёмная магия уничтожит тебя — Артём никогда не выйдет из клетки!»"
        }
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
      let cutsceneAfterAction = null;
      let currentEnemy = null;
      let isRolling = false;
      let parryBonusNext = 0;
      let potionsLeft = 2;
      let currentRiddleIdx = 0;
      let crystalSeq = [];
      let leverStates = [false, true, false]; // false = ВНИЗ, true = ВВЕРХ

      function updateHud() {
        if (!state) return;
        locLabel.textContent = activeOverlay === "title" ? "DUNGEONS AND VANYA" : LOCATIONS[state.loc].name;
        let h = "";
        for (let i = 0; i < 3; i++) h += i < state.lives ? "❤️" : "🖤";
        heartsDisplay.textContent = h;
        hpPill.textContent = "HP: " + Math.max(0, state.hp) + "/" + state.maxHp;
        atkPill.textContent = "БОНУС АТАКИ: +" + state.atkBonus;
      }

      function resetGame() {
        state = {
          loc: "forest",
          px: 34,
          py: 120,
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
          crystalSolved: false,
          demonDefeated: false,
          leverSolved: false,
          sorcererDefeated: false,
          artemRescued: false
        };
        crystalSeq = [];
        leverStates = [false, true, false];
        updateHud();
      }

      resetGame();

      function focusCanvas() {
        try { canvas.focus({ preventScroll: true }); } catch (err) { canvas.focus(); }
      }

      document.getElementById("btnFullscreen").addEventListener("click", function() {
        const isFs = Boolean(document.fullscreenElement || document.webkitFullscreenElement);
        if (!isFs && gameShell.requestFullscreen) {
          gameShell.requestFullscreen().catch(function() {});
        } else if (isFs && document.exitFullscreen) {
          document.exitFullscreen().catch(function() {});
        }
        focusCanvas();
      });

      // Ваня: короткие светлые волосы по всей макушке (без выступающих ушек по бокам)
      function drawDetailedVanyaPortrait(targetCtx, ox, oy, t, withSword) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        // Костюм в тонкую полоску
        p(12, 29, 24, 18, "sj");
        p(15, 29, 1, 18, "sjl");
        p(19, 29, 1, 18, "sjl");
        p(28, 29, 1, 18, "sjl");
        p(32, 29, 1, 18, "sjl");
        p(12, 29, 2, 18, "sjd");
        p(34, 29, 2, 18, "sjd");
        // Рубашка и галстук
        p(19, 28, 10, 7, "c");
        p(22, 29, 4, 15, "tie");
        p(23, 31, 2, 2, "sjl");
        // Шея
        p(20, 24, 8, 5, "skd");
        // Короткая светло-русоватая стрижка сверху и по всей макушке
        p(15, 6, 18, 3, "hb");
        p(15, 9, 18, 3, "hbd");
        p(16, 7, 4, 2, "hbd");
        p(22, 6, 5, 2, "c");
        p(28, 7, 4, 2, "hbd");
        p(15, 11, 2, 2, "hb");
        p(31, 11, 2, 2, "hb");
        // Лицо
        p(15, 12, 18, 13, "sk");
        p(15, 19, 2, 5, "skd");
        p(31, 19, 2, 5, "skd");
        // Чёрный наушник у левого края лица
        p(14, 16, 2, 4, "ear");
        p(15, 17, 1, 2, "sjl");
        // Очки
        p(16, 13, 7, 5, "glf");
        p(17, 14, 5, 3, "gl");
        p(18, 14, 2, 1, "c");
        p(23, 15, 2, 1, "glf");
        p(25, 13, 7, 5, "glf");
        p(26, 14, 5, 3, "gl");
        p(27, 14, 2, 1, "c");
        // Бородка
        p(19, 20, 10, 2, "hbd");
        p(20, 22, 8, 3, "hb");
        p(21, 24, 6, 2, "hbd");

        if (withSword) {
          const swBob = (Math.floor(t * 6) % 2) * -1;
          targetCtx.fillStyle = PAL.Y;
          targetCtx.fillRect(ox + 38, oy + 26 + swBob, 6, 2);
          targetCtx.fillStyle = PAL.t;
          targetCtx.fillRect(ox + 40, oy + 28 + swBob, 2, 5);
          targetCtx.fillStyle = PAL.sw;
          targetCtx.fillRect(ox + 40, oy + 8 + swBob, 2, 18);
          targetCtx.fillStyle = PAL.c;
          targetCtx.fillRect(ox + 40, oy + 8 + swBob, 1, 16);
        }
      }

      function drawDetailedArtemPortrait(targetCtx, ox, oy, t) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        p(10, 24, 28, 23, "fc");
        p(12, 22, 24, 7, "fcd");
        p(14, 23, 20, 5, "fc");
        p(11, 25, 3, 18, "fcd");
        p(34, 25, 3, 18, "fcd");
        p(15, 10, 18, 14, "sk");
        p(15, 19, 2, 5, "skd");
        p(31, 19, 2, 5, "skd");
        p(15, 6, 18, 5, "fb");
        p(15, 9, 18, 3, "fbd");
        p(16, 11, 5, 2, "fbd");
        p(21, 11, 5, 2, "fb");
        p(27, 11, 5, 2, "fbd");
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

      function startCutscene(slides, onComplete) {
        cutsceneQueue = slides;
        cutsceneIndex = 0;
        cutsceneAfterAction = onComplete || null;
        activeOverlay = "cutscene";
        titleOverlay.classList.add("hidden");
        combatOverlay.classList.add("hidden");
        riddleOverlay.classList.add("hidden");
        crystalPuzzleOverlay.classList.add("hidden");
        leverPuzzleOverlay.classList.add("hidden");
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
          const cb = cutsceneAfterAction;
          cutsceneAfterAction = null;
          if (cb) {
            cb();
          } else {
            activeOverlay = "play";
            updateHud();
            focusCanvas();
          }
        }
      });

      document.getElementById("btnStartGame").addEventListener("click", function() {
        resetGame();
        startCutscene([
          {
            title: "ПРОЛОГ",
            scene: "vanya_alone",
            text: "О нет, Артёма похитил злой колдун, я должен спасти его... Ваня поправляет очки и собирается с духом."
          },
          {
            title: "КЛИНОК В РУКЕ",
            scene: "vanya_sword",
            text: "Ваня сжимает меч: «Впереди семь испытаний, загадки, головоломки и броски кубика d20. Я спасу Артёма!»"
          }
        ], function() {
          activeOverlay = "play";
          setLog("Путь начался! Двигайся стрелками (↑ ↓ ← →) и нажимай E / Space у объектов.");
          focusCanvas();
        });
      });

      function triggerEnemyCutscene(enemyType, enemyConfig) {
        const info = ENEMY_THREATS[enemyType];
        startCutscene([
          {
            title: info.title,
            scene: "vs_" + enemyType,
            enemyType: enemyType,
            text: info.text
          }
        ], function() {
          openCombat(enemyConfig);
        });
      }

      function openCombat(enemyConfig) {
        currentEnemy = Object.assign({}, enemyConfig);
        parryBonusNext = 0;
        potionsLeft = 2;
        activeOverlay = "combat";
        combatOverlay.classList.remove("hidden");
        document.getElementById("combatEnemyName").textContent = "СХВАТКА: " + currentEnemy.name.toUpperCase();
        document.getElementById("playerDie").textContent = "d20";
        document.getElementById("enemyDie").textContent = "?";
        document.getElementById("btnRollDice").disabled = false;
        document.getElementById("btnParryDice").disabled = false;
        document.getElementById("btnPotionDice").disabled = false;
        document.getElementById("btnPotionDice").textContent = "🧪 Зелье (" + potionsLeft + ")";
        document.getElementById("combatLog").textContent =
          "У Вани в руке меч! Атакуй (d20), парируй или выпей зелье.";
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

      function setCombatButtonsDisabled(dis) {
        document.getElementById("btnRollDice").disabled = dis;
        document.getElementById("btnParryDice").disabled = dis;
        document.getElementById("btnPotionDice").disabled = dis || potionsLeft <= 0;
      }

      function enemyTurn(damageReductionFactor, extraLogPrefix) {
        const eDieEl = document.getElementById("enemyDie");
        const eRoll = Math.floor(Math.random() * 20) + 1;
        eDieEl.textContent = eRoll;

        let eDmg = Math.max(5, Math.floor(eRoll * 0.75) + currentEnemy.atk);
        if (eRoll === 20) eDmg += 8;
        if (eRoll === 1) eDmg = 3;
        eDmg = Math.max(1, Math.round(eDmg * damageReductionFactor));

        state.hp -= eDmg;
        updateCombatLabels();

        if (state.hp <= 0) {
          state.lives -= 1;
          updateCombatLabels();
          if (state.lives > 0) {
            state.hp = state.maxHp;
            updateCombatLabels();
            document.getElementById("combatLog").textContent =
              extraLogPrefix + "Враг выбросил " + eRoll + " (-" + eDmg +
              " HP). Потеряна жизнь! Осталось " + state.lives + " ❤️. Выбирай действие!";
            setCombatButtonsDisabled(false);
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
          return false;
        }

        document.getElementById("combatLog").textContent =
          extraLogPrefix + currentEnemy.name + " выбросил " + eRoll + " и нанёс " + eDmg + " урона.";
        setCombatButtonsDisabled(false);
        isRolling = false;
        return true;
      }

      document.getElementById("btnRollDice").addEventListener("click", function() {
        if (isRolling || !currentEnemy) return;
        isRolling = true;
        setCombatButtonsDisabled(true);
        const pDieEl = document.getElementById("playerDie");
        const eDieEl = document.getElementById("enemyDie");
        pDieEl.classList.add("rolling");
        eDieEl.classList.add("rolling");

        let ticks = 0;
        const timer = setInterval(function() {
          pDieEl.textContent = Math.floor(Math.random() * 20) + 1;
          eDieEl.textContent = Math.floor(Math.random() * 20) + 1;
          ticks++;
          if (ticks >= 9) {
            clearInterval(timer);
            pDieEl.classList.remove("rolling");
            eDieEl.classList.remove("rolling");

            const pRoll = Math.floor(Math.random() * 20) + 1;
            pDieEl.textContent = pRoll;

            let pDmg = pRoll + state.atkBonus + parryBonusNext;
            if (pRoll === 20) pDmg *= 2;
            if (pRoll === 1) pDmg = 4;
            parryBonusNext = 0;

            currentEnemy.hp -= pDmg;
            updateCombatLabels();

            if (currentEnemy.hp <= 0) {
              document.getElementById("combatLog").textContent =
                "🎲 Ваня выбросил " + pRoll + " (урон " + pDmg + ") и победил: " + currentEnemy.name + "!";
              state[currentEnemy.flag] = true;
              state.atkBonus += 2;
              updateHud();
              setTimeout(function() {
                combatOverlay.classList.add("hidden");
                activeOverlay = "play";
                isRolling = false;
                setLog("Победа! Двигайся дальше.");
                focusCanvas();
              }, 1000);
              return;
            }

            enemyTurn(1.0, "🎲 Ваня ударил на " + pDmg + " HP. ");
          }
        }, 60);
      });

      document.getElementById("btnParryDice").addEventListener("click", function() {
        if (isRolling || !currentEnemy) return;
        isRolling = true;
        setCombatButtonsDisabled(true);
        parryBonusNext = 4;
        enemyTurn(0.45, "🛡️ Ваня встал в стойку (+4 к след. удару, урон снижен). ");
      });

      document.getElementById("btnPotionDice").addEventListener("click", function() {
        if (isRolling || !currentEnemy || potionsLeft <= 0) return;
        isRolling = true;
        setCombatButtonsDisabled(true);
        potionsLeft -= 1;
        document.getElementById("btnPotionDice").textContent = "🧪 Зелье (" + potionsLeft + ")";
        state.hp = Math.min(state.maxHp, state.hp + 35);
        updateCombatLabels();
        enemyTurn(1.0, "🧪 Ваня выпил зелье (+35 HP). ");
      });

      // Загадки Голема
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

      // Головоломка 1: Кристаллы (порядок: 1 -> 3 -> 2)
      function openCrystalPuzzle() {
        activeOverlay = "crystal";
        crystalSeq = [];
        document.getElementById("crystalProgress").textContent = "Порядок: —";
        crystalPuzzleOverlay.classList.remove("hidden");
      }

      function pressCrystal(num) {
        crystalSeq.push(num);
        const target = [1, 3, 2];
        document.getElementById("crystalProgress").textContent = "Выбрано: " + crystalSeq.join(" ➔ ");
        for (let i = 0; i < crystalSeq.length; i++) {
          if (crystalSeq[i] !== target[i]) {
            crystalSeq = [];
            document.getElementById("crystalProgress").textContent = "Сброс! Порядок: —";
            document.getElementById("crystalPrompt").textContent =
              "Кристаллы мигнули красным! Вспомни порядок: Рассвет (I) ➔ Глубина (III) ➔ Пламя (II).";
            return;
          }
        }
        if (crystalSeq.length === target.length) {
          state.crystalSolved = true;
          state.hp = Math.min(state.maxHp, state.hp + 20);
          updateHud();
          crystalPuzzleOverlay.classList.add("hidden");
          activeOverlay = "play";
          setLog("Кристаллы засияли в унисон! Портал в Лавовые Пещеры открыт (+20 HP).");
          focusCanvas();
        }
      }

      document.getElementById("crys1").addEventListener("click", function() { pressCrystal(1); });
      document.getElementById("crys2").addEventListener("click", function() { pressCrystal(2); });
      document.getElementById("crys3").addEventListener("click", function() { pressCrystal(3); });

      // Головоломка 2: Рычаги лабиринта (цель: ВВЕРХ, ВНИЗ, ВВЕРХ -> [true, false, true])
      function openLeverPuzzle() {
        activeOverlay = "lever";
        updateLeverLabels();
        leverPuzzleOverlay.classList.remove("hidden");
      }

      function updateLeverLabels() {
        document.getElementById("levBtn1").textContent = "Рычаг 1: " + (leverStates[0] ? "ВВЕРХ" : "ВНИЗ");
        document.getElementById("levBtn2").textContent = "Рычаг 2: " + (leverStates[1] ? "ВВЕРХ" : "ВНИЗ");
        document.getElementById("levBtn3").textContent = "Рычаг 3: " + (leverStates[2] ? "ВВЕРХ" : "ВНИЗ");
      }

      document.getElementById("levBtn1").addEventListener("click", function() { leverStates[0] = !leverStates[0]; updateLeverLabels(); });
      document.getElementById("levBtn2").addEventListener("click", function() { leverStates[1] = !leverStates[1]; updateLeverLabels(); });
      document.getElementById("levBtn3").addEventListener("click", function() { leverStates[2] = !leverStates[2]; updateLeverLabels(); });
      document.getElementById("levConfirm").addEventListener("click", function() {
        if (leverStates[0] === true && leverStates[1] === false && leverStates[2] === true) {
          state.leverSolved = true;
          state.atkBonus += 3;
          updateHud();
          leverPuzzleOverlay.classList.add("hidden");
          activeOverlay = "play";
          setLog("Механизм щёлкнул! Путь в Тронный Зал Цитадели открыт (+3 к бонусу атаки).");
          focusCanvas();
        } else {
          document.getElementById("leverStateText").textContent =
            "Механизм не сработал! Нужная комбинация: Рычаг 1 — ВВЕРХ, Рычаг 2 — ВНИЗ, Рычаг 3 — ВВЕРХ.";
        }
      });

      // Управление на карте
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
          if (!state.chest1Opened && dist(px, py, 124, 92) <= 44) return "[E / Space] Открыть сундук (+25 HP, +2 Атака)";
          if (!state.goblinDefeated && dist(px, py, 320, 124) <= 48) return "[E / Space] Встреча с Лесным Гоблином (d20)";
          if (state.goblinDefeated && px >= 400) return "Иди правее в портал ➔ Руины Древних";
        } else if (loc === "ruins") {
          if (!state.skeletonDefeated && dist(px, py, 290, 124) <= 48) return "[E / Space] Встреча со Скелетом-Стражем (d20)";
          if (state.skeletonDefeated && px >= 400) return "Иди правее в портал ➔ Мост Забвения";
        } else if (loc === "bridge") {
          if (!state.riddlesSolved && dist(px, py, 240, 114) <= 52) return "[E / Space] Ответить на загадки Голема";
          if (state.riddlesSolved && px >= 400) return "Иди правее в портал ➔ Зал Кристаллов";
        } else if (loc === "crystal") {
          if (!state.crystalSolved && dist(px, py, 240, 116) <= 56) return "[E / Space] Решить головоломку кристаллов";
          if (state.crystalSolved && px >= 400) return "Иди правее в портал ➔ Лавовые Пещеры";
        } else if (loc === "cavern") {
          if (!state.chest2Opened && dist(px, py, 152, 88) <= 44) return "[E / Space] Открыть сундук (+40 HP, +3 Атака)";
          if (!state.demonDefeated && dist(px, py, 324, 124) <= 48) return "[E / Space] Встреча с Огненным Демоном (d20)";
          if (state.demonDefeated && px >= 400) return "Иди правее в портал ➔ Врата Лабиринта";
        } else if (loc === "labyrinth") {
          if (!state.leverSolved && dist(px, py, 240, 116) <= 56) return "[E / Space] Настроить рычаги лабиринта";
          if (state.leverSolved && px >= 400) return "Иди правее в портал ➔ Тронный Зал Цитадели";
        } else if (loc === "citadel") {
          if (!state.sorcererDefeated && dist(px, py, 292, 124) <= 52) return "[E / Space] Битва со Злым Колдуном (d20)";
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 372, 86) <= 58) {
            return "[E / Space] Освободить Артёма!";
          }
        }
        return "";
      }

      function handleInteract() {
        const loc = state.loc;
        const px = state.px;
        const py = state.py;

        if (loc === "forest") {
          if (!state.chest1Opened && dist(px, py, 124, 92) <= 44) {
            state.chest1Opened = true;
            state.hp = Math.min(state.maxHp, state.hp + 25);
            state.atkBonus += 2;
            updateHud();
            setLog("Сундук открыт! +25 HP и +2 к бонусу атаки.");
            return;
          }
          if (!state.goblinDefeated && dist(px, py, 320, 124) <= 48) {
            triggerEnemyCutscene("goblin", {
              name: "Лесной Гоблин",
              type: "goblin",
              hp: 36,
              maxHp: 36,
              atk: 6,
              flag: "goblinDefeated"
            });
            return;
          }
        } else if (loc === "ruins") {
          if (!state.skeletonDefeated && dist(px, py, 290, 124) <= 48) {
            triggerEnemyCutscene("skeleton", {
              name: "Скелет-Страж",
              type: "skeleton",
              hp: 52,
              maxHp: 52,
              atk: 9,
              flag: "skeletonDefeated"
            });
            return;
          }
        } else if (loc === "bridge") {
          if (!state.riddlesSolved && dist(px, py, 240, 114) <= 52) {
            openRiddleModal();
            return;
          }
        } else if (loc === "crystal") {
          if (!state.crystalSolved && dist(px, py, 240, 116) <= 56) {
            openCrystalPuzzle();
            return;
          }
        } else if (loc === "cavern") {
          if (!state.chest2Opened && dist(px, py, 152, 88) <= 44) {
            state.chest2Opened = true;
            state.hp = Math.min(state.maxHp, state.hp + 40);
            state.atkBonus += 3;
            updateHud();
            setLog("Сундук открыт! +40 HP и +3 к бонусу атаки.");
            return;
          }
          if (!state.demonDefeated && dist(px, py, 324, 124) <= 48) {
            triggerEnemyCutscene("demon", {
              name: "Огненный Демон",
              type: "demon",
              hp: 68,
              maxHp: 68,
              atk: 12,
              flag: "demonDefeated"
            });
            return;
          }
        } else if (loc === "labyrinth") {
          if (!state.leverSolved && dist(px, py, 240, 116) <= 56) {
            openLeverPuzzle();
            return;
          }
        } else if (loc === "citadel") {
          if (!state.sorcererDefeated && dist(px, py, 292, 124) <= 52) {
            triggerEnemyCutscene("sorcerer", {
              name: "Злой Колдун",
              type: "sorcerer",
              hp: 92,
              maxHp: 92,
              atk: 15,
              flag: "sorcererDefeated"
            });
            return;
          }
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 372, 86) <= 58) {
            state.artemRescued = true;
            startCutscene([
              {
                title: "СПАСЕНИЕ АРТЁМА",
                scene: "reunion",
                text: "Клетка открыта! Артём выбегает к Ване: «Ты прошёл весь путь ради меня!»"
              },
              {
                title: "ФИНАЛ: ПОЦЕЛУЙ И ПОДАРОК ❤️",
                scene: "kiss",
                showCoupon: true,
                text: "Ваня и Артём целуют друг друга! Ваня получает купон на бесконечное количество поцелуев."
              }
            ], function() {
              resetGame();
              activeOverlay = "title";
              updateHud();
              titleOverlay.classList.remove("hidden");
            });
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
            state.px = info.portalX - 10;
            setLog("Сначала победи Лесного Гоблина!");
            return;
          }
          if (state.loc === "ruins" && !state.skeletonDefeated) {
            state.px = info.portalX - 10;
            setLog("Сначала победи Скелета-Стража!");
            return;
          }
          if (state.loc === "bridge" && !state.riddlesSolved) {
            state.px = info.portalX - 10;
            setLog("Сначала ответь на загадки Голема!");
            return;
          }
          if (state.loc === "crystal" && !state.crystalSolved) {
            state.px = info.portalX - 10;
            setLog("Сначала реши головоломку кристаллов!");
            return;
          }
          if (state.loc === "cavern" && !state.demonDefeated) {
            state.px = info.portalX - 10;
            setLog("Сначала победи Огненного Демона!");
            return;
          }
          if (state.loc === "labyrinth" && !state.leverSolved) {
            state.px = info.portalX - 10;
            setLog("Сначала настрой рычаги лабиринта!");
            return;
          }
          state.loc = info.next;
          state.px = 34;
          state.py = 120;
          updateHud();
          setLog("Локация: " + LOCATIONS[state.loc].name);
        }
      }

      // Детализированная отрисовка на сетке 480x270
      function rect(x, y, w, h, key) {
        ctx.fillStyle = PAL[key] || key;
        ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
      }

      function drawSpriteScaled(matrix, gx, gy, scale, bob) {
        const b = bob || 0;
        const s = scale || 2;
        for (let dy = 0; dy < matrix.length; dy++) {
          const row = matrix[dy];
          for (let dx = 0; dx < row.length; dx++) {
            const ch = row[dx];
            if (ch !== ".") rect(gx + dx * s, gy + dy * s + b, s, s, ch);
          }
        }
      }

      function drawHeroOnMap(t) {
        const step = state.isMoving ? (Math.floor(t * 11) % 2) : 0;
        const idle = !state.isMoving && (Math.floor(t * 2.4) % 2 === 0) ? 1 : 0;
        const gx = Math.round(state.px);
        const gy = Math.round(state.py) + idle;
        const s = 2;

        rect(gx + 2, Math.round(state.py) + 27, 20, 4, "sh");
        const lLeg = step === 0 ? "sjd" : "k";
        const rLeg = step === 1 ? "sjd" : "k";
        const rows = [
          [".", "hb", "hb", "hb", "hb", "hb", "hb", "hbd", "."],
          [".", "hbd", "hb", "hb", "hb", "hb", "hb", "hbd", "."],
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
            if (rows[dy][dx] !== ".") rect(gx + (dx + 1) * s, gy + dy * s, s, s, rows[dy][dx]);
          }
        }
        // Меч в руке Вани
        rect(gx + 20, gy + 8, 2, 12, "sw");
        rect(gx + 18, gy + 18, 6, 2, "y");
        rect(gx + 20, gy + 20, 2, 4, "t");
      }

      function drawArtemOnMap(gx, gy, bob) {
        const y = Math.round(gy) + bob;
        const s = 2;
        rect(gx + 2, Math.round(gy) + 25, 20, 4, "k");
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
        drawSpriteScaled(mat, gx, y, s, 0);
      }

      function drawWorld(t) {
        const phase = Math.floor(t * 4) % 4;
        const loc = state.loc;

        if (loc === "forest") {
          rect(0, 0, W, H, "g");
          for (let y = 0; y < H; y += 2) {
            for (let x = 0; x < W; x += 2) {
              if ((x * 13 + y * 7) % 29 === 0) rect(x, y, 2, 1, "G");
              else if ((x * 5 + y * 17) % 31 === 0) rect(x, y, 1, 2, "d");
            }
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) {
              const col = Math.abs(dy) >= 15 ? "P" : ((x * 3 + dy * 7) % 13 === 0 ? "P" : ((x + dy * 5) % 19 === 0 ? "t" : "p"));
              rect(x, 132 + dy, 1, 1, col);
            }
          }
          [[32, 16], [104, 14], [192, 16], [280, 14], [364, 16], [48, 198], [152, 202], [256, 198], [352, 202]].forEach(function(tr, idx) {
            const shift = ((phase + idx) % 4 === 0) ? 1 : 0;
            rect(tr[0] + 6, tr[1] + 34, 16, 4, "sh");
            rect(tr[0] + 10, tr[1] + 20, 8, 16, "t");
            rect(tr[0] + 14, tr[1] + 20, 4, 16, "T");
            rect(tr[0] + 2, tr[1] + 2, 24, 20, "d");
            rect(tr[0] + 4 + shift, tr[1], 20, 16, "G");
            rect(tr[0] + 6 + shift, tr[1] + 2, 8, 6, "g");
          });
          // Сундук
          rect(116, 84, 22, 16, state.chest1Opened ? "P" : "y");
          rect(118, 88, 18, 10, "t");
          rect(126, 90, 2, 4, "y");
          if (!state.goblinDefeated) {
            drawSpriteScaled([
              "..ggggg..",
              ".ggggggg.",
              "grrrrrrrg",
              ".ggggggg.",
              "tt.b2b.tt",
              "...b2b...",
              "...t.t..."
            ], 312, 116, 2, phase % 2);
          }
        } else if (loc === "ruins") {
          rect(0, 0, W, H, "d");
          for (let y = 0; y < H; y += 4) {
            for (let x = 0; x < W; x += 4) {
              rect(x, y, 3, 3, (x + y) % 8 === 0 ? "g" : "d");
            }
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -18; dy <= 18; dy++) {
              rect(x, 132 + dy, 1, 1, (x + dy) % 9 === 0 ? "s" : ((x * 5 + dy) % 17 === 0 ? "k" : "S"));
            }
          }
          [72, 176, 272, 368].forEach(function(cx, i) {
            rect(cx, 32, 20, 44, "S");
            rect(cx + 4, 36, 12, 36, "c");
            rect(cx + 6, 44, 8, 2, "s");
            rect(cx + 8, 24, 4, 7, (phase + i) % 2 === 0 ? "O" : "y");
            rect(cx, 188, 20, 40, "S");
            rect(cx + 4, 192, 12, 32, "c");
          });
          if (!state.skeletonDefeated) {
            drawSpriteScaled([
              "..ccccc..",
              ".ckccckc.",
              "..ccccc..",
              ".c.SSS.c.",
              "c..SSS..c",
              "...c.c...",
              "...S.S..."
            ], 280, 116, 2, phase % 2);
          }
        } else if (loc === "bridge") {
          rect(0, 0, W, H, "g");
          for (let y = 0; y < H; y++) {
            for (let x = 176; x <= 296; x++) {
              const wv = (y + x + Math.floor(t * 8)) % 10;
              rect(x, y, 1, 1, wv === 0 ? "c" : (wv < 3 ? "W" : "w"));
            }
          }
          for (let x = 16; x < 176; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 11 === 0 ? "P" : "p");
          }
          for (let x = 296; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 11 === 0 ? "P" : "p");
          }
          for (let x = 172; x <= 300; x++) {
            rect(x, 112, 1, 40, x % 6 === 0 ? "B" : "b");
            rect(x, 112, 1, 4, "T");
            rect(x, 148, 1, 4, "T");
          }
          if (!state.riddlesSolved) {
            drawSpriteScaled([
              "..SSSSS..",
              ".SSSSSSS.",
              "SSOOSSOO.",
              "kSSSSSSSk",
              ".SSSyySS.",
              "..k...k.."
            ], 228, 104, 2, phase % 2);
          }
        } else if (loc === "crystal") {
          rect(0, 0, W, H, "k");
          for (let y = 16; y < H - 16; y += 16) {
            for (let x = 16; x < W - 16; x += 16) {
              rect(x, y, 14, 14, (x + y) % 32 === 0 ? "s" : "d");
            }
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 8 === 0 ? "cr" : "S");
          }
          // Три кристалла в зале
          const cCol = state.crystalSolved ? "cr2" : "cr";
          rect(140, 68, 12, 22, cCol);
          rect(234, 68, 12, 22, "lava2");
          rect(328, 68, 12, 22, "b2");
        } else if (loc === "cavern") {
          rect(0, 0, W, H, "T");
          for (let x = 0; x < W; x++) {
            for (let y = 16; y < 52; y++) rect(x, y, 1, 1, (x + y + phase) % 6 === 0 ? "lava2" : "lava");
            for (let y = 208; y < 252; y++) rect(x, y, 1, 1, (x * 2 + y + phase) % 6 === 0 ? "lava2" : "lava");
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -18; dy <= 18; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 7 === 0 ? "k" : "s");
          }
          rect(140, 80, 22, 16, state.chest2Opened ? "s" : "y");
          rect(142, 84, 18, 10, "r");
          if (!state.demonDefeated) {
            drawSpriteScaled([
              "y.......y",
              ".rrrrrrr.",
              "rrOrrrOrr",
              ".RRRRRRR.",
              "rr.RRR.rr",
              "...R.R..."
            ], 316, 116, 2, phase % 2);
          }
        } else if (loc === "labyrinth") {
          rect(0, 0, W, H, "k");
          // Стены лабиринта
          for (let x = 24; x < W - 24; x += 24) {
            rect(x, 24, 12, 56, "S");
            rect(x + 2, 26, 8, 52, "s");
            rect(x, 190, 12, 56, "S");
            rect(x + 2, 192, 8, 52, "s");
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 10 === 0 ? "Y" : "s");
          }
          // 3 рычага
          [160, 236, 312].forEach(function(lx, idx) {
            rect(lx, 84, 8, 12, "S");
            rect(lx + 3, leverStates[idx] ? 74 : 94, 2, 10, state.leverSolved ? "G" : "y");
          });
        } else if (loc === "citadel") {
          rect(0, 0, W, H, "s");
          for (let y = 16; y < H - 16; y += 12) {
            for (let x = 16; x < W - 16; x += 12) {
              rect(x, y, 10, 10, (x + y) % 24 === 0 ? "S" : "s");
            }
          }
          for (let x = 20; x < 340; x++) {
            for (let dy = -12; dy <= 12; dy++) {
              rect(x, 132 + dy, 1, 1, Math.abs(dy) >= 11 ? "y" : (Math.abs(dy) === 10 ? "R" : "r"));
            }
          }
          // Клетка с Артёмом (прутья не закрывают лицо)
          rect(352, 64, 52, 48, "k");
          drawArtemOnMap(368, 76, phase % 2);
          for (let x = 352; x <= 404; x++) {
            rect(x, 64, 1, 2, "y");
            rect(x, 110, 1, 2, "y");
            if (!state.artemRescued && x % 10 === 0) {
              for (let y = 66; y < 110; y++) rect(x, y, 1, 1, "S");
            }
          }
          for (let y = 64; y <= 112; y++) {
            rect(352, y, 2, 1, "y");
            rect(402, y, 2, 1, "y");
          }
          if (!state.sorcererDefeated) {
            drawSpriteScaled([
              "...mmm...",
              "..mmmmm..",
              ".MMMMMMM.",
              "..r...r..",
              ".mmmmmmm.",
              "m.myyym.m",
              "..m...m.."
            ], 280, 116, 2, phase % 2);
          }
        }

        if (LOCATIONS[loc].next) {
          for (let y = 106; y <= 160; y++) {
            for (let x = W - 36; x < W - 20; x++) {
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
          const slide = cutsceneQueue[cutsceneIndex];
          const sc = slide.scene;
          if (sc === "vanya_alone") {
            drawDetailedVanyaPortrait(cutCtx, 24, 0, t, false);
          } else if (sc === "vanya_sword") {
            drawDetailedVanyaPortrait(cutCtx, 24, 0, t, true);
          } else if (sc && sc.indexOf("vs_") === 0) {
            drawDetailedVanyaPortrait(cutCtx, 6, 0, t, true);
            drawEnemyPortrait(cutCtx, slide.enemyType, t);
            cutCtx.drawImage(combatEnemyCtx.canvas, 48, 0);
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
            const speed = 112;
            const nx = Math.max(18, Math.min(W - 36, state.px + vx * speed * dt));
            const ny = Math.max(44, Math.min(H - 52, state.py + vy * speed * dt));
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
