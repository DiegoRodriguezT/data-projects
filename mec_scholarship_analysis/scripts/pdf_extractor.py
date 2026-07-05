import pdfplumber
import pandas as pd

def crop_page(page):
    x0, x1 = 0, page.width
    y0, y1 = page.lines[0]['top'] - 1, page.height
    return page.crop((x0, y0, x1, y1))

def extract_page_data(page):
    page = crop_page(page)
    vlines = [line['x0'] for line in page.lines]
    vlines.append(0)
    vlines.sort()
    lines = [line for line in page.extract_text_lines() if line['x0'] < 100]
    hlines = [line['top'] for line in lines] + [lines[-1]['bottom']]

    table = page.extract_table(table_settings={
        "vertical_strategy": "explicit",
        "horizontal_strategy": "explicit",
        "explicit_vertical_lines": vlines,
        "explicit_horizontal_lines": hlines
    })

    columns = ['NOMBRE', 'DNI', 'ESTUDIOS', 'AYUDAS', 'IMPORTE']
    df = pd.DataFrame(table[1:], columns=columns)
    return df

def extract_pdf_data(document):    
    with pdfplumber.open(document) as pdf:
        universidad = pdf.pages[1].extract_text_lines()[2]['text']
        pages_results = []
        for page in pdf.pages[1:]:
            page_result = extract_page_data(page)
            pages_results.append(page_result)
        df = pd.concat(pages_results, ignore_index=True)
    df["UNIVERSIDAD"] = universidad
    return df
