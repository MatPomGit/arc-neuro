# Local M01 build. Requires apa7, biblatex-apa, biber and latexmk.
.PHONY: all pdf clean
all: pdf
pdf:
	latexmk -pdf -file-line-error -halt-on-error -interaction=nonstopmode main.tex
clean:
	latexmk -c main.tex
