DC := $(shell docker compose version >/dev/null 2>&1 && echo "docker compose" || echo "error")
SERVICE = tg-fd
CURRENT_UID := $(shell id -u 2>/dev/null || echo 1000)
CURRENT_GID := $(shell id -g 2>/dev/null || echo 1000)
export current_uid=$(CURRENT_UID)
export current_gid=$(CURRENT_GID)

all: check build run

check:
ifeq ($(DC),error)
	@echo "❌ Ошибка: Docker Compose не установлен или не запущен!"
	@exit 1
else 
	@echo "✅ Docker обнаружен, запуск..."
endif

build:
	$(DC) build

run:
	@mkdir -p sessions
	$(DC) run --service-ports $(SERVICE)

up:
	$(DC) up --remove-orphans

start:
	$(DC) start

stop:
	$(DC) stop

down:
	$(DC) down

clean:
	$(DC) down -v
	rm -rf sessions/