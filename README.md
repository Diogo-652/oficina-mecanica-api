# API REST - Sistema de Gestão de Oficina Mecânica
Desenvolvido com **Python + Django REST Framework**

## Instalação

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Criar o banco de dados
python manage.py makemigrations
python manage.py migrate

# 3. Criar superusuário (opcional, para o admin)
python manage.py createsuperuser

# 4. Rodar o servidor
python manage.py runserver
```

## Endpoints da API

### Clientes
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | /api/clientes/ | Listar todos |
| POST | /api/clientes/ | Cadastrar |
| GET | /api/clientes/{id}/ | Buscar por ID |
| PUT | /api/clientes/{id}/ | Editar |
| DELETE | /api/clientes/{id}/ | Excluir |
| GET | /api/clientes/{id}/veiculos/ | Veículos do cliente |

### Veículos
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | /api/veiculos/ | Listar todos |
| POST | /api/veiculos/ | Cadastrar |
| GET | /api/veiculos/{id}/ | Buscar por ID |
| PUT | /api/veiculos/{id}/ | Editar |
| DELETE | /api/veiculos/{id}/ | Excluir |

### Ordens de Serviço
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | /api/ordens/ | Listar todas |
| POST | /api/ordens/ | Abrir nova OS |
| GET | /api/ordens/{id}/ | Buscar por ID |
| PUT | /api/ordens/{id}/ | Editar |
| DELETE | /api/ordens/{id}/ | Excluir |
| PATCH | /api/ordens/{id}/status/ | Atualizar status |
| GET | /api/ordens/abertas/ | Listar OS abertas |

### Mecânicos
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | /api/mecanicos/ | Listar todos |
| POST | /api/mecanicos/ | Cadastrar |
| GET | /api/mecanicos/{id}/ | Buscar por ID |
| PUT | /api/mecanicos/{id}/ | Editar |
| DELETE | /api/mecanicos/{id}/ | Excluir |

## Exemplo de JSON

### Cadastrar Cliente (POST /api/clientes/)
```json
{
  "nome": "João da Silva",
  "cpf": "123.456.789-00",
  "telefone": "(11) 99999-0000",
  "email": "joao@email.com",
  "endereco": "Rua das Flores, 123"
}
```

### Abrir Ordem de Serviço (POST /api/ordens/)
```json
{
  "veiculo": 1,
  "mecanico": 1,
  "descricao": "Troca de óleo e filtro",
  "status": "aberta",
  "valor_total": "150.00"
}
```

## Camadas do Projeto
- **Diagrama**: `README.md` (seção de endpoints)
- **Models**: `clientes/models.py`, `ordens/models.py`
- **Serializers**: `clientes/serializers.py`, `ordens/serializers.py`
- **Views**: `clientes/views.py`, `ordens/views.py`
- **URLs/Rotas**: `clientes/urls.py`, `ordens/urls.py`, `oficina_api/urls.py`
