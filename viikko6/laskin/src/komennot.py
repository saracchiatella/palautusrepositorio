
class Summa:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._vanha_arvo = 0

    def suorita(self, arvo):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.plus(arvo)

    def kumoa(self):
        erotus = self._vanha_arvo - self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.plus(erotus)


class Erotus:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._vanha_arvo = 0

    def suorita(self, arvo):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.miinus(arvo)

    def kumoa(self):
        erotus = self._sovelluslogiikka.arvo() - self._vanha_arvo
        self._sovelluslogiikka.plus(erotus)


class Nollaus:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka
        self._vanha_arvo = 0

    def suorita(self, arvo):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()

    def kumoa(self):
        self._sovelluslogiikka.plus(self._vanha_arvo)


class Kumoa:
    def __init__(self, sovelluslogiikka):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self, arvo):
        pass



