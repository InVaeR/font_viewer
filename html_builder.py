"""Генератор HTML для галереи шрифтов."""

# Английская и русская панграммы
ENGLISH_PANG = "The quick brown fox jumps over the lazy dog."
RUSSIAN_PANG = "Съешь ещё этих мягких французских булок, да выпей чаю."


def generate_html(fonts, default_sample=ENGLISH_PANG):
    """Возвращает готовую HTML‑строку с сеткой шрифтов, поиском и образцом."""

    # Алфавиты и символы для предпросмотра
    alphabets = "\n".join([
        "abcdefghijklmnopqrstuvwxyz",
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
        "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ",
        "1234567890  oO08 iIlL1 g9qCGQ 8%&",
        "<([{}])> .,;: ~-_= +−×÷±∞≈ AE => ff fi",
    ])

    style = """
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: system-ui, -apple-system, sans-serif;
            background: linear-gradient(135deg, #0b0c10 0%, #1a1a2e 100%);
            color: #d4d4dc;
            padding: 40px 20px;
            min-height: 100vh;
        }
        .container { max-width: 1450px; margin: 0 auto; }
        header {
            text-align: center;
            margin-bottom: 40px;
        }
        h1 {
            font-size: 2.6rem;
            font-weight: 700;
            letter-spacing: -0.5px;
            background: linear-gradient(90deg, #c084fc, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 8px;
        }
        .subtitle {
            font-size: 1.2rem;
            color: #9ca3af;
            font-weight: 300;
        }
        .controls {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
            justify-content: center;
            align-items: center;
            margin-bottom: 50px;
        }
        .search-box, .sample-box {
            padding: 14px 24px;
            font-size: 15px;
            border: 2px solid #27293d;
            border-radius: 40px;
            background: #1f1f33;
            color: #f1f5f9;
            outline: none;
            transition: all 0.3s ease;
            backdrop-filter: blur(10px);
        }
        .search-box { min-width: 220px; }
        .sample-box { flex: 1; min-width: 280px; max-width: 600px; }
        .search-box:focus, .sample-box:focus {
            border-color: #818cf8;
            box-shadow: 0 0 18px rgba(129, 140, 248, 0.25);
        }
        .search-box::placeholder, .sample-box::placeholder { color: #6b7280; }

        .btn {
            padding: 12px 18px;
            font-size: 14px;
            font-weight: 600;
            border: none;
            border-radius: 30px;
            cursor: pointer;
            backdrop-filter: blur(10px);
            background: rgba(99, 102, 241, 0.15);
            color: #c7d2fe;
            border: 1px solid #4f46e5;
            transition: all 0.2s ease;
        }
        .btn:hover {
            background: rgba(99, 102, 241, 0.3);
            border-color: #818cf8;
            color: #e0e7ff;
        }

        /* 2 КОЛОНКИ */
        .font-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 22px;
        }
        @media (max-width: 900px) { .font-grid { grid-template-columns: 1fr; } }

        .font-card {
            background: rgba(30, 30, 46, 0.65);
            backdrop-filter: blur(12px);
            border: 1px solid #2d2d44;
            border-radius: 22px;
            padding: 22px 24px;
            cursor: pointer;
            transition: transform 0.2s ease, box-shadow 0.3s ease, border-color 0.3s;
            position: relative;
            overflow: hidden;
        }
        .font-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 24px 40px -12px rgba(0,0,0,0.6), 0 0 0 1px rgba(129,140,248,0.25);
            border-color: #4f46e5;
        }
        .font-name {
            font-size: 13px;
            font-weight: 600;
            color: #a5b4fc;
            margin-bottom: 14px;
            user-select: all;
            letter-spacing: 0.3px;
        }
        .toast {
            position: fixed;
            bottom: 30px;
            left: 50%;
            transform: translateX(-50%);
            background: rgba(79, 70, 229, 0.9);
            color: white;
            padding: 12px 28px;
            border-radius: 50px;
            font-size: 15px;
            font-weight: 500;
            backdrop-filter: blur(10px);
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.3s ease;
            z-index: 100;
        }
        .toast.show { opacity: 1; }
        .alphabets {
            font-family: inherit;
            white-space: pre-wrap;
            margin-bottom: 12px;
            color: #f1f5f9;
            line-height: 1.8;
            font-size: 18px;
        }
        .user-sample {
            font-size: 19px;
            font-weight: 500;
            margin-top: 10px;
            padding-top: 10px;
            border-top: 1px dashed #3f3f5e;
            color: #e2e8f0;
        }
        .no-results {
            text-align: center;
            font-size: 1.3rem;
            color: #f87171;
            margin-top: 60px;
        }
    </style>
    """

    script = """
    <script>
        const sampleInput = document.getElementById('sampleInput');
        const toast = document.getElementById('toast');

        function updateSamples() {
            const userText = sampleInput.value.trim() || sampleInput.getAttribute('data-default');
            document.querySelectorAll('.user-sample').forEach(el => {
                el.textContent = userText;
            });
        }

        sampleInput.addEventListener('input', updateSamples);

        function insertEnglish() {
            sampleInput.value = document.getElementById('btnEn').getAttribute('data-text');
            updateSamples();
            sampleInput.focus();
        }

        function insertRussian() {
            sampleInput.value = document.getElementById('btnRu').getAttribute('data-text');
            updateSamples();
            sampleInput.focus();
        }

        function copyFontName(card) {
            const name = card.querySelector('.font-name').textContent.trim();
            navigator.clipboard.writeText(name).then(() => {
                toast.textContent = 'Скопировано: ' + name;
                toast.classList.add('show');
                setTimeout(() => toast.classList.remove('show'), 2000);
            }).catch(() => {
                const textarea = document.createElement('textarea');
                textarea.value = name;
                document.body.appendChild(textarea);
                textarea.select();
                document.execCommand('copy');
                document.body.removeChild(textarea);
                toast.textContent = 'Скопировано (fallback)';
                toast.classList.add('show');
                setTimeout(() => toast.classList.remove('show'), 2000);
            });
        }

        function filterFonts() {
            const query = document.getElementById('searchInput').value.toLowerCase();
            const cards = document.querySelectorAll('.font-card');
            let visible = 0;
            cards.forEach(card => {
                const name = card.querySelector('.font-name').textContent.toLowerCase();
                if (name.includes(query)) {
                    card.style.display = '';
                    visible++;
                } else {
                    card.style.display = 'none';
                }
            });
            document.getElementById('noResults').style.display = visible === 0 ? 'block' : 'none';
        }

        // Инициализация при загрузке
        window.addEventListener('DOMContentLoaded', () => {
            updateSamples();
        });
    </script>
    """

    # Карточки шрифтов
    cards = []
    escaped_alphabet = alphabets.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    for fname in fonts:
        cards.append(f"""
        <div class="font-card" onclick="copyFontName(this)">
            <div class="font-name">{fname}</div>
            <div class="font-sample" style="font-family: '{fname}', sans-serif;">
                <div class="alphabets">{escaped_alphabet}</div>
                <div class="user-sample">{default_sample}</div>
            </div>
        </div>
        """)

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Просмотр шрифтов</title>
    {style}
</head>
<body>
    <div class="container">
        <header>
            <h1>Просмотр шрифтов</h1>
            <div class="subtitle">{len(fonts)} установленных семейств</div>
        </header>
        <div class="controls">
            <input type="text" id="searchInput" class="search-box" placeholder="Поиск по названию..." oninput="filterFonts()">
            <input type="text" id="sampleInput" class="sample-box" placeholder="Ваш текст для образца..."
                   value="{default_sample}" data-default="{default_sample}">
            <button id="btnEn" class="btn" onclick="insertEnglish()" data-text="{ENGLISH_PANG}">🇬🇧 English</button>
            <button id="btnRu" class="btn" onclick="insertRussian()" data-text="{RUSSIAN_PANG}">🇷🇺 Русский</button>
        </div>
        <div class="font-grid" id="fontGrid">
            {''.join(cards)}
        </div>
        <div id="noResults" class="no-results" style="display: none;">🔍 Ничего не найдено</div>
    </div>
    <div id="toast" class="toast"></div>
    {script}
</body>
</html>
"""
    return html