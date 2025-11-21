import pandas as pd
import os
import logging
from datetime import datetime

# Настройка логгера
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

def log_join_info(join_type, left_df, right_df, result_df, key):
    """Логирование информации о JOIN операции"""
    logger.info(f"ТИП JOIN: {join_type.upper()}")
    logger.info(f"Временная метка: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info(f"Ключ соединения: {key}")
    logger.info(f"Левая таблица: {len(left_df)} строк")
    logger.info(f"Правая таблица: {len(right_df)} строк")
    logger.info(f"Результирующая таблица: {len(result_df)} строк")
    logger.info(f"Колонки в результате: {', '.join(result_df.columns)}")

def main():
    logger.info("НАЧАЛО ВЫПОЛНЕНИЯ JOIN ОПЕРАЦИЙ")
    
    # Чтение входных данных
    logger.info("Чтение входных файлов...")
    sample_metadata = pd.read_csv('/input/sample_metadata.csv')
    ms_results = pd.read_csv('/input/mass_spectrometry_results.csv')
    quality_data = pd.read_csv('/input/quality_data.csv')
    
    logger.info(f"Загружены метаданные образцов: {len(sample_metadata)} записей")
    logger.info(f"Загружены результаты масс-спектрометрии: {len(ms_results)} записей")
    logger.info(f"Загружены данные о качестве: {len(quality_data)} записей")
    logger.info("")

    os.makedirs('/output', exist_ok=True)
    
    logger.info("Выполнение INNER JOIN")
    inner_join = pd.merge(
        sample_metadata,
        ms_results,
        on='sample_id',
        how='inner'
    )
    log_join_info('INNER', sample_metadata, ms_results, inner_join, 'sample_id')
    inner_join.to_csv('/output/inner_join.csv', index=False)
    logger.info(f"Сохранён inner_join.csv ({len(inner_join)} строк)\n")
    

    logger.info("Выполнение LEFT JOIN")
    left_join = pd.merge(
        sample_metadata,
        ms_results,
        on='sample_id',
        how='left'
    )
    log_join_info('LEFT', sample_metadata, ms_results, left_join, 'sample_id')
    left_join.to_csv('/output/left_join.csv', index=False)
    logger.info(f"Сохранён left_join.csv ({len(left_join)} строк)\n")
    

    logger.info("Выполнение RIGHT JOIN")
    right_join = pd.merge(
        sample_metadata,
        quality_data,
        on='sample_id',
        how='right'
    )
    log_join_info('RIGHT', sample_metadata, quality_data, right_join, 'sample_id')
    right_join.to_csv('/output/right_join.csv', index=False)
    logger.info(f"Сохранён right_join.csv ({len(right_join)} строк)\n")
    

    logger.info("Выполнение OUTER JOIN")
    outer_join = pd.merge(
        ms_results,
        quality_data,
        on='sample_id',
        how='outer'
    )
    log_join_info('OUTER', ms_results, quality_data, outer_join, 'sample_id')
    outer_join.to_csv('/output/outer_join.csv', index=False)
    logger.info(f"Сохранён outer_join.csv ({len(outer_join)} строк)\n")
    
    logger.info("ВСЕ JOIN ОПЕРАЦИИ УСПЕШНО ЗАВЕРШЕНЫ!")

    logger.info("Выходные файлы сохранены в /output/:")
    logger.info("  - inner_join.csv")
    logger.info("  - left_join.csv")
    logger.info("  - right_join.csv")
    logger.info("  - outer_join.csv")

if __name__ == "__main__":
    main()

