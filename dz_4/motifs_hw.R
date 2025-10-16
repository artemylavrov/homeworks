# Домашка по R. 

motifs2 <- matrix(c(
  "a", "C", "g", "G", "T", "A", "A", "t", "t", "C", "a", "G",
  "t", "G", "G", "G", "C", "A", "A", "T", "t", "C", "C", "a",
  "A", "C", "G", "t", "t", "A", "A", "t", "t", "C", "G", "G",
  "T", "G", "C", "G", "G", "G", "A", "t", "t", "C", "C", "C",
  "t", "C", "G", "a", "A", "A", "A", "t", "t", "C", "a", "G",
  "A", "C", "G", "G", "C", "G", "A", "a", "t", "T", "C", "C",
  "T", "C", "G", "t", "G", "A", "A", "t", "t", "a", "C", "G",
  "t", "C", "G", "G", "G", "A", "A", "t", "t", "C", "a", "C",
  "A", "G", "G", "G", "T", "A", "A", "t", "t", "C", "C", "G",
  "t", "C", "G", "G", "A", "A", "A", "a", "t", "C", "a", "C"
), nrow = 10, byrow = TRUE)

motifs2 <- toupper(motifs2)
cat("Размеры матрицы:", nrow(motifs2), "x", ncol(motifs2), "\n\n")
alphabet <- c("A", "C", "G", "T")

col_counts <- function(col_vec) {
  as.integer(table(factor(col_vec, levels = alphabet)))
}

count_mat <- apply(seq_len(ncol(motifs2)), function(j) col_counts(motifs2[, j]))
rownames(count_mat) <- alphabet
colnames(count_mat) <- paste0("pos", seq_len(ncol(motifs2)))

profile_mat <- count_mat / nrow(motifs2)

scoreMotifs <- function(motifs) {
  m <- toupper(motifs)
  alphabet <- c("A", "C", "G", "T")
  counts <- apply(seq_len(ncol(m)), function(j) {
    as.integer(table(factor(m[, j], levels = alphabet)))
  })
  if (is.null(dim(counts))) counts <- matrix(counts, nrow = 4, dimnames = list(alphabet, "pos1"))
  N <- nrow(m)
  sum(N - apply(counts, 2, max))
}

getConsensus <- function(motifs) {
  m <- toupper(motifs)
  alphabet <- c("A", "C", "G", "T")
  counts <- apply(seq_len(ncol(m)), function(j) {
    as.integer(table(factor(m[, j], levels = alphabet)))
  })
  if (is.null(dim(counts))) counts <- matrix(counts, nrow = 4, dimnames = list(alphabet, "pos1"))
  rownames(counts) <- alphabet
  best <- apply(counts, 2, function(x) alphabet[which.max(x)])
  paste0(best, collapse = "")
}


motif_score <- scoreMotifs(motifs2)
consensus <- getConsensus(motifs2)

cat("COUNT-матрица:\n"); print(count_mat); cat("\n")
cat("PROFILE-матрица:\n"); print(round(profile_mat, 3)); cat("\n")
cat("Score для motifs2:", motif_score, "\n")
cat("Consensus последовательность:", consensus, "\n\n")


png("nucleotide_frequencies.png", width = 600, height = 400)
barplot(profile_mat[, 1],
        main = "Частоты нуклеотидов в 1-м столбце",
        xlab = "Нуклеотид", ylab = "Доля",
        col = "skyblue", ylim = c(0, 1))
dev.off()
cat("График сохранен в файл nucleotide_frequencies.png\n")

invisible(list(
  motifs2 = motifs2,
  count_mat = count_mat,
  profile_mat = profile_mat,
  score = motif_score,
  consensus = consensus
))
