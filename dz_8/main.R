library(readxl)
patients <- read_excel("./common/Пациенты.xlsx")

# 1 тип данных в столбцах Возраст и Глюкоза
str(patients$Возраст)
str(patients$глюкоза)

# 2 преобразовываем переменную Пол в фактор с уровнями "м", "ж"
patients$Пол <- factor(patients$Пол, levels = c("м", "ж"))
levels(patients$Пол)

# 3 создаем возрастные группы
patients$возраст_группа_2 <- ifelse(patients$Возраст <= 60, "Молодые", "Старшие")

# 4 
patients[patients$Возраст > 75, ]

# 5 
head(patients[, c("лейкоциты", "глюкоза")])
summary(patients[, c("лейкоциты", "глюкоза")])

# 6 Ср уровень глюкозы по полу
aggregate(глюкоза ~ Пол, data = patients, FUN = mean)

# 7 Ср уровень лейкоцитов по полу и возрастным группам
aggregate(лейкоциты ~ Пол + возраст_группа_2, data = patients, FUN = mean)

# 8 - 9 статистики по глюкозе
aggregate(глюкоза ~ Пол, data = patients, 
          FUN = function(x) c(среднее = mean(x), sd = sd(x), n = length(x)))


# 10. Боксплоты
boxplot(глюкоза ~ Пол, data = patients,
        main = "Распределение уровня глюкозы по полу",
        xlab = "Пол", ylab = "глюкоза",
        col = c("lightblue", "pink"))

# 11 T-тест по лейкоцитам между м и ж
patients_task <- patients
patients_task$глюкоза[c(3, 15, 45)] <- NA 

t_test_result <- t.test(лейкоциты ~ Пол, data = patients_task)
t_test_result

# 12 Подсчёт NA в df
sum(is.na(patients_task))

# 13 строки где глюкоза = NA
which(is.na(patients_task$глюкоза))

# 14 датафрейм без NA 
patients_no_na <- na.omit(patients_task)
dim(patients_task)
dim(patients_no_na)

# 15 замена на медиану
median_glucose <- median(patients_task$глюкоза, na.rm = TRUE)
patients_task$глюкоза[is.na(patients_task$глюкоза)] <- median_glucose

# 16
aggregate(лейкоциты ~ Пол, data = patients_task, FUN = mean, na.rm = TRUE)
aggregate(лейкоциты ~ Пол, data = patients_no_na, FUN = mean, na.rm = TRUE)

# 17. ср и sd гемоглобина по возрастным группам
final_result <- aggregate(гемоглобин ~ возраст_группа_2, data = patients, 
                          FUN = function(x) c(среднее = mean(x), sd = sd(x)))

final_result <- data.frame(
  возраст_группа_2 = final_result$возраст_группа_2,
  среднее_гемоглобин = final_result$гемоглобин[, "среднее"],
  sd_гемоглобин = final_result$гемоглобин[, "sd"]
)
final_result

# 18 сохраняем 
# Определяем путь для сохранения (в контейнере будет /output, иначе текущая директория)
output_path <- if (dir.exists("/output")) "/output/анализ_гемоглобина.csv" else "анализ_гемоглобина.csv"
write.csv(final_result, output_path, row.names = FALSE)
cat("Результат сохранен в:", output_path, "\n")
