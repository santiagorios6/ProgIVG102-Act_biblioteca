from abc import ABC, abstractmethod


class PoliticaMulta(ABC):
    @abstractmethod
    def calcular(self, dias_retraso):
        pass


class MultaPorDia(PoliticaMulta):
    def __init__(self, valor_dia):
        self.valor_dia = valor_dia

    def calcular(self, dias_retraso):
        return max(0, dias_retraso) * self.valor_dia


class MultaConGracia(PoliticaMulta):
    def __init__(self, valor_dia, dias_gracia):
        self.valor_dia = valor_dia
        self.dias_gracia = dias_gracia

    def calcular(self, dias_retraso):
        dias_cobrables = max(0, dias_retraso - self.dias_gracia)
        return dias_cobrables * self.valor_dia


class SinMulta(PoliticaMulta):
    def calcular(self, dias_retraso):
        return 0


SIN_MULTA = SinMulta()