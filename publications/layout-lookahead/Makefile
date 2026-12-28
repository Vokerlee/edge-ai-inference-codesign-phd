include ../scripts/llncs.mk

.DEFAULT_GOAL := all
.PHONY: all article sensitivity clean

all: article sensitivity

article sensitivity: verify-llncs
	TEXINPUTS=./build: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build $@.tex
	cp build/$@.pdf ../layout-lookahead$(if $(filter sensitivity,$@),-sensitivity).pdf

clean:
	latexmk -C -outdir=build article.tex sensitivity.tex
	$(RM) build/llncs.cls build/llncs.cls.tmp ../layout-lookahead.pdf ../layout-lookahead-sensitivity.pdf
