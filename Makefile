# Caminho do app
APP_MODULE=app.main:app

# Build e execução local
run:
	uvicorn $(APP_MODULE) --reload --host 0.0.0.0 --port 8000

install:
	pip install -r requirements.txt

rebuild:
	docker-compose down --volumes --remove-orphans
	docker-compose build --no-cache
	docker-compose up

# Kubernetes
k8s-deploy:
	kubectl apply -f k8s/deployment.yaml
	kubectl apply -f k8s/service.yaml

k8s-delete:
	kubectl delete -f k8s/deployment.yaml
	kubectl delete -f k8s/service.yaml

# Prometheus (caso necessário em separado)
monitoring:
	docker-compose -f monitoring/prometheus.yml up
