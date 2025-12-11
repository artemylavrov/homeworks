# ДЗ 10 - Anti-join в Docker

Контейнер делает три вида anti-join для двух таблиц с тестовыми данными.

anti_left - строки из первой таблицы которых нет во второй
anti_right - строки из второй таблицы которых нет в первой
anti_outer - объединение обоих результатов

## Как запустить

Сначала нужно сгенерировать данные:
```
mkdir -p data
Rscript data_generator.R
```

Собрать образ:
```
docker build -t anti-join-analysis .
```

Запустить контейнер (папка data монтируется):
```
docker run -v $(pwd)/data:/data anti-join-analysis
```

После запуска в папке data появятся файлы anti_left.csv, anti_right.csv и anti_outer.csv
