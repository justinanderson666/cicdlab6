install:
	python3 -m pip install -r requirements.txt

run:
	python3 app/app.py

test:
	python3 tests/run_tests.py

docker-build:
	docker build -t cicdlab6:lab6 .

docker-run:
	docker run --rm -p 8080:5000 cicdlab6:lab6
