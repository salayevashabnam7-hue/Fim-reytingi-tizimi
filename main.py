import json
import os

FAYL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "filmlar.json")


class Film:
    def __init__(self, nomi, janr, yil, baholar=None):
        self.nomi = nomi
        self.janr = janr
        self.yil = yil
        self.baholar = baholar if baholar is not None else []

    def baho_qoshish(self, baho):
        self.baholar.append(baho)

    def reyting(self):
        if not self.baholar:
            return 0
        return sum(self.baholar) / len(self.baholar)

    def to_dict(self):
        return {
            "nomi": self.nomi,
            "janr": self.janr,
            "yil": self.yil,
            "baholar": self.baholar,
        }

    def __str__(self):
        return (f"{self.nomi} ({self.yil}) | {self.janr} | "
                f"Reyting: {self.reyting():.1f} ({len(self.baholar)} ta baho)")


class FilmTizimi:
    def __init__(self, fayl):
        self.fayl = fayl
        self.filmlar = []
        self.yuklash()

    def yuklash(self):
        """Fayldan filmlarni o'qiydi."""
        try:
            with open(self.fayl, "r", encoding="utf-8") as f:
                self.filmlar = [Film(**d) for d in json.load(f)]
        except FileNotFoundError:
            self.filmlar = []
        except json.JSONDecodeError:
            print("Fayl buzilgan. Uni tekshiring yoki o'chiring.")
            raise SystemExit(1)

    def saqlash(self):
        """Filmlarni faylga yozadi."""
        with open(self.fayl, "w", encoding="utf-8") as f:
            json.dump([film.to_dict() for film in self.filmlar], f,
                      ensure_ascii=False, indent=4)

    def topish(self, nomi):
        for film in self.filmlar:
            if film.nomi.lower() == nomi.lower():
                return film
        return None

    def qoshish(self, film):
        if self.topish(film.nomi):
            return False
        self.filmlar.append(film)
        self.saqlash()
        return True

    def ochirish(self, nomi):
        film = self.topish(nomi)
        if not film:
            return False
        self.filmlar.remove(film)
        self.saqlash()
        return True

    def reyting_boyicha(self):
        return sorted(self.filmlar, key=lambda f: f.reyting(), reverse=True)


def matn_kiritish(xabar):
    while True:
        matn = input(xabar).strip()
        if matn:
            return matn
        print("Bo'sh qoldirib bo'lmaydi.")


def son_kiritish(xabar, kichik, katta):
    while True:
        try:
            son = int(input(xabar))
            if kichik <= son <= katta:
                return son
        except ValueError:
            pass
        print(f"{kichik} dan {katta} gacha son kiriting.")


def royxat_chiqarish(filmlar):
    if not filmlar:
        print("Filmlar topilmadi.")
    for i, film in enumerate(filmlar, 1):
        print(f"{i}. {film}")


def main():
    tizim = FilmTizimi(FAYL)

    while True:
        print("\n=== FILM REYTINGI TIZIMI ===")
        print("1. Film qo'shish")
        print("2. Filmga baho berish")
        print("3. Reyting bo'yicha ro'yxat")
        print("4. Film qidirish")
        print("5. Filmni o'chirish")
        print("0. Chiqish")

        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            film = Film(
                matn_kiritish("Film nomi: "),
                matn_kiritish("Janri: "),
                son_kiritish("Chiqqan yili: ", 1888, 2100),
            )
            if tizim.qoshish(film):
                print("Film qo'shildi.")
            else:
                print("Bu film allaqachon bor.")

        elif tanlov == "2":
            film = tizim.topish(matn_kiritish("Film nomi: "))
            if film:
                film.baho_qoshish(son_kiritish("Baho (1-10): ", 1, 10))
                tizim.saqlash()
                print("Baho saqlandi.")
            else:
                print("Film topilmadi.")

        elif tanlov == "3":
            royxat_chiqarish(tizim.reyting_boyicha())

        elif tanlov == "4":
            soz = matn_kiritish("Qidiruv so'zi: ").lower()
            royxat_chiqarish(
                [f for f in tizim.filmlar if soz in f.nomi.lower()])

        elif tanlov == "5":
            if tizim.ochirish(matn_kiritish("Film nomi: ")):
                print("Film o'chirildi.")
            else:
                print("Film topilmadi.")

        elif tanlov == "0":
            print("Xayr!")
            break

        else:
            print("Noto'g'ri tanlov.")


if __name__ == "__main__":
    main()
