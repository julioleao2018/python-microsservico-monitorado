# Microsserviço com FastAPI, Prometheus e Grafana

Este projeto implementa um microsserviço Python com FastAPI, instrumentado com Prometheus para coleta de métricas e Grafana para visualização. A arquitetura segue os princípios da Clean Architecture para garantir separação de responsabilidades e escalabilidade.

## Tecnologias Utilizadas

- **FastAPI**: Framework web moderno e rápido para Python.
- **Prometheus**: Sistema de monitoramento e alerta para serviços.
- **Grafana**: Plataforma de visualização de métricas.
- **Docker**: Containerização dos serviços.
- **Makefile**: Automação de build e execução.

## Estrutura de Pastas

```
app/
├── adapters/              # Camada de adaptação (ex: integração externa)
├── api/v1/                # Rotas da aplicação
├── core/                  # Configurações e middlewares
├── domain/                # Entidades de domínio
├── infrastructure/        # Conexões externas (se houver)
├── use_cases/             # Regras de negócio (casos de uso)
└── main.py                # Ponto de entrada FastAPI
monitoring/
└── prometheus.yml         # Configuração do Prometheus
k8s/                       # (opcional) Manifests para Kubernetes
```

## Como Executar com Docker Compose

```bash
make rebuild  # ou docker-compose up --build
```

Após isso, os seguintes serviços estarão disponíveis:

- FastAPI: http://localhost:8000/docs
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (usuário/senha padrão: admin/admin)

## 🛠 Exemplo de Endpoint

- `GET /v1/processar`: Endpoint de teste que retorna status de sucesso.

## Métricas Disponíveis

Expostas automaticamente via `/metrics` usando `prometheus_fastapi_instrumentator`. Exemplos:

- `http_requests_total`
- `process_resident_memory_bytes`
- `process_cpu_seconds_total`

## Observações

- Arquitetura implementada seguindo Clean Architecture.
- Métricas disponíveis localmente sem necessidade de API Keys externas.
- Grafana configurado para leitura do Prometheus (adicionar via painel “Data Sources”).

---

Desenvolvido para fins acadêmicos e monitoramento local.