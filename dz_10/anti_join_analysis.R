cat("Проверка dplyr...\n")
if (!require(dplyr, quietly = TRUE)) {
  stop("dplyr не установлен!")
}
cat("Версия dplyr:", as.character(packageVersion("dplyr")), "\n\n")

sample_metadata <- read.csv("/data/sample_metadata.csv")
mass_spec_results <- read.csv("/data/mass_spec_results.csv")

cat("Загружено sample_metadata:", nrow(sample_metadata), "строк\n")
cat("Загружено mass_spec_results:", nrow(mass_spec_results), "строк\n\n")

anti_left <- anti_join(sample_metadata, mass_spec_results, by = "sample_id")
cat("Anti left join (есть в metadata, нет в mass_spec):", nrow(anti_left), "строк\n")

anti_right <- anti_join(mass_spec_results, sample_metadata, by = "sample_id")
cat("Anti right join (есть в mass_spec, нет в metadata):", nrow(anti_right), "строк\n")

anti_outer <- bind_rows(anti_left, anti_right)
cat("Anti outer join (не совпали ни в одной таблице):", nrow(anti_outer), "строк\n\n")

write.csv(anti_left, "/data/anti_left.csv", row.names = FALSE)
write.csv(anti_right, "/data/anti_right.csv", row.names = FALSE)
write.csv(anti_outer, "/data/anti_outer.csv", row.names = FALSE)

cat("Результаты сохранены в /data/\n")
