NAME = stockholm

all: build run

build:
	docker build -t $(NAME) .

run:
	docker run --rm -it --network none --name $(NAME) $(NAME)

test-files:
	docker exec $(NAME) python -m zipfile -e \
		/app/stockholm_samples.zip /home/student/infection

stop:
	docker stop $(NAME)

clean:
	-docker stop $(NAME)
	docker rmi $(NAME)

re: clean all

.PHONY: all build run test-files stop clean re
