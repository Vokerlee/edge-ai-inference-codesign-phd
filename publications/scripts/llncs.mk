CLASS_SHA256 := e9894c92191fcd195eef3120a36d2f75b52030eadcbdc3ce1463179746526e6a
CLASS_URL := https://mirrors.ibiblio.org/CTAN/macros/latex/contrib/llncs/llncs.cls

build/llncs.cls:
	mkdir -p build
	curl -fsSL --retry 3 $(CLASS_URL) -o $@.tmp
	echo '$(CLASS_SHA256)  $@.tmp' | sha256sum --check
	mv $@.tmp $@

.PHONY: verify-llncs
verify-llncs: build/llncs.cls
	echo '$(CLASS_SHA256)  $<' | sha256sum --check
