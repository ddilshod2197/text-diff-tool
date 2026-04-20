def text_diff(original, modified):
    original_lines = original.splitlines()
    modified_lines = modified.splitlines()

    diff = []
    max_len = max(len(original_lines), len(modified_lines))

    for i in range(max_len):
        original_line = original_lines[i] if i < len(original_lines) else ''
        modified_line = modified_lines[i] if i < len(modified_lines) else ''

        if original_line != modified_line:
            diff.append(f'+ {modified_line}')
            diff.append(f'- {original_line}')
        elif original_line == '' and modified_line != '':
            diff.append(f'+ {modified_line}')
        elif original_line != '' and modified_line == '':
            diff.append(f'- {original_line}')

    return '\n'.join(diff)

# Test
original_text = "This is the original text.\nIt has multiple lines."
modified_text = "This is the modified text.\nIt has multiple lines too.\nAnd an extra line."

print(text_diff(original_text, modified_text))
```

Kodni o'rganish uchun quyidagilar qilishingiz mumkin:

- `text_diff` funksiyasi ikkita matn (`original` va `modified`) o'z ichiga oladi.
- Matnlarni satrlarga bo'lish uchun `splitlines` metodi ishlatiladi.
- Matnlarning uzunligini topish uchun `max` funksiyasi ishlatiladi.
- Matnlarning har bir satrini tekshirish uchun `for` tsikli ishlatiladi.
- Agar matnlarning bir satrida farq borligi aniqlansa, `+` belgisi bilan yangi satr va `-` belgisi bilan o'zgarmagan satr qo'shiladi.
- Agar matnlarning bir satrida farq yo'q bo'lsa, lekin biridan ikkinchisiga qaraganda uzunroq bo'lsa, `+` belgisi bilan yangi satr qo'shiladi.
- Agar matnlarning bir satrida farq yo'q bo'lsa, lekin biridan ikkinchisiga qaraganda qisqaroq bo'lsa, `-` belgisi bilan o'zgarmagan satr qo'shiladi.
- `join` metodi orqali `diff` ro'yxatini satrlarga bo'lish uchun `'\n'` belgisi qo'shiladi.
- Test uchun `original_text` va `modified_text` matnlari belgilanadi.
- `text_diff` funksiyasiga `original_text` va `modified_text` matnlari beriladi va natija konsolga chiqariladi.
