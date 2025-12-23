import re
import csv



#1
with open('task1-ru.txt', encoding='utf-8') as f:
    text = f.read()

    print(re.findall(r'\b[а-яё]*е\b', text, flags=re.I))
    print(re.findall(r'\(([+-]?\d*\.?\d+)\)', text))


# 2
with open('task2.html', encoding='utf-8') as f:
    html = f.read()

    style_widths = re.findall(r'width\s*:\s*([0-9]+px)', html, flags=re.I)
    style_heights = re.findall(r'height\s*:\s*([0-9]+px)', html, flags=re.I)
    all_sizes = style_widths + style_heights

    print(all_sizes)


#3
with open('task3.txt', encoding='utf-8') as f:
    text_3 = f.read()
    words = text_3.split()
    ids = []
    for w in words:
        if w.isdigit():
            ids.append(w)

    surname = re.findall(r'[A-Z][a-zA-Z]+', text_3)
    el_pochta = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text_3)
    date = re.findall(r'\d{4}-\d{2}-\d{2}', text_3)
    url = re.findall(r'https?://[^\s]+', text_3)

with open('task_3_out.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['ID', 'Surname', 'Email', 'Date', 'URL']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for i in range(len(ids)):
        writer.writerow({
            'ID': ids[i],
            'Surname': surname[i],
            'Email': el_pochta[i],
            'Date': date[i],
            'URL': url[i]
        })



