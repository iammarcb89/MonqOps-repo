.PHONY: dev install start stop status logs tail test clean format

dev:
	./scripts/dev_run.sh

install:
	./scripts/install_systemd.sh

start:
	sudo systemctl start webapp

stop:
	sudo systemctl stop webapp

status:
	systemctl status webapp --no-pager || true

logs:
	journalctl -u webapp -n 100 --no-pager

tail:
	journalctl -u webapp -f

test:
	python -m pyflakes app.py || true
	black --check app.py

format:
	black app.py

clean:
	find . -name '__pycache__' -type d -exec rm -rf {} +
