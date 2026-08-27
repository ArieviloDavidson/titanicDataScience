# 🚢 Titanic Survival Prediction API & Data Science

Projeto de **Ciência de Dados** e **Machine Learning** que analisa os dados históricos do naufrágio do Titanic e disponibiliza um modelo preditivo em produção via **FastAPI** para calcular a probabilidade de sobrevivência de um passageiro.

---

## 🌐 Link da API em Produção

- **Base URL:** [https://titanic-api-defr.onrender.com/](https://titanic-api-defr.onrender.com/)
- **Documentação Interativa (Swagger UI):** [https://titanic-api-defr.onrender.com/docs](https://titanic-api-defr.onrender.com/docs)
- **Documentação Alternativa (Redoc):** [https://titanic-api-defr.onrender.com/redoc](https://titanic-api-defr.onrender.com/redoc)

---

## 🧪 Como Testar a API

### 1. Teste Visual pelo Navegador (Swagger UI)

1. Acesse [https://titanic-api-defr.onrender.com/docs](https://titanic-api-defr.onrender.com/docs);
2. Clique no endpoint **`POST /predict`**;
3. Clique no botão **"Try it out"**;
4. Edite o JSON com os dados do passageiro e clique em **"Execute"**.

---

### 2. Teste via Requisição HTTP (`POST /predict`)

#### Endpoint:
```http
POST https://titanic-api-defr.onrender.com/predict
Content-Type: application/json
```

#### Exemplo de Payload (Corpo da Requisição):
```json
{
  "nome": "Rose DeWitt Bukater",
  "sexo": "Feminino",
  "idade": 17,
  "classe": 1,
  "irmaos_conjuges": 0,
  "pais_filhos": 1,
  "porto_embarque": "S",
  "tem_cabine": true,
  "tarifa": 100.0
}
```

#### Exemplo de Resposta (JSON):
```json
{
  "nome": "Rose DeWitt Bukater",
  "chance_sobrevivencia": 91.53,
  "chance_morte": 8.47,
  "sobreviveria": true,
  "veredito": "Parabéns, Rose DeWitt Bukater! Você SOBREVIVERIA ao Titanic!",
  "dados_recebidos": {
    "sexo": "Feminino",
    "idade": 17,
    "classe": "1ª Classe",
    "familiares": 1,
    "porto": "Southampton",
    "cabine": "Sim"
  }
}
```

#### Exemplo usando cURL no Terminal:
```bash
curl -X POST "https://titanic-api-defr.onrender.com/predict" \
     -H "Content-Type: application/json" \
     -d '{
       "nome": "Jack Dawson",
       "sexo": "Masculino",
       "idade": 20,
       "classe": 3,
       "irmaos_conjuges": 0,
       "pais_filhos": 0,
       "porto_embarque": "S",
       "tem_cabine": false
     }'
```

---

## 💻 Executando Localmente

Caso queira rodar a API localmente na sua máquina:

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Inicie o servidor:
   ```bash
   uvicorn main:app --reload
   ```

3. Acesse no navegador:
   - API: `http://127.0.0.1:8000`
   - Documentação: `http://127.0.0.1:8000/docs`