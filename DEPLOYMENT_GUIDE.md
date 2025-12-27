# 🚀 Руководство по деплою

## Шаг 1: Подготовка GitHub репозитория

### Инициализация Git (если еще не сделано)
```bash
git init
git add .
git commit -m "Initial commit: NomadVisa Comparator MVP"
```

### Создание репозитория на GitHub
1. Перейдите на [github.com](https://github.com)
2. Нажмите "New repository"
3. Название: `nomadvisa-comparator` (или любое другое)
4. Описание: "Interactive tool to compare digital nomad visa programs"
5. Выберите "Public"
6. НЕ добавляйте README, .gitignore или лицензию (у нас уже есть)
7. Нажмите "Create repository"

### Отправка кода на GitHub
```bash
git remote add origin https://github.com/ваш-username/nomadvisa-comparator.git
git branch -M main
git push -u origin main
```

## Шаг 2: Деплой на Streamlit Cloud

### Подготовка
1. Убедитесь, что все файлы запушены на GitHub
2. Файл `requirements.txt` должен быть в корне проекта
3. Файл `app.py` должен быть в корне проекта

### Процесс деплоя
1. Перейдите на [share.streamlit.io](https://share.streamlit.io)
2. Нажмите "New app"
3. Авторизуйтесь через GitHub (если не авторизованы)
4. Выберите ваш репозиторий: `yourusername/nomadvisa-comparator`
5. Branch: `main`
6. Main file path: `app.py`
7. Нажмите "Deploy!"

### Ожидание
- Деплой занимает 2-5 минут
- Вы увидите логи сборки в реальном времени
- После завершения получите публичную ссылку вида: `https://yourapp.streamlit.app`

## Шаг 3: Проверка

### Чек-лист финальной проверки
- [ ] Приложение открывается по публичной ссылке
- [ ] Таблица отображает все 28 виз
- [ ] Фильтры работают корректно
- [ ] Можно найти "визы дешевле $500 с доходом до $2000"
- [ ] Лучшие варианты выделены звездочкой ✨
- [ ] Сортировка по колонкам работает
- [ ] Приложение корректно отображается на мобильном

### Тестовые сценарии
1. **Поиск бюджетных виз:**
   - Установите "Макс стоимость": $200
   - Установите "Макс доход": $2000
   - Результат: должны показаться страны типа Colombia, Portugal, Brazil

2. **Поиск европейских виз:**
   - Выберите только "Europe" в регионах
   - Проверьте разнообразие стран

3. **Поиск простых виз:**
   - Выберите только "Easy" в сложности
   - Проверьте количество результатов

## Шаг 4: Публикация на Reddit

### Подготовка поста
```markdown
Заголовок:
[Tool] I built a free tool to compare 28+ Digital Nomad Visas in 10 seconds

Текст:
Hey r/SideProject!

I saw the recent post about comparing digital nomad visa programs and how
everyone was drowning in spreadsheets. So I built a quick tool to solve this:

🔗 [Live Demo](https://your-app.streamlit.app)

Features:
- Filter by budget, income requirements, region
- Sort by any column
- Highlights best options automatically
- Works on mobile
- 100% free, no signup

Tech: Python + Streamlit (took ~6 hours to build)

Data includes 28+ countries with info on fees, income requirements,
duration, and complexity.

Let me know if you want me to add more countries or features!

GitHub: https://github.com/yourusername/nomadvisa-comparator
```

## Шаг 5: Обновление данных (в будущем)

### Редактирование CSV
1. Откройте файл `data/visas.csv`
2. Добавьте или измените строки
3. Сохраните файл
4. Выполните:
```bash
git add data/visas.csv
git commit -m "Update visa data"
git push
```
5. Streamlit Cloud автоматически перезапустит приложение!

## Troubleshooting

### Ошибка при деплое: "File not found"
- Проверьте, что `app.py` находится в корне репозитория
- Проверьте, что путь в настройках деплоя: `app.py` (не `./app.py`)

### Ошибка: "Module not found"
- Проверьте, что `requirements.txt` содержит все зависимости
- Убедитесь, что версии пакетов совместимы

### Приложение работает локально, но не на Streamlit Cloud
- Проверьте, что используется относительный путь: `data/visas.csv`
- Проверьте, что папка `data` и файл `visas.csv` закоммичены в Git

## Готово! 🎉

Ваше приложение теперь доступно всему миру!
