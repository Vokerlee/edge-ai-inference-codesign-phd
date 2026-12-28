CLASS_SHA256 := e9894c92191fcd195eef3120a36d2f75b52030eadcbdc3ce1463179746526e6a
CLASS_URL := https://mirrors.ibiblio.org/CTAN/macros/latex/contrib/llncs/llncs.cls

.PHONY: all clean

all: build/llncs.cls
	TEXINPUTS=./build: latexmk -pdf -pdflatex='pdflatex %O %S' -no-shell-escape \
		-interaction=nonstopmode -halt-on-error -file-line-error -outdir=build article.tex
	cp build/article.pdf ../layout-lookahead.pdf

build/llncs.cls:
	mkdir -p build
	curl -fsSL --retry 3 $(CLASS_URL) -o $@.tmp
	echo '$(CLASS_SHA256)  $@.tmp' | sha256sum --check
	mv $@.tmp $@

clean:
	latexmk -C -outdir=build article.tex
	$(RM) build/llncs.cls build/llncs.cls.tmp ../layout-lookahead.pdf
