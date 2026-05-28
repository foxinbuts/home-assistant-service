.PHONY: install up down logs clean-docker

# Установка локального окружения для разработки
install:
	cd sensor_service && poetry install
	cd rule_service && poetry install
	cd dashboard_service && poetry install

# Запуск всей распределенной системы в Docker
up:
	docker compose up --build -d

# Остановить систему
down:
	docker compose down

# Посмотреть логи всех запущенных сервисов
logs:
	docker compose logs -f

# Полная очистка образов и неиспользуемых контейнеров
clean-docker:
	docker compose down -v
	docker system prune -f
