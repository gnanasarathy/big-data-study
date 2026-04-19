from mrjob.job import MRJob
import re

# Regular expression to find words
WORD_RE = re.compile(r"[\w']+")

class MRWordCount(MRJob):

    # The Mapper: splits lines into words and yields (word, 1)
    def mapper(self, _, line):
        for word in WORD_RE.findall(line):
            yield (word.lower(), 1)

    # The Reducer: receives (word, [1, 1, 1...]) and sums the list
    def reducer(self, word, counts):
        yield (word, sum(counts))

if __name__ == '__main__':
    MRWordCount.run()