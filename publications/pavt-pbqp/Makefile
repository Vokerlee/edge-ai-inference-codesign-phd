.PHONY: all clean

all: article evidence

.PHONY: article evidence
article evidence:
	latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build $@.tex
	cp build/$@.pdf ../pavt-pbqp$(if $(filter evidence,$@),-evidence).pdf

clean:
	latexmk -C -outdir=build article.tex evidence.tex
	$(RM) ../pavt-pbqp.pdf ../pavt-pbqp-evidence.pdf
