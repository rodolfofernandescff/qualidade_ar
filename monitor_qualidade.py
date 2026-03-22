"""
╔════════════════════════════════════════════════════════════════════════════╗
║         MONITOR DE QUALIDADE DO AR E ALERTAS DE SAÚDE                     ║
║            Consumindo a API de Poluição do OpenWeatherMap                 ║
╚════════════════════════════════════════════════════════════════════════════╝

Este script é um exemplo educacional que demonstra como:
  1. ✓ Carregar variáveis de ambiente de um arquivo .env
  2. ✓ Fazer requisições HTTP para uma API externa
  3. ✓ Tratar erros comuns (indisponibilidade, dados inválidos)
  4. ✓ Fazer parsing (análise) de respostas JSON
  5. ✓ Aplicar lógica de negócio (classificação de AQI)
  6. ✓ Apresentar dados de forma legível ao usuário

Requisitos: pip install requests python-dotenv
"""

# ═════════════════════════════════════════════════════════════════════════════
# ETAPA 1: IMPORTAÇÕES
# ═════════════════════════════════════════════════════════════════════════════
# Importamos as bibliotecas necessárias:
# - 'os': para interagir com o sistema operacional
# - 'sys': para operações relacionadas ao programa
# - 'requests': para fazer requisições HTTP à API
# - 'load_dotenv' e 'dotenv_values': para carregar variáveis de .env

import os
import sys
from typing import Dict, Optional, Tuple

# Importação da biblioteca requests (usada para requisições HTTP)
try:
    import requests
except ImportError:
    print("❌ Erro: A biblioteca 'requests' não está instalada.")
    print("   Execute: pip install requests")
    sys.exit(1)

# Importação da biblioteca python-dotenv
try:
    from dotenv import load_dotenv
except ImportError:
    print("❌ Erro: A biblioteca 'python-dotenv' não está instalada.")
    print("   Execute: pip install python-dotenv")
    sys.exit(1)


# ═════════════════════════════════════════════════════════════════════════════
# ETAPA 2: CARREGAMENTO DE VARIÁVEIS DE AMBIENTE
# ═════════════════════════════════════════════════════════════════════════════
# A função load_dotenv() busca por um arquivo chamado '.env' no diretório
# atual e carrega todas as variáveis definidas nele para o ambiente do Python.
# Isso é uma prática segura para não expor chaves de API no código-fonte.

# Determina o caminho para o arquivo .env (no mesmo diretório do script)
env_path = os.path.join(os.path.dirname(__file__), '.env')

# Carrega as variáveis do arquivo .env
load_dotenv(env_path)

# Obtém a chave de API a partir das variáveis de ambiente
API_KEY = os.getenv('OPENWEATHER_API_KEY')

# Verifica se a chave foi carregada. Se não, o script não pode continuar.
if not API_KEY:
    print("❌ ERRO CRÍTICO: Chave de API não encontrada!")
    print("\n📋 Para configurar:")
    print("   1. Copie o arquivo '.env.example' para '.env'")
    print("   2. Dentro de '.env', adicione sua chave de API:")
    print("      OPENWEATHER_API_KEY=sua_chave_aqui")
    print("\n🔑 Obtenha sua chave de API em:")
    print("   https://openweathermap.org/api/air-pollution")
    sys.exit(1)


# ═════════════════════════════════════════════════════════════════════════════
# ETAPA 3: CONSTANTS E CONFIGURAÇÕES
# ═════════════════════════════════════════════════════════════════════════════

# URL base da API de Poluição do OpenWeatherMap
# Esta API retorna informações sobre qualidade do ar, AQI e poluentes
API_BASE_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

# Timeout padrão para requisições (em segundos)
# Se a API não responder em 5 segundos, consideramos como erro
REQUEST_TIMEOUT = 5

# Dicionário que mapeia valores de AQI para categorias legíveis
# AQI varia de 1 a 5, sendo 1 a melhor qualidade e 5 a pior
AQI_CATEGORIES = {
    1: {
        "categoria": "Excelente ✨",
        "descricao": "A qualidade do ar é satisfatória",
        "cor": "🟢",
    },
    2: {
        "categoria": "Bom 👍",
        "descricao": "A qualidade do ar é aceitável",
        "cor": "🟡",
    },
    3: {
        "categoria": "Moderado ⚠️",
        "descricao": "Alguns grupos podem sentir efeitos à saúde",
        "cor": "🟠",
    },
    4: {
        "categoria": "Ruim ❌",
        "descricao": "Risco à saúde, especialmente para grupos sensíveis",
        "cor": "🔴",
    },
    5: {
        "categoria": "Muito Ruim 🚨",
        "descricao": "Recomenda-se evitar atividades ao ar livre",
        "cor": "🟣",
    },
}

# Recomendações de saúde baseadas no AQI
HEALTH_RECOMMENDATIONS = {
    1: "✅ Qualidade ideal! Ideal para atividades ao ar livre, exercício físico e recreação.",
    2: "👍 Boa qualidade. Atividades ao ar livre ainda são saudáveis para a maioria.",
    3: "⚠️ Qualidade moderada. Pessoas com problemas respiratórios devem limitar atividades intensas ao ar livre.",
    4: "❌ Qualidade ruim. Recomenda-se evitar atividades físicas ao ar livre. Pessoas sensíveis devem permanecer em casa.",
    5: "🚨 Qualidade muito ruim! Toda população deve evitar atividades ao ar livre. Use máscara se necessário sair.",
}

# Poluentes principais monitorados (em siglas)
POLLUTANTS_NAMES = {
    "PM2.5": "Partículas Finas (PM2.5)",
    "PM10": "Partículas Grossas (PM10)",
    "NO2": "Dióxido de Nitrogênio (NO2)",
    "SO2": "Dióxido de Enxofre (SO2)",
    "O3": "Ozônio (O3)",
    "CO": "Monóxido de Carbono (CO)",
}


# ═════════════════════════════════════════════════════════════════════════════
# ETAPA 4: FUNÇÕES AUXILIARES
# ═════════════════════════════════════════════════════════════════════════════

def obter_coordenadas_cidade(nome_cidade: str) -> Optional[Tuple[float, float]]:
    """
    Obtém as coordenadas (latitude, longitude) de uma cidade usando a API
    de Geocodificação do OpenWeatherMap.
    
    Parâmetros:
        nome_cidade (str): Nome da cidade a buscar
    
    Retorna:
        Tuple[float, float]: Tupla com (latitude, longitude) ou None se não encontrado
    
    Como funciona:
        1. Montamos uma URL com o nome da cidade
        2. Fazemos uma requisição GET
        3. Se sucesso, extraímos o primeiro resultado
        4. Retornamos latitude e longitude
    """
    try:
        # URL da API de geocodificação (retorna coordenadas a partir do nome)
        geocode_url = "https://api.openweathermap.org/geo/1.0/direct"
        
        # Parâmetros da requisição
        params = {
            "q": nome_cidade,      # Nome da cidade
            "limit": 1,            # Retorna apenas 1 resultado
            "appid": API_KEY,      # Chave de autenticação
        }
        
        # Fazemos a requisição GET (sem parâmetros na URL, mas como params)
        resposta = requests.get(geocode_url, params=params, timeout=REQUEST_TIMEOUT)
        
        # Verificamos se a resposta foi bem-sucedida (código 200)
        resposta.raise_for_status()
        
        # Analisamos a resposta JSON
        dados = resposta.json()
        
        # Se não encontrou nada, retorna None
        if not dados:
            return None
        
        # Extrai latitude e longitude do primeiro resultado
        latitude = dados[0]["lat"]
        longitude = dados[0]["lon"]
        
        return (latitude, longitude)
    
    except requests.exceptions.Timeout:
        print("❌ Erro: A requisição de geocodificação expirou (timeout).")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API de geocodificação.")
        return None
    except (KeyError, IndexError):
        print(f"❌ Erro: Não foi possível encontrar a cidade '{nome_cidade}'.")
        return None
    except Exception as e:
        print(f"❌ Erro inesperado na geocodificação: {e}")
        return None


def obter_dados_qualidade_ar(latitude: float, longitude: float) -> Optional[Dict]:
    """
    Faz uma requisição à API de Poluição do OpenWeatherMap e retorna os dados.
    
    Parâmetros:
        latitude (float): Latitude da localização
        longitude (float): Longitude da localização
    
    Retorna:
        Dict: Dicionário com dados de qualidade do ar, ou None em caso de erro
    
    Como funciona:
        1. Construímos a URL com latitude, longitude e chave de API
        2. Fazemos uma requisição GET
        3. Verificamos se foi bem-sucedida
        4. Fazemos o parsing do JSON
        5. Retornamos os dados
    """
    try:
        # Parâmetros que enviaremos à API
        # A API espera: latitude, longitude, e chave de autenticação
        parametros = {
            "lat": latitude,              # Latitude
            "lon": longitude,             # Longitude
            "appid": API_KEY,             # Chave de autenticação
        }
        
        # Fazemos uma requisição GET à API
        # requests.get() faz uma requisição HTTP GET e retorna a resposta
        resposta = requests.get(
            API_BASE_URL,
            params=parametros,
            timeout=REQUEST_TIMEOUT
        )
        
        # raise_for_status() lança uma exceção se o código HTTP indicar erro
        # (por exemplo, 404 Not Found, 500 Server Error, etc.)
        resposta.raise_for_status()
        
        # Converte a resposta JSON em um dicionário Python
        dados = resposta.json()
        
        # Retorna os dados
        return dados
    
    except requests.exceptions.Timeout:
        # Exceção levantada quando a requisição demora mais que REQUEST_TIMEOUT
        print("❌ Erro: A API não respondeu a tempo (timeout).")
        print("   A API do OpenWeatherMap pode estar momentaneamente instável.")
        return None
    
    except requests.exceptions.ConnectionError:
        # Exceção levantada quando não consegue conectar à API
        print("❌ Erro: Não foi possível conectar à API.")
        print("   Verifique sua conexão de internet.")
        return None
    
    except requests.exceptions.HTTPError as e:
        # Exceção levantada para erros HTTP (4xx, 5xx)
        if resposta.status_code == 401:
            print("❌ Erro: Chave de API inválida ou expirada!")
        elif resposta.status_code == 429:
            print("❌ Erro: Limite de requisições atingido. Tente novamente mais tarde.")
        elif resposta.status_code == 400:
            print("❌ Erro: Requisição inválida. Verifique as coordenadas.")
        else:
            print(f"❌ Erro HTTP {resposta.status_code}: {e}")
        return None
    
    except ValueError:
        # Exceção levantada se o JSON for inválido
        print("❌ Erro: A resposta da API não é um JSON válido.")
        return None


def exibir_qualidade_ar(dados: Dict, nome_cidade: str, latitude: float, longitude: float) -> None:
    """
    Processa e exibe os dados de qualidade do ar de forma formatada e educacional.
    
    Parâmetros:
        dados (Dict): Dicionário com dados da API
        nome_cidade (str): Nome da cidade
        latitude (float): Latitude
        longitude (float): Longitude
    
    Como funciona:
        1. Extrai o AQI do dicionário
        2. Busca a categoria correspondente
        3. Exibe informações formatadas
        4. Exibe recomendações de saúde
        5. Exibe os poluentes individuais
    """
    
    # Verificamos se o dicionário contém a chave esperada
    if "list" not in dados or not dados["list"]:
        print("❌ Erro: Resposta da API sem dados de qualidade do ar.")
        return
    
    # Extraímos o primeiro (e único) elemento de "list"
    # A API retorna os dados em um array, mesmo com uma única localização
    dados_localizacao = dados["list"][0]
    
    # Extraem o AQI (Air Quality Index) da resposta
    # AQI varia de 1 a 5, sendo 1 a melhor qualidade
    aqi = dados_localizacao.get("main", {}).get("aqi", 0)
    
    # Valida o AQI (deve estar entre 1 e 5)
    if aqi < 1 or aqi > 5:
        print("❌ Erro: AQI fora do intervalo esperado (1-5).")
        return
    
    # Obtém as informações da categoria
    categoria_info = AQI_CATEGORIES[aqi]
    recomendacao = HEALTH_RECOMMENDATIONS[aqi]
    poluentes = dados_localizacao.get("components", {})
    
    # Exibe um cabeçalho bonito
    print("\n" + "="*80)
    print(f"📍 RESULTADO PARA: {nome_cidade}")
    print(f"📍 Coordenadas: Latitude {latitude:.4f}, Longitude {longitude:.4f}")
    print("="*80)
    
    # Exibe o AQI com a categoria
    print(f"\n{categoria_info['cor']} AQI (Índice de Qualidade do Ar): {aqi}")
    print(f"   Categoria: {categoria_info['categoria']}")
    print(f"   Descrição: {categoria_info['descricao']}")
    
    # Exibe recomendação de saúde
    print(f"\n💊 RECOMENDAÇÃO DE SAÚDE:")
    print(f"   {recomendacao}")
    
    # Exibe os poluentes individuais se disponíveis
    if poluentes:
        print(f"\n📊 CONCENTRAÇÃO DE POLUENTES:")
        print(f"   (valores em µg/m³)")
        
        # Dicionário para mapear nomes curtos a nomes descritivos
        poluentes_exibicao = {
            "pm2_5": ("PM2.5", "Partículas Finas"),
            "pm10": ("PM10", "Partículas Grossas"),
            "no2": ("NO2", "Dióxido de Nitrogênio"),
            "so2": ("SO2", "Dióxido de Enxofre"),
            "o3": ("O3", "Ozônio"),
            "co": ("CO", "Monóxido de Carbono"),
        }
        
        # Itera sobre os poluentes e exibe seus valores
        for chave_api, (sigla, nome_descritivo) in poluentes_exibicao.items():
            if chave_api in poluentes:
                valor = poluentes[chave_api]
                print(f"   • {sigla:6s} ({nome_descritivo:25s}): {valor:8.2f} µg/m³")
    
    print("\n" + "="*80 + "\n")


def menu_principal() -> None:
    """
    Função principal que controla o fluxo do programa.
    
    Fluxo:
        1. Exibe boas-vindas
        2. Pede ao usuário para inserir uma cidade
        3. Obtém as coordenadas da cidade
        4. Faz requisição à API de qualidade do ar
        5. Exibe os dados de forma formatada
    """
    
    print("\n" + "╔" + "="*78 + "╗")
    print("║" + " "*78 + "║")
    print("║" + "  🌍 BEM-VINDO AO MONITOR DE QUALIDADE DO AR E ALERTAS DE SAÚDE  ".center(78) + "║")
    print("║" + "  Um exemplo completo de consumo de API em Python  ".center(78) + "║")
    print("║" + " "*78 + "║")
    print("╚" + "="*78 + "╝\n")
    
    # Pede ao usuário para inserir uma cidade
    nome_cidade = input("Digite o nome da cidade (ex: São Paulo, Rio de Janeiro): ").strip()
    
    # Valida se o usuário digitou algo
    if not nome_cidade:
        print("❌ Por favor, digite um nome de cidade válido.")
        return
    
    print(f"\n⏳ Buscando dados para '{nome_cidade}'...")
    
    # ETAPA A: Obtém coordenadas da cidade
    print("   ↳ Obtendo coordenadas geográficas...")
    coordenadas = obter_coordenadas_cidade(nome_cidade)
    
    if not coordenadas:
        print("❌ Não foi possível encontrar as coordenadas da cidade.")
        return
    
    latitude, longitude = coordenadas
    print(f"   ✓ Coordenadas encontradas: ({latitude:.4f}, {longitude:.4f})")
    
    # ETAPA B: Obtém dados de qualidade do ar
    print("   ↳ Consultando API de qualidade do ar...")
    dados = obter_dados_qualidade_ar(latitude, longitude)
    
    if not dados:
        print("❌ Não foi possível obter dados de qualidade do ar.")
        return
    
    print("   ✓ Dados recebidos com sucesso!")
    
    # ETAPA C: Exibe os dados
    exibir_qualidade_ar(dados, nome_cidade, latitude, longitude)


# ═════════════════════════════════════════════════════════════════════════════
# ETAPA 5: PONTO DE ENTRADA DO SCRIPT
# ═════════════════════════════════════════════════════════════════════════════
# Este bloco é executado apenas quando o script é rodado diretamente
# (não quando é importado como módulo em outro script)

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        # Captura Ctrl+C (interrupção do usuário) de forma graciosa
        print("\n\n⏹️  Programa interrompido pelo usuário. Até logo!")
        sys.exit(0)
    except Exception as e:
        # Captura qualquer erro não tratado
        print(f"\n❌ Erro não tratado: {e}")
        sys.exit(1)
