from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Montant invalide")
        self._montant = montant

    @abstractmethod
    def payer(self):
        pass


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        if not self._luhn(numero):
            raise ValueError("Numéro de carte invalide")
        self._numero = numero
        self._cvv = cvv

    def payer(self):
        return f"Paiement par Carte Bancaire de {self._montant:.2f} € accepté"

    def _luhn(self, numero):
        total = 0
        reverse = numero[::-1]
        for i, n in enumerate(reverse):
            n = int(n)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        return total % 10 == 0


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self._email = email
        self._token = token

    def payer(self):
        return f"Paiement PayPal de {self._montant:.2f} € effectué"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau):
        super().__init__(montant)
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self):
        return f"Paiement Crypto ({self._reseau}) de {self._montant:.2f} € confirmé"


def traiter_paiements(liste_paiements):
    for p in liste_paiements:
        print(p.payer())


if __name__ == "__main__":
    paiements = [
        CarteBancaire(100, "4532015112830366", "123"),
        CarteBancaire(50, "4532015112830366", "456"),
        PayPal(75, "user@mail.com", "TOKEN123"),
        PayPal(30, "client@mail.com", "TOKEN456"),
        Crypto(200, "wallet_abc", "BTC"),
        Crypto(120, "wallet_xyz", "ETH")
    ]

    traiter_paiements(paiements)
