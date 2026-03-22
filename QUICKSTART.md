# ⚡ INÍCIO RÁPIDO (Quick Start)

## 1️⃣ Instalar Dependências (2 minutos)

```bash
pip install -r requirements.txt
```

## 2️⃣ Configurar Chave de API (3 minutos)

### Passo A: Obter Chave
1. Vá para https://openweathermap.org/api/air-pollution
2. Clique em "Sign Up"
3. Crie uma conta (gratuita)
4. Vá para "API Keys" e copie sua chave

### Passo B: Configurar Arquivo `.env`
```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

### Passo C: Adicionar Chave
Abra o arquivo `.env` e coloque sua chave:
```
OPENWEATHER_API_KEY=sua_chave_aqui_sem_aspas
```

## 3️⃣ Executar o Script (1 minuto)

```bash
python air_quality_monitor.py
```

## 4️⃣ Digitar uma Cidade

Quando o script perguntar, digite um nome de cidade:
```
Digite o nome da cidade: São Paulo
```

## ✅ Pronto!

Você verá dados de qualidade do ar, alertas de saúde e recomendações! 🎉

---

## 📚 Agora Que Está Funcionando

- Leia o arquivo `README.md` para entender o projeto
- Leia o `air_quality_monitor.py` - está cheio de comentários educacionais!
- Consulte `GUIA_APRENDIZADO.md` para conceitos
- Veja `EXEMPLOS_AVANCADOS.md` para expandir o projeto

---

## ❌ Problemas Comuns

### "ModuleNotFoundError: No module named 'requests'"
```bash
pip install requests python-dotenv
```

### "KeyError: 'OPENWEATHER_API_KEY'"
- Verifique se o arquivo `.env` existe
- Verifique se tem a chave correta dentro

### "City not found"
- O nome da cidade deve estar em inglês (ex: "Sao Paulo" ao invés de "São Paulo")
- Ou tente com o código do país (ex: "São Paulo, BR")

### "401 Unauthorized"
- Sua chave de API está inválida ou expirada
- Crie uma nova em https://openweathermap.org/api/air-pollution

### "429 Too Many Requests"
- Você ultrapassou o limite de requisições gratuitas
- Aguarde alguns minutos ou use o cache (ver EXEMPLOS_AVANCADOS.md)

---

## 🎬 Próximas Ações

Depois de testar:
1. [ ] Modifique o código para adicionar novos recursos
2. [ ] Teste com múltiplas cidades
3. [ ] Salve dados em arquivo (ver EXEMPLOS_AVANCADOS.md)
4. [ ] Crie uma versão com interface web (Streamlit)
5. [ ] Faça deploy em produção

**Bom aprendizado! 🚀**
