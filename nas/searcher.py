import random
class NASearcher:
    def __init__(self, space, obj): self.space, self.obj, self.hist = space, obj, []
    def search(self, n=100):
        for _ in range(n):
            c = self.space.sample(); s = self.obj(c); self.hist.append((c,s))
        return max(self.hist, key=lambda x: x[1])

class SearchSpace:
    def __init__(self): self.s = {}
    def add(self, name, choices): self.s[name] = choices
    def sample(self): return {n: random.choice(ch) for n,ch in self.s.items()}
