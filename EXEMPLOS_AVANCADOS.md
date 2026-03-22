"""
╔════════════════════════════════════════════════════════════════════════════╗
║  EXEMPLO DE USO AVANÇADO - Estendendo o Monitor de Qualidade do Ar       ║
╚════════════════════════════════════════════════════════════════════════════╝

Este arquivo demonstra como expandir o projeto principal com funcionalidades extras.
Estes são exemplos de código que você pode adaptar para seu projeto.

NÃO execute diretamente! Use como referência e copie o que achar útil.
"""

# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 1: Verificar Múltiplas Cidades e Comparar
# ═════════════════════════════════════════════════════════════════════════════

def comparar_qualidade_multiplas_cidades(cidades: list) -> None:
    """
    Exemplo: Busca dados de qualidade do ar para várias cidades e compara.
    
    Uso:
        cidades = ["São Paulo", "Rio de Janeiro", "Brasília"]
        comparar_qualidade_multiplas_cidades(cidades)
    
    Este é um exemplo - você precisaria importar as funções do script principal
    """
    print("Este é um exemplo de como estender o projeto!")
    print(f"Você compararia as {len(cidades)} cidades:")
    for cidade in cidades:
        print(f"  • {cidade}")


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 2: Salvar Dados em Arquivo JSON
# ═════════════════════════════════════════════════════════════════════════════

def salvar_dados_json(dados: dict, nome_arquivo: str = "dados_ar.json") -> None:
    """
    Exemplo: Salva os dados de qualidade do ar em um arquivo JSON.
    
    Código necessário:
    
    import json
    from datetime import datetime
    
    def salvar_dados_json(dados: dict, nome_arquivo: str = "dados_ar.json") -> None:
        '''Salva dados em JSON com timestamp'''
        
        # Adiciona timestamp
        dados_com_timestamp = {
            "timestamp": datetime.now().isoformat(),
            "dados": dados
        }
        
        # Salva em arquivo
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(dados_com_timestamp, arquivo, indent=2, ensure_ascii=False)
        
        print(f"✓ Dados salvos em {nome_arquivo}")
    """
    pass


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 3: Ler Histórico de Arquivo
# ═════════════════════════════════════════════════════════════════════════════

def ler_historico_qualidade_ar(nome_arquivo: str = "dados_ar.json") -> dict:
    """
    Exemplo: Lê dados previamente salvos do arquivo JSON.
    
    Código necessário:
    
    import json
    import os
    
    def ler_historico_qualidade_ar(nome_arquivo: str = "dados_ar.json") -> dict:
        '''Lê dados salvos anteriormente'''
        
        if not os.path.exists(nome_arquivo):
            print(f"❌ Arquivo {nome_arquivo} não encontrado")
            return {}
        
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        
        return dados
    """
    pass


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 4: Enviar Alerta por E-mail
# ═════════════════════════════════════════════════════════════════════════════

def enviar_alerta_email(aqi: int, email_destino: str) -> None:
    """
    Exemplo: Envia um e-mail de alerta se AQI for muito ruim.
    
    ⚠️  Requer: pip install python-dotenv
    
    Código necessário:
    
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    import os
    from dotenv import load_dotenv
    
    def enviar_alerta_email(aqi: int, email_destino: str) -> None:
        '''Envia e-mail de alerta'''
        
        # Carrega credenciais do .env
        load_dotenv()
        EMAIL_REMETENTE = os.getenv('EMAIL_REMETENTE')
        SENHA_EMAIL = os.getenv('SENHA_EMAIL')
        
        if aqi < 4:
            return  # Só alerta se AQI for ruim (4 ou 5)
        
        try:
            # Conecta ao servidor SMTP (Gmail neste exemplo)
            servidor = smtplib.SMTP_SSL('smtp.gmail.com', 465)
            servidor.login(EMAIL_REMETENTE, SENHA_EMAIL)
            
            # Cria a mensagem
            mensagem = MIMEMultipart()
            mensagem['From'] = EMAIL_REMETENTE
            mensagem['To'] = email_destino
            mensagem['Subject'] = f'⚠️ Alerta: Qualidade do Ar Ruim (AQI {aqi})'
            
            corpo = f"""
            Olá!
            
            A qualidade do ar está ruim em sua região!
            
            Índice de Qualidade do Ar (AQI): {aqi}
            
            Recomendações:
            - Evite atividades ao ar livre
            - Use máscara se sair de casa
            - Mantenha janelas fechadas
            
            Verifique mais em: https://seusite.com
            
            Atenciosamente,
            Sistema de Monitoramento de Qualidade do Ar
            """
            
            mensagem.attach(MIMEText(corpo, 'plain', 'utf-8'))
            
            # Envia e-mail
            servidor.send_message(mensagem)
            servidor.quit()
            
            print(f"✓ E-mail de alerta enviado para {email_destino}")
        
        except Exception as e:
            print(f"❌ Erro ao enviar e-mail: {e}")
    """
    pass


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 5: Criar Um Cache Para Evitar Gastar Quota
# ═════════════════════════════════════════════════════════════════════════════

def obter_dados_com_cache(latitude: float, longitude: float, 
                          tempo_cache_minutos: int = 60) -> dict:
    """
    Exemplo: Usa cache para evitar chamar API várias vezes em pouco tempo.
    
    Código necessário:
    
    import json
    import os
    from datetime import datetime, timedelta
    
    ARQUIVO_CACHE = "cache_qualidade_ar.json"
    
    def obter_dados_com_cache(latitude: float, longitude: float, 
                              tempo_cache_minutos: int = 60) -> dict:
        '''Retorna dados do cache se disponível, senão faz requisição'''
        
        # Verifica se cache existe e ainda é válido
        if os.path.exists(ARQUIVO_CACHE):
            with open(ARQUIVO_CACHE, 'r') as f:
                cache = json.load(f)
            
            # Verifica se é para a mesma localização
            if cache['lat'] == latitude and cache['lon'] == longitude:
                tempo_decorrido = datetime.now() - datetime.fromisoformat(cache['timestamp'])
                
                # Se cache ainda é válido
                if tempo_decorrido < timedelta(minutes=tempo_cache_minutos):
                    print("✓ Usando dados do cache (economia de quota!)")
                    return cache['dados']
        
        # Se não há cache válido, faz requisição (código do projeto principal)
        # dados = obter_dados_qualidade_ar(latitude, longitude)
        # ... salva em cache ...
        # return dados
    """
    pass


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 6: Interface com Menu de Opções
# ═════════════════════════════════════════════════════════════════════════════

def menu_com_opcoes() -> None:
    """
    Exemplo: Cria um menu interativo com várias opções.
    
    Código necessário:
    
    def menu_com_opcoes() -> None:
        '''Menu principal com várias funcionalidades'''
        
        while True:
            print("\\n" + "="*50)
            print("MENU DE OPÇÕES")
            print("="*50)
            print("1. Consultar qualidade do ar")
            print("2. Comparar múltiplas cidades")
            print("3. Ver histórico")
            print("4. Configurar alertas")
            print("5. Sair")
            print("="*50)
            
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                # Chama função do projeto principal
                menu_principal()
            elif opcao == '2':
                cidades = input("Digite cidades separadas por vírgula: ").split(',')
                comparar_qualidade_multiplas_cidades([c.strip() for c in cidades])
            elif opcao == '3':
                dados = ler_historico_qualidade_ar()
                print(dados)
            elif opcao == '4':
                print("Função em desenvolvimento...")
            elif opcao == '5':
                print("Até logo!")
                break
            else:
                print("Opção inválida!")
    """
    pass


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 7: Testes Unitários com pytest
# ═════════════════════════════════════════════════════════════════════════════

"""
Exemplo: Arquivo de testes (salve como 'test_air_quality.py')

⚠️  Requer: pip install pytest pytest-mock

--------- test_air_quality.py ---------

import pytest
from unittest.mock import patch, MagicMock
from air_quality_monitor import obter_coordenadas_cidade, obter_dados_qualidade_ar


def test_obter_coordenadas_cidade_sucesso():
    '''Testa se obter_coordenadas_cidade retorna coordenadas válidas'''
    
    coordenadas = obter_coordenadas_cidade("São Paulo")
    
    assert coordenadas is not None
    assert isinstance(coordenadas, tuple)
    assert len(coordenadas) == 2
    latitude, longitude = coordenadas
    assert -90 <= latitude <= 90
    assert -180 <= longitude <= 180


def test_obter_coordenadas_cidade_nao_encontrada():
    '''Testa se retorna None para cidade inexistente'''
    
    coordenadas = obter_coordenadas_cidade("XyZaBcDeFgHiJkLmNoP")
    
    assert coordenadas is None


@patch('requests.get')
def test_obter_dados_com_timeout(mock_get):
    '''Testa tratamento de timeout'''
    
    import requests
    
    # Simula um timeout
    mock_get.side_effect = requests.exceptions.Timeout()
    
    dados = obter_dados_qualidade_ar(-23.5505, -46.6333)
    
    assert dados is None


@patch('requests.get')
def test_obter_dados_sucesso(mock_get):
    '''Testa se os dados são retornados corretamente'''
    
    # Simula resposta da API
    mock_resposta = MagicMock()
    mock_resposta.json.return_value = {
        'list': [{
            'main': {'aqi': 2},
            'components': {'pm2_5': 25.3, 'pm10': 40.2}
        }]
    }
    mock_get.return_value = mock_resposta
    
    dados = obter_dados_qualidade_ar(-23.5505, -46.6333)
    
    assert dados is not None
    assert dados['list'][0]['main']['aqi'] == 2


----- EXECUTE COM -----
pytest test_air_quality.py -v

"""


# ═════════════════════════════════════════════════════════════════════════════
# EXEMPLO 8: Logging (Registrar Eventos)
# ═════════════════════════════════════════════════════════════════════════════

"""
Exemplo: Adicione logging ao seu projeto principal

import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('qualidade_ar.log'),  # Salva em arquivo
        logging.StreamHandler()  # Também mostra no console
    ]
)

logger = logging.getLogger(__name__)

# Use assim:
logger.info("Iniciando consulta de qualidade do ar")
logger.warning("AQI muito alto!")
logger.error("Falha ao estabelecer conexão com API")

# Isto cria um arquivo 'qualidade_ar.log' com histórico de tudo que aconteceu
"""


# ═════════════════════════════════════════════════════════════════════════════
# COMO USAR ESTES EXEMPLOS
# ═════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                   EXEMPLOS DE EXTENSÃO DO PROJETO                         ║
╚════════════════════════════════════════════════════════════════════════════╝

Este arquivo contém exemplos de como expandir o projeto principal.

COMO USAR:
---------

1. **Exemplo 1 - Múltiplas Cidades:**
   Copie a função 'comparar_qualidade_multiplas_cidades' para seu código

2. **Exemplo 2 - Salvar em JSON:**
   Integre a função 'salvar_dados_json' para persistir dados

3. **Exemplo 3 - Histórico:**
   Use 'ler_historico_qualidade_ar' para recuperar dados antigos

4. **Exemplo 4 - Alertas por E-mail:**
   Configure variáveis de ambiente EMAIL_REMETENTE e SENHA_EMAIL

5. **Exemplo 5 - Cache:**
   Use para economizar quota da API em múltiplas consultas

6. **Exemplo 6 - Menu:**
   Crie uma interface mais amigável com múltiplas opções

7. **Exemplo 7 - Testes:**
   Escreva testes para garantir que seu código funciona

8. **Exemplo 8 - Logging:**
   Registre eventos em arquivo para debugging

PRÓXIMOS PASSOS:
---------------
1. Escolha um dos exemplos acima
2. Adapte-o para sua necessidade
3. Teste com cuidado
4. Integre ao projeto principal

BOM APRENDIZADO! 🚀
    """)
