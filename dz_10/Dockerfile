FROM r-base:4.3.2

RUN R -e "install.packages('dplyr', repos='https://cloud.r-project.org/')"

COPY anti_join_analysis.R /app/anti_join_analysis.R

WORKDIR /app

CMD ["Rscript", "anti_join_analysis.R"]

