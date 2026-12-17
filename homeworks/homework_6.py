class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"


# GlowStreamer - в первую очередь стример, а мутант это его фишка, поэтому Streamer первым.
# live() достанется от Streamer, потому что Python ищет метод слева направо.
# Если поменять местами (Mutant, Streamer), сработает live() от Mutant
# и выведется "Я... я свечусь в темноте... это мой вайб..."
class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return f"Стрим в темноте: {self.live()} Свечусь и {self.superpower()}. Итог: {self.earn()}"


# ViralCyborg - в первую очередь мутант-киборг, а тикток он снимает потом, поэтому Mutant первым.
# live() достанется от Mutant, потому что он стоит в скобках первым.
# Если поменять местами (TikToker, Mutant), сработает live() от TikToker
# и выведется "Снимаю трендовый тикток под песню месяца!"
class ViralCyborg(Mutant, TikToker):
    def ultimate_content(self):
        return f"Киборг в тиктоке: снял видео где {self.superpower()}. Результат: {self.viral()}"


# DonateMage - в первую очередь стример, который колдует на стримах, поэтому Streamer первым.
# live() достанется от Streamer, потому что он стоит первым в скобках.
# Если поменять местами (TikToker, Streamer), сработает live() от TikToker
# и выведется "Снимаю трендовый тикток под песню месяца!"
class DonateMage(Streamer, TikToker):
    def ultimate_content(self):
        return f"Магия донатов: {self.live()} Потом нарезка в тикток: {self.viral()} И в итоге: {self.earn()}"


hero = GlowStreamer()
print(GlowStreamer.mro())
print(hero.live())
print(hero.ultimate_content())
print()

hero = ViralCyborg()
print(ViralCyborg.mro())
print(hero.live())
print(hero.ultimate_content())
print()

hero = DonateMage()
print(DonateMage.mro())
print(hero.live())
print(hero.ultimate_content())