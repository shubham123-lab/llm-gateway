class Cache:

    def __init__(self):
        self._store = {}
        self.hits = 0
        self.misses = 0

    def _normalize(self, prompt):
        return prompt.strip().lower()

    def get(self, prompt):
        key = self._normalize(prompt)

        if key in self._store:
            self.hits += 1
            return self._store[key]

        self.misses+=1

        return  None

    def set(self, prompt, response):
        key = self._normalize(prompt)
        self._store[key] = response

