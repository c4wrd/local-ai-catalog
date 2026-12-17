.PHONY: setup collect generate build serve validate archive
setup:
	npm ci
	curl -fsSL https://github.com/gohugoio/hugo/releases/download/v0.145.0/hugo_0.145.0_linux-amd64.tar.gz -o .npm/hugo.tar.gz
	echo '5be7b7d5026d01515685a8aad1ca015133c0569688819f139ae9fb21e33fd9aa  .npm/hugo.tar.gz' | sha256sum -c -
	tar xzf .npm/hugo.tar.gz hugo
collect:
	python3 scripts/collect.py
generate:
	python3 scripts/build.py
build: generate
	./hugo --cleanDestinationDir
	node_modules/.bin/pagefind --site public
serve: build
	python3 -m http.server 8000 --bind 127.0.0.1 -d public
validate: build
	python3 scripts/check.py
	python3 scripts/test_offline.py
archive: validate
	mkdir -p dist
	cd public && zip -qr -FS ../dist/atlas.zip .
	zip -qr -FS dist/source.zip data review content layouts static examples/*.py examples/requirements.txt examples/probes.json examples/cases/*.py examples/runs/*.json scripts snapshots .github .npmrc .gitignore hugo.toml Makefile package*.json README.md -x 'content/models/*' 'content/tasks/*' 'static/files/*' '*__pycache__*'
	cd dist && sha256sum *.zip > SHA256SUMS
