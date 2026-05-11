# Regular expressions

Домашнее задание к лекции 2.2 «Regular expressions».

## Что делает программа

Программа приводит в порядок адресную книгу:

1. Раскладывает ФИО по полям `lastname`, `firstname`, `surname`.
2. Приводит телефоны к формату `+7(999)999-99-99`.
3. Добавочный номер приводит к формату `+7(999)999-99-99 доб.9999`.
4. Объединяет дубли по фамилии и имени.
5. Сохраняет результат в файл `phonebook.csv`.

## Запуск

```bash
python main.py
```

## Файлы

```text
regexp_homework_submit/
├── main.py
├── phonebook_raw.csv
├── phonebook.csv
└── README.md
```
