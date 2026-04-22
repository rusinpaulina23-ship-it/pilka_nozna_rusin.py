class IBadaniaMedyczne:
    def __init__(self):
        self.MaWazneBadania = False

    def WykonajBadanie(self):
        self.MaWazneBadania = True


class CzlonekTurnieju:
    def __init__(self, id, imie, nazwisko, wartosc):
        self.Id = id
        self.Imie = imie
        self.Nazwisko = nazwisko
        self.WartoscRynkowa = wartosc
        self.JestDostepny = True

    def PobierzTypCzlonka(self):
        raise NotImplementedError()


class Zawodnik(CzlonekTurnieju, IBadaniaMedyczne):
    def __init__(self, id, imie, nazwisko, wiek, pozycja, wartosc):
        CzlonekTurnieju.__init__(self, id, imie, nazwisko, wartosc)
        IBadaniaMedyczne.__init__(self)
        self.Pozycja = pozycja
        self.Wiek = wiek
        self.Gole = 0

    def PobierzTypCzlonka(self):
        return "Zawodnik"


class Trener(CzlonekTurnieju):
    def __init__(self, id, imie, nazwisko, licencja, wartosc):
        super().__init__(id, imie, nazwisko, wartosc)
        self.PosiadaLicencjePro = licencja

    def PobierzTypCzlonka(self):
        return "Trener"


class DruzynaModel:
    def __init__(self, nazwa):
        self.Nazwa = nazwa
        self.Zawodnicy = []
        self.Trener = None
        self.Punkty = 0
        self.Wygrane = 0
        self.Remisy = 0
        self.Porazki = 0
        self.GoleStrzelone = 0
        self.GoleStracone = 0

    def ObliczWartoscDruzyny(self):
        return sum(z.WartoscRynkowa for z in self.Zawodnicy)

    def WyswietlPelneInfo(self):
        print(f"\n=== DRUŻYNA: {self.Nazwa} ===")
        print(f"Trener: {self.Trener.Imie} {self.Trener.Nazwisko}")
        print(f"Wartość drużyny: {self.ObliczWartoscDruzyny():,} €")
        print(f"Statystyki: {self.Punkty} pkt | W:{self.Wygrane} R:{self.Remisy} P:{self.Porazki} | G+:{self.GoleStrzelone} G-:{self.GoleStracone}")
        print("\nZawodnicy:")
        for z in self.Zawodnicy:
            print(f"- {z.Imie} {z.Nazwisko} | {z.Pozycja} | Wiek: {z.Wiek} | Wartość: {z.WartoscRynkowa:,} €")


class ZakladModel:
    def __init__(self, nazwa, gosp, gosc, stawka):
        self.NazwaGracza = nazwa
        self.TypGospodarz = gosp
        self.TypGosc = gosc
        self.Stawka = stawka


class ManagerTurnieju:
    @staticmethod
    def RejestrujWynik(gosp, gosc, bramkiGosp, bramkiGosc):
        gosp.GoleStrzelone += bramkiGosp
        gosp.GoleStracone += bramkiGosc
        gosc.GoleStrzelone += bramkiGosc
        gosc.GoleStracone += bramkiGosp

        if bramkiGosp > bramkiGosc:
            gosp.Punkty += 3
            gosp.Wygrane += 1
            gosc.Porazki += 1
        elif bramkiGosp < bramkiGosc:
            gosc.Punkty += 3
            gosc.Wygrane += 1
            gosp.Porazki += 1
        else:
            gosp.Punkty += 1
            gosc.Punkty += 1
            gosp.Remisy += 1
            gosc.Remisy += 1

    @staticmethod
    def RozliczZaklad(zaklad, realnyGosp, realnyGosc):
        print(f"\n[BUKMACHER] Wynik meczu: {realnyGosp}:{realnyGosc}. Typ gracza {zaklad.NazwaGracza}: {zaklad.TypGospodarz}:{zaklad.TypGosc}")
        if zaklad.TypGospodarz == realnyGosp and zaklad.TypGosc == realnyGosc:
            print(">> GRATULACJE! Wygrana została dopisana do konta.")
        else:
            print(">> NIESTETY. Kupon nie wszedł.")

    @staticmethod
    def WyswietlTabele(druzyny):
        posortowane = sorted(druzyny, key=lambda d: (d.Punkty, d.GoleStrzelone - d.GoleStracone), reverse=True)
        print("\n| DRUŻYNA         | PKT | W | R | P | G+ | G- | WARTOŚĆ SKŁADU |")
        print("|-----------------|-----|---|---|---|----|----|----------------|")
        for d in posortowane:
            print(f"| {d.Nazwa:<15} | {d.Punkty:<3} | {d.Wygrane:<1} | {d.Remisy:<1} | {d.Porazki:<1} | {d.GoleStrzelone:<2} | {d.GoleStracone:<2} | {d.ObliczWartoscDruzyny():,} |")


def pobierz_liczbe(txt):
    while True:
        try:
            return int(input(txt))
        except:
            print("Podaj liczbę.")


def main():
    real = DruzynaModel("Real Madryt")
    real.Trener = Trener(10, "Carlo", "Ancelotti", True, 5000000)
    real.Zawodnicy = [
        Zawodnik(1, "Kylian", "Mbappe", 27, "Napastnik", 180000000),
        Zawodnik(3, "Vinicius", "Junior", 25, "Skrzydłowy", 150000000),
        Zawodnik(4, "Jude", "Bellingham", 22, "Pomocnik", 180000000),
        Zawodnik(5, "Federico", "Valverde", 27, "Pomocnik", 120000000),
        Zawodnik(6, "Rodrygo", "Goes", 25, "Skrzydłowy", 110000000),
        Zawodnik(7, "Eduardo", "Camavinga", 23, "Pomocnik", 100000000),
        Zawodnik(8, "Aurelien", "Tchouameni", 25, "Pomocnik", 100000000),
        Zawodnik(9, "Antonio", "Rudiger", 33, "Obrońca", 30000000),
        Zawodnik(10, "David", "Alaba", 33, "Obrońca", 20000000),
        Zawodnik(11, "Thibaut", "Courtois", 34, "Bramkarz", 35000000)
    ]

    barca = DruzynaModel("FC Barcelona")
    barca.Trener = Trener(20, "Hansi", "Flick", True, 6000000)
    barca.Zawodnicy = [
        Zawodnik(2, "Robert", "Lewandowski", 37, "Napastnik", 15000000),
        Zawodnik(3, "Lamine", "Yamal", 18, "Skrzydłowy", 90000000),
        Zawodnik(4, "Pedri", "Gonzalez", 23, "Pomocnik", 90000000),
        Zawodnik(5, "Gavi", "", 21, "Pomocnik", 75000000),
        Zawodnik(6, "Ferran", "Torres", 26, "Skrzydłowy", 35000000),
        Zawodnik(7, "Raphinha", "", 29, "Skrzydłowy", 45000000),
        Zawodnik(8, "Frenkie", "de Jong", 28, "Pomocnik", 70000000),
        Zawodnik(9, "Ronald", "Araujo", 27, "Obrońca", 70000000),
        Zawodnik(10, "Jules", "Kounde", 27, "Obrońca", 60000000),
        Zawodnik(11, "Marc-Andre", "ter Stegen", 34, "Bramkarz", 15000000)
    ]

    print("=== SYSTEM TURNIEJOWY PRO 2026 ===\n")
    imie = input("Podaj swoje imię: ")

    t1 = pobierz_liczbe("Ile goli strzeli Real Madryt? ")
    t2 = pobierz_liczbe("Ile goli strzeli FC Barcelona? ")

    zaklad = ZakladModel(imie, t1, t2, 100)

    ManagerTurnieju.RejestrujWynik(real, barca, 2, 1)
    ManagerTurnieju.RozliczZaklad(zaklad, 2, 1)

    ManagerTurnieju.WyswietlTabele([real, barca])

    real.WyswietlPelneInfo()
    barca.WyswietlPelneInfo()

    input("\nNaciśnij Enter, aby zakończyć...")


main()
