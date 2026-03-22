# 📋 Cheat Sheet - APIs e Python

## 📦 Instalação de Pacotes

```bash
# Instalar pacotes do requirements.txt
pip install -r requirements.txt

# Instalar pacote específico
pip install requests

# Instalar múltiplos pacotes
pip install requests python-dotenv pytest

# Listar pacotes instalados
pip list

# Congelar dependências (criar requirements.txt)
pip freeze > requirements.txt
```

## 🔑 Variáveis de Ambiente

```python
# Carregar .env
from dotenv import load_dotenv
import os

load_dotenv()

# Obter variável
API_KEY = os.getenv('OPENWEATHER_API_KEY')

# Obter com valor padrão
DEBUG = os.getenv('DEBUG', 'False')

# Verificar se existe
if not API_KEY:
    print("Variável não encontrada!")
```

## 🌐 Requisições HTTP

```python
import requests

# GET simples
resposta = requests.get('https://api.exemplo.com/dados')

# GET com parâmetros
params = {'cidade': 'São Paulo', 'país': 'BR'}
resposta = requests.get('https://api.exemplo.com/dados', params=params)
# URL resultante: https://api.exemplo.com/dados?cidade=São%20Paulo&país=BR

# POST com dados
dados = {'nome': 'João', 'email': 'joao@email.com'}
resposta = requests.post('https://api.exemplo.com/usuario', json=dados)

# Com timeout
resposta = requests.get(url, timeout=5)  # 5 segundos

# Com headers customizados
headers = {'Authorization': f'Bearer {token}', 'User-Agent': 'Python/3.9'}
resposta = requests.get(url, headers=headers)

# Verificar status
if resposta.status_code == 200:
    print("Sucesso!")
elif resposta.status_code == 404:
    print("Não encontrado!")
elif resposta.status_code == 401:
    print("Não autenticado!")
elif resposta.status_code == 500:
    print("Erro no servidor!")
```

## ✅ Verificar Resposta

```python
# Verificar se bem-sucedida (recomendado!)
resposta.raise_for_status()  # Lança exceção se erro

# Status code
print(resposta.status_code)  # 200, 404, 500, etc.

# Headers
print(resposta.headers['Content-Type'])

# Texto puro
print(resposta.text)

# JSON (convertido para dicionário)
dados = resposta.json()

# Bytes brutos
print(resposta.content)
```

## 🛡️ Tratamento de Erros

```python
import requests

try:
    resposta = requests.get(url, timeout=5)
    resposta.raise_for_status()
    dados = resposta.json()

except requests.exceptions.Timeout:
    print("Timeout: API demorou demais")
except requests.exceptions.ConnectionError:
    print("Erro de conexão: Sem internet")
except requests.exceptions.HTTPError as e:
    print(f"Erro HTTP: {e.response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Erro na requisição: {e}")
except ValueError:
    print("JSON inválido")
except KeyError as e:
    print(f"Chave não encontrada: {e}")
```

## 🔄 Manipular JSON

```python
import json

# String JSON para dicionário
texto_json = '{"nome": "João", "idade": 30}'
dicionario = json.loads(texto_json)

# Dicionário para string JSON
dicionario = {"nome": "João", "idade": 30}
texto_json = json.dumps(dicionario, indent=2)

# Salvar dicionário em arquivo JSON
with open('dados.json', 'w') as f:
    json.dump(dicionario, f, indent=2)

# Carregar dicionário de arquivo JSON
with open('dados.json', 'r') as f:
    dicionario = json.load(f)

# Acessar valores aninhados com segurança
aqi = dados.get('list', [{}])[0].get('main', {}).get('aqi')
```

## 📚 Type Hints

```python
from typing import Dict, List, Optional, Tuple

def funcao_basica(nome: str, idade: int) -> str:
    """Função simples com tipo hints"""
    return f"{nome} tem {idade} anos"

def retorna_tupla(x: int) -> Tuple[int, int]:
    """Retorna tupla"""
    return (x, x * 2)

def opcional(valor: Optional[str] = None) -> None:
    """Parâmetro opcional (pode ser None)"""
    if valor:
        print(valor)

def com_lista(cidades: List[str]) -> Dict[str, int]:
    """Recebe lista, retorna dicionário"""
    return {cidade: len(cidade) for cidade in cidades}
```

## 🧪 Testes com Pytest

```bash
# Instalar
pip install pytest pytest-mock

# Rodar testes
pytest
pytest test_air_quality.py  # Arquivo específico
pytest -v                    # Verbose
pytest -k "qualidade"        # Apenas testes com "qualidade" no nome
```

```python
# Teste simples
def test_soma():
    assert 1 + 1 == 2

# Teste com fixture
@pytest.fixture
def dados_cidade():
    return {"nome": "São Paulo", "aqi": 3}

def test_aqi(dados_cidade):
    assert dados_cidade["aqi"] > 0

# Mock de requisição
@pytest.fixture
def mock_api(monkeypatch):
    def mock_get(*args, **kwargs):
        return MagicMock(json=lambda: {"list": [{"main": {"aqi": 2}}]})
    monkeypatch.setattr("requests.get", mock_get)

def test_com_mock(mock_api):
    resultado = obter_dados_qualidade_ar(-23.5505, -46.6333)
    assert resultado is not None
```

## 📝 Logging

```python
import logging

# Configurar
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Usar
logger.debug("Mensagem de debug")
logger.info("Informação general")
logger.warning("Aviso")
logger.error("Erro")
logger.critical("Erro crítico")
```

## 📂 Arquivo/Pasta

```python
import os
import os.path

# Verificar se arquivo existe
if os.path.exists('dados.json'):
    print("Existe!")

# Criar diretório
os.makedirs('data/logs', exist_ok=True)

# Listar arquivos
arquivos = os.listdir('.')

# Caminho absoluto
caminho_abs = os.path.abspath('dados.json')

# Diretório do script atual
dir_script = os.path.dirname(__file__)

# Juntar caminhos
caminho = os.path.join(dir_script, 'data', 'arquivo.json')

# Extensão do arquivo
nome, ext = os.path.splitext('arquivo.json')
# nome = 'arquivo', ext = '.json'

# Listar com glob
import glob
json_files = glob.glob('**/*.json', recursive=True)
```

## ⏰ Data e Hora

```python
from datetime import datetime, timedelta

# Agora
agora = datetime.now()
print(agora)  # 2026-03-19 14:30:45.123456

# Formato customizado
print(agora.strftime('%d/%m/%Y %H:%M:%S'))  # 19/03/2026 14:30:45

# Adicionar tempo
amanha = agora + timedelta(days=1)
daqui_5_minutos = agora + timedelta(minutes=5)

# ISO format (para JSON)
iso_string = agora.isoformat()  # 2026-03-19T14:30:45.123456
```

## 🎯 Dicas de Debug

```python
# Imprimir tipo
print(type(variavel))

# Imprimir estrutura
import pprint
pprint.pprint(dados_complexos)

# Inspecionar variável
print(vars(objeto))

# Debugger interativo
import pdb
pdb.set_trace()  # Pausa executação aqui

# Ou use:
breakpoint()  # Python 3.7+
```

## 🚀 Estrutura Básica de um Script

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Descrição do módulo/script
"""

import os
import sys
from typing import Optional
from dotenv import load_dotenv
import requests

# Constantes
API_KEY = os.getenv('API_KEY')
BASE_URL = "https://api.exemplo.com"

def funcao_principal(parametro: str) -> Optional[dict]:
    """Descrição da função"""
    try:
        # Sua lógica aqui
        pass
    except Exception as e:
        print(f"Erro: {e}")
        return None

def menu_principal() -> None:
    """Menu interativo"""
    while True:
        print("1. Opção 1")
        print("2. Opção 2")
        print("0. Sair")
        
        opcao = input("Escolha: ").strip()
        
        if opcao == '0':
            break
        elif opcao == '1':
            funcao_principal("teste")

if __name__ == "__main__":
    load_dotenv()
    
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\nPrograma interrompido!")
        sys.exit(0)
```

## 📌 Comandos Úteis Windows/PowerShell

```powershell
# Listar arquivos
Get-ChildItem
Get-ChildItem -Recurse  # Recursivo

# Criar pasta
New-Item -ItemType Directory -Name "pasta"

# Criar arquivo
"conteúdo" | Out-File arquivo.txt

# Copiar arquivo
Copy-Item .env.example .env

# Ver conteúdo
Get-Content arquivo.txt

# Deletar
Remove-Item arquivo.txt
Remove-Item pasta -Recurse

# Mudar diretório
Set-Location C:\caminho

# Contar linhas código Python
(Get-ChildItem -Filter "*.py" | Measure-Object -Line).Lines
```

---

**Dúvidas? Releia o código comentado em `air_quality_monitor.py` ou consulte `GUIA_APRENDIZADO.md`**
