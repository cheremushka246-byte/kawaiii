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
      padding: 0 14px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      font-weight: bold;
      font-size: 13px;
      flex-shrink: 0;
    }
    .hud-group {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .hearts {
      font-size: 16px;
      letter-spacing: 2px;
    }
    .loc-label {
      color: #e6b85c;
      text-transform: uppercase;
    }
    .progress-track {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      background: #0f121f;
      border: 1px solid #5a4628;
      padding: 3px 7px;
    }
    .prog-pip {
      width: 9px;
      height: 9px;
      background: #2b324a;
      border: 1px solid #6d532b;
    }
    .prog-pip.done {
      background: #52bd6b;
    }
    .prog-pip.active {
      background: #ffcd75;
      box-shadow: 0 0 6px #ffcd75;
    }
    .stat-pill {
      background: #0f121f;
      border: 2px solid #5a4628;
      padding: 3px 9px;
      color: #b8e986;
      font-size: 12px;
    }
    .stat-pill.insp {
      color: #ffd982;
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

    .zone-banner {
      position: absolute;
      top: 18px;
      left: 50%;
      transform: translateX(-50%) translateY(-10px);
      background: rgba(18, 22, 38, 0.94);
      border: 2px solid #e6b85c;
      box-shadow: 4px 4px 0 #000000;
      padding: 9px 22px;
      text-align: center;
      z-index: 15;
      pointer-events: none;
      opacity: 0;
      transition: opacity 0.35s ease, transform 0.35s ease;
    }
    .zone-banner.show {
      opacity: 1;
      transform: translateX(-50%) translateY(0px);
    }
    .zone-banner-title {
      font-size: 15px;
      font-weight: 900;
      color: #ffe08a;
      letter-spacing: 1.5px;
      text-transform: uppercase;
    }
    .zone-banner-sub {
      font-size: 12px;
      color: #d8dff2;
      margin-top: 3px;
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

    .dnd-menu-bg {
      background: rgba(10, 9, 15, 0.36);
      overflow: hidden;
    }
    #titleBgCanvas {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
      z-index: 0;
      pointer-events: none;
    }
    .title-content {
      position: relative;
      z-index: 2;
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 24px 36px;
      background: rgba(13, 10, 18, 0.68);
      border: 2px solid rgba(230, 184, 92, 0.55);
      box-shadow: 0 0 40px rgba(0, 0, 0, 0.85);
      gap: 14px;
    }
    .dnd-crest-line {
      width: min(520px, 74vw);
      height: 4px;
      background: linear-gradient(90deg, transparent, #e6b85c, #fff0b8, #e6b85c, transparent);
      box-shadow: 0 3px 0 #000000;
      margin: 4px 0 8px 0;
      animation: crestPulse 2.4s ease-in-out infinite;
    }
    @keyframes crestPulse {
      0%, 100% { transform: scaleX(0.92); opacity: 0.82; }
      50% { transform: scaleX(1.04); opacity: 1; }
    }
    .pixel-title {
      font-size: clamp(28px, 5.2vw, 64px);
      font-weight: 900;
      text-align: center;
      line-height: 1.12;
      letter-spacing: 4px;
      color: #f6c762;
      text-transform: uppercase;
      margin: 0;
      animation: titleFloatGlow 2.8s ease-in-out infinite;
    }
    @keyframes titleFloatGlow {
      0%, 100% {
        transform: translateY(0px) scale(1);
        text-shadow:
          3px 3px 0px #5e1924,
          6px 6px 0px #000000,
          0 0 14px rgba(240, 190, 89, 0.35);
      }
      50% {
        transform: translateY(-4px) scale(1.02);
        color: #ffe08a;
        text-shadow:
          3px 3px 0px #7a1d2c,
          6px 6px 0px #000000,
          0 0 26px rgba(255, 210, 110, 0.75);
      }
    }

    .difficulty-picker {
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: center;
      margin-bottom: 4px;
    }
    .diff-btn {
      font-family: 'Courier New', Courier, monospace;
      font-weight: bold;
      font-size: 12px;
      padding: 8px 14px;
      background: #171d33;
      color: #d6deeb;
      border: 2px solid #6d532b;
      cursor: pointer;
    }
    .diff-btn.active {
      background: #2b4436;
      color: #fff3c4;
      border-color: #ffcd75;
      box-shadow: 0 0 10px rgba(255, 205, 117, 0.3);
    }

    .dnd-btn {
      font-family: 'Courier New', Courier, monospace;
      font-weight: bold;
      font-size: 13px;
      letter-spacing: 0.8px;
      padding: 10px 15px;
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
    .dnd-btn.gold {
      background: #7c4d12;
      color: #fff4c2;
    }
    .dnd-btn.gold:hover {
      background: #9e6318;
      color: #ffffff;
    }
    .dnd-btn.crit-btn {
      background: #6e3514;
      color: #ffe299;
    }
    .dnd-btn.crit-btn:hover {
      background: #94481b;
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
      width: min(960px, 95vw);
      background: #171b2e;
      border: 3px solid #e6b85c;
      box-shadow: 7px 7px 0px #000000;
      padding: 18px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      max-height: 92vh;
      overflow-y: auto;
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
      gap: 32px;
      background: #0e111f;
      border: 2px solid #493b26;
      padding: 12px;
      min-height: 196px;
    }
    .portrait-stage.boss-enraged {
      border-color: #ff5577;
      box-shadow: inset 0 0 28px rgba(196, 54, 72, 0.35);
    }
    .portrait-canvas {
      width: 184px;
      height: 184px;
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
    .combat-subnote {
      font-size: 13px;
      color: #ffd982;
      background: #14182b;
      border-left: 3px solid #e6b85c;
      padding: 8px 12px;
      line-height: 1.4;
    }
    .combat-subnote.fumble {
      color: #ff9eb5;
      border-left-color: #ff4d6d;
    }
    .combat-subnote.phase2 {
      color: #ff85a6;
      border-left-color: #ff4d6d;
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
      width: 64px;
      height: 64px;
      background: #9e2736;
      border: 3px solid #e6b85c;
      display: flex;
      justify-content: center;
      align-items: center;
      font-size: 23px;
      font-weight: 900;
      color: #ffffff;
      clip-path: polygon(50% 0%, 95% 25%, 95% 75%, 50% 100%, 5% 75%, 5% 25%);
      transition: transform 0.12s ease;
    }
    .d20.enemy {
      background: #4b2863;
    }
    .d20.crit {
      background: #c96a16;
      box-shadow: 0 0 16px #ffcf66;
      transform: scale(1.12);
    }
    .d20.fumble {
      background: #383c54;
      border-color: #ff6b8b;
      color: #ffb3c4;
      transform: scale(0.92);
    }
    .d20.rolling {
      animation: diceSpinShake 0.11s infinite;
    }
    @keyframes diceSpinShake {
      0% { transform: rotate(-18deg) scale(1.12); }
      33% { transform: rotate(16deg) scale(0.94); }
      66% { transform: rotate(-12deg) scale(1.08); }
      100% { transform: rotate(12deg) scale(1.0); }
    }

    .combat-actions {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 8px;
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
      gap: 10px;
    }

    .coupon-card {
      background: linear-gradient(135deg, #2b1426 0%, #1c1329 55%, #301820 100%);
      border: 3px solid #e6b85c;
      outline: 2px dashed #ff9ebb;
      outline-offset: -7px;
      padding: 18px 22px;
      text-align: center;
      color: #fff4d2;
      box-shadow: 0 0 24px rgba(255, 117, 151, 0.22), 5px 5px 0 #000;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 8px;
    }
    .coupon-badge {
      font-size: 11px;
      letter-spacing: 3px;
      text-transform: uppercase;
      color: #f0be59;
      background: rgba(0, 0, 0, 0.35);
      padding: 3px 10px;
      border: 1px solid #8c6a37;
    }
    .coupon-title {
      font-size: 21px;
      font-weight: 900;
      color: #ff85a6;
      text-shadow: 2px 2px 0 #000;
    }
    .coupon-sub {
      font-size: 14px;
      color: #f4ebd4;
      max-width: 580px;
      line-height: 1.45;
    }
    .coupon-seal {
      font-size: 12px;
      color: #ffd982;
      font-weight: bold;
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
      font-size: 13px;
      font-weight: bold;
      pointer-events: none;
      z-index: 10;
      max-width: 92vw;
      text-align: center;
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
        <div class="progress-track" id="progressTrack" title="Прогресс локаций"></div>
        <span class="hearts" id="heartsDisplay">❤️❤️❤️</span>
      </div>
      <div class="hud-group">
        <span class="stat-pill" id="hpPill">HP: 100/100</span>
        <span class="stat-pill" id="atkPill">БОНУС АТАКИ: +2</span>
        <span class="stat-pill insp" id="inspPill">ВДОХНОВЕНИЕ: 1/2</span>
        <button class="mini-btn" id="btnAudioToggle" type="button">♪ Звук: ВКЛ</button>
        <button class="mini-btn" id="btnFullscreen" type="button">⛶ Экран</button>
      </div>
    </div>

    <div class="viewport" id="viewport">
      <canvas id="gameCanvas" width="480" height="270" tabindex="0"></canvas>
      <div class="zone-banner" id="zoneBanner">
        <div class="zone-banner-title" id="zoneBannerTitle">1/7: ШЕПЧУЩИЙ ЛЕС</div>
        <div class="zone-banner-sub" id="zoneBannerSub">Цель локации</div>
      </div>
      <div class="floating-hint hidden" id="floatingHint"></div>

      <!-- ГЛАВНОЕ МЕНЮ С D&D ПЕЙЗАЖЕМ -->
      <div class="overlay dnd-menu-bg" id="titleOverlay">
        <canvas id="titleBgCanvas" width="480" height="270"></canvas>
        <div class="title-content">
          <h1 class="pixel-title">DUNGEONS AND VANYA</h1>
          <div class="dnd-crest-line"></div>
          <div class="difficulty-picker" role="group" aria-label="Выбор сложности">
            <button class="diff-btn active" id="diffStory" type="button">Сюжетный</button>
            <button class="diff-btn" id="diffHard" type="button">Хардкорный d20</button>
          </div>
          <button class="dnd-btn" id="btnStartGame" type="button">▶ Начать игру</button>
        </div>
      </div>

      <!-- КАТ-СЦЕНЫ -->
      <div class="overlay hidden" id="cutsceneOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span id="cutsceneTitle">ПРОЛОГ</span>
            <span id="cutsceneStep">1 / 2</span>
          </div>
          <div class="portrait-stage">
            <canvas class="portrait-canvas" id="cutsceneCanvas" width="128" height="64" style="width: 384px; height: 192px;"></canvas>
          </div>
          <div class="dialogue-box" id="cutsceneText"></div>
          <div id="couponContainer" class="hidden">
            <div class="coupon-card">
              <div class="coupon-badge">Королевская Грамота Победы</div>
              <div class="coupon-title">КУПОН НА БЕСКОНЕЧНОЕ КОЛИЧЕСТВО ПОЦЕЛУЕВ</div>
              <div class="coupon-sub">
                Пожалован отважному Ване за прохождение семи испытаний и спасение Артёма из цитадели Злого Колдуна. Предъявителю гарантирована вечная нежность и неограниченный запас поцелуев!
              </div>
              <div class="coupon-seal">Печать Гильдии Искателей Приключений • Срок действия: Бесконечность</div>
              <button class="dnd-btn gold" id="btnDownloadCoupon" type="button">Скачать купон</button>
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
            <span id="combatStatusHp">Враг HP: 46/46 | Жизни: ❤️❤️❤️</span>
          </div>
          <div class="portrait-stage" id="combatPortraitStage">
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatHeroCanvas" width="64" height="64"></canvas>
              <div style="color: #9be7ff; font-weight: bold; margin-top: 4px;" id="combatHeroHpLabel">Ваня: 100 HP</div>
            </div>
            <div style="font-size: 28px; font-weight: bold; color: #e6b85c;">VS</div>
            <div style="text-align: center;">
              <canvas class="portrait-canvas" id="combatEnemyCanvas" width="64" height="64"></canvas>
              <div style="color: #ff7597; font-weight: bold; margin-top: 4px;" id="combatEnemyHpLabel">Враг: 46 HP</div>
            </div>
          </div>
          <div class="dice-arena">
            <div class="dice-box">
              <div class="d20" id="playerDie">d20</div>
              <span style="font-size: 13px; color: #9be7ff;">Кубик Вани</span>
            </div>
            <div class="combat-actions">
              <button class="dnd-btn" id="btnRollDice" type="button">🎲 Атака (d20)</button>
              <button class="dnd-btn crit-btn" id="btnLungeDice" type="button">⚡ Выпад (Вдохн.)</button>
              <button class="dnd-btn alt" id="btnParryDice" type="button">🛡️ Парировать</button>
              <button class="dnd-btn heal" id="btnPotionDice" type="button">🧪 Зелье (2)</button>
            </div>
            <div class="dice-box">
              <div class="d20 enemy" id="enemyDie">?</div>
              <span style="font-size: 13px; color: #ff7597;">Кубик Врага</span>
            </div>
          </div>
          <div class="combat-subnote" id="combatBanter">
            Совет: удачные ходы и криты копят Вдохновение — потрать его на мощный выпад.
          </div>
          <div class="dialogue-box" id="combatLog">
            У Вани в руке меч! Выбери действие в бою.
          </div>
        </div>
      </div>

      <!-- СВЯТИЛИЩЕ УЛУЧШЕНИЙ -->
      <div class="overlay hidden" id="shrineOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>АЛТАРЬ ВЫБОРА</span>
            <span>ОДНО УЛУЧШЕНИЕ</span>
          </div>
          <div class="dialogue-box" id="shrineText">
            Древний алтарь откликается на прикосновение. Выбери одно улучшение для дальнейшего пути.
          </div>
          <div class="puzzle-row">
            <button class="dnd-btn" id="shrineAtk" type="button">Заточка клинка (+2 к атаке)</button>
            <button class="dnd-btn heal" id="shrineHp" type="button">Крепкий панцирь (+25 макс. HP и лечение)</button>
            <button class="dnd-btn alt" id="shrineFocus" type="button">Стойка сосредоточения (+1 к атаке и +15 HP)</button>
          </div>
        </div>
      </div>

      <!-- ЗАГАДКИ ГОЛЕМА -->
      <div class="overlay hidden" id="riddleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>🗿 РУНИЧЕСКИЙ ГОЛЕМ</span>
            <span id="riddleCounter">1 / 2</span>
          </div>
          <div class="dialogue-box" id="riddleQuestion"></div>
          <div class="answers-grid" id="riddleAnswers"></div>
        </div>
      </div>

      <!-- ГОЛОВОЛОМКА 1: АЛТАРЬ ШИФРА -->
      <div class="overlay hidden" id="crystalPuzzleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>АЛТАРЬ ПЯТИ РУН</span>
            <span id="crystalProgress">Выбрано: 0 / 5</span>
          </div>
          <div class="dialogue-box" id="crystalPrompt"></div>
          <div class="puzzle-row">
            <button class="dnd-btn" id="crys1" type="button">1. Алый</button>
            <button class="dnd-btn alt" id="crys2" type="button">2. Лазурный</button>
            <button class="dnd-btn heal" id="crys3" type="button">3. Изумрудный</button>
            <button class="dnd-btn" id="crys4" type="button" style="background:#7a5418;">4. Янтарный</button>
            <button class="dnd-btn" id="crys5" type="button" style="background:#4b2863;">5. Фиолетовый</button>
            <button class="dnd-btn alt" id="crysCheck" type="button">Проверить</button>
            <button class="dnd-btn" id="crysClear" type="button">Сброс</button>
          </div>
        </div>
      </div>

      <!-- ГОЛОВОЛОМКА 2: ПЯТЬ СВЯЗАННЫХ РЫЧАГОВ -->
      <div class="overlay hidden" id="leverPuzzleOverlay">
        <div class="scene-card">
          <div class="scene-header">
            <span>МЕХАНИЗМ ПЯТИ РЫЧАГОВ</span>
            <span id="leverHeaderStatus">Связанный механизм</span>
          </div>
          <div class="dialogue-box" id="leverStateText">
            Каждый рычаг меняет своё состояние; рычаги 2 и 4 при нажатии переворачивают соседний левый (1 и 3); рычаг 5 дополнительно переворачивает рычаг 1. Цель: все 5 рычагов должны смотреть ВВЕРХ.
          </div>
          <div class="puzzle-row">
            <button class="dnd-btn alt" id="levBtn1" type="button">Рычаг 1: ВНИЗ</button>
            <button class="dnd-btn alt" id="levBtn2" type="button">Рычаг 2: ВВЕРХ</button>
            <button class="dnd-btn alt" id="levBtn3" type="button">Рычаг 3: ВНИЗ</button>
            <button class="dnd-btn alt" id="levBtn4" type="button">Рычаг 4: ВВЕРХ</button>
            <button class="dnd-btn alt" id="levBtn5" type="button">Рычаг 5: ВНИЗ</button>
            <button class="dnd-btn" id="levConfirm" type="button">Проверить</button>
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

      const titleBgCanvas = document.getElementById("titleBgCanvas");
      const titleBgCtx = titleBgCanvas.getContext("2d");
      titleBgCtx.imageSmoothingEnabled = false;

      const locLabel = document.getElementById("locLabel");
      const progressTrack = document.getElementById("progressTrack");
      const heartsDisplay = document.getElementById("heartsDisplay");
      const hpPill = document.getElementById("hpPill");
      const atkPill = document.getElementById("atkPill");
      const inspPill = document.getElementById("inspPill");
      const floatingHint = document.getElementById("floatingHint");
      const zoneBanner = document.getElementById("zoneBanner");
      const zoneBannerTitle = document.getElementById("zoneBannerTitle");
      const zoneBannerSub = document.getElementById("zoneBannerSub");

      const titleOverlay = document.getElementById("titleOverlay");
      const cutsceneOverlay = document.getElementById("cutsceneOverlay");
      const combatOverlay = document.getElementById("combatOverlay");
      const shrineOverlay = document.getElementById("shrineOverlay");
      const riddleOverlay = document.getElementById("riddleOverlay");
      const crystalPuzzleOverlay = document.getElementById("crystalPuzzleOverlay");
      const leverPuzzleOverlay = document.getElementById("leverPuzzleOverlay");

      const W = 480;
      const H = 270;

      // Прежняя фоновая музыка и музыка боя
      const MusicEngine = (function() {
        let audioCtx = null;
        let enabled = true;
        let stepIdx = 0;
        let timerId = null;

        const themes = {
          menu: [
            196.00, 293.66, 329.63, 392.00,
            349.23, 293.66, 261.63, 293.66,
            220.00, 329.63, 392.00, 440.00,
            392.00, 329.63, 293.66, 246.94
          ],
          play: [
            261.63, 392.00, 329.63, 440.00,
            392.00, 349.23, 329.63, 293.66,
            246.94, 369.99, 293.66, 392.00,
            329.63, 293.66, 261.63, 329.63
          ],
          combat: [
            164.81, 196.00, 220.00, 196.00,
            155.56, 185.00, 207.65, 185.00,
            146.83, 196.00, 246.94, 220.00,
            174.61, 164.81, 146.83, 130.81
          ],
          victory: [
            293.66, 369.99, 440.00, 587.33,
            523.25, 440.00, 493.88, 587.33,
            440.00, 369.99, 440.00, 587.33,
            659.25, 587.33, 440.00, 587.33
          ]
        };

        let currentMode = "menu";

        function ensureCtx() {
          if (!audioCtx) {
            const AC = window.AudioContext || window.webkitAudioContext;
            if (AC) audioCtx = new AC();
          }
          if (audioCtx && audioCtx.state === "suspended") {
            audioCtx.resume().catch(function() {});
          }
        }

        function playTone(freq, mode) {
          if (!enabled || !audioCtx || !freq) return;
          const now = audioCtx.currentTime;
          const osc = audioCtx.createOscillator();
          const gain = audioCtx.createGain();
          osc.type = mode === "combat" ? "square" : (mode === "victory" ? "triangle" : "sine");
          osc.frequency.setValueAtTime(freq, now);

          const peak = mode === "combat" ? 0.022 : 0.042;
          gain.gain.setValueAtTime(0.0001, now);
          gain.gain.exponentialRampToValueAtTime(peak, now + 0.025);
          gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.25);

          osc.connect(gain);
          gain.connect(audioCtx.destination);
          osc.start(now);
          osc.stop(now + 0.27);
        }

        function sfxNote(freq, dur, type, vol, delay) {
          if (!enabled || !audioCtx) return;
          const start = audioCtx.currentTime + (delay || 0);
          const osc = audioCtx.createOscillator();
          const gain = audioCtx.createGain();
          osc.type = type || "triangle";
          osc.frequency.setValueAtTime(freq, start);

          gain.gain.setValueAtTime(0.0001, start);
          gain.gain.exponentialRampToValueAtTime(vol || 0.08, start + 0.012);
          gain.gain.exponentialRampToValueAtTime(0.0001, start + dur);

          osc.connect(gain);
          gain.connect(audioCtx.destination);
          osc.start(start);
          osc.stop(start + dur + 0.02);
        }

        function tick() {
          const seq = themes[currentMode] || themes.menu;
          const freq = seq[stepIdx % seq.length];
          stepIdx++;
          playTone(freq, currentMode);
        }

        function startLoop() {
          if (timerId) clearInterval(timerId);
          const intervalMs = currentMode === "combat" ? 195 : 270;
          timerId = setInterval(tick, intervalMs);
        }

        return {
          setMode: function(mode) {
            if (currentMode !== mode) {
              currentMode = mode;
              stepIdx = 0;
              startLoop();
            }
          },
          kick: function() {
            ensureCtx();
            if (!timerId) startLoop();
          },
          toggle: function() {
            enabled = !enabled;
            if (enabled) {
              ensureCtx();
              startLoop();
              tick();
            }
            return enabled;
          },
          isEnabled: function() {
            return enabled;
          },
          sfx: function(kind) {
            ensureCtx();
            if (!enabled || !audioCtx) return;
            if (kind === "dice") {
              sfxNote(340, 0.05, "square", 0.05, 0);
              sfxNote(420, 0.05, "square", 0.05, 0.05);
              sfxNote(510, 0.06, "square", 0.05, 0.10);
            } else if (kind === "hit") {
              sfxNote(240, 0.09, "sawtooth", 0.08, 0);
              sfxNote(150, 0.11, "triangle", 0.08, 0.04);
            } else if (kind === "miss") {
              sfxNote(210, 0.07, "sine", 0.06, 0);
              sfxNote(155, 0.11, "sine", 0.05, 0.06);
            } else if (kind === "crit") {
              sfxNote(523.25, 0.08, "triangle", 0.10, 0);
              sfxNote(659.25, 0.08, "triangle", 0.10, 0.06);
              sfxNote(783.99, 0.10, "triangle", 0.11, 0.12);
              sfxNote(1046.50, 0.18, "sine", 0.10, 0.18);
            } else if (kind === "hurt") {
              sfxNote(180, 0.12, "sawtooth", 0.08, 0);
              sfxNote(110, 0.16, "sawtooth", 0.08, 0.07);
            } else if (kind === "heal") {
              sfxNote(440, 0.09, "sine", 0.07, 0);
              sfxNote(554.37, 0.09, "sine", 0.07, 0.07);
              sfxNote(659.25, 0.14, "sine", 0.08, 0.14);
            } else if (kind === "chest") {
              sfxNote(392.00, 0.08, "triangle", 0.08, 0);
              sfxNote(493.88, 0.08, "triangle", 0.08, 0.07);
              sfxNote(587.33, 0.14, "triangle", 0.09, 0.14);
            } else if (kind === "puzzleOk") {
              sfxNote(523.25, 0.08, "triangle", 0.08, 0);
              sfxNote(659.25, 0.08, "triangle", 0.08, 0.08);
              sfxNote(783.99, 0.16, "triangle", 0.09, 0.16);
            } else if (kind === "puzzleErr") {
              sfxNote(220, 0.11, "sawtooth", 0.06, 0);
              sfxNote(174.61, 0.15, "sawtooth", 0.06, 0.09);
            } else if (kind === "phase2") {
              sfxNote(130.81, 0.14, "sawtooth", 0.09, 0);
              sfxNote(196.00, 0.14, "sawtooth", 0.09, 0.11);
              sfxNote(277.18, 0.20, "sawtooth", 0.10, 0.22);
            } else if (kind === "victory") {
              sfxNote(523.25, 0.10, "triangle", 0.09, 0);
              sfxNote(659.25, 0.10, "triangle", 0.09, 0.09);
              sfxNote(783.99, 0.10, "triangle", 0.09, 0.18);
              sfxNote(1046.50, 0.25, "triangle", 0.11, 0.27);
            }
          }
        };
      })();

      const btnAudioToggle = document.getElementById("btnAudioToggle");
      btnAudioToggle.addEventListener("click", function() {
        const on = MusicEngine.toggle();
        btnAudioToggle.textContent = on ? "♪ Звук: ВКЛ" : "♪ Звук: ВЫКЛ";
        focusCanvas();
      });

      const DIFFICULTY_CONFIG = {
        story: {
          label: "Сюжетный",
          maxHp: 100,
          potions: 2,
          enemyAtkDelta: 0,
          enemyScale: 0.9,
          phase2Bonus: 5
        },
        hard: {
          label: "Хардкорный d20",
          maxHp: 82,
          potions: 1,
          enemyAtkDelta: 6,
          enemyScale: 1.15,
          phase2Bonus: 7
        }
      };

      let selectedDifficulty = "story";

      const diffStoryBtn = document.getElementById("diffStory");
      const diffHardBtn = document.getElementById("diffHard");

      function setDifficultyUi(mode) {
        selectedDifficulty = mode;
        diffStoryBtn.classList.toggle("active", mode === "story");
        diffHardBtn.classList.toggle("active", mode === "hard");
      }

      diffStoryBtn.addEventListener("click", function() {
        MusicEngine.kick();
        setDifficultyUi("story");
      });
      diffHardBtn.addEventListener("click", function() {
        MusicEngine.kick();
        setDifficultyUi("hard");
      });

      const PAL = {
        g: "#298246", G: "#52bd6b", d: "#184f30", sh: "#10301e",
        t: "#874f33", T: "#5c3326", p: "#d6b37e", P: "#a88356",
        w: "#226ba6", W: "#66c2f0", c: "#f4f4f4", b: "#9c6538",
        B: "#6b3e21", s: "#46506b", S: "#7a89ad", k: "#181c2b",
        o: "#eb7852", O: "#ffb55e", y: "#ffcd75", Y: "#d99b38",
        r: "#c43648", R: "#8f2232", m: "#833696", M: "#c26ee0",
        b2: "#41a6f6", n: "#382820", lava: "#ff5522", lava2: "#ffaa22",
        cr: "#4fe3c1", cr2: "#a8ffea",
        hb: "#e3c598", hbd: "#b59367",
        sk: "#f2c69b", skd: "#c9966b",
        gl: "#9be7ff", glf: "#8c5828",
        sj: "#565c6e", sjd: "#383d4b", sjl: "#767e94", tie: "#171a24",
        sw: "#e6f2ff",
        fb: "#5e432c", fbd: "#3a2718", fc: "#181b26", fcd: "#2c3145",
        eye: "#4a6b5d", lip: "#d98282", heart: "#ff4d6d"
      };

      const LOC_ORDER = ["forest", "ruins", "bridge", "crystal", "cavern", "labyrinth", "citadel"];

      const LOCATIONS = {
        forest:    { idx: 0, name: "1/7: ШЕПЧУЩИЙ ЛЕС",         goal: "Открой сундук, победи Гоблина и иди в портал справа.", next: "ruins",     portalX: 438, yMin: 106, yMax: 160 },
        ruins:     { idx: 1, name: "2/7: РУИНЫ ДРЕВНИХ",        goal: "Загляни к алтарю, одолей Скелета-Стража и пройди в портал.", next: "bridge",    portalX: 438, yMin: 106, yMax: 160 },
        bridge:    { idx: 2, name: "3/7: МОСТ ЗАБВЕНИЯ",        goal: "Ответь на оба вопроса Голема и перейди мост к порталу.", next: "crystal",   portalX: 438, yMin: 106, yMax: 160 },
        crystal:   { idx: 3, name: "4/7: ЗАЛ КРИСТАЛЛОВ",        goal: "Собери верную цепочку из 5 рун у алтаря в центре зала.", next: "cavern",    portalX: 438, yMin: 106, yMax: 160 },
        cavern:    { idx: 4, name: "5/7: ЛАВОВЫЕ ПЕЩЕРЫ",      goal: "Возьми усиления, победи Огненного Демона и иди в портал.", next: "labyrinth", portalX: 438, yMin: 106, yMax: 160 },
        labyrinth: { idx: 5, name: "6/7: ВРАТА ЛАБИРИНТА",     goal: "Переведи все 5 связанных рычагов в положение ВВЕРХ.", next: "citadel",   portalX: 438, yMin: 106, yMax: 160 },
        citadel:   { idx: 6, name: "7/7: ТРОННЫЙ ЗАЛ ЦИТАДЕЛИ", goal: "Победи Злого Колдуна (включая 2-ю фазу!) и освободи Артёма.", next: null,        portalX: null, yMin: 0, yMax: 0 }
      };

      const ENEMY_THREATS = {
        goblin: {
          title: "ВСТРЕЧА: ЛЕСНОЙ ГОБЛИН",
          text: "Лесной Гоблин скалит острые зубы и крутит кинжал: «Артём теперь мой трофей! Я прикончу тебя в лесу и никому его не отдам!»"
        },
        skeleton: {
          title: "ВСТРЕЧА: СКЕЛЕТ-СТРАЖ",
          text: "Скелет-Страж с лязгом поднимает тяжёлую секиру: «Ни шагу дальше к Артёму! Я раскрошу тебя в пыль и запру его навечно!»"
        },
        demon: {
          title: "ВСТРЕЧА: ОГНЕННЫЙ ДЕМОН",
          text: "Из пламени выступает Огненный Демон: «Я сожгу тебя дотла в жарком дыхании! Артём останется в плену, а ты сгинешь!»"
        },
        sorcerer: {
          title: "ФИНАЛ: ЗЛОЙ КОЛДУН",
          text: "Злой Колдун вскидывает посох: «Твоя прогулка окончена! Тёмный удар разорвёт тебя на части, и Артём останется со мной навсегда!»"
        }
      };

      const ENEMY_REACTIONS = {
        goblin: {
          lunge: "Гоблин ойкает: «Эй, слишком быстро! Куда так летишь?!»",
          parry: "Гоблин злится: «Хватит выставлять железяку перед носом!»",
          potion: "Гоблин ухмыляется: «Пей-пей, всё равно догоню!»",
          crit: "Гоблин отлетает: «Ай-яй-яй, меткий у тебя удар!»",
          fumble: "Гоблин хохочет: «Мимо, мимо! Смотри под ноги!»"
        },
        skeleton: {
          lunge: "Кости Скелета-Стража глухо звякают от стремительного выпада.",
          parry: "Секира Стража скрежещет о стойку Вани: «Твёрдая оборона...»",
          potion: "Глазницы Стража вспыхивают красным при виде зелья.",
          crit: "Скелет-Страж содрогается от сокрушительного удара!",
          fumble: "Скелет-Страж молчаливо выжидает после промаха Вани."
        },
        demon: {
          lunge: "Огненный Демон шипит: «Острый клинок режет даже жар!»",
          parry: "Искры гаснут о защитную стойку Вани: «Неплохая выучка!»",
          potion: "Демон рычит: «Пламя не погасить одними глотками!»",
          crit: "Пламя Демона вздрагивает от критического удара Вани!",
          fumble: "Демон усмехается: «Жар сбивает прицел, смертный?»"
        },
        sorcerer: {
          lunge: "Злой Колдун морщится: «Дерзкий выпад... но магия глубже!»",
          parry: "Посох Колдуна бьётся о стойку Вани: «Ты упрямее, чем я думал.»",
          potion: "Колдун хмурится: «Зелья лишь оттягивают неизбежное!»",
          crit: "Мантия Колдуна развевается от сокрушительного крита!",
          fumble: "Колдун смеётся: «Оступился — и это твой конец!»"
        }
      };

      const CRIT_QUOTES = [
        "КРИТИЧЕСКИЙ УДАР (20)! Ваня вкладывает всю силу в точный выпад — очки блестят, клинок поёт!",
        "НАТУРАЛЬНАЯ ДВАДЦАТКА! Блестящий расчёт и молниеносный удар прямо в слабую точку врага!",
        "КРИТ 20! Удача на стороне Вани — сокрушительный удар оставляет врагу мало шансов!"
      ];

      const FUMBLE_QUOTES = [
        "НЕУДАЧНЫЙ БРОСОК (1)! Клинок скользнул в сторону, но Ваня вовремя держит равновесие.",
        "ПРОВАЛ (1)! Кубик подвёл — удар вышел слабым, зато следующий ход можно перевернуть с умом.",
        "НИЗКИЙ БРОСОК (1)! Ваня едва не оступился, но не теряет духа ради Артёма."
      ];

      const LOW_ROLL_QUOTES = [
        "Неточный бросок — удар вышел скользящим, но схватка ещё впереди.",
        "Бросок невысокий: враг успевает прикрыться отчасти.",
        "Сдержанный бросок — стоит приберечь Вдохновение или встать в защиту."
      ];

      const RIDDLES = [
        {
          q: "Что Артём сказал тебе в первые минуты вашей встречи?",
          options: ["Видишь я не скуф", "Как дела", "Ты че подстригся?"],
          correct: 2
        },
        {
          q: "Что Артёму нравится в тебе больше всего?",
          options: ["Глаза", "Живот", "Руки"],
          correct: 1
        }
      ];

      const CRYSTAL_CLUE_TEXT =
        "Надпись гласит: «Первый знак стоит у левого края, второй — на три правее него, третий — у самого правого края, четвёртый — между первым и вторым, пятый — между вторым и третьим». В ряду слева направо: [1: Алый, 2: Лазурный, 3: Изумрудный, 4: Янтарный, 5: Фиолетовый].";

      let state = null;
      const keys = new Set();
      let activeOverlay = "title";
      let cutsceneQueue = [];
      let cutsceneIndex = 0;
      let cutsceneAfterAction = null;
      let currentEnemy = null;
      let isRolling = false;
      let parryBonusNext = 0;
      let lungeReductionNext = 1.0;
      let potionsLeft = 2;
      let currentRiddleIdx = 0;
      let crystalSeq = [];
      let leverStates = [false, true, false, true, false];
      let bannerTimerId = null;

      function showZoneBanner(locKey) {
        const info = LOCATIONS[locKey];
        if (!info || !zoneBanner) return;
        zoneBannerTitle.textContent = info.name;
        zoneBannerSub.textContent = info.goal;
        zoneBanner.classList.add("show");
        if (bannerTimerId) clearTimeout(bannerTimerId);
        bannerTimerId = setTimeout(function() {
          zoneBanner.classList.remove("show");
        }, 2300);
      }

      function renderProgressTrack() {
        if (!progressTrack || !state) return;
        const curIdx = LOCATIONS[state.loc] ? LOCATIONS[state.loc].idx : 0;
        let html = "";
        for (let i = 0; i < LOC_ORDER.length; i++) {
          let cls = "prog-pip";
          if (activeOverlay !== "title") {
            if (i < curIdx) cls += " done";
            else if (i === curIdx) cls += " active";
          }
          html += '<span class="' + cls + '"></span>';
        }
        progressTrack.innerHTML = html;
      }

      function updateHud() {
        if (!state) return;
        locLabel.textContent = activeOverlay === "title" ? "DUNGEONS AND VANYA" : LOCATIONS[state.loc].name;
        renderProgressTrack();
        let h = "";
        for (let i = 0; i < 3; i++) h += i < state.lives ? "❤️" : "🖤";
        heartsDisplay.textContent = h;
        hpPill.textContent = "HP: " + Math.max(0, state.hp) + "/" + state.maxHp;
        atkPill.textContent = "БОНУС АТАКИ: +" + state.atkBonus;
        inspPill.textContent = "ВДОХНОВЕНИЕ: " + state.inspiration + "/2";

        const btnLunge = document.getElementById("btnLungeDice");
        if (btnLunge) {
          btnLunge.disabled = isRolling || state.inspiration <= 0;
          btnLunge.textContent = "⚡ Выпад (" + state.inspiration + ")";
        }

        if (activeOverlay === "title") {
          MusicEngine.setMode("menu");
        } else if (activeOverlay === "combat") {
          MusicEngine.setMode("combat");
        } else if (state.artemRescued) {
          MusicEngine.setMode("victory");
        } else {
          MusicEngine.setMode("play");
        }
      }

      function resetGame() {
        const cfg = DIFFICULTY_CONFIG[selectedDifficulty] || DIFFICULTY_CONFIG.story;
        potionsLeft = cfg.potions;
        state = {
          difficulty: selectedDifficulty,
          loc: "forest",
          px: 34,
          py: 120,
          lives: 3,
          hp: cfg.maxHp,
          maxHp: cfg.maxHp,
          atkBonus: 2,
          inspiration: 1,
          animTime: 0,
          isMoving: false,
          chest1Opened: false,
          chest2Opened: false,
          shrine1Used: false,
          shrine2Used: false,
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
        leverStates = [false, true, false, true, false];
        updateHud();
      }

      resetGame();

      function drawDndTitleLandscape(t) {
        const phase = Math.floor(t * 4) % 4;
        function r(x, y, w, h, col) {
          titleBgCtx.fillStyle = col;
          titleBgCtx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
        }

        r(0, 0, W, 145, "#110f24");
        r(0, 65, W, 80, "#1c1533");
        r(0, 110, W, 38, "#2b1c38");

        r(392, 24, 24, 24, "#fff2c2");
        r(396, 28, 16, 16, "#ffe082");
        const stars = [[36, 22], [94, 38], [148, 18], [212, 34], [276, 20], [336, 44], [66, 74], [182, 66], [312, 72]];
        stars.forEach(function(st, i) {
          const twinkle = (Math.floor(t * 3 + i) % 3 === 0) ? "#ffffff" : "#9ba4d4";
          r(st[0], st[1], 2, 2, twinkle);
        });

        for (let x = 0; x < W; x += 6) {
          const h1 = Math.round(48 + Math.sin(x * 0.016) * 26 + Math.cos(x * 0.035) * 10);
          r(x, 140 - h1, 6, h1, "#25203d");
        }
        r(344, 72, 16, 44, "#2d2642");
        r(342, 66, 20, 6, "#463a5c");
        r(362, 62, 18, 54, "#352c4d");
        r(360, 54, 22, 8, "#564670");
        r(382, 76, 14, 40, "#2d2642");
        r(368, 74, 6, 8, phase % 2 === 0 ? "#ffb55e" : "#ffcd75");

        r(218, 92, 44, 54, "#3b354f");
        r(222, 96, 36, 48, "#181429");
        for (let y = 98; y < 144; y += 2) {
          for (let x = 224; x < 256; x += 2) {
            const c = ((x + y + phase) % 3 === 0) ? "#c26ee0" : (((x * 3 + y) % 4 === 0) ? "#66c2f0" : "#833696");
            r(x, y, 2, 2, c);
          }
        }

        r(0, 142, W, H - 142, "#173b2b");
        for (let y = 144; y < H; y += 6) {
          r(0, y, W, 2, (y + phase) % 12 === 0 ? "#20523b" : "#122e21");
        }
        for (let x = 30; x < W - 30; x += 4) {
          const pw = 18 + Math.sin(x * 0.02) * 5;
          r(x, 178 - pw / 2, 4, pw, "#9e7b52");
          r(x, 182 - pw / 2, 4, 3, "#785a38");
        }

        [[28, 108], [64, 114], [104, 104], [412, 106], [442, 116]].forEach(function(tr) {
          r(tr[0] + 6, tr[1] + 24, 6, 12, "#4a2c18");
          r(tr[0], tr[1] + 12, 18, 12, "#123324");
          r(tr[0] + 3, tr[1] + 4, 12, 10, "#1c4d35");
          r(tr[0] + 6, tr[1] - 2, 6, 8, "#296b48");
        });

        [[166, 134], [312, 134]].forEach(function(torch, idx) {
          r(torch[0], torch[1] + 8, 4, 14, "#5c3326");
          const fl = (phase + idx) % 2 === 0 ? "#ffaa22" : "#ff5522";
          r(torch[0] - 1, torch[1] + 1, 6, 7, fl);
          r(torch[0] + 1, torch[1] - 2, 2, 4, "#fff2c2");
        });

        for (let i = 0; i < 16; i++) {
          const sx = ((i * 37 + Math.floor(t * 28)) % (W - 20)) + 10;
          const sy = 155 - ((i * 19 + Math.floor(t * 22)) % 120);
          r(sx, sy, 2, 2, i % 2 === 0 ? "#ffcd75" : "#ff85a6");
        }
      }

      function downloadCouponJpg() {
        const cw = 900;
        const ch = 540;
        const cCanvas = document.createElement("canvas");
        cCanvas.width = cw;
        cCanvas.height = ch;
        const cCtx = cCanvas.getContext("2d");

        const grad = cCtx.createLinearGradient(0, 0, cw, ch);
        grad.addColorStop(0, "#241120");
        grad.addColorStop(0.5, "#171226");
        grad.addColorStop(1, "#2b151d");
        cCtx.fillStyle = grad;
        cCtx.fillRect(0, 0, cw, ch);

        cCtx.strokeStyle = "#e6b85c";
        cCtx.lineWidth = 8;
        cCtx.strokeRect(22, 22, cw - 44, ch - 44);

        cCtx.setLineDash([12, 8]);
        cCtx.strokeStyle = "#ff85a6";
        cCtx.lineWidth = 3;
        cCtx.strokeRect(38, 38, cw - 76, ch - 76);
        cCtx.setLineDash([]);

        cCtx.textAlign = "center";
        cCtx.fillStyle = "#f0be59";
        cCtx.font = "bold 18px 'Courier New', monospace";
        cCtx.fillText("DUNGEONS AND VANYA • СЕРТИФИКАТ ПОБЕДЫ", cw / 2, 92);

        cCtx.fillStyle = "#ff85a6";
        cCtx.font = "bold 36px 'Courier New', monospace";
        cCtx.fillText("КУПОН НА БЕСКОНЕЧНОЕ", cw / 2, 162);
        cCtx.fillText("КОЛИЧЕСТВО ПОЦЕЛУЕВ", cw / 2, 210);

        cCtx.strokeStyle = "#8c6a37";
        cCtx.lineWidth = 2;
        cCtx.beginPath();
        cCtx.moveTo(140, 240);
        cCtx.lineTo(cw - 140, 240);
        cCtx.stroke();

        cCtx.fillStyle = "#f4f1ea";
        cCtx.font = "21px 'Courier New', monospace";
        cCtx.fillText("Выдан отважному Ване за прохождение семи испытаний", cw / 2, 290);
        cCtx.fillText("и спасение Артёма из цитадели Злого Колдуна.", cw / 2, 326);

        cCtx.fillStyle = "#ffe08a";
        cCtx.font = "bold 22px 'Courier New', monospace";
        cCtx.fillText("Статус: НЕОГРАНИЧЕННО • Срок действия: ВЕЧНО", cw / 2, 384);

        cCtx.fillStyle = "#9e2736";
        cCtx.beginPath();
        cCtx.arc(cw / 2, 452, 34, 0, Math.PI * 2);
        cCtx.fill();
        cCtx.strokeStyle = "#e6b85c";
        cCtx.lineWidth = 3;
        cCtx.stroke();

        cCtx.fillStyle = "#fff3c4";
        cCtx.font = "bold 22px 'Courier New', monospace";
        cCtx.fillText("♥", cw / 2, 460);

        const dataUrl = cCanvas.toDataURL("image/jpeg", 0.94);
        const link = document.createElement("a");
        link.href = dataUrl;
        link.download = "kupon_vanya_artem.jpg";
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        MusicEngine.sfx("chest");
        setLog("Купон сохранён в файл kupon_vanya_artem.jpg");
      }

      document.getElementById("btnDownloadCoupon").addEventListener("click", function() {
        MusicEngine.kick();
        downloadCouponJpg();
      });

      function focusCanvas() {
        try { canvas.focus({ preventScroll: true }); } catch (err) { canvas.focus(); }
      }

      document.getElementById("btnFullscreen").addEventListener("click", function() {
        MusicEngine.kick();
        const isFs = Boolean(document.fullscreenElement || document.webkitFullscreenElement);
        if (!isFs && gameShell.requestFullscreen) {
          gameShell.requestFullscreen().catch(function() {});
        } else if (isFs && document.exitFullscreen) {
          document.exitFullscreen().catch(function() {});
        }
        focusCanvas();
      });

      function drawDetailedVanyaPortrait(targetCtx, ox, oy, t, withSword) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        p(16, 40, 32, 23, "sj");
        p(16, 40, 3, 23, "sjd");
        p(45, 40, 3, 23, "sjd");
        for (let sx = 20; sx <= 42; sx += 4) {
          p(sx, 40, 1, 23, "sjl");
        }
        p(25, 39, 14, 9, "c");
        p(28, 40, 8, 7, "sjl");
        p(30, 41, 4, 21, "tie");
        p(31, 43, 2, 2, "sjl");
        p(28, 34, 8, 6, "skd");
        p(29, 34, 6, 5, "sk");

        p(21, 9, 22, 6, "hb");
        p(22, 9, 20, 2, "hbd");
        p(20, 13, 3, 6, "hb");
        p(41, 13, 3, 6, "hb");

        p(22, 15, 20, 19, "sk");
        p(22, 26, 2, 7, "skd");
        p(40, 26, 2, 7, "skd");
        p(20, 20, 2, 5, "skd");
        p(42, 20, 2, 5, "skd");

        p(23, 18, 8, 6, "glf");
        p(24, 19, 6, 4, "gl");
        p(25, 19, 2, 2, "c");
        p(31, 20, 2, 2, "glf");
        p(33, 18, 8, 6, "glf");
        p(34, 19, 6, 4, "gl");
        p(35, 19, 2, 2, "c");

        p(31, 22, 2, 4, "skd");
        p(32, 25, 2, 1, "sk");

        p(29, 27, 6, 2, "hbd");
        p(30, 27, 4, 1, "hb");
        p(29, 29, 6, 1, "sk");
        p(28, 30, 8, 4, "hb");
        p(29, 30, 6, 2, "hbd");
        p(29, 34, 6, 1, "hbd");

        if (withSword) {
          const swBob = (Math.floor(t * 6) % 2) * -1;
          targetCtx.fillStyle = PAL.Y;
          targetCtx.fillRect(ox + 51, oy + 36 + swBob, 8, 2);
          targetCtx.fillStyle = PAL.t;
          targetCtx.fillRect(ox + 54, oy + 38 + swBob, 2, 7);
          targetCtx.fillStyle = PAL.sw;
          targetCtx.fillRect(ox + 54, oy + 10 + swBob, 2, 26);
          targetCtx.fillStyle = PAL.c;
          targetCtx.fillRect(ox + 54, oy + 10 + swBob, 1, 24);
        }
      }

      function drawDetailedArtemPortrait(targetCtx, ox, oy, t) {
        const bob = Math.floor(t * 3) % 2;
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(ox + x, oy + y + bob, w, h);
        }
        p(15, 35, 34, 28, "fc");
        p(18, 32, 28, 9, "fcd");
        p(20, 33, 24, 6, "fc");
        p(17, 36, 3, 24, "fcd");
        p(44, 36, 3, 24, "fcd");
        p(24, 42, 16, 2, "fcd");
        p(31, 42, 2, 20, "fcd");

        p(22, 14, 20, 19, "sk");
        p(22, 25, 2, 7, "skd");
        p(40, 25, 2, 7, "skd");
        p(20, 20, 2, 5, "skd");
        p(42, 20, 2, 5, "skd");

        p(21, 8, 22, 4, "fb");
        p(20, 12, 24, 4, "fbd");
        p(21, 12, 7, 5, "fb");
        p(28, 12, 6, 4, "fbd");
        p(34, 12, 8, 5, "fb");
        p(36, 15, 4, 3, "fbd");
        p(23, 15, 4, 2, "fbd");

        p(24, 18, 6, 1, "fbd");
        p(34, 18, 6, 1, "fbd");
        p(25, 20, 4, 3, "eye");
        p(26, 20, 2, 1, "c");
        p(35, 20, 4, 3, "eye");
        p(36, 20, 2, 1, "c");
        p(31, 23, 2, 3, "skd");
        p(28, 28, 8, 2, "lip");
        p(29, 28, 6, 1, "heart");
      }

      function drawEnemyPortrait(targetCtx, type, t, enraged) {
        targetCtx.clearRect(0, 0, 64, 64);
        const bob = Math.floor(t * (enraged ? 7 : 4)) % 2;
        if (enraged) {
          targetCtx.fillStyle = (Math.floor(t * 8) % 2 === 0) ? "rgba(255, 77, 109, 0.28)" : "rgba(194, 110, 224, 0.24)";
          targetCtx.fillRect(6, 4, 52, 58);
        }
        function p(x, y, w, h, col) {
          targetCtx.fillStyle = PAL[col] || col;
          targetCtx.fillRect(x, y + bob, w, h);
        }
        if (type === "goblin") {
          p(8, 19, 9, 5, "G");
          p(9, 20, 7, 3, "g");
          p(47, 19, 9, 5, "G");
          p(48, 20, 7, 3, "g");
          p(18, 11, 28, 22, "g");
          p(19, 11, 26, 4, "G");
          p(19, 30, 26, 3, "d");
          p(22, 17, 7, 2, "d");
          p(35, 17, 7, 2, "d");
          p(23, 19, 5, 4, "r");
          p(24, 19, 2, 2, "y");
          p(36, 19, 5, 4, "r");
          p(37, 19, 2, 2, "y");
          p(24, 27, 16, 2, "d");
          p(26, 27, 2, 4, "c");
          p(36, 27, 2, 4, "c");
          p(15, 34, 34, 26, "t");
          p(18, 36, 28, 24, "b");
          p(30, 34, 4, 26, "T");
          p(50, 28, 3, 18, "sw");
          p(48, 44, 7, 2, "y");
        } else if (type === "skeleton") {
          p(21, 9, 22, 20, "c");
          p(22, 10, 20, 3, "S");
          p(27, 10, 2, 6, "s");
          p(35, 11, 2, 5, "s");
          p(24, 16, 6, 6, "k");
          p(34, 16, 6, 6, "k");
          p(25, 17, 3, 3, "r");
          p(35, 17, 3, 3, "r");
          p(31, 23, 2, 3, "s");
          p(25, 27, 14, 3, "S");
          p(27, 27, 2, 3, "k");
          p(31, 27, 2, 3, "k");
          p(35, 27, 2, 3, "k");
          p(16, 33, 32, 27, "s");
          p(19, 35, 26, 25, "S");
          p(24, 38, 16, 2, "c");
          p(24, 44, 16, 2, "c");
          p(24, 50, 16, 2, "c");
          p(31, 35, 2, 22, "s");
        } else if (type === "demon") {
          p(14, 5, 5, 10, "y");
          p(17, 9, 4, 7, "Y");
          p(45, 5, 5, 10, "y");
          p(43, 9, 4, 7, "Y");
          p(19, 14, 26, 20, "r");
          p(20, 14, 24, 3, "R");
          p(22, 19, 6, 4, "y");
          p(24, 20, 2, 2, "k");
          p(36, 19, 6, 4, "y");
          p(38, 20, 2, 2, "k");
          p(25, 28, 14, 3, "k");
          p(27, 28, 2, 4, "c");
          p(35, 28, 2, 4, "c");
          p(14, 35, 36, 25, "R");
          p(17, 37, 30, 23, "r");
          p(26, 37, 12, 23, "O");
          p(29, 41, 6, 15, "lava2");
        } else {
          p(28, 2, 8, 5, enraged ? "r" : "m");
          p(23, 7, 18, 6, enraged ? "r" : "m");
          p(15, 13, 34, 4, enraged ? "y" : "M");
          p(20, 17, 24, 15, "skd");
          p(23, 21, 6, 3, enraged ? "y" : "r");
          p(35, 21, 6, 3, enraged ? "y" : "r");
          p(26, 28, 12, 2, "k");
          p(14, 33, 36, 27, enraged ? "R" : "m");
          p(17, 35, 30, 25, enraged ? "r" : "M");
          p(29, 33, 6, 27, "y");
          p(31, 37, 2, 19, enraged ? "heart" : "O");
          p(51, 17, 3, 43, "t");
          p(49, 11, 7, 7, enraged ? "heart" : "M");
          p(51, 13, 3, 3, "c");
        }
      }

      function startCutscene(slides, onComplete) {
        cutsceneQueue = slides;
        cutsceneIndex = 0;
        cutsceneAfterAction = onComplete || null;
        activeOverlay = "cutscene";
        titleOverlay.classList.add("hidden");
        combatOverlay.classList.add("hidden");
        shrineOverlay.classList.add("hidden");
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
        MusicEngine.kick();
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
        MusicEngine.kick();
        MusicEngine.sfx("chest");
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
          updateHud();
          showZoneBanner(state.loc);
          setLog("Режим: " + DIFFICULTY_CONFIG[state.difficulty].label + ". Цель: " + LOCATIONS[state.loc].goal);
          focusCanvas();
        });
      });

      function triggerEnemyCutscene(enemyType, enemyConfig) {
        MusicEngine.sfx("dice");
        const info = ENEMY_THREATS[enemyType];
        const cfg = DIFFICULTY_CONFIG[state.difficulty] || DIFFICULTY_CONFIG.story;
        const adjusted = Object.assign({}, enemyConfig, {
          atk: Math.max(4, enemyConfig.atk + cfg.enemyAtkDelta),
          dmgScale: cfg.enemyScale,
          phase2Bonus: cfg.phase2Bonus
        });
        startCutscene([
          {
            title: info.title,
            scene: "vs_enemy",
            enemyType: enemyType,
            text: info.text
          }
        ], function() {
          openCombat(adjusted);
        });
      }

      function getEnemyReaction(kind) {
        if (!currentEnemy) return "";
        const bank = ENEMY_REACTIONS[currentEnemy.type];
        return (bank && bank[kind]) ? " " + bank[kind] : "";
      }

      function openCombat(enemyConfig) {
        const cfg = DIFFICULTY_CONFIG[state.difficulty] || DIFFICULTY_CONFIG.story;
        currentEnemy = Object.assign({}, enemyConfig, {
          isBoss: enemyConfig.type === "sorcerer",
          phaseTwo: false
        });
        parryBonusNext = 0;
        lungeReductionNext = 1.0;
        potionsLeft = cfg.potions;
        activeOverlay = "combat";
        updateHud();
        combatOverlay.classList.remove("hidden");
        document.getElementById("combatPortraitStage").classList.remove("boss-enraged");
        document.getElementById("combatEnemyName").textContent = "СХВАТКА: " + currentEnemy.name.toUpperCase();

        const pDie = document.getElementById("playerDie");
        const eDie = document.getElementById("enemyDie");
        pDie.textContent = "d20";
        pDie.classList.remove("crit", "fumble");
        eDie.textContent = "?";
        eDie.classList.remove("crit", "fumble");

        setCombatButtonsDisabled(false);
        document.getElementById("btnPotionDice").textContent = "🧪 Зелье (" + potionsLeft + ")";

        const banterEl = document.getElementById("combatBanter");
        banterEl.classList.remove("fumble", "phase2");
        banterEl.textContent = currentEnemy.isBoss
          ? "Финальный бой! На 50% HP Злой Колдун перейдёт во 2-ю фазу — береги Вдохновение и зелья."
          : "Ваня держит стойку. Выбери атаку, вдохновлённый выпад, парирование или зелье.";
        document.getElementById("combatLog").textContent =
          "У Вани в руке меч! Бросай d20 или используй приём.";
        updateCombatLabels();
      }

      function updateCombatLabels() {
        if (!currentEnemy) return;
        let h = "";
        for (let i = 0; i < 3; i++) h += i < state.lives ? "❤️" : "🖤";
        const phaseTag = currentEnemy.isBoss ? (currentEnemy.phaseTwo ? " [ФАЗА II]" : " [ФАЗА I]") : "";
        document.getElementById("combatStatusHp").textContent =
          "Враг HP: " + Math.max(0, currentEnemy.hp) + "/" + currentEnemy.maxHp + phaseTag + " | Жизни: " + h;
        document.getElementById("combatHeroHpLabel").textContent = "Ваня: " + Math.max(0, state.hp) + " HP";
        document.getElementById("combatEnemyHpLabel").textContent =
          currentEnemy.name + phaseTag + ": " + Math.max(0, currentEnemy.hp) + " HP";
        updateHud();
      }

      function setCombatButtonsDisabled(dis) {
        document.getElementById("btnRollDice").disabled = dis;
        document.getElementById("btnLungeDice").disabled = dis || state.inspiration <= 0;
        document.getElementById("btnParryDice").disabled = dis;
        document.getElementById("btnPotionDice").disabled = dis || potionsLeft <= 0;
      }

      function checkBossPhaseShift() {
        if (!currentEnemy || !currentEnemy.isBoss || currentEnemy.phaseTwo) return "";
        if (currentEnemy.hp > 0 && currentEnemy.hp <= Math.floor(currentEnemy.maxHp * 0.5)) {
          currentEnemy.phaseTwo = true;
          const bonus = currentEnemy.phase2Bonus || 5;
          currentEnemy.atk += bonus;
          MusicEngine.sfx("phase2");
          document.getElementById("combatPortraitStage").classList.add("boss-enraged");
          const banterEl = document.getElementById("combatBanter");
          banterEl.classList.remove("fumble");
          banterEl.classList.add("phase2");
          banterEl.textContent =
            "ФАЗА II! Злой Колдун вспыхивает тёмным пламенем и усиливает атаки (+" + bonus + " к урону)!";
          return " 🔥 Колдун переходит во 2-ю фазу! ";
        }
        return "";
      }

      function enemyTurn(damageReductionFactor, extraLogPrefix) {
        const eDieEl = document.getElementById("enemyDie");
        const eRoll = Math.floor(Math.random() * 20) + 1;
        eDieEl.textContent = eRoll;

        const scale = currentEnemy.dmgScale || 1.0;
        let eDmg = Math.max(6, Math.floor((Math.floor(eRoll * 0.9) + currentEnemy.atk) * scale));
        if (eRoll === 20) eDmg += Math.round(8 * scale);
        if (eRoll === 1) eDmg = Math.max(3, Math.round(4 * scale));
        eDmg = Math.max(2, Math.round(eDmg * damageReductionFactor * lungeReductionNext));
        lungeReductionNext = 1.0;

        state.hp -= eDmg;
        updateCombatLabels();

        if (state.hp <= 0) {
          state.lives -= 1;
          updateCombatLabels();
          if (state.lives > 0) {
            state.hp = state.maxHp;
            updateCombatLabels();
            MusicEngine.sfx("hurt");
            document.getElementById("combatBanter").textContent =
              "Второй шанс! Ваня переводит дух и снова сжимает рукоять.";
            document.getElementById("combatLog").textContent =
              extraLogPrefix + "Враг выбросил " + eRoll + " (-" + eDmg +
              " HP). Потеряна жизнь! Осталось " + state.lives + " ❤️. Выбирай действие!";
            setCombatButtonsDisabled(false);
            isRolling = false;
          } else {
            MusicEngine.sfx("hurt");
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

        const banterEl = document.getElementById("combatBanter");
        if (!banterEl.classList.contains("fumble") && !banterEl.classList.contains("phase2")) {
          if (eDmg <= 6) {
            MusicEngine.sfx("heal");
            banterEl.textContent =
              "Отличный контроль дистанции: враг едва задел Ваню (" + eDmg + " урона).";
          } else if (eRoll >= 17) {
            MusicEngine.sfx("hurt");
            banterEl.textContent =
              "Тяжёлый удар врага (d20 = " + eRoll + ") — время для парирования или зелья!";
          } else {
            MusicEngine.sfx("hit");
            banterEl.textContent =
              "Размен ударами продолжается: враг выбросил " + eRoll + ".";
          }
        }

        document.getElementById("combatLog").textContent =
          extraLogPrefix + currentEnemy.name + " выбросил " + eRoll + " и нанёс " + eDmg + " урона.";
        setCombatButtonsDisabled(false);
        isRolling = false;
        return true;
      }

      function executeAttack(isLunge) {
        if (isRolling || !currentEnemy) return;
        if (isLunge && state.inspiration <= 0) return;

        isRolling = true;
        setCombatButtonsDisabled(true);
        MusicEngine.sfx("dice");

        if (isLunge) {
          state.inspiration -= 1;
          lungeReductionNext = 0.55;
        }

        const pDieEl = document.getElementById("playerDie");
        const eDieEl = document.getElementById("enemyDie");
        pDieEl.classList.remove("crit", "fumble");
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

            let pRoll = Math.floor(Math.random() * 20) + 1;
            if (isLunge && pRoll < 18) pRoll = Math.min(20, pRoll + 4);
            pDieEl.textContent = pRoll;

            const isCrit = pRoll === 20;
            const isFumble = pRoll === 1 && !isLunge;
            const isLowRoll = pRoll >= 2 && pRoll <= 4;

            const banterEl = document.getElementById("combatBanter");
            banterEl.classList.remove("fumble", "phase2");

            if (isCrit) {
              pDieEl.classList.add("crit");
              MusicEngine.sfx("crit");
              state.inspiration = Math.min(2, state.inspiration + 1);
              banterEl.textContent =
                CRIT_QUOTES[Math.floor(Math.random() * CRIT_QUOTES.length)] + getEnemyReaction("crit");
            } else if (isFumble) {
              pDieEl.classList.add("fumble");
              MusicEngine.sfx("miss");
              banterEl.classList.add("fumble");
              banterEl.textContent =
                FUMBLE_QUOTES[Math.floor(Math.random() * FUMBLE_QUOTES.length)] + getEnemyReaction("fumble");
            } else if (isLowRoll) {
              MusicEngine.sfx("miss");
              banterEl.classList.add("fumble");
              banterEl.textContent =
                LOW_ROLL_QUOTES[Math.floor(Math.random() * LOW_ROLL_QUOTES.length)];
            } else if (isLunge) {
              state.inspiration = Math.min(2, state.inspiration + 1);
              banterEl.textContent =
                "Мощный выпад (" + pRoll + ") снижает ответ врага на этот ход!" + getEnemyReaction("lunge");
            } else if (pRoll >= 14) {
              state.inspiration = Math.min(2, state.inspiration + 1);
              banterEl.textContent = "Уверенный бросок (" + pRoll + ")! Ваня набирает +1 Вдохновение.";
            } else {
              banterEl.textContent = "Клинок Вани находит брешь в защите (" + pRoll + ").";
            }

            let pDmg = Math.max(2, Math.floor(pRoll * 0.95) + state.atkBonus + parryBonusNext + (isLunge ? 6 : 0));
            if (isCrit) pDmg = Math.round(pDmg * 1.8) + 4;
            else if (isFumble) pDmg = 2;
            parryBonusNext = 0;

            currentEnemy.hp -= pDmg;
            const phaseNote = checkBossPhaseShift();
            updateCombatLabels();

            if (currentEnemy.hp <= 0) {
              MusicEngine.sfx("victory");
              banterEl.classList.remove("fumble", "phase2");
              banterEl.textContent = currentEnemy.isBoss
                ? "Злой Колдун повержен! Путь к Артёму свободен!"
                : "Победа в схватке! Путь дальше открыт.";
              document.getElementById("combatLog").textContent =
                (isCrit ? "🌟 КРИТ 20! " : (isLunge ? "⚡ Выпад! " : "🎲 ")) +
                "Ваня выбросил " + pRoll + " (урон " + pDmg + ") и победил: " + currentEnemy.name + "!";
              state[currentEnemy.flag] = true;
              state.atkBonus += 1;
              state.inspiration = Math.min(2, state.inspiration + 1);
              updateHud();
              setTimeout(function() {
                combatOverlay.classList.add("hidden");
                activeOverlay = "play";
                isRolling = false;
                updateHud();
                setLog("Враг повержен! " + LOCATIONS[state.loc].goal);
                focusCanvas();
              }, 1100);
              return;
            }

            const tag = isCrit
              ? "🌟 КРИТ 20! "
              : (isFumble ? "💨 ПРОМАХ (1)! " : (isLowRoll ? "▫️ Слабый бросок (" + pRoll + "). " : (isLunge ? "⚡ Выпад! " : "🎲 ")));
            const prefix = tag + "Ваня нанёс " + pDmg + " HP." + phaseNote;
            enemyTurn(1.0, prefix);
          }
        }, 65);
      }

      document.getElementById("btnRollDice").addEventListener("click", function() {
        MusicEngine.kick();
        executeAttack(false);
      });

      document.getElementById("btnLungeDice").addEventListener("click", function() {
        MusicEngine.kick();
        executeAttack(true);
      });

      document.getElementById("btnParryDice").addEventListener("click", function() {
        MusicEngine.kick();
        if (isRolling || !currentEnemy) return;
        isRolling = true;
        setCombatButtonsDisabled(true);
        MusicEngine.sfx("heal");
        parryBonusNext = 4;
        const banterEl = document.getElementById("combatBanter");
        banterEl.classList.remove("fumble", "phase2");
        banterEl.textContent =
          "Глубокая защита: Ваня гасит часть урона и готовит усиленный ответ." + getEnemyReaction("parry");
        enemyTurn(0.45, "🛡️ Ваня встал в стойку (+4 к след. удару, урон снижен). ");
      });

      document.getElementById("btnPotionDice").addEventListener("click", function() {
        MusicEngine.kick();
        if (isRolling || !currentEnemy || potionsLeft <= 0) return;
        isRolling = true;
        setCombatButtonsDisabled(true);
        MusicEngine.sfx("heal");
        potionsLeft -= 1;
        document.getElementById("btnPotionDice").textContent = "🧪 Зелье (" + potionsLeft + ")";
        state.hp = Math.min(state.maxHp, state.hp + 32);
        updateCombatLabels();
        const banterEl = document.getElementById("combatBanter");
        banterEl.classList.remove("fumble", "phase2");
        banterEl.textContent =
          "Целебное зелье возвращает силы (+32 HP)!" + getEnemyReaction("potion");
        enemyTurn(1.0, "🧪 Ваня выпил зелье (+32 HP). ");
      });

      let activeShrineFlag = null;
      function openShrineModal(flagName) {
        MusicEngine.sfx("chest");
        activeShrineFlag = flagName;
        activeOverlay = "shrine";
        shrineOverlay.classList.remove("hidden");
      }

      function applyShrineChoice(mode) {
        MusicEngine.sfx("puzzleOk");
        if (activeShrineFlag) state[activeShrineFlag] = true;
        if (mode === "atk") {
          state.atkBonus += 2;
          setLog("Алтарь усиления: +2 к бонусу атаки. " + LOCATIONS[state.loc].goal);
        } else if (mode === "hp") {
          state.maxHp += 25;
          state.hp = state.maxHp;
          setLog("Алтарь стойкости: +25 к макс. HP и полное лечение. " + LOCATIONS[state.loc].goal);
        } else {
          state.atkBonus += 1;
          state.hp = Math.min(state.maxHp, state.hp + 15);
          setLog("Алтарь равновесия: +1 к бонусу атаки и +15 HP. " + LOCATIONS[state.loc].goal);
        }
        updateHud();
        shrineOverlay.classList.add("hidden");
        activeOverlay = "play";
        focusCanvas();
      }

      document.getElementById("shrineAtk").addEventListener("click", function() { applyShrineChoice("atk"); });
      document.getElementById("shrineHp").addEventListener("click", function() { applyShrineChoice("hp"); });
      document.getElementById("shrineFocus").addEventListener("click", function() { applyShrineChoice("focus"); });

      function openRiddleModal() {
        MusicEngine.sfx("dice");
        activeOverlay = "riddle";
        currentRiddleIdx = 0;
        riddleOverlay.classList.remove("hidden");
        renderRiddle();
      }

      function renderRiddle() {
        const item = RIDDLES[currentRiddleIdx];
        document.getElementById("riddleCounter").textContent = (currentRiddleIdx + 1) + " / " + RIDDLES.length;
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
              MusicEngine.sfx("puzzleOk");
              currentRiddleIdx++;
              if (currentRiddleIdx < RIDDLES.length) {
                renderRiddle();
              } else {
                state.riddlesSolved = true;
                state.atkBonus += 2;
                state.inspiration = Math.min(2, state.inspiration + 1);
                updateHud();
                riddleOverlay.classList.add("hidden");
                activeOverlay = "play";
                setLog("Голем пропустил Ваню (+2 к атаке). Иди в портал справа!");
                focusCanvas();
              }
            } else {
              MusicEngine.sfx("puzzleErr");
              document.getElementById("riddleQuestion").textContent = "Неверно. Подумай ещё раз: " + item.q;
            }
          });
          grid.appendChild(b);
        });
      }

      function openCrystalPuzzle() {
        MusicEngine.sfx("dice");
        activeOverlay = "crystal";
        resetCrystalSeq();
        crystalPuzzleOverlay.classList.remove("hidden");
      }

      function addCrystal(num) {
        if (crystalSeq.length >= 5) return;
        MusicEngine.sfx("dice");
        if (crystalSeq.length === 0) {
          document.getElementById("crystalPrompt").textContent = CRYSTAL_CLUE_TEXT;
        }
        crystalSeq.push(num);
        document.getElementById("crystalProgress").textContent = "Выбрано: " + crystalSeq.length + " / 5";
      }

      function resetCrystalSeq() {
        MusicEngine.sfx("hit");
        crystalSeq = [];
        document.getElementById("crystalProgress").textContent = "Выбрано: 0 / 5";
        document.getElementById("crystalPrompt").textContent = CRYSTAL_CLUE_TEXT;
      }

      function checkCrystalPuzzle() {
        const target = [1, 4, 5, 2, 3];
        const ok = crystalSeq.length === 5 && crystalSeq.every(function(v, i) { return v === target[i]; });
        if (ok) {
          MusicEngine.sfx("puzzleOk");
          state.crystalSolved = true;
          state.hp = Math.min(state.maxHp, state.hp + 15);
          updateHud();
          crystalPuzzleOverlay.classList.add("hidden");
          activeOverlay = "play";
          setLog("Руны выстроены верно (+15 HP). Проход открыт — иди в портал справа!");
          focusCanvas();
        } else {
          MusicEngine.sfx("puzzleErr");
          crystalSeq = [];
          document.getElementById("crystalProgress").textContent = "Выбрано: 0 / 5";
          document.getElementById("crystalPrompt").textContent =
            "Цепь не совпала. Нажми «Сброс», чтобы вернуться к условию задания.";
        }
      }

      document.getElementById("crys1").addEventListener("click", function() { addCrystal(1); });
      document.getElementById("crys2").addEventListener("click", function() { addCrystal(2); });
      document.getElementById("crys3").addEventListener("click", function() { addCrystal(3); });
      document.getElementById("crys4").addEventListener("click", function() { addCrystal(4); });
      document.getElementById("crys5").addEventListener("click", function() { addCrystal(5); });
      document.getElementById("crysCheck").addEventListener("click", checkCrystalPuzzle);
      document.getElementById("crysClear").addEventListener("click", resetCrystalSeq);

      function openLeverPuzzle() {
        MusicEngine.sfx("dice");
        activeOverlay = "lever";
        updateLeverLabels();
        leverPuzzleOverlay.classList.remove("hidden");
      }

      function updateLeverLabels() {
        for (let i = 0; i < 5; i++) {
          const btn = document.getElementById("levBtn" + (i + 1));
          btn.textContent = "Рычаг " + (i + 1) + ": " + (leverStates[i] ? "ВВЕРХ" : "ВНИЗ");
        }
      }

      function toggleSeal(idx) {
        MusicEngine.sfx("hit");
        leverStates[idx] = !leverStates[idx];
        if (idx === 1) leverStates[0] = !leverStates[0];
        if (idx === 3) leverStates[2] = !leverStates[2];
        if (idx === 4) leverStates[0] = !leverStates[0];
        updateLeverLabels();
      }

      document.getElementById("levBtn1").addEventListener("click", function() { toggleSeal(0); });
      document.getElementById("levBtn2").addEventListener("click", function() { toggleSeal(1); });
      document.getElementById("levBtn3").addEventListener("click", function() { toggleSeal(2); });
      document.getElementById("levBtn4").addEventListener("click", function() { toggleSeal(3); });
      document.getElementById("levBtn5").addEventListener("click", function() { toggleSeal(4); });
      document.getElementById("levConfirm").addEventListener("click", function() {
        if (leverStates.every(function(v) { return v === true; })) {
          MusicEngine.sfx("puzzleOk");
          state.leverSolved = true;
          state.atkBonus += 2;
          updateHud();
          leverPuzzleOverlay.classList.add("hidden");
          activeOverlay = "play";
          setLog("Механизм открыт (+2 к атаке). Иди в портал к Тронному Залу!");
          focusCanvas();
        } else {
          MusicEngine.sfx("puzzleErr");
          document.getElementById("leverStateText").textContent =
            "Механизм не разомкнут — не все рычаги в положении ВВЕРХ.";
        }
      });

      window.addEventListener("keydown", function(e) {
        if (activeOverlay !== "play") return;
        MusicEngine.kick();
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
          MusicEngine.kick();
          if (activeOverlay === "play") keys.add(keyName);
        });
        window.addEventListener("pointerup", function() { keys.delete(keyName); });
      }
      bindMobileBtn("mUp", "ArrowUp");
      bindMobileBtn("mDown", "ArrowDown");
      bindMobileBtn("mLeft", "ArrowLeft");
      bindMobileBtn("mRight", "ArrowRight");
      document.getElementById("mAct").addEventListener("click", function() {
        MusicEngine.kick();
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
          if (!state.chest1Opened && dist(px, py, 124, 92) <= 44) return "[E / Space] Открыть сундук (+15 HP, +1 Атака)";
          if (!state.goblinDefeated && dist(px, py, 320, 124) <= 48) return "[E / Space] Встреча с Лесным Гоблином (d20)";
          if (state.goblinDefeated && px >= 400) return "Иди правее в портал ➔ Руины Древних";
          if (state.goblinDefeated) return "Гоблин повержен — шагай направо в портал";
        } else if (loc === "ruins") {
          if (!state.shrine1Used && dist(px, py, 152, 88) <= 44) return "[E / Space] Подойти к алтарю улучшений";
          if (!state.skeletonDefeated && dist(px, py, 290, 124) <= 48) return "[E / Space] Встреча со Скелетом-Стражем (d20)";
          if (state.skeletonDefeated && px >= 400) return "Иди правее в портал ➔ Мост Забвения";
          if (state.skeletonDefeated) return "Страж повержен — направляйся в правый портал";
        } else if (loc === "bridge") {
          if (!state.riddlesSolved && dist(px, py, 240, 114) <= 52) return "[E / Space] Поговорить с Големом";
          if (state.riddlesSolved && px >= 400) return "Иди правее в портал ➔ Зал Кристаллов";
          if (state.riddlesSolved) return "Загадки решены — иди в портал справа";
        } else if (loc === "crystal") {
          if (!state.crystalSolved && dist(px, py, 240, 116) <= 56) return "[E / Space] Осмотреть алтарь рун";
          if (state.crystalSolved && px >= 400) return "Иди правее в портал ➔ Лавовые Пещеры";
          if (state.crystalSolved) return "Рунный шифр открыт — иди в портал справа";
        } else if (loc === "cavern") {
          if (!state.chest2Opened && dist(px, py, 152, 88) <= 44) return "[E / Space] Открыть сундук (+20 HP, +2 Атака)";
          if (!state.shrine2Used && dist(px, py, 224, 178) <= 44) return "[E / Space] Подойти к алтарю улучшений";
          if (!state.demonDefeated && dist(px, py, 324, 124) <= 48) return "[E / Space] Встреча с Огненным Демоном (d20)";
          if (state.demonDefeated && px >= 400) return "Иди правее в портал ➔ Врата Лабиринта";
          if (state.demonDefeated) return "Демон повержен — шагай в портал справа";
        } else if (loc === "labyrinth") {
          if (!state.leverSolved && dist(px, py, 240, 116) <= 56) return "[E / Space] Осмотреть механизм рычагов";
          if (state.leverSolved && px >= 400) return "Иди правее в портал ➔ Тронный Зал Цитадели";
          if (state.leverSolved) return "Рычаги разблокированы — иди в портал справа";
        } else if (loc === "citadel") {
          if (!state.sorcererDefeated && dist(px, py, 292, 124) <= 52) return "[E / Space] Битва со Злым Колдуном (d20)";
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 372, 86) <= 58) {
            return "[E / Space] Освободить Артёма!";
          }
          if (state.sorcererDefeated && !state.artemRescued) {
            return "Колдун повержен — подойди к клетке Артёма справа вверху";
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
            state.hp = Math.min(state.maxHp, state.hp + 15);
            state.atkBonus += 1;
            MusicEngine.sfx("chest");
            updateHud();
            setLog("Сундук открыт! +15 HP и +1 к бонусу атаки. Теперь сразись с Гоблином.");
            return;
          }
          if (!state.goblinDefeated && dist(px, py, 320, 124) <= 48) {
            triggerEnemyCutscene("goblin", {
              name: "Лесной Гоблин",
              type: "goblin",
              hp: 46,
              maxHp: 46,
              atk: 8,
              flag: "goblinDefeated"
            });
            return;
          }
        } else if (loc === "ruins") {
          if (!state.shrine1Used && dist(px, py, 152, 88) <= 44) {
            openShrineModal("shrine1Used");
            return;
          }
          if (!state.skeletonDefeated && dist(px, py, 290, 124) <= 48) {
            triggerEnemyCutscene("skeleton", {
              name: "Скелет-Страж",
              type: "skeleton",
              hp: 66,
              maxHp: 66,
              atk: 11,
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
            state.hp = Math.min(state.maxHp, state.hp + 20);
            state.atkBonus += 2;
            MusicEngine.sfx("chest");
            updateHud();
            setLog("Сундук открыт! +20 HP и +2 к бонусу атаки.");
            return;
          }
          if (!state.shrine2Used && dist(px, py, 224, 178) <= 44) {
            openShrineModal("shrine2Used");
            return;
          }
          if (!state.demonDefeated && dist(px, py, 324, 124) <= 48) {
            triggerEnemyCutscene("demon", {
              name: "Огненный Демон",
              type: "demon",
              hp: 88,
              maxHp: 88,
              atk: 14,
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
              hp: 130,
              maxHp: 130,
              atk: 17,
              flag: "sorcererDefeated"
            });
            return;
          }
          if (state.sorcererDefeated && !state.artemRescued && dist(px, py, 372, 86) <= 58) {
            state.artemRescued = true;
            MusicEngine.sfx("victory");
            updateHud();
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
                text: "Ваня и Артём целуют друг друга! Ваня получает купон на бесконечное количество поцелуев и может скачать его."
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
        setLog("Подойди ближе к объекту или врагу и нажми E / Space. Подсказка: " + LOCATIONS[loc].goal);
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
            setLog("Сначала ответь на вопросы Голема!");
            return;
          }
          if (state.loc === "crystal" && !state.crystalSolved) {
            state.px = info.portalX - 10;
            setLog("Сначала разгадай алтарь рун!");
            return;
          }
          if (state.loc === "cavern" && !state.demonDefeated) {
            state.px = info.portalX - 10;
            setLog("Сначала победи Огненного Демона!");
            return;
          }
          if (state.loc === "labyrinth" && !state.leverSolved) {
            state.px = info.portalX - 10;
            setLog("Сначала настрой рычаги!");
            return;
          }
          state.loc = info.next;
          state.px = 34;
          state.py = 120;
          MusicEngine.sfx("chest");
          updateHud();
          showZoneBanner(state.loc);
          setLog(LOCATIONS[state.loc].name + " — " + LOCATIONS[state.loc].goal);
        }
      }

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
          [".", "hb", "hb", "hb", "hb", "hb", "hb", "hb", "."],
          [".", "hb", "sk", "sk", "sk", "sk", "sk", "hb", "."],
          [".", "hbd", "glf", "gl", "glf", "sk", "glf", "gl", "glf"],
          [".", "sk", "skd", "sk", "sk", "sk", "sk", "sk", "."],
          [".", "sk", "sk", "hb", "hb", "sk", "sk", "skd", "."],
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

      function drawShrineOnMap(gx, gy, used, phase) {
        rect(gx, gy, 18, 16, "S");
        rect(gx + 3, gy + 3, 12, 10, "s");
        rect(gx + 6, gy + 5, 6, 6, used ? "k" : (phase % 2 === 0 ? "cr" : "cr2"));
      }

      function drawMapParticles(loc, t) {
        for (let i = 0; i < 14; i++) {
          let px = 0;
          let py = 0;
          let col = "y";
          if (loc === "forest") {
            px = ((i * 39 + Math.floor(t * 18)) % (W - 30)) + 15;
            py = 36 + ((i * 23 + Math.floor(t * 12)) % 190);
            col = i % 2 === 0 ? "G" : "y";
          } else if (loc === "ruins" || loc === "bridge") {
            px = ((i * 43 + Math.floor(t * 14)) % (W - 30)) + 15;
            py = 40 + ((i * 19 + Math.floor(t * 9)) % 185);
            col = i % 2 === 0 ? "c" : "Y";
          } else if (loc === "crystal" || loc === "labyrinth") {
            px = ((i * 41 + Math.floor(t * 20)) % (W - 30)) + 15;
            py = 42 + ((i * 29 + Math.floor(t * 16)) % 180);
            col = i % 2 === 0 ? "cr2" : "M";
          } else if (loc === "cavern") {
            px = ((i * 35 + Math.floor(t * 15)) % (W - 30)) + 15;
            py = 195 - ((i * 21 + Math.floor(t * 28)) % 145);
            col = i % 2 === 0 ? "lava2" : "O";
          } else if (loc === "citadel") {
            px = ((i * 37 + Math.floor(t * 16)) % (W - 30)) + 15;
            py = 40 + ((i * 27 + Math.floor(t * 14)) % 185);
            col = state.sorcererDefeated ? "heart" : (i % 2 === 0 ? "M" : "y");
          }
          rect(px, py, 2, 2, col);
        }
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
          [[92, 64], [244, 58], [380, 62]].forEach(function(m) {
            rect(m[0] + 2, m[1] + 3, 2, 3, "c");
            rect(m[0], m[1], 6, 3, "r");
          });
          [[64, 54], [210, 48], [390, 56], [82, 212], [230, 216], [395, 210]].forEach(function(b) {
            rect(b[0], b[1] + 4, 16, 8, "d");
            rect(b[0] + 2, b[1], 12, 8, "G");
          });
          [[175, 86], [260, 178], [360, 82]].forEach(function(rk) {
            rect(rk[0], rk[1] + 2, 12, 7, "s");
            rect(rk[0] + 2, rk[1], 8, 5, "S");
          });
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
          for (let y = 0; y < H; y += 6) {
            for (let x = 0; x < W; x += 6) {
              rect(x, y, 5, 5, (x + y) % 12 === 0 ? "g" : "sh");
            }
          }
          [[116, 52], [224, 52], [320, 52], [116, 196], [224, 196], [320, 196]].forEach(function(st) {
            rect(st[0], st[1], 18, 10, "s");
            rect(st[0] + 2, st[1] + 2, 14, 6, "S");
            rect(st[0] + 5, st[1] + 4, 6, 2, "k");
          });
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -18; dy <= 18; dy++) {
              rect(x, 132 + dy, 1, 1, (x + dy) % 9 === 0 ? "s" : ((x * 5 + dy) % 17 === 0 ? "k" : "S"));
            }
          }
          [72, 176, 272, 368].forEach(function(cx, i) {
            rect(cx, 32, 20, 44, "S");
            rect(cx + 4, 36, 12, 36, "c");
            rect(cx + 6, 44, 8, 2, "s");
            rect(cx + 6, 56, 8, 2, "s");
            rect(cx + 8, 24, 4, 7, (phase + i) % 2 === 0 ? "O" : "y");
            rect(cx, 188, 20, 40, "S");
            rect(cx + 4, 192, 12, 32, "c");
          });
          drawShrineOnMap(143, 80, state.shrine1Used, phase);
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
          for (let y = 0; y < H; y += 3) {
            for (let x = 0; x < W; x += 3) {
              if ((x + y) % 15 === 0) rect(x, y, 2, 1, "G");
            }
          }
          [[54, 68], [134, 182], [336, 70], [388, 184]].forEach(function(r) {
            rect(r[0], r[1], 14, 9, "S");
            rect(r[0] + 2, r[1] + 2, 10, 5, "c");
          });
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
            if (x % 18 === 0) {
              rect(x, 106, 3, 6, "T");
              rect(x, 152, 3, 6, "T");
            }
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
          [[56, 46], [404, 46], [56, 206], [404, 206]].forEach(function(pt) {
            rect(pt[0], pt[1], 14, 14, "S");
            rect(pt[0] + 4, pt[1] + 2, 6, 6, phase % 2 === 0 ? "O" : "y");
          });
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 8 === 0 ? "cr" : "S");
          }
          [104, 168, 232, 296, 360].forEach(function(cx, i) {
            const cols = ["r", "b2", "G", "y", "M"];
            rect(cx - 2, 86, 18, 8, "S");
            rect(cx + 2, 64, 10, 22, state.crystalSolved ? "cr2" : cols[i]);
          });
        } else if (loc === "cavern") {
          rect(0, 0, W, H, "T");
          [[76, 68], [220, 68], [364, 68], [92, 184], [244, 184], [372, 184]].forEach(function(rk) {
            rect(rk[0], rk[1], 22, 12, "k");
            rect(rk[0] + 3, rk[1] + 2, 16, 8, "s");
          });
          for (let x = 0; x < W; x++) {
            for (let y = 16; y < 52; y++) rect(x, y, 1, 1, (x + y + phase) % 6 === 0 ? "lava2" : "lava");
            for (let y = 208; y < 252; y++) rect(x, y, 1, 1, (x * 2 + y + phase) % 6 === 0 ? "lava2" : "lava");
          }
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -18; dy <= 18; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 7 === 0 ? "k" : "s");
          }
          rect(140, 80, 22, 16, state.chest2Opened ? "s" : "y");
          rect(142, 84, 18, 10, "r");
          drawShrineOnMap(215, 170, state.shrine2Used, phase);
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
          for (let x = 24; x < W - 24; x += 24) {
            rect(x, 24, 12, 56, "S");
            rect(x + 2, 26, 8, 52, "s");
            rect(x, 190, 12, 56, "S");
            rect(x + 2, 192, 8, 52, "s");
          }
          [96, 192, 288, 384].forEach(function(fx) {
            rect(fx, 76, 4, 8, "t");
            rect(fx - 1, 70, 6, 6, phase % 2 === 0 ? "O" : "y");
          });
          for (let x = 16; x < W - 24; x++) {
            for (let dy = -16; dy <= 16; dy++) rect(x, 132 + dy, 1, 1, (x + dy) % 10 === 0 ? "Y" : "s");
          }
          [116, 174, 232, 290, 348].forEach(function(lx, idx) {
            rect(lx, 84, 8, 12, "S");
            rect(lx + 3, leverStates[idx] ? 74 : 94, 2, 10, state.leverSolved ? "G" : "y");
          });
        } else if (loc === "citadel") {
          rect(0, 0, W, H, "k");
          for (let y = 12; y < H - 12; y += 16) {
            for (let x = 12; x < W - 12; x += 16) {
              const tileCol = ((x + y) / 16) % 2 === 0 ? "s" : "S";
              rect(x, y, 15, 15, tileCol);
              rect(x + 2, y + 2, 11, 11, "k");
            }
          }
          rect(266, 88, 56, 88, "S");
          rect(272, 94, 44, 76, "s");
          rect(282, 102, 24, 34, "R");
          rect(286, 106, 16, 26, "m");
          rect(280, 134, 28, 8, "y");

          [116, 212].forEach(function(bx) {
            rect(bx, 18, 22, 4, "y");
            rect(bx + 2, 22, 18, 20, "R");
            rect(bx + 4, 22, 14, 17, "r");
            rect(bx + 9, 26, 4, 8, "y");
          });

          [[76, 42], [184, 42], [292, 42], [76, 206], [184, 206], [292, 206]].forEach(function(cl) {
            rect(cl[0] - 2, cl[1] - 2, 20, 26, "k");
            rect(cl[0], cl[1], 16, 22, "S");
            rect(cl[0] + 3, cl[1] + 3, 10, 16, "c");
            rect(cl[0] + 5, cl[1] + 5, 6, 12, "s");
            rect(cl[0] + 5, cl[1] - 8, 6, 7, state.sorcererDefeated ? "y" : (phase % 2 === 0 ? "O" : "lava2"));
            rect(cl[0] + 6, cl[1] - 6, 4, 4, "c");
          });

          for (let x = 20; x < 330; x++) {
            for (let dy = -12; dy <= 12; dy++) {
              const col = Math.abs(dy) === 12 ? "y" : (Math.abs(dy) === 11 ? "R" : ((x % 16 === 0 && dy === 0) ? "Y" : "r"));
              rect(x, 132 + dy, 1, 1, col);
            }
          }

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

        drawMapParticles(loc, t);
      }

      const cutCtx = document.getElementById("cutsceneCanvas").getContext("2d");
      const combatHeroCtx = document.getElementById("combatHeroCanvas").getContext("2d");
      const combatEnemyCtx = document.getElementById("combatEnemyCanvas").getContext("2d");

      function renderOverlayCanvases(t) {
        if (activeOverlay === "title") {
          drawDndTitleLandscape(t);
        } else if (activeOverlay === "cutscene" && cutsceneQueue[cutsceneIndex]) {
          cutCtx.clearRect(0, 0, 128, 64);
          const slide = cutsceneQueue[cutsceneIndex];
          const sc = slide.scene;
          if (sc === "vanya_alone") {
            drawDetailedVanyaPortrait(cutCtx, 32, 0, t, false);
          } else if (sc === "vanya_sword") {
            drawDetailedVanyaPortrait(cutCtx, 30, 0, t, true);
          } else if (sc === "vs_enemy") {
            drawDetailedVanyaPortrait(cutCtx, 4, 0, t, true);
            drawEnemyPortrait(combatEnemyCtx, slide.enemyType, t, false);
            cutCtx.drawImage(combatEnemyCtx.canvas, 60, 0);
          } else if (sc === "reunion") {
            drawDetailedVanyaPortrait(cutCtx, 8, 0, t, false);
            drawDetailedArtemPortrait(cutCtx, 56, 0, t);
          } else if (sc === "kiss") {
            const lean = Math.floor(t * 2) % 2;
            drawDetailedVanyaPortrait(cutCtx, 18 + lean, 0, t, false);
            drawDetailedArtemPortrait(cutCtx, 46 - lean, 0, t);
            cutCtx.fillStyle = PAL.heart;
            const hy = 5 - (Math.floor(t * 4) % 3);
            cutCtx.fillRect(61, hy, 2, 2);
            cutCtx.fillRect(65, hy, 2, 2);
            cutCtx.fillRect(60, hy + 2, 8, 2);
            cutCtx.fillRect(62, hy + 4, 4, 2);
            cutCtx.fillRect(63, hy + 6, 2, 1);
          }
        } else if (activeOverlay === "combat" && currentEnemy) {
          combatHeroCtx.clearRect(0, 0, 64, 64);
          drawDetailedVanyaPortrait(combatHeroCtx, 0, 0, t, true);
          drawEnemyPortrait(combatEnemyCtx, currentEnemy.type, t, Boolean(currentEnemy.phaseTwo));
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
