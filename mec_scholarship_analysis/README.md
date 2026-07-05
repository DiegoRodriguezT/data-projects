# MEC Scholarship Data Analysis

This repository contains the extraction, processing, and exploratory data analysis of the Spanish Ministry of Education (MEC) university scholarship records for the 2025-2026 year. The dataset contains almost 250,000 university scholarship records in all the country, excluding Catalonian universities.

## Project Structure

- `data/`: Contains the final processed dataset, cleaned and anonymized for analysis, in a .csv file.
  > [!NOTE]
  > The original PDF files downloaded from the ministry page are not included in this repository to comply with RGPD, and they can no longer be downloaded from the ministry's website. However, the final processed dataset is provided.
- `scripts/`: Jupyter notebooks and Python scripts used for extraction and analysis.
  - `extract_mec_data.ipynb`: Parses the 83 individual pdf files from each university and creates a single cleaned and anonymized dataset with pandas.
  - `extract_institutions_info.ipynb`: Adds metadata to the dataset related to universities (institution type, autonomous community, etc.) obtained from the RUCT.
  - `analyze.ipynb`: Analyzes the distribution of funds across different academic institutions, learning modalities, and autonomous communities using exploratory data analysis.
  - `pdf_extractor.py`: Utility script for parsing tables from pdf files, using pdfplumber and pandas libraries.

## Setup & Installation

```bash
# Clone main repository
git clone https://github.com/DiegoRodriguezT/data-projects.git
cd data-projects

# Create and activate a virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Navigate to this project and install its dependencies
cd mec_scholarship_analysis
pip install -r requirements.txt
```

## Usage

1. **Extraction (Phase 1)**: Since the final anonymized dataset `universidades.csv` is already provided in the repository, you **do not** need to run the extraction notebooks (`extract_mec_data.ipynb` and `extract_institutions_info.ipynb`). They are included for showing the process followed.
2. **Analysis (Phase 2)**: You can start a Jupyter Notebook server and run `analyze.ipynb` to explore the dataset and view the visualizations.

```bash
jupyter notebook scripts/analyze.ipynb
```
