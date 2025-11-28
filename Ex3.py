from abc import ABC, abstractmethod

def verif_luhn_simple(numero):
    return numero.isdigit() and len(numero) >= 4  # version simplifiée


class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self._montant = montant  # attribut protégé

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not verif_luhn_simple(numero):
            raise ValueError("Numéro de carte invalide.")
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return f"[CB] Paiement de {self._montant}€ effectué avec la carte ****{self._numero[-4:]}"


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self):
        return f"[PayPal] Paiement de {self._montant}€ depuis {self._email}"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"[Crypto-{self._reseau}] Paiement de {self._montant}€ via wallet {self._wallet_id}"


def traiter_paiements(liste):
    for p in liste:
        print(p.payer())       # POLYMORPHISME
        

if __name__ == "__main__":
    paiements = [
        CarteBancaire(50, "12345678", 123),
        CarteBancaire(20, "98765432", 999),
        PayPal(15, "user@mail.com", "TOKEN123"),
        PayPal(100, "admin@mail.com", "ABC999"),
        Crypto(250, "WALLET123", "BTC"),
        Crypto(90, "ETH9999", "ETH"),
    ]

    traiter_paiements(paiements)