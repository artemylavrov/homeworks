# Mass Spectrometry Pipeline

## Запуск

1. Docker образ:
```bash
docker build -t mass_spec_pipeline:latest .
```

2. pipeline:
```bash
snakemake --cores 1 --use-singularity
```

## Результаты

- `anti_left.csv` - строки из первой таблицы которых нет во второй
- `anti_right.csv` - строки из второй таблицы которых нет в первой
- `anti_outer.csv` - объединение обоих результатов

## Граф правил

![rulegraph](rulegraph.png)

## Граф файлов

![filegraph](filegraph.png)

## Генерация графов

```bash
snakemake --rulegraph | dot -Tpng > rulegraph.png
snakemake --filegraph | dot -Tpng > filegraph.png
```
