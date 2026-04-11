# 🐍 PlayErsGames Snake

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyGame-2.0+-green?style=for-the-badge&logo=python&logoColor=white" alt="PyGame">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="License">
</p>

<p align="center">
  <b>Классическая игра "Змейка" с ретро-стилем и пасхалкой 🐮</b>
</p>

---

## 📸 Обзор

Классическая аркадная игра "Змейка", написанная на Python с использованием PyGame. Управляй змейкой, собирай еду, расти и старайся не врезаться в стены или в себя! А в конце ждёт сюрприз от коровы 🐄

## ✨ Особенности

- 🎮 **Классический геймплей** — управление стрелками, растущая змейка
- 🍎 **Система очков** — отслеживание набранных баллов
- 🐮 **Cowsay пасхалка** — при проигрыше появляется ASCII-корова с секретным сообщением
- 🐳 **Docker поддержка** — играй в контейнере
- 📦 **Готовый билд** — PyInstaller для создания standalone executable

## 🚀 Быстрый старт

### Требования

- Python 3.8 или выше
- pip

### Установка

```bash
# Клонирование репозитория
git clone https://github.com/PlayErsGames/Snake.git
cd Snake

# Установка зависимостей
pip install pygame cowsay
```

### Запуск

```bash
python Snake.py
```

## 🐳 Docker

```bash
# Сборка образа
docker build -t snake-game .

# Запуск контейнера
docker run -it snake-game
```

## 🎮 Управление

| Клавиша | Действие |
|---------|----------|
| `↑` | Двигаться вверх |
| `↓` | Двигаться вниз |
| `←` | Двигаться влево |
| `→` | Двигаться вправо |

## 🛠️ Технологии

- **Python 3** — основной язык
- **PyGame** — графика и игровой цикл
- **cowsay** — ASCII-арт корова для финального экрана

## 📁 Структура проекта

```
Snake/
├── Snake.py          # Основной файл игры
├── Snake.spec        # Конфигурация PyInstaller
├── Dockerfile        # Docker образ
├── build/            # Сборочные файлы
├── dist/             # Готовые бинарники
└── .gitignore        # Игнорируемые файлы
```

## 🏗️ Сборка executable

```bash
# Установка PyInstaller
pip install pyinstaller

# Сборка
pyinstaller Snake.spec

# Готовый файл будет в dist/Snake/
```

## 📝 Лицензия

MIT License — свободное использование и модификация.

---

<p align="center">
  <sub>Сделано с ❤️ от PlayErsGames</sub>
</p>
