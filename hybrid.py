class Actor:
    def cinema(self):
        print("Tamil cinema actor")
class vijay(Actor):
    def wellknown(self):
        print("better dancer")
class thalapathy(Actor):
    def nickname(self):
        print("thalapathy")
class laastfilm(thalapathy):
    def last(self):
        print("jananayagan")
ob=laastfilm()
ob.last()
ob.nickname()
ob.cinema()
ob=vijay()
ob.cinema()
ob.wellknown()
