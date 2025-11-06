#!/usr/bin/env Rscript

# Задание 10: Получите информацию о 10 белках разной длины. 
# Постройте в R столбчатую диаграмму (barplot), отображающую длину каждого белка.

if (!require("httr")) install.packages("httr", repos = "http://cran.us.r-project.org")
if (!require("jsonlite")) install.packages("jsonlite", repos = "http://cran.us.r-project.org")

library(httr)
library(jsonlite)

get_protein_info <- function(accession) {
  url <- paste0("https://www.ebi.ac.uk/proteins/api/proteins/", accession)
  
  response <- GET(url, accept("application/json"))
  
  if (status_code(response) == 200) {
    data <- content(response, as = "parsed")
    
    protein_name <- ifelse(
      !is.null(data$protein$recommendedName$fullName$value),
      data$protein$recommendedName$fullName$value,
      accession
    )
    
    length <- ifelse(
      !is.null(data$sequence$length),
      data$sequence$length,
      0
    )
    
    return(list(
      accession = accession,
      name = protein_name,
      length = length
    ))
  }
  return(NULL)
}

protein_accessions <- c(
  "P01308", "P68871", "P01112", "P63104", "P62258",
  "P04637", "P10636", "P05067", "P02768", "P00738"
)

proteins_data <- list()

for (accession in protein_accessions) {
  protein_info <- get_protein_info(accession)
  if (!is.null(protein_info)) {
    proteins_data[[length(proteins_data) + 1]] <- protein_info
  }
}

proteins_df <- data.frame(
  Accession = sapply(proteins_data, function(x) x$accession),
  Name = sapply(proteins_data, function(x) substr(x$name, 1, 20)),
  Length = sapply(proteins_data, function(x) x$length)
)

proteins_df <- proteins_df[order(proteins_df$Length), ]

print(proteins_df)

png("proteins_barplot.png", width = 1200, height = 800, res = 120)

par(mar = c(10, 5, 4, 2))

barplot(
  proteins_df$Length,
  names.arg = proteins_df$Accession,
  las = 2,
  col = rainbow(nrow(proteins_df)),
  border = "black",
  main = "Длина последовательностей белков",
  xlab = "",
  ylab = "Длина (аминокислоты)",
  cex.names = 0.9,
  ylim = c(0, max(proteins_df$Length) * 1.1)
)

text(
  x = seq(0.7, by = 1.2, length.out = nrow(proteins_df)),
  y = proteins_df$Length + max(proteins_df$Length) * 0.02,
  labels = proteins_df$Length,
  cex = 0.8,
  col = "black"
)

legend(
  "topleft",
  legend = paste(proteins_df$Accession, "-", proteins_df$Name),
  fill = rainbow(nrow(proteins_df)),
  cex = 0.7
)

dev.off()

cat("График сохранен: proteins_barplot.png\n")

write.csv(proteins_df, "proteins_lengths.csv", row.names = FALSE)
cat("Данные сохранены: proteins_lengths.csv\n")

cat(sprintf("\nМин: %d а.к. (%s)\n", 
            min(proteins_df$Length), 
            proteins_df$Accession[which.min(proteins_df$Length)]))
cat(sprintf("Макс: %d а.к. (%s)\n", 
            max(proteins_df$Length), 
            proteins_df$Accession[which.max(proteins_df$Length)]))
cat(sprintf("Средняя: %.1f а.к.\n", mean(proteins_df$Length)))
