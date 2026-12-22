html_content = """<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>臺中張家祖廟｜全景與虛擬導覽整合</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;600;700&family=Noto+Serif+TC:wght@600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #f6f8f7;
      --surface: #ffffff;
      --surface-soft: #eef3f1;
      --primary: #2d5a4c;
      --primary-hover: #214439;
      --accent: #b5654d;
      --text: #222c29;
      --text-muted: #5a6b65;
      --border: #dce5e1;
      --shadow: 0 10px 30px rgba(34, 44, 41, 0.06);
      --radius: 16px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      font-family: "Noto Sans TC", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background-color: var(--bg);
      color: var(--text);
      line-height: 1.75;
      -webkit-font-smoothing: antialiased;
    }

    /* 頂部導覽列 */
    header {
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(255, 255, 255, 0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }

    .nav-container {
      max-width: 1180px;
      margin: 0 auto;
      padding: 0.9rem 1.5rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 0.65rem;
      text-decoration: none;
      color: var(--primary);
      font-weight: 700;
      font-size: 1.15rem;
    }

    .brand-badge {
      background: var(--primary);
      color: #fff;
      font-size: 0.72rem;
      padding: 0.2rem 0.55rem;
      border-radius: 999px;
      font-weight: 500;
      letter-spacing: 0.04em;
    }

    .nav-links {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      flex-wrap: wrap;
    }

    .nav-btn {
      text-decoration: none;
      font-size: 0.92rem;
      font-weight: 500;
      color: var(--text-muted);
      padding: 0.45rem 0.95rem;
      border-radius: 999px;
      transition: all 0.2s ease;
    }

    .nav-btn:hover {
      background: var(--surface-soft);
      color: var(--primary);
    }

    /* 主內容區 */
    main {
      max-width: 1180px;
      margin: 0 auto;
      padding: 2.2rem 1.5rem 4rem;
      display: flex;
      flex-direction: column;
      gap: 2.2rem;
    }

    /* 簡介卡片 */
    .hero-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 2.2rem 2.4rem;
      box-shadow: var(--shadow);
      position: relative;
      overflow: hidden;
    }

    .hero-card::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      width: 6px;
      height: 100%;
      background: linear-gradient(180deg, var(--primary), var(--accent));
    }

    .hero-eyebrow {
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--accent);
      letter-spacing: 0.08em;
      margin-bottom: 0.45rem;
    }

    .hero-title {
      font-family: "Noto Serif TC", serif;
      font-size: clamp(1.7rem, 3vw, 2.3rem);
      color: var(--primary);
      margin-bottom: 0.9rem;
      line-height: 1.3;
    }

    .hero-desc {
      color: var(--text);
      font-size: 1.02rem;
      max-width: 72ch;
      margin-bottom: 1.4rem;
    }

    .meta-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 0.9rem;
      padding-top: 1.2rem;
      border-top: 1px dashed var(--border);
    }

    .meta-item {
      background: var(--surface-soft);
      padding: 0.75rem 1rem;
      border-radius: 10px;
      font-size: 0.9rem;
    }

    .meta-label {
      display: block;
      font-size: 0.78rem;
      color: var(--text-muted);
      margin-bottom: 0.15rem;
    }

    .meta-value {
      font-weight: 600;
      color: var(--text);
    }

    .source-note {
      margin-top: 1rem;
      font-size: 0.82rem;
      color: var(--text-muted);
    }

    .source-note a {
      color: var(--primary);
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    /* 整合區塊（上下呈現） */
    .viewer-section {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      box-shadow: var(--shadow);
      overflow: hidden;
      scroll-margin-top: 84px;
    }

    .viewer-header {
      padding: 1.2rem 1.6rem;
      background: #fafcfb;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      flex-wrap: wrap;
    }

    .viewer-title-group {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }

    .step-badge {
      width: 30px;
      height: 30px;
      border-radius: 8px;
      background: var(--surface-soft);
      color: var(--primary);
      font-weight: 700;
      font-size: 0.9rem;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }

    .viewer-title {
      font-size: 1.18rem;
      font-weight: 700;
      color: var(--text);
    }

    .viewer-subtitle {
      font-size: 0.85rem;
      color: var(--text-muted);
    }

    .viewer-actions {
      display: flex;
      align-items: center;
      gap: 0.55rem;
    }

    .btn-outline {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      padding: 0.45rem 0.9rem;
      font-size: 0.85rem;
      font-weight: 500;
      color: var(--primary);
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      text-decoration: none;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .btn-outline:hover {
      background: var(--surface-soft);
      border-color: var(--primary);
    }

    .iframe-wrapper {
      position: relative;
      width: 100%;
      height: 620px;
      background: #e9efec;
    }

    .iframe-wrapper iframe {
      width: 100%;
      height: 100%;
      border: none;
      display: block;
    }

    /* 頁尾 */
    footer {
      text-align: center;
      padding: 1.5rem 1rem 2.5rem;
      font-size: 0.85rem;
      color: var(--text-muted);
    }

    .back-to-top {
      display: inline-block;
      margin-top: 0.5rem;
      color: var(--primary);
      text-decoration: none;
      font-weight: 500;
    }

    .back-to-top:hover {
      text-decoration: underline;
    }

    @media (max-width: 768px) {
      .hero-card {
        padding: 1.6rem 1.4rem;
      }
      .iframe-wrapper {
        height: 460px;
      }
      .viewer-header {
        padding: 1rem 1.2rem;
      }
    }
  </style>
</head>
<body id="top">

  <header>
    <div class="nav-container">
      <a href="#top" class="brand">
        <span>臺中張家祖廟</span>
        <span class="brand-badge">市定古蹟</span>
      </a>
      <nav class="nav-links" aria-label="頁面快速導覽">
        <a href="#intro" class="nav-btn">古蹟簡介</a>
        <a href="#panorama" class="nav-btn">01 戶外全景展示</a>
        <a href="#tour" class="nav-btn">02 虛擬導覽系統</a>
      </nav>
    </div>
  </header>

  <main>
    <!-- 張家祖廟簡介 -->
    <section id="intro" class="hero-card">
      <div class="hero-eyebrow">臺中市西屯區文化資產</div>
      <h1 class="hero-title">張家祖廟｜全景與導覽整合體驗</h1>
      <p class="hero-desc">
        臺中張家祖廟位於西屯區協和里（舊名下七張犁），為祖籍福建省漳州府平和縣馬堂田背鄉之張氏祠堂，興建於日治明治37年（1904年）。建築坐西朝東，為兩進兩廊四護龍的四合院祠宇，廟前設有寬廣前埕、半月池與惜字亭。整體格局融合中部傳統民居特色，並以中軸線劃分左右，兩側作法各異、極具藝術與歷史保存價值，已指定為臺中市市定古蹟。
      </p>

      <div class="meta-grid">
        <div class="meta-item">
          <span class="meta-label">古蹟地址</span>
          <span class="meta-value">臺中市西屯區協和里安和路111號</span>
        </div>
        <div class="meta-item">
          <span class="meta-label">開放時間</span>
          <span class="meta-value">週二至週日 09:00–12:00 / 13:00–17:00（週一公休）</span>
        </div>
        <div class="meta-item">
          <span class="meta-label">定時導覽</span>
          <span class="meta-value">每月第2、4個週日 10:30 與 15:30（需線上預約）</span>
        </div>
      </div>

      <p class="source-note">
        資料來源：<a href="https://www.tchac.taichung.gov.tw/building?uid=33&pid=7" target="_blank" rel="noopener noreferrer">臺中市政府文化局／臺中市文化資產處</a>
      </p>
    </section>

    <!-- 頁面一：Panorama Example -->
    <section id="panorama" class="viewer-section">
      <div class="viewer-header">
        <div class="viewer-title-group">
          <span class="step-badge">01</span>
          <div>
            <h2 class="viewer-title">戶外全景展示</h2>
            <p class="viewer-subtitle">可拖曳畫面自由環視周邊環境與建築外觀</p>
          </div>
        </div>
        <div class="viewer-actions">
          <button type="button" class="btn-outline" onclick="reloadFrame('frame-panorama')">重新載入</button>
          <a href="https://tina1000217-afk.github.io/outside/panorama_example.html" target="_blank" rel="noopener noreferrer" class="btn-outline">新視窗開啟 ↗</a>
        </div>
      </div>
      <div class="iframe-wrapper">
        <iframe
          id="frame-panorama"
          src="https://tina1000217-afk.github.io/outside/panorama_example.html"
          title="戶外全景展示"
          loading="lazy"
          allowfullscreen
        ></iframe>
      </div>
    </section>

    <!-- 頁面二：Tour -->
    <section id="tour" class="viewer-section">
      <div class="viewer-header">
        <div class="viewer-title-group">
          <span class="step-badge">02</span>
          <div>
            <h2 class="viewer-title">虛擬導覽系統</h2>
            <p class="viewer-subtitle">透過互動導覽深入探索空間動線與細節</p>
          </div>
        </div>
        <div class="viewer-actions">
          <button type="button" class="btn-outline" onclick="reloadFrame('frame-tour')">重新載入</button>
          <a href="https://tina1000217-afk.github.io/hw10/tour.html" target="_blank" rel="noopener noreferrer" class="btn-outline">新視窗開啟 ↗</a>
        </div>
      </div>
      <div class="iframe-wrapper">
        <iframe
          id="frame-tour"
          src="https://tina1000217-afk.github.io/hw10/tour.html"
          title="虛擬導覽系統"
          loading="lazy"
          allowfullscreen
        ></iframe>
      </div>
    </section>
  </main>

  <footer>
    <p>臺中張家祖廟 整合展示頁面</p>
    <a href="#top" class="back-to-top">↑ 回到頂部</a>
  </footer>

  <script>
    function reloadFrame(id) {
      const iframe = document.getElementById(id);
      if (iframe) {
        iframe.src = iframe.src;
      }
    }
  </script>
</body>
</html>
"""

with open("zhang_ancestral_hall_integrated.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("HTML file generated successfully.")