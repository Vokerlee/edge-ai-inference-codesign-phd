include ../scripts/llncs.mk

.DEFAULT_GOAL := all
.PHONY: all clean

all: verify-llncs
	TEXINPUTS=./build: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build article.tex
	cp build/article.pdf ../layout-lookahead.pdf

clean:
	latexmk -C -outdir=build article.tex
	$(RM) build/llncs.cls build/llncs.cls.tmp ../layout-lookahead.pdf
