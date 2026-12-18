.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2046 demo
grafico:
	./bin/ara2046 grafico assets/grafico.svg
serve:
	./bin/ara2046 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2046 grafico /tmp/ara2046-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2046-grafico-check.svg
	./bin/ara2046 demo > /dev/null
	./bin/ara2046 evaluate exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
