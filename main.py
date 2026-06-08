from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="NovaTeam Tools")

# ============= ГЛАВНАЯ СТРАНИЦА =============
INDEX_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NovaTeam - Мощные инструменты</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: #0a0a0f;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            color: #e0e0e0;
        }
        
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            z-index: 1000;
            padding: 1rem 2rem;
        }
        
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
            transition: color 0.3s;
        }
        
        .nav-links a:hover {
            color: #ff3b6f;
        }
        
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        
        .donate-nav-btn:hover {
            background: rgba(255, 59, 111, 0.1);
        }
        
        .hero {
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 6rem 2rem 4rem;
        }
        
        .hero h1 {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        
        .hero p {
            font-size: 1.25rem;
            color: #aaa;
            max-width: 600px;
            margin: 0 auto 2rem;
        }
        
        .btn {
            padding: 0.8rem 2rem;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            transition: all 0.3s;
            display: inline-block;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            color: #0a0a0f;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 0 30px rgba(255, 59, 111, 0.5);
        }
        
        .btn-outline {
            border: 1px solid #ff3b6f;
            color: #ff3b6f;
            background: transparent;
        }
        
        .section {
            padding: 5rem 2rem;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .section-title {
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }
        
        .tools-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
            gap: 2rem;
        }
        
        .tool-card {
            background: rgba(20, 20, 30, 0.8);
            border: 1px solid rgba(255, 59, 111, 0.2);
            border-radius: 20px;
            padding: 2rem;
            transition: all 0.3s;
        }
        
        .tool-card:hover {
            border-color: #ff3b6f;
            transform: translateY(-5px);
            box-shadow: 0 10px 30px rgba(255, 59, 111, 0.2);
        }
        
        .tool-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }
        
        .tool-name {
            font-size: 1.6rem;
            margin-bottom: 0.5rem;
        }
        
        .tool-version {
            color: #ff3b6f;
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }
        
        .tool-description {
            color: #aaa;
            margin-bottom: 1rem;
            line-height: 1.5;
        }
        
        .tool-features {
            margin: 1rem 0;
            padding-left: 1rem;
        }
        
        .tool-features li {
            color: #888;
            margin-bottom: 0.3rem;
            font-size: 0.9rem;
        }
        
        .tool-link {
            display: inline-block;
            margin-top: 1rem;
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.7rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f;
            text-decoration: none;
            font-weight: 600;
        }
        
        .team-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 2rem;
            margin-top: 2rem;
        }
        
        .team-card {
            background: rgba(20, 20, 30, 0.6);
            border: 1px solid rgba(255, 59, 111, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            text-align: center;
            transition: all 0.3s;
        }
        
        .team-card:hover {
            border-color: rgba(255, 59, 111, 0.4);
            transform: translateY(-3px);
        }
        
        .team-avatar {
            font-size: 3rem;
            margin-bottom: 1rem;
        }
        
        .team-name {
            font-size: 1.3rem;
            margin-bottom: 0.3rem;
        }
        
        .team-role {
            color: #ff3b6f;
            font-size: 0.8rem;
            margin-bottom: 0.5rem;
        }
        
        .team-badge {
            display: inline-block;
            background: rgba(255, 59, 111, 0.15);
            padding: 0.2rem 0.6rem;
            border-radius: 20px;
            font-size: 0.7rem;
            margin-top: 0.5rem;
        }
        
        .founder {
            border-color: #ff3b6f;
            background: rgba(255, 59, 111, 0.1);
        }
        
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
            color: #666;
        }
        
        @media (max-width: 768px) {
            .hero h1 { font-size: 2rem; }
            .tools-grid { grid-template-columns: 1fr; }
            .team-grid { grid-template-columns: 1fr; }
            .nav-links { gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo">
                <span class="nova">Nova</span><span>Team</span>
            </a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="hero">
        <div>
            <h1>NovaTeam <span class="gradient-text">Tools</span></h1>
            <p>Мощные инструменты для оптимизации и управления</p>
            <a href="/tools" class="btn btn-primary">Наши программы →</a>
        </div>
    </section>
    
    <section class="section">
        <h2 class="section-title">Наши <span class="gradient-text">программы</span></h2>
        <div class="tools-grid">
            <div class="tool-card">
                <div class="tool-icon">⚡</div>
                <h3 class="tool-name">NovaTweaker</h3>
                <div class="tool-version">Версия 2.0.0</div>
                <p class="tool-description">Мощный твикер для Windows с более чем 100 оптимизациями. Ускорение системы, отключение телеметрии, настройка конфиденциальности и производительности.</p>
                <ul class="tool-features">
                    <li>✓ 100+ оптимизаций системы</li>
                    <li>✓ Отключение телеметрии Windows</li>
                    <li>✓ Настройка производительности</li>
                    <li>✓ Оптимизация реестра</li>
                    <li>✓ Cleaner для мусорных файлов</li>
                </ul>
                <a href="https://t.me/awall_paster" class="tool-link" target="_blank">⬇️ Скачать NovaTweaker</a>
            </div>
            
            <div class="tool-card">
                <div class="tool-icon">🖥️</div>
                <h3 class="tool-name">Ultimate Overseer</h3>
                <div class="tool-version">Версия 1.5.0</div>
                <p class="tool-description">Аналог AnyDesk для управления компьютером через телефон. Запусти сервер на ПК и подключайся через любой браузер.</p>
                <ul class="tool-features">
                    <li>✓ Управление ПК с телефона</li>
                    <li>✓ Доступ через любой браузер</li>
                    <li>✓ Защищённое соединение</li>
                    <li>✓ Управление мышью и клавиатурой</li>
                    <li>✓ Просмотр экрана в реальном времени</li>
                </ul>
                <a href="https://t.me/awall_paster" class="tool-link" target="_blank">⬇️ Скачать Ultimate Overseer</a>
            </div>
        </div>
    </section>
    
    <section class="section">
        <h2 class="section-title">Наша <span class="gradient-text">команда</span></h2>
        <div class="team-grid">
            <div class="team-card founder">
                <div class="team-avatar">👑</div>
                <div class="team-name">ESPpaster</div>
                <div class="team-role">Основатель & Главный разработчик</div>
                <div class="team-badge">Основал NovaTeam</div>
            </div>
            
            <div class="team-card">
                <div class="team-avatar">❄️</div>
                <div class="team-name">beloeokno</div>
                <div class="team-role">Ведущий разработчик</div>
                <div class="team-badge">Ключевой вклад в проекты</div>
            </div>
            
            <div class="team-card">
                <div class="team-avatar">🌟</div>
                <div class="team-name">ofibb</div>
                <div class="team-role">Разработчик</div>
                <div class="team-badge">Новое поколение</div>
            </div>
        </div>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam. Все программы предоставлены бесплатно.</p>
        <p>
            <a href="https://t.me/awall_paster" style="color: #ff3b6f; text-decoration: none;">@awall_paster</a>
        </p>
    </footer>
</body>
</html>
"""

# ============= СТРАНИЦА ПРОГРАММ =============
TOOLS_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Программы NovaTeam</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background: #0a0a0f;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            color: #e0e0e0;
        }
        
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            z-index: 1000;
            padding: 1rem 2rem;
        }
        
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
            transition: color 0.3s;
        }
        
        .nav-links a:hover {
            color: #ff3b6f;
        }
        
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        
        .section {
            padding: 6rem 2rem 4rem;
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .section-title {
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }
        
        .tools-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
            gap: 2rem;
        }
        
        .tool-card {
            background: rgba(20, 20, 30, 0.8);
            border: 1px solid rgba(255, 59, 111, 0.2);
            border-radius: 20px;
            padding: 2rem;
            transition: all 0.3s;
        }
        
        .tool-card:hover {
            border-color: #ff3b6f;
            transform: translateY(-5px);
        }
        
        .tool-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }
        
        .tool-name {
            font-size: 1.6rem;
            margin-bottom: 0.5rem;
        }
        
        .tool-version {
            color: #ff3b6f;
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }
        
        .tool-description {
            color: #aaa;
            margin-bottom: 1rem;
            line-height: 1.5;
        }
        
        .tool-features {
            margin: 1rem 0;
            padding-left: 1rem;
        }
        
        .tool-features li {
            color: #888;
            margin-bottom: 0.3rem;
            font-size: 0.9rem;
        }
        
        .tool-link {
            display: inline-block;
            margin-top: 1rem;
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.7rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f;
            text-decoration: none;
            font-weight: 600;
        }
        
        .back-link {
            display: inline-block;
            margin-top: 2rem;
            color: #ff3b6f;
            text-decoration: none;
        }
        
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
            color: #666;
        }
        
        @media (max-width: 768px) {
            .tools-grid { grid-template-columns: 1fr; }
            .section { padding: 5rem 1rem 2rem; }
            .nav-links { gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo">
                <span class="nova">Nova</span><span>Team</span>
            </a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="section">
        <h1 class="section-title">Наши <span class="gradient-text">программы</span></h1>
        <div class="tools-grid">
            <div class="tool-card">
                <div class="tool-icon">⚡</div>
                <h3 class="tool-name">NovaTweaker</h3>
                <div class="tool-version">Версия 2.0.0</div>
                <p class="tool-description">Мощный твикер для Windows с более чем 100 оптимизациями. Ускорение системы, отключение телеметрии, настройка конфиденциальности и производительности.</p>
                <ul class="tool-features">
                    <li>✓ 100+ оптимизаций системы</li>
                    <li>✓ Отключение телеметрии Windows</li>
                    <li>✓ Настройка производительности</li>
                    <li>✓ Оптимизация реестра</li>
                    <li>✓ Cleaner для мусорных файлов</li>
                    <li>✓ Отключение ненужных служб</li>
                </ul>
                <a href="https://t.me/awall_paster" class="tool-link" target="_blank">⬇️ Скачать NovaTweaker</a>
            </div>
            
            <div class="tool-card">
                <div class="tool-icon">🖥️</div>
                <h3 class="tool-name">Ultimate Overseer</h3>
                <div class="tool-version">Версия 1.5.0</div>
                <p class="tool-description">Аналог AnyDesk для управления компьютером через телефон. Запусти сервер на ПК и подключайся через любой браузер.</p>
                <ul class="tool-features">
                    <li>✓ Управление ПК с телефона</li>
                    <li>✓ Доступ через любой браузер</li>
                    <li>✓ Защищённое соединение</li>
                    <li>✓ Управление мышью и клавиатурой</li>
                    <li>✓ Просмотр экрана в реальном времени</li>
                    <li>✓ Кроссплатформенность</li>
                </ul>
                <a href="https://t.me/awall_paster" class="tool-link" target="_blank">⬇️ Скачать Ultimate Overseer</a>
            </div>
        </div>
        <div style="text-align: center;">
            <a href="/" class="back-link">← На главную</a>
        </div>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam. Все программы предоставлены бесплатно.</p>
        <p><a href="https://t.me/awall_paster" style="color: #ff3b6f; text-decoration: none;">@awall_paster</a></p>
    </footer>
</body>
</html>
"""

# ============= СТРАНИЦА FAQ =============
FAQ_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FAQ - NovaTeam</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0a0a0f;
            font-family: 'Inter', sans-serif;
            color: #e0e0e0;
        }
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            padding: 1rem 2rem;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
        }
        .nav-links a:hover {
            color: #ff3b6f;
        }
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        .section {
            padding: 6rem 2rem 4rem;
            max-width: 900px;
            margin: 0 auto;
        }
        .section-title {
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }
        .faq-item {
            background: rgba(20, 20, 30, 0.6);
            border: 1px solid rgba(255, 59, 111, 0.15);
            border-radius: 12px;
            margin-bottom: 1rem;
            overflow: hidden;
        }
        .faq-question {
            padding: 1.2rem;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            background: rgba(255, 59, 111, 0.05);
            border-bottom: 1px solid rgba(255, 59, 111, 0.1);
        }
        .faq-question:hover {
            background: rgba(255, 59, 111, 0.1);
        }
        .faq-answer {
            padding: 0 1.2rem;
            max-height: 0;
            overflow: hidden;
            transition: max-height 0.3s ease;
            color: #aaa;
            line-height: 1.6;
        }
        .faq-item.open .faq-answer {
            padding: 1.2rem;
            max-height: 500px;
        }
        .donate-btn {
            display: inline-block;
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1rem;
            border-radius: 6px;
            color: #0a0a0f;
            text-decoration: none;
            font-weight: 600;
            margin-top: 0.5rem;
        }
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
        }
        @media (max-width: 768px) {
            .nav-links { gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo"><span class="nova">Nova</span><span>Team</span></a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="section">
        <h1 class="section-title">Часто задаваемые <span class="gradient-text">вопросы</span></h1>
        
        <div class="faq-item">
            <div class="faq-question">❓ Безопасны ли ваши программы?</div>
            <div class="faq-answer">Да, все программы проходят проверку на вирусы. Антивирус может ложно срабатывать из-за специфики твиков, но мы гарантируем безопасность.</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❓ Как установить NovaTweaker?</div>
            <div class="faq-answer">Скачайте архив из Telegram канала, запустите от имени администратора, выберите нужные твики и нажмите "Применить".</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❓ Как пользоваться Ultimate Overseer?</div>
            <div class="faq-answer">Запустите программу на ПК, она создаст сервер. Через любой браузер на телефоне введите IP-адрес и порт — получите доступ к управлению.</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❓ Поддерживает ли NovaTweaker Windows 11?</div>
            <div class="faq-answer">Да, NovaTweaker полностью совместим с Windows 10 и Windows 11.</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❓ Можно ли откатить изменения?</div>
            <div class="faq-answer">Да, в NovaTweaker есть функция создания точки восстановления системы перед применением твиков.</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❓ Как связаться с поддержкой?</div>
            <div class="faq-answer">Пишите в Telegram канал @awall_paster или напрямую разработчикам: @ESPpaster, @beloeokno, @ofibb</div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">❤️ Как поддержать проект?</div>
            <div class="faq-answer">Вы можете поддержать разработку NovaTeam через DonationAlerts. Любая сумма помогает проекту развиваться!<br><br>
            <a href="https://www.donationalerts.com/r/novateamt" class="donate-btn" target="_blank">❤️ Поддержать NovaTeam</a></div>
        </div>
        
        <div class="faq-item">
            <div class="faq-question">💰 На что идут донаты?</div>
            <div class="faq-answer">Средства идут на оплату серверов, покупку антидетект браузеров для тестирования, прокси и развитие новых функций.</div>
        </div>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam | <a href="https://t.me/awall_paster" style="color: #ff3b6f;">@awall_paster</a></p>
    </footer>
    
    <script>
        document.querySelectorAll('.faq-question').forEach(q => {
            q.addEventListener('click', () => {
                q.parentElement.classList.toggle('open');
            });
        });
    </script>
</body>
</html>
"""

# ============= СТРАНИЦА CHANGELOG =============
CHANGELOG_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Обновления - NovaTeam</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0a0a0f;
            font-family: 'Inter', sans-serif;
            color: #e0e0e0;
        }
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            padding: 1rem 2rem;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
        }
        .nav-links a:hover {
            color: #ff3b6f;
        }
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        .section {
            padding: 6rem 2rem 4rem;
            max-width: 900px;
            margin: 0 auto;
        }
        .section-title {
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }
        .changelog-item {
            background: rgba(20, 20, 30, 0.6);
            border-left: 3px solid #ff3b6f;
            border-radius: 8px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
        }
        .version {
            font-size: 1.3rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        .date {
            color: #ff3b6f;
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }
        .changes {
            list-style: none;
            padding-left: 1rem;
        }
        .changes li {
            margin-bottom: 0.5rem;
            color: #aaa;
        }
        .changes li.new::before {
            content: "✨ ";
            color: #00ff88;
        }
        .changes li.fix::before {
            content: "🔧 ";
            color: #ff8e3c;
        }
        .changes li.update::before {
            content: "📦 ";
            color: #ff3b6f;
        }
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
        }
        @media (max-width: 768px) {
            .nav-links { gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo"><span class="nova">Nova</span><span>Team</span></a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="section">
        <h1 class="section-title">История <span class="gradient-text">обновлений</span></h1>
        
        <div class="changelog-item">
            <div class="version">NovaTweaker v2.0.0</div>
            <div class="date">15 Февраля 2026</div>
            <ul class="changes">
                <li class="new">✨ Добавлено 15 новых твиков для Windows 11</li>
                <li class="new">✨ Новый интерфейс с поиском твиков</li>
                <li class="fix">🔧 Исправлен баг с откатом изменений</li>
                <li class="update">📦 Обновлена база твиков реестра</li>
            </ul>
        </div>
        
        <div class="changelog-item">
            <div class="version">Ultimate Overseer v1.5.0</div>
            <div class="date">10 Февраля 2026</div>
            <ul class="changes">
                <li class="new">✨ Добавлено управление мышью с телефона</li>
                <li class="new">✨ Поддержка нескольких мониторов</li>
                <li class="fix">🔧 Исправлена проблема с соединением через HTTPS</li>
                <li class="update">📦 Улучшена производительность стриминга экрана</li>
            </ul>
        </div>
        
        <div class="changelog-item">
            <div class="version">NovaTweaker v1.8.5</div>
            <div class="date">25 Января 2026</div>
            <ul class="changes">
                <li class="new">✨ Добавлен очиститель временных файлов</li>
                <li class="fix">🔧 Исправлены ложные срабатывания антивируса</li>
            </ul>
        </div>
        
        <div class="changelog-item">
            <div class="version">Ultimate Overseer v1.2.0</div>
            <div class="date">18 Января 2026</div>
            <ul class="changes">
                <li class="new">✨ Первый публичный релиз</li>
                <li class="new">✨ Базовая поддержка удалённого управления</li>
            </ul>
        </div>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam | <a href="https://t.me/awall_paster" style="color: #ff3b6f;">@awall_paster</a></p>
    </footer>
</body>
</html>
"""

# ============= СТРАНИЦА ГАЙДОВ =============
GUIDE_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Гайды - NovaTeam</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0a0a0f;
            font-family: 'Inter', sans-serif;
            color: #e0e0e0;
        }
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            padding: 1rem 2rem;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
        }
        .nav-links a:hover {
            color: #ff3b6f;
        }
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        .section {
            padding: 6rem 2rem 4rem;
            max-width: 900px;
            margin: 0 auto;
        }
        .section-title {
            font-size: 2.5rem;
            text-align: center;
            margin-bottom: 3rem;
        }
        .guide-card {
            background: rgba(20, 20, 30, 0.6);
            border: 1px solid rgba(255, 59, 111, 0.15);
            border-radius: 16px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            transition: all 0.3s;
        }
        .guide-card:hover {
            border-color: #ff3b6f;
        }
        .guide-title {
            font-size: 1.3rem;
            margin-bottom: 0.5rem;
        }
        .guide-desc {
            color: #aaa;
            margin-bottom: 1rem;
        }
        .guide-link {
            color: #ff3b6f;
            text-decoration: none;
        }
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
        }
        @media (max-width: 768px) {
            .nav-links { gap: 1rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo"><span class="nova">Nova</span><span>Team</span></a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="section">
        <h1 class="section-title">Полезные <span class="gradient-text">гайды</span></h1>
        
        <div class="guide-card">
            <div class="guide-title">📖 Как разогнать Windows с помощью NovaTweaker</div>
            <div class="guide-desc">Пошаговая инструкция по максимальной оптимизации системы</div>
            <a href="https://t.me/awall_paster" class="guide-link" target="_blank">Читать →</a>
        </div>
        
        <div class="guide-card">
            <div class="guide-title">🖥️ Удалёнка через Ultimate Overseer</div>
            <div class="guide-desc">Настройка удалённого доступа к ПК с телефона за 5 минут</div>
            <a href="https://t.me/awall_paster" class="guide-link" target="_blank">Читать →</a>
        </div>
        
        <div class="guide-card">
            <div class="guide-title">⚡ Топ-10 твиков для игр</div>
            <div class="guide-desc">Какие настройки повысят FPS в играх</div>
            <a href="https://t.me/awall_paster" class="guide-link" target="_blank">Читать →</a>
        </div>
        
        <div class="guide-card">
            <div class="guide-title">🔒 Как отключить телеметрию Windows</div>
            <div class="guide-desc">Сохраняем приватность с помощью NovaTweaker</div>
            <a href="https://t.me/awall_paster" class="guide-link" target="_blank">Читать →</a>
        </div>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam | <a href="https://t.me/awall_paster" style="color: #ff3b6f;">@awall_paster</a></p>
    </footer>
</body>
</html>
"""

# ============= СТРАНИЦА DONATE (ПОДДЕРЖАТЬ) =============
DONATE_HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Поддержать NovaTeam</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            background: #0a0a0f;
            font-family: 'Inter', sans-serif;
            color: #e0e0e0;
        }
        .gradient-text {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            background: rgba(10, 10, 15, 0.95);
            backdrop-filter: blur(10px);
            border-bottom: 1px solid rgba(255, 59, 111, 0.2);
            padding: 1rem 2rem;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            text-decoration: none;
        }
        .logo .nova {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }
        .nav-links a {
            color: #e0e0e0;
            text-decoration: none;
        }
        .nav-links a:hover {
            color: #ff3b6f;
        }
        .telegram-btn {
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #0a0a0f !important;
            font-weight: 600;
        }
        .donate-nav-btn {
            border: 1px solid #ff3b6f;
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            color: #ff3b6f !important;
            font-weight: 600;
        }
        .section {
            padding: 6rem 2rem 4rem;
            max-width: 800px;
            margin: 0 auto;
            text-align: center;
        }
        .section-title {
            font-size: 2.5rem;
            margin-bottom: 1.5rem;
        }
        .donate-card {
            background: rgba(20, 20, 30, 0.8);
            border: 1px solid rgba(255, 59, 111, 0.3);
            border-radius: 24px;
            padding: 2rem;
            margin: 2rem 0;
        }
        .donate-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }
        .donate-description {
            color: #aaa;
            margin-bottom: 2rem;
            line-height: 1.6;
        }
        .donate-button {
            display: inline-block;
            background: linear-gradient(135deg, #ff3b6f, #ff8e3c);
            padding: 1rem 2.5rem;
            border-radius: 50px;
            color: #0a0a0f;
            text-decoration: none;
            font-weight: 700;
            font-size: 1.2rem;
            transition: all 0.3s;
        }
        .donate-button:hover {
            transform: translateY(-3px);
            box-shadow: 0 0 30px rgba(255, 59, 111, 0.5);
        }
        .perks {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 1rem;
            margin: 2rem 0;
        }
        .perk {
            background: rgba(255, 59, 111, 0.1);
            padding: 0.8rem;
            border-radius: 12px;
            font-size: 0.9rem;
        }
        footer {
            text-align: center;
            padding: 3rem 2rem;
            border-top: 1px solid rgba(255, 59, 111, 0.1);
        }
        @media (max-width: 768px) {
            .nav-links { gap: 1rem; }
            .section-title { font-size: 1.8rem; }
        }
    </style>
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <a href="/" class="logo"><span class="nova">Nova</span><span>Team</span></a>
            <div class="nav-links">
                <a href="/">Главная</a>
                <a href="/tools">Программы</a>
                <a href="/faq">FAQ</a>
                <a href="/changelog">Обновления</a>
                <a href="/guide">Гайды</a>
                <a href="/donate" class="donate-nav-btn">❤️ Поддержать</a>
                <a href="https://t.me/awall_paster" target="_blank" class="telegram-btn">📱 Telegram</a>
            </div>
        </div>
    </nav>
    
    <section class="section">
        <h1 class="section-title">Поддержать <span class="gradient-text">NovaTeam</span></h1>
        <p style="margin-bottom: 2rem;">Ваша поддержка помогает проекту развиваться и создавать новые инструменты</p>
        
        <div class="donate-card">
            <div class="donate-icon">❤️</div>
            <h2>DonationAlerts</h2>
            <div class="donate-description">
                Вы можете поддержать нашу команду через DonationAlerts.<br>
                Любая сумма важна и помогает проекту становиться лучше!
            </div>
            <a href="https://www.donationalerts.com/r/novateamt" class="donate-button" target="_blank">
                ❤️ Поддержать NovaTeam
            </a>
        </div>
        
        <div class="perks">
            <div class="perk">🎁 Доступ к бета-версиям</div>
            <div class="perk">💬 Приоритетная поддержка</div>
            <div class="perk">📢 Ваше имя в списке спонсоров</div>
            <div class="perk">⚡ Ранний доступ к новым программам</div>
        </div>
        
        <p style="color: #666; font-size: 0.9rem;">
            Все программы NovaTeam остаются бесплатными.<br>
            Донаты — это способ сказать спасибо команде за работу.
        </p>
    </section>
    
    <footer>
        <p>© 2026 NovaTeam | <a href="https://t.me/awall_paster" style="color: #ff3b6f;">@awall_paster</a></p>
    </footer>
</body>
</html>
"""

# ============= МАРШРУТЫ =============
@app.get("/", response_class=HTMLResponse)
async def home():
    return INDEX_HTML

@app.get("/tools", response_class=HTMLResponse)
async def tools_page():
    return TOOLS_HTML

@app.get("/faq", response_class=HTMLResponse)
async def faq_page():
    return FAQ_HTML

@app.get("/changelog", response_class=HTMLResponse)
async def changelog_page():
    return CHANGELOG_HTML

@app.get("/guide", response_class=HTMLResponse)
async def guide_page():
    return GUIDE_HTML

@app.get("/donate", response_class=HTMLResponse)
async def donate_page():
    return DONATE_HTML

@app.get("/tool/{tool_id}", response_class=HTMLResponse)
async def tool_detail(tool_id: int):
    return TOOLS_HTML

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)