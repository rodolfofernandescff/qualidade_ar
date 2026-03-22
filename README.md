# 🌍 Monitor de Qualidade do Ar e Alertas de Saúde

## 📋 Sobre o Projeto

Este projeto foi desenvolvido como parte do meu portfólio para demonstrar habilidades em **Python** e no **consumo de APIs públicas**.

O "Monitor de Qualidade do Ar" utiliza a **API de Poluição do Ar do OpenWeatherMap** para obter dados em tempo real sobre os níveis de poluição de uma localidade específica. O objetivo é não apenas apresentar os números, mas também categorizar a qualidade do ar e fornecer recomendações simples de saúde baseadas nos dados, auxiliando a comunidade a tomar decisões mais informadas sobre atividades ao ar livre.

**Principais Aprendizados:**
* Consumo de APIs RESTful usando a biblioteca `requests`.
* Manipulação de dados JSON.
* Tratamento de exceções e erros de rede.
* Gerenciamento seguro de chaves de API com variáveis de ambiente (`python-dotenv`).

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
* Python 3.7 ou superior instalado.
* Uma chave de API gratuita do [OpenWeatherMap](https://openweathermap.org/api/air-pollution).

### Instalação Rápida

1.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure a chave de API:**
    * Acesse https://openweathermap.org/api/air-pollution e crie uma conta (gratuita).
    * Copie o arquivo `.env.example` para `.env`:
      ```bash
      cp .env.example .env          # macOS/Linux
      copy .env.example .env        # Windows
      ```
    * Abra o arquivo `.env` e adicione sua chave:
      ```
      OPENWEATHER_API_KEY=sua_chave_api_aqui
      ```

3.  **Execute o script:**
    ```bash
    python air_quality_monitor.py
    ```

4.  **Digite o nome da cidade:**
    * Quando solicitado, digite o nome de uma cidade (ex: São Paulo, New York, Tokyo)
    * O script buscará as coordenadas e exibirá os dados de qualidade do ar

---

## 🛠️ Tecnologias Utilizadas

* [Python](https://www.python.org/)
* [Library: requests](https://requests.readthedocs.io/) - Para fazer requisições HTTP.
* [Library: python-dotenv](https://github.com/theskumar/python-dotenv) - Para gerenciar chaves de API com segurança.
* [API: OpenWeatherMap Air Pollution](https://openweathermap.org/api/air-pollution)

---

## 📚 O Que Você Aprenderá

Este projeto é **altamente comentado** e educacional. Cada etapa está bem documentada para que você entenda como:

### 1️⃣ **Importações e Dependências**
- Como importar bibliotecas externas
- Tratamento de erros quando uma biblioteca não está instalada
- Use de type hints para melhor documentação do código

### 2️⃣ **Variáveis de Ambiente**
- Carregar variáveis de arquivo `.env` com segurança
- Por que **nunca** colocar chaves de API no código-fonte
- Validação de variáveis obrigatórias

### 3️⃣ **Requisições HTTP com `requests`**
- Construção de URLs com parâmetros
- Método `GET` para obter dados
- Diferença entre `params` e dados no corpo da requisição
- Timeout e tratamento de conexão

### 4️⃣ **Tratamento de Erros de API**
- `Timeout` - API demorou demais
- `ConnectionError` - Sem internet
- `HTTPError` - Erros do servidor (401, 429, 500, etc.)
- `ValueError` - JSON inválido

### 5️⃣ **Parsing de JSON**
- Conversão de resposta JSON para dicionário Python
- Acesso seguro a valores aninhados
- Validação de dados recebidos

### 6️⃣ **Lógica de Negócio**
- Mapeamento de valores numéricos para categorias
- Dicionários para consultas rápidas
- Formatação e apresentação de dados

### 7️⃣ **Estrutura e Boas Práticas**
- Funções bem definidas com responsabilidade única
- Docstrings completas explicando cada função
- Fluxo claro e testável
- Tratamento de exceções no programa principal

---

## 🗺️ Próximos Passos (Ideias de Evolução)

Depois de entender o código atual, você pode expandir o projeto:

* [ ] **Interface Web** - Criar uma interface com [Streamlit](https://streamlit.io/) ou [Flask](https://flask.palletsprojects.com/)
* [ ] **Múltiplas Cidades** - Comparar qualidade do ar entre várias cidades
* [ ] **Histórico de Dados** - Armazenar dados em banco de dados (SQLite, PostgreSQL) e criar gráficos
* [ ] **Alertas Automáticos** - Enviar e-mail ou notificação quando AQI ficar ruim
* [ ] **Testes Automatizados** - Adicionar testes com `pytest`
* [ ] **Logging** - Registrar erros e requisições em arquivo de log
* [ ] **Deploy** - Colocar em produção (Heroku, Railway, AWS)

---

## 📖 Estrutura de Arquivos

```
qualidade_ar/
├── .env.example          # Exemplo de variáveis de ambiente
├── .env                  # Seu arquivo local com chave de API (não commitar!)
├── .gitignore            # Arquivos a ignorar no Git
├── requirements.txt      # Dependências do projeto
├── README.md             # Este arquivo
└── air_quality_monitor.py  # Script principal (MUITO comentado!)
```

---

## ⚠️ Notas Importantes

1. **Nunca commite o arquivo `.env`** - Ele contém sua chave de API privada!
   - O arquivo `.gitignore` já está configurado para ignorá-lo automaticamente

2. **Obtenha sua chave gratuitamente** em https://openweathermap.org/api/air-pollution
   - A chave tem limite de requisições, mas é mais que suficiente para prototipagem

3. **O código está altamente comentado** para fins educacionais
   - Em produção, você removeria muitos comentários
   - Mantenha comentários que explicam o "por que", não o "como"