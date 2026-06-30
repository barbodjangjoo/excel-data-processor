# Excel Data Processor

A personal Python tool for processing and filtering large Excel files

---

## 📋 About the Project

I built this tool to solve my own recurring problem.

Every month I received a large Excel file containing information about women's beauty salons across Iran. I needed to:
- Extract only the salons in **Tehran province**
- Clean the mobile numbers
- Convert the data into my preferred standard format

Instead of doing this manually every time, I developed this Python script to automate the entire process.

---

## ✨ Features

- Efficiently handles large Excel files (18,000+ rows)
- Automatic mobile number cleaning
- Smart filtering by province (e.g., only Tehran)
- Generates clean, standardized output
- Clean, readable, and maintainable code

---

## 🛠️ Technologies Used

- Python
- Pandas
- Pathlib

---

## 🚀 How to Run

```bash
# 1. Clone the repository
git clone https://github.com/barbodjangjoo/excel-data-processor.git
cd excel-data-processor

# 2. Install dependencies
pip install -r requirements.txt

# 3. Place your input Excel file in data/raw/

# 4. Run the script
python main.py


excel-data-processor/
├── data/
│   ├── raw/           # Input files
│   └── processed/     # Output files
├── main.py
├── requirements.txt
└── README.md