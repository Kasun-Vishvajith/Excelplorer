# E X C E L P L O R E R

**E X C E L P L O R E R** is a sleek, premium command-line utility for interactive CSV diagnostics, cleaning, and preprocessing. 

This application was developed as the **2nd extension of [ExCSV](https://github.com/Dilara-Dasanayaka/ExCSV.git)** by **[Kasun-Vishvajith](https://github.com/Kasun-Vishvajith)** and **[Dilara_Dasanayaka](https://github.com/Dilara-Dasanayaka)**.

---

## 🚀 Features

- **Interactive File Explorer**: Easily select from a list of local CSV files or drop/paste a file path directly.
- **Sleek Data Diagnostics**: Analyzes data types (Integer, Float, Date, Boolean, String) and missing percentage for every column in seconds, rendered via a clean terminal UI using [Rich](https://github.com/Textualize/rich).
- **Y Variable Alignment & Clean**: Identify and select your target dependent variable ($Y$). Clears out any missing/null rows on a copied dataset to prevent modeling errors.
- **Train/Test Splitting**: Shuffle and split your preprocessed data into train and test sets with customizable ratios (e.g., 80-20, 70-30) and randomized seeding for reproducible research.
- **Non-destructive Preprocessing**: All outputs are exported as copies with custom suffixes (`_Excelplorer.csv`, `_Train_Excelplorer.csv`, `_Test_Excelplorer.csv`) leaving your original source files completely untouched.

---

## 🛠️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Kasun-Vishvajith/Excelplorer.git
   cd Excelplorer
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python explorer.py
   ```

---

## 👥 Authors & Credits

This application is the 2nd extension of **[ExCSV](https://github.com/Dilara-Dasanayaka/ExCSV.git)**, originally designed for fast CSV diagnostics.

* **Kasun-Vishvajith** - [@Kasun-Vishvajith](https://github.com/Kasun-Vishvajith)
* **Dilara_Dasanayaka** - [@Dilara-Dasanayaka](https://github.com/Dilara-Dasanayaka)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
