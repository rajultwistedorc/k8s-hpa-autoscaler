NS ?= default
IMAGE ?= k8s-hpa-autoscaler:local

.PHONY: deploy scale load-test monitor

deploy:
	docker build -t $(IMAGE) ./app
	kubectl apply -f manifests/configmap.yml
	kubectl apply -f manifests/deployment.yml
	kubectl apply -f manifests/service.yml
	kubectl apply -f manifests/hpa.yml
	kubectl apply -f manifests/ingress.yml

scale:
	kubectl -n $(NS) get hpa flask-hpa-app -w

load-test:
	pip install locust
	locust -f load-test/locustfile.py --host=http://localhost:8080

monitor:
	kubectl -n $(NS) top pods -l app=flask-hpa-app
	kubectl -n $(NS) get hpa
