from pydantic import BaseModel, Field
from typing import Optional

class HouseFeatures(BaseModel):
    # --- Numéricos / contínuos ---
    LotArea: Optional[float] = Field(
        None, description="Área do lote em pés² (não construída). Ex.: 8450."
    )
    OverallQual: Optional[int] = Field(
        None, ge=1, le=10,
        description="Qualidade geral do material e acabamento (1=ruim, 10=excelente)."
    )
    OverallCond: Optional[int] = Field(
        None, ge=1, le=10,
        description="Condição geral da casa (1=ruim, 10=excelente)."
    )
    YearBuilt: Optional[int] = Field(
        None, description="Ano de construção original da casa. Ex.: 2003."
    )
    YearRemodAdd: Optional[int] = Field(
        None, alias="1stFlrSF", description="(ALERTA) Campo com alias errado no dataset base; use o correto abaixo."
    )  # manter compat, mas não usar; ver FirstFlrSF
    MasVnrArea: Optional[float] = Field(
        None, description="Área de revestimento de alvenaria (masonry veneer) em pés²."
    )
    BsmtFinSF1: Optional[float] = Field(
        None, description="Área acabada do porão - tipo 1 (pés²)."
    )
    BsmtUnfSF: Optional[float] = Field(
        None, description="Área NÃO acabada do porão (pés²)."
    )
    TotalBsmtSF: Optional[float] = Field(
        None, description="Área total do porão (acabada + não) em pés²."
    )
    FirstFlrSF: Optional[float] = Field(
        None, alias="1stFlrSF",
        description="Área do 1º andar em pés². Alias aceito: '1stFlrSF'."
    )
    SecondFlrSF: Optional[float] = Field(
        None, alias="2ndFlrSF",
        description="Área do 2º andar em pés². Alias aceito: '2ndFlrSF'."
    )
    GrLivArea: Optional[float] = Field(
        None, description="Área habitável acima do nível (sem porão/garagem) em pés²."
    )
    FullBath: Optional[int] = Field(
        None, description="Banheiros completos acima do nível (chuveiro/banheira, pia e vaso)."
    )
    HalfBath: Optional[int] = Field(
        None, description="Lavatórios (meio banheiro) acima do nível (sem chuveiro/banheira)."
    )
    BedroomAbvGr: Optional[int] = Field(
        None, description="Dormitórios acima do nível (exclui porão)."
    )
    KitchenAbvGr: Optional[int] = Field(
        None, description="Cozinhas acima do nível."
    )
    TotRmsAbvGrd: Optional[int] = Field(
        None, description="Total de cômodos acima do nível (exclui banheiros)."
    )
    Fireplaces: Optional[int] = Field(
        None, description="Quantidade de lareiras."
    )
    GarageCars: Optional[int] = Field(
        None, description="Capacidade da garagem em número de carros."
    )
    GarageArea: Optional[float] = Field(
        None, description="Área da garagem em pés²."
    )
    WoodDeckSF: Optional[float] = Field(
        None, description="Área de deck de madeira em pés²."
    )
    OpenPorchSF: Optional[float] = Field(
        None, description="Área de varanda aberta em pés²."
    )
    EnclosedPorch: Optional[float] = Field(
        None, description="Área de varanda fechada em pés²."
    )
    ScreenPorch: Optional[float] = Field(
        None, description="Área de varanda com tela/mosquiteiro em pés²."
    )

    # --- Categóricas ---
    MSZoning: Optional[str] = Field(
        None, description="Zonação do imóvel. Ex.: RL (Residencial baixa densidade), RM (média), C (comercial)."
    )
    Neighborhood: Optional[str] = Field(
        None, description="Bairro dentro de Ames. Ex.: NAmes, CollgCr, OldTown."
    )
    BldgType: Optional[str] = Field(
        None, description="Tipo de construção. Ex.: 1Fam (unifamiliar), TwnhsE (sobrado geminado externo)."
    )
    HouseStyle: Optional[str] = Field(
        None, description="Estilo da casa. Ex.: 1Story, 2Story, 1.5Fin, SLvl."
    )
    RoofStyle: Optional[str] = Field(
        None, description="Estilo do telhado. Ex.: Gable, Hip, Gambrel."
    )
    Exterior1st: Optional[str] = Field(
        None, description="Revestimento externo principal. Ex.: VinylSd, MetalSd, HdBoard."
    )
    Exterior2nd: Optional[str] = Field(
        None, description="Revestimento externo secundário (se houver)."
    )
    MasVnrType: Optional[str] = Field(
        None, description="Tipo de revestimento de alvenaria. Ex.: BrkFace, Stone, None."
    )
    ExterQual: Optional[str] = Field(
        None, description="Qualidade do exterior (condiz com material). Ex.: Ex, Gd, TA, Fa."
    )
    ExterCond: Optional[str] = Field(
        None, description="Condição do exterior. Ex.: Ex, Gd, TA, Fa."
    )
    Foundation: Optional[str] = Field(
        None, description="Tipo de fundação. Ex.: PConc (concreto), CBlock (bloco), BrkTil."
    )
    BsmtQual: Optional[str] = Field(
        None, description="Altura/qualidade do porão. Ex.: Ex, Gd, TA, Fa, NA (sem porão)."
    )
    BsmtExposure: Optional[str] = Field(
        None, description="Exposição do porão (janelas). Ex.: Gd, Av, Mn, No, NA."
    )
    HeatingQC: Optional[str] = Field(
        None, description="Qualidade/condição do aquecimento. Ex.: Ex, Gd, TA, Fa, Po."
    )
    CentralAir: Optional[str] = Field(
        None, description="Possui ar-condicionado central? 'Y' ou 'N'."
    )
    KitchenQual: Optional[str] = Field(
        None, description="Qualidade da cozinha. Ex.: Ex, Gd, TA, Fa, Po."
    )
    Functional: Optional[str] = Field(
        None, description="Funcionalidade (reduções por problemas). Ex.: Typ (típico), Min1, Min2, Mod, Maj1, Maj2."
    )
    GarageType: Optional[str] = Field(
        None, description="Tipo/posição da garagem. Ex.: Attchd, Detchd, BuiltIn, CarPort, Basment, NA."
    )
    GarageFinish: Optional[str] = Field(
        None, description="Acabamento interno da garagem. Ex.: Fin, RFn, Unf, NA."
    )
    PavedDrive: Optional[str] = Field(
        None, description="Entrada pavimentada? Y (sim), P (parcial), N (não)."
    )
    SaleCondition: Optional[str] = Field(
        None, description="Condição de venda. Ex.: Normal, Abnorml, AdjLand, Alloca, Family, Partial."
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "GrLivArea": 1500,
                "OverallQual": 7,
                "GarageCars": 2,
                "GarageArea": 450,
                "YearBuilt": 2005,
                "YearRemodAdd": 2010,
                "Neighborhood": "NAmes",
                "MSZoning": "RL",
                "FullBath": 2,
                "LotArea": 8000,
                "TotalBsmtSF": 900,
                "KitchenQual": "TA",
                "Foundation": "PConc",
                "Functional": "Typ",
                "Fireplaces": 1,
                "OpenPorchSF": 40
            }
        }
    }

class PredictResponse(BaseModel):
    price: float
