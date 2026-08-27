from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import joblib
import pandas as pd
import os

app = FastAPI(
    title="Titanic Survival Prediction API",
    description="API para prever probabilidade de sobrevivência de passageiros no Titanic com Machine Learning",
    version="1.0.0"
)

# Habilita CORS para permitir requisições do seu portfólio React (GitHub Pages, Vercel, Localhost, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Caminho do modelo
MODEL_PATH = os.path.join(os.path.dirname(__file__), "modelo_titanic.joblib")

# Carregamento do modelo serializado
if os.path.exists(MODEL_PATH):
    modelo = joblib.load(MODEL_PATH)
else:
    modelo = None
    print(f"AVISO: Arquivo do modelo '{MODEL_PATH}' não foi encontrado!")

# Schema de validação dos dados de entrada
class PassageiroInput(BaseModel):
    nome: str = Field(default="Passageiro", description="Nome do passageiro")
    sexo: str = Field(default="Masculino", description="Sexo: 'Masculino' ou 'Feminino'")
    idade: int = Field(default=25, ge=1, le=100, description="Idade em anos")
    classe: int = Field(default=2, ge=1, le=3, description="Classe: 1, 2 ou 3")
    irmaos_conjuges: int = Field(default=0, ge=0, le=10, description="Qtd de irmãos ou cônjuge")
    pais_filhos: int = Field(default=0, ge=0, le=10, description="Qtd de pais ou filhos")
    porto_embarque: str = Field(default="S", description="Porto: 'S' (Southampton), 'C' (Cherbourg), 'Q' (Queenstown)")
    tem_cabine: bool = Field(default=False, description="True se possui cabine registrada")
    tarifa: float | None = Field(default=None, description="Valor da tarifa (opcional)")

@app.get("/")
def health_check():
    """Rota de verificação de status da API."""
    return {
        "status": "online",
        "api": "Titanic Survival Prediction API",
        "versao": "1.0.0",
        "modelo_carregado": modelo is not None,
        "docs": "/docs"
    }

@app.post("/predict")
def prever_sobrevivencia(p: PassageiroInput):
    """
    Recebe os dados do passageiro e retorna a probabilidade calculada pela IA.
    """
    if modelo is None:
        return {"erro": "Modelo de Machine Learning não carregado no servidor."}

    # Normalização de gênero
    is_female = 1 if p.sexo.strip().lower() in ["f", "feminino", "female", "mulher"] else 0

    # Normalização do porto de embarque
    porto_str = p.porto_embarque.strip().upper()
    is_c = 1 if porto_str.startswith("C") or "CHERBOURG" in porto_str else 0
    is_q = 1 if porto_str.startswith("Q") or "QUEENSTOWN" in porto_str else 0
    is_s = 1 if (not is_c and not is_q) else 0

    # Estimativa de tarifa por classe se não informada
    if p.tarifa is None or p.tarifa <= 0:
        tarifas_medianas = {1: 60.0, 2: 15.0, 3: 8.0}
        tarifa_final = tarifas_medianas.get(p.classe, 15.0)
    else:
        tarifa_final = float(p.tarifa)

    qtd_familiares = p.irmaos_conjuges + p.pais_filhos
    viaja_sozinho = 1 if qtd_familiares == 0 else 0
    cabine_val = 1 if p.tem_cabine else 0

    # Criação do DataFrame com a exata ordem das features do modelo
    dados_df = pd.DataFrame([{
        'Classe_Passagem': p.classe,
        'Sexo_Feminino': is_female,
        'Idade': p.idade,
        'Irmaos_Conjuges': p.irmaos_conjuges,
        'Pais_Filhos': p.pais_filhos,
        'Tamanho_Familia': qtd_familiares,
        'Viaja_Sozinho': viaja_sozinho,
        'Tarifa': tarifa_final,
        'Tem_Cabine': cabine_val,
        'Porto_C': is_c,
        'Porto_Q': is_q,
        'Porto_S': is_s
    }])

    # Predição de probabilidades
    probs = modelo.predict_proba(dados_df)[0]
    prob_morte = round(float(probs[0] * 100), 2)
    prob_sobreviver = round(float(probs[1] * 100), 2)
    sobreviveu = prob_sobreviver >= 50.0

    return {
        "nome": p.nome,
        "chance_sobrevivencia": prob_sobreviver,
        "chance_morte": prob_morte,
        "sobreviveria": sobreviveu,
        "veredito": f"Parabéns, {p.nome}! Você SOBREVIVERIA ao Titanic!" if sobreviveu else f"Infelizmente, {p.nome}, as chances indicam que você NÃO SOBREVIVERIA.",
        "dados_recebidos": {
            "sexo": "Feminino" if is_female else "Masculino",
            "idade": p.idade,
            "classe": f"{p.classe}ª Classe",
            "familiares": qtd_familiares,
            "porto": "Cherbourg" if is_c else ("Queenstown" if is_q else "Southampton"),
            "cabine": "Sim" if cabine_val else "Não"
        }
    }
