include ../scripts/llncs.mk

.DEFAULT_GOAL := all
.PHONY: all article sensitivity clean

all: article sensitivity

article sensitivity: verify-llncs
	TEXINPUTS=./build: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build $@.tex
	cp build/$@.pdf ../layout-lookahead$(if $(filter sensitivity,$@),-sensitivity).pdf

# Use the LLNCS class supplied with the INTELS proceedings template.
.PHONY: intels
intels:
	mkdir -p build/intels
	@if test -n "$(TEMPLATE)"; then unzip -p "$(TEMPLATE)" llncs.cls > build/intels/llncs.cls; \
	else test -f build/intels/llncs.cls || { echo "Specify TEMPLATE=ProceedingsLaTeX2epackage.zip"; exit 1; }; fi
	echo '04ec99046ad9867f6cd54ffd1ef8c47c767b327d1baec77536db0528cd492fa2  build/intels/llncs.cls' | sha256sum --check
	TEXINPUTS=./build/intels: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build/intels intels.tex
	cp build/intels/intels.pdf ../layout-lookahead-intels.pdf

clean:
	latexmk -C -outdir=build/intels intels.tex
	$(RM) build/intels/llncs.cls ../layout-lookahead-intels.pdf
	latexmk -C -outdir=build article.tex sensitivity.tex
	$(RM) build/llncs.cls build/llncs.cls.tmp ../layout-lookahead.pdf ../layout-lookahead-sensitivity.pdf
