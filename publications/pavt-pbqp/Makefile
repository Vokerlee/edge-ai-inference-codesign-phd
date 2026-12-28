include ../scripts/llncs.mk

.DEFAULT_GOAL := all
.PHONY: all clean article evidence ccis

all: article evidence ccis

ccis: verify-llncs

article evidence ccis:
	TEXINPUTS=./build: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build $@.tex
	cp build/$@.pdf ../pavt-pbqp$(if $(filter article,$@),,-$@).pdf

clean:
	latexmk -C -outdir=build article.tex evidence.tex ccis.tex
	$(RM) build/llncs.cls build/llncs.cls.tmp
	$(RM) ../pavt-pbqp.pdf ../pavt-pbqp-evidence.pdf ../pavt-pbqp-ccis.pdf
