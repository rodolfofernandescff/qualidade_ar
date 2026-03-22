# 📚 Guia de Aprendizado - Consumindo APIs em Python

Este guia complementar ajudará você a entender melhor os conceitos usados no projeto.

---

## 🎯 Conceitos Principais Explicados

### 1. O que é uma API?

**API** (Application Programming Interface) é um conjunto de "regras" que permitem que um programa converse com outro.

Pense assim:
- Você é um **cliente** (seu script Python)
- O OpenWeatherMap é um **servidor** (computador com dados)
- A **API** é o "cardápio" que diz como pedir os dados

### 2. HTTP GET vs POST

**GET**: Pedir dados (buscar informação)
```python
requests.get(url, params={"cidade": "São Paulo"})
```

**POST**: Enviar dados (criar informação)
```python
requests.post(url, data={"nome": "João", "email": "joao@email.com"})
```

Neste projeto, usamos **GET** porque apenas pedimos datos, não criamos nada.

### 3. O que é JSON?

**JSON** é um formato de dados legível que combina:
- Chaves e valores (como um dicionário Python)
- Arrays/listas
- Strings, números, booleanos

Exemplo:
```json
{
  "cidade": "São Paulo",
  "aqi": 3,
  "poluentes": [
    {"tipo": "PM2.5", "valor": 35.2},
    {"tipo": "PM10", "valor": 45.8}
  ]
}
```

Em Python, convertemos com: `dados = resposta.json()`

### 4. Variáveis de Ambiente

**Variáveis de ambiente** são valores armazenados fora do código, geralmente em um arquivo `.env`.

**Por quê?**
- ✅ Segurança - Chaves de API não ficam públicas no GitHub
- ✅ Flexibilidade - Mudar valores sem editar código
- ✅ Produção - Diferentes valores para produção vs desenvolvimento

**Como usar:**
```python
# .env
OPENWEATHER_API_KEY=abc123def456

# Seu código Python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENWEATHER_API_KEY')
```

### 5. Tratamento de Exceções

Quando algo dá errado em uma requisição HTTP, Python lança uma **exceção** (erro).

```python
try:
    resposta = requests.get(url, timeout=5)
    resposta.raise_for_status()  # Lança erro se status HTTP for 4xx ou 5xx
except requests.exceptions.Timeout:
    print("A API demorou muito!")
except requests.exceptions.ConnectionError:
    print("Sem internet!")
except requests.exceptions.HTTPError:
    print("Erro no servidor da API!")
```

---

## 🔍 Dissecando uma Requisição HTTP

```python
# Construindo a URL e parâmetros
url = "https://api.openweathermap.org/data/2.5/air_pollution"
params = {
    "lat": -23.5505,     # Latitude de São Paulo
    "lon": -46.6333,     # Longitude de São Paulo
    "appid": API_KEY,    # Sua chave de autenticação
}

# Fazendo a requisição
resposta = requests.get(url, params=params, timeout=5)

# A URL resultante seria:
# https://api.openweathermap.org/data/2.5/air_pollution?lat=-23.5505&lon=-46.6333&appid=...
```

**O que acontece:**
1. Python envia uma requisição HTTP GET para aquela URL
2. O servidor do OpenWeatherMap processa seu pedido
3. O servidor responde com dados em JSON
4. Python recebe e converte para dicionário

---

## ⚙️ Respondendo a Diferentes Erros

### Erro: `ModuleNotFoundError: No module named 'requests'`
**Solução:**
```bash
pip install requests
```

### Erro: `KeyError: 'OPENWEATHER_API_KEY'`
**Motivo**: Arquivo `.env` não existe ou não tem a chave
**Solução**:
```bash
cp .env.example .env
# Edite .env e adicione sua chave
```

### Erro: `requests.exceptions.Timeout`
**Motivo**: API demorou mais de 5 segundos
**Solução**: Aumentar timeout ou tentar novamente
```python
resposta = requests.get(url, timeout=10)  # 10 segundos
```

### Erro: `HTTPError 401 Unauthorized`
**Motivo**: Chave de API inválida ou expirada
**Solução**: Verificar chave no `.env`

### Erro: `HTTPError 429 Too Many Requests`
**Motivo**: Ultrapassou limite de requisições
**Solução**: Esperar alguns minutos ou usar plano pago

---

## 💡 Boas Práticas Aprendidas

### ✅ Sempre use variáveis de ambiente para dados sensíveis
```python
# ❌ NUNCA faça isso:
API_KEY = "abc123def456"  # Vai vazar no GitHub!

# ✅ SEMPRE faça assim:
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv('OPENWEATHER_API_KEY')
```

### ✅ Sempre trate exceções de requisições HTTP
```python
try:
    resposta = requests.get(url)
except requests.exceptions.RequestException as e:
    print(f"Erro: {e}")
```

### ✅ Use type hints para documentar código
```python
def obter_dados(latitude: float, longitude: float) -> dict:
    """Retorna um dicionário com dados"""
    pass
```

### ✅ Adicione docstrings às funções
```python
def minha_funcao(param1: str) -> int:
    """
    Descrição do que a função faz.
    
    Parâmetros:
        param1: Descrição do param
    
    Retorna:
        int: O que a função retorna
    """
    pass
```

### ✅ Use constantes para valores que não mudam
```python
# ✅ Bom
API_BASE_URL = "https://api.openweathermap.org/data/2.5/air_pollution"
REQUEST_TIMEOUT = 5

# ❌ Evitar
resposta = requests.get("https://api.openweathermap.org/data/2.5/air_pollution", timeout=5)
```

---

## 🧪 Testando Seu Conhecimento

Depois de entender o projeto, tente responder:

1. **Como você mudaria a cidade sem reeditar o código?**
   - Resposta: Pedindo entrada do usuário com `input()`

2. **E se quisesse salvar os dados em um arquivo?**
   - Resposta: Usar `json.dump()` para gravar em JSON ou CSV

3. **Como você alertaria o usuário se o AQI fosse muito ruim?**
   - Resposta: Adicionar lógica condicional ou enviar e-mail

4. **Como você testaria o código sem gastar quota da API?**
   - Resposta: Mockar a resposta com `unittest.mock` ou `pytest-mock`

---

## 📖 Recursos Adicionais

### Documentação Oficial
- [Requests Documentation](https://requests.readthedocs.io/)
- [Python-dotenv Documentation](https://python-dotenv.readthedocs.io/)
- [OpenWeatherMap API Docs](https://openweathermap.org/api)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

### Tutoriais Recomendados
- RealPython: [Python Requests Library](https://realpython.com/python-requests/)
- RealPython: [How to Make HTTP Requests](https://realpython.com/api-integration-in-python/)
- YouTube: Pesquise "Python API tutorial"

### Autres APIs Similares Para Aprender
- [OpenWeatherMap - Múltiplas APIs](https://openweathermap.org/api)
- [OpenStreetMap - Dados de localização](https://wiki.openstreetmap.org/wiki/API)
- [GitHub API - Dados de repositórios](https://docs.github.com/en/rest)
- [JSONPlaceholder - API fake para testes](https://jsonplaceholder.typicode.com/)

---

## 🎓 Próximas Competências Para Desenvolver

1. **Async/Await** - Fazer múltiplas requisições simultaneamente
2. **Banco de Dados** - Armazenar histórico de dados
3. **Tests** - Escrever testes com `pytest` ou `unittest`
4. **Web Framework** - Criar API própria com Flask ou FastAPI
5. **Deploy** - Hospedar seu código em nuvem

---

**Bom aprendizado! 🚀**
