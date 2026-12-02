all: build run

build:
	docker compose build

run:
	docker compose up -d

client:
	docker compose exec client bash

server:
	docker compose exec server bash

inquisitor:
	docker compose exec inquisitor bash

stop:
	docker compose down

clean:
	docker compose down --rmi local

re: clean all

.PHONY: all build run client server inquisitor stop clean re
