.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1882 demo
grafico:
	./bin/ara1882 grafico assets/grafico.svg
serve:
	./bin/ara1882 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1882 grafico /tmp/ara1882-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1882-grafico-check.svg
	./bin/ara1882 demo > /dev/null
	./bin/ara1882 schedule exemplo/appointments.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
