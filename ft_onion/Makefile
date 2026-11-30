NAME = onion

all: build run

build:
	docker build -t $(NAME) .

run:
	docker run --rm -it --name $(NAME) $(NAME)

stop:
	docker stop $(NAME)

clean:
	-docker stop $(NAME)
	docker rmi $(NAME)

re: clean all

.PHONY: all build run stop clean re
