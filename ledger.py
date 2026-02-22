from fossil import Fossil


class Ledger:
    def __init__(self):
        self._specimens = []
        self._counter = 0

    def log(self, fossil):
        self._counter += 1
        fossil.id = self._counter
        self._specimens.append(fossil)
        return fossil

    def specimens(self):
        return list(self._specimens)
