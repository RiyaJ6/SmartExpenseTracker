<p align="center">
  <img src="https://img.icons8.com/color/96/000000/money.png" alt="logo" />
  <h1 align="center">Smart Expense Tracker</h1>
  <p align="center">A hybrid CLI + GUI Python expense tracker with smart auto-categorization and visual insights.</p>

  <p align="center">
    <img src="https://img.shields.io/badge/Python-3.8%2B-blue?logo=python" alt="Python" />
    <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License" />
    <img src="https://img.shields.io/badge/Contributions-Welcome-orange" alt="Contributions Welcome" />
    <img src="https://img.shields.io/badge/Status-Ready-brightgreen" alt="Status" />
  </p>
</p>

---

## 🔥 Why this project stands out
- **Hybrid UX**: Use fast CLI for power users or a friendly Tkinter GUI for casual use.  
- **Smart categorization**: Lightweight "AI-ish" keyword mapper auto-categorizes entries (can be overridden).  
- **Visual insights**: Pie chart to see where money goes.  
- **One-file, production-minded**: Single script ready for Codespaces and GitHub.

---

## Features
- Add expenses from CLI or GUI.
- Auto-categorization (keyword-based).
- Manual category override (CLI prompt & GUI combobox).
- CSV storage: `./data/expenses.csv`.
- Pie chart visualization (matplotlib).

---

## 📁 Files

smart_expense_tracker.py — single-file app (CLI + GUI)

README.md — this file

LICENSE — MIT

## 🧭 Usage notes

Data is stored in ./data/expenses.csv. Back it up or export it for other tools.

If the GUI shows a blank window on some Linux environments, ensure Tkinter is installed for your Python (sudo apt install python3-tk).

## ♻️ Extensibility ideas (quick wins)

Replace CSV with SQLite for queries / monthly summaries.

Improve categorization using a tiny ML model or spaCy keywords.

Add export to PDF / Excel and scheduled email reports.

## 🤝 Contributing

PRs welcome. For big changes, open an issue first describing the feature.

## 📝 License

MIT — feel free to fork and adapt.

## 📦 Install & Run

```bash
# clone & install matplotlib
git clone https://github.com/<your-username>/SmartExpenseTracker.git
cd SmartExpenseTracker
pip install matplotlib

Run GUI (recommended):

python smart_expense_tracker.py --mode gui


Run CLI:

python smart_expense_tracker.py --mode cli


Or run and follow the prompt:

python smart_expense_tracker.py
# choose gui or cli when asked

