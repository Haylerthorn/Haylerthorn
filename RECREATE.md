# Как переделать этот профиль с нуля

1. Создай публичный репозиторий с именем = твой ник (например `Haylerthorn`).
2. Скопируй сюда всё содержимое: `README.md`, `ASSET_CREDITS.md`, `assets/` (8 файлов).
3. `pixel-sticker-strip.png` можно пересобрать: `python gen_pixels.py`
   (нужен `pip install pillow`; файл сам запишется в `./assets/`).
4. SVG — ручные, с локальной SMIL-анимацией (без JS и CSS-анимаций);
   правь цвета/формы прямо в файлах.
5. Закоммить одним коммитом и запушь в `main`:
   `git init -b main && git add -A && git commit -m "pastel pony garden" && git push -u origin main`

Палитра: #F5A9B8 #FFFFFF #5BCEFA #FFF0A6 #FFF7DC #FFD6E8 #D9EFCB #DCCBF2
