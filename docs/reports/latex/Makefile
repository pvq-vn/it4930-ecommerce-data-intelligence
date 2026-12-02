.PHONY: all clean

all:
	latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build -jobname=bao_cao_it4930_nhom12 main.tex
	cp build/bao_cao_it4930_nhom12.pdf bao_cao_it4930_nhom12.pdf

clean:
	latexmk -c -outdir=build -jobname=bao_cao_it4930_nhom12 main.tex
