#!/usr/bin/env Rscript

# Задание 13: Сделайте запрос к Proteins API, чтобы получить данные о белке 
# в формате FASTA. Сохраните результат в файл с расширением .fasta

library(httr)

get_protein_fasta <- function(accession) {
  url <- paste0("https://www.ebi.ac.uk/proteins/api/proteins/", accession)
  
  response <- GET(url, accept("text/x-fasta"))
  
  if (status_code(response) == 200) {
    fasta_content <- content(response, as = "text", encoding = "UTF-8")
    return(fasta_content)
  }
  
  cat(sprintf("Ошибка: HTTP %d\n", status_code(response)))
  return(NULL)
}

save_fasta <- function(accession, output_file = NULL) {
  if (is.null(output_file)) {
    output_file <- paste0(accession, ".fasta")
  }
  
  cat(sprintf("Получение данных для %s...\n", accession))
  
  fasta_content <- get_protein_fasta(accession)
  
  if (!is.null(fasta_content)) {
    writeLines(fasta_content, output_file)
    
    cat(sprintf("Сохранено: %s\n\n", output_file))
    
    lines <- strsplit(fasta_content, "\n")[[1]]
    cat("Первые строки:\n")
    cat(paste(head(lines, 10), collapse = "\n"), "\n")
    if (length(lines) > 10) {
      cat(sprintf("... еще %d строк\n", length(lines) - 10))
    }
    
    sequence_lines <- lines[-1]
    sequence <- paste(sequence_lines, collapse = "")
    length <- nchar(sequence)
    
    cat(sprintf("\nДлина: %d аминокислот\n", length))
    
    return(TRUE)
  }
  
  return(FALSE)
}

proteins <- list(
  list(accession = "P04637", name = "p53"),
  list(accession = "P05067", name = "APP"),
  list(accession = "P10636", name = "Tau")
)

for (protein in proteins) {
  cat(sprintf("%s (%s)\n", protein$accession, protein$name))
  save_fasta(protein$accession)
  cat("\n")
}

cat("Готово!\n")

cat("\nДемонстрация форматов:\n")

accession <- "P04637"

cat("1. JSON format:\n")
response_json <- GET(
  paste0("https://www.ebi.ac.uk/proteins/api/proteins/", accession),
  accept("application/json")
)
cat(sprintf("   Статус: %d\n", status_code(response_json)))
cat(sprintf("   Content-Type: %s\n\n", headers(response_json)$`content-type`))

cat("2. FASTA format:\n")
response_fasta <- GET(
  paste0("https://www.ebi.ac.uk/proteins/api/proteins/", accession),
  accept("text/x-fasta")
)
cat(sprintf("   Статус: %d\n", status_code(response_fasta)))
cat(sprintf("   Content-Type: %s\n", headers(response_fasta)$`content-type`))
