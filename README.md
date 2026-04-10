# 🍝 RotLang

**RotLang** is a meme-driven, JSON-configurable programming language runtime built in Python.

It lets you define your own programming keywords using simple JSON files and execute them through a lightweight interpreter.

---

## 🧠 What is RotLang?

RotLang is a **custom scripting language engine** where:

- Keywords are defined in a JSON file
- Code is interpreted in real time
- Syntax is flexible and moddable
- Built for experimentation, creativity, and chaos

Think of it as:

> “Python-like execution powered by brainrot syntax packs”

---

## ⚙️ Features

✔ JSON-based language system  
✔ Custom keyword mapping (fully moddable)  
✔ CLI execution (`rot run file.rot`)  
✔ Variable support  
✔ Print system  
✔ Lightweight interpreter (Python-based core)  
✔ EXE build support (via PyInstaller)

---

## 📦 Project Structure

```
RotLang/
├── rotlang.py          # Core interpreter engine
├── cli.py              # Command line interface
├── rotlang.json        # Default language pack
├── installer.py        # Setup helper
├── build.py            # EXE builder
└── script.rot          # Example program
```


---

## 🚀 Installation

### 1. Clone or download the project

```bash
git clone https://github.com/yourname/rotlang
cd rotlang
```

### 2. Install dependencies (optional)

RotLang only requires **Python 3**.

---

## ▶️ How to Run

### Run a RotLang file:

```bash
python cli.py run script.rot
```


---

## 🍝 Example Code

### `script.rot`

```rot
cappuchino_assasino "hello world"

x = 10
cappuchino_assasino x
```

### Output:

```
hello world
10
```


---

## 🧾 Language System (JSON)

RotLang syntax is controlled by `rotlang.json`.

### Example Config

```json
{
  "cappuchino_assasino": "print",
  "bomardino_corodilo": "def",
  "skibidi_pasta": "if",
  "ohio_moment": "else",
  "tung_tung_tung_sahur": "while",
  "rizz_return": "return"
}
```

This means:
- You can completely change the language without editing the interpreter
- Create your own "dialects" of RotLang
## 🧪 Build Executable (.exe)

You can compile RotLang into a standalone executable.

**Step 1:**
```bash
python build.py
```

**Step 2:** Run the executable

```bash
dist/rot.exe run script.rot
```
## 🧠 Design Philosophy

RotLang is built around three core ideas:

- **Modularity** → Everything is configurable
- **Chaos-friendly syntax** → Meme-driven keywords
- **Simple execution model** → Easy to understand and extend
## 🔥 Example Dialects

You can create different language packs:

- `italian.json`
- `skibidi.json`
- `ultra_brainrot.json`

Swap them to completely change syntax behavior.

## ⚠️ Disclaimer

RotLang is:

- **Experimental**
- **Not production-safe**
- **Built for learning, experimentation, and fun**

⚠️ Do not use it for critical systems.

## 🚀 Future Plans

- [ ] Function system upgrade
- [ ] Real AST parser
- [ ] If/else block improvements
- [ ] Loop enhancements
- [ ] Hawk_TUI integration (terminal UI runtime)
- [ ] Plugin system for JSON dialects

## 💀 Author Note

RotLang started as a meme idea and evolved into a real interpreter system.

It sits somewhere between:

> Programming language + experiment + chaos engine

---

## 📜 License

## 📜 License

This project is open-source under the MIT License.

You are free to use, modify, and distribute it.

---

## 🍝 Final Words

> "Every serious language starts as something ridiculous."

RotLang is no exception.

---

### 🧠 Next Steps?

I can also help you make:

- GitHub-ready repo setup (with badges, logo, etc.)
- A RotLang logo (actually looks cool)
- CLI polish (`rot --help`, `rot repl`)
- A full "v1 release announcement post"

Just say 👍