import bisect
import heapq

scores = {"doc1": 0.31, "doc2": 0.92, "doc3": 0.77, "doc4": 0.88, "doc5": 0.12}
print(heapq.nlargest(3, scores, key=scores.get))       # the top 3, without sorting everything
print(heapq.nsmallest(1, scores.values()))

thresholds = [0.3, 0.6, 0.85]                          # a sorted list
labels = ["weak", "fair", "good", "great"]
for s in [0.1, 0.7, 0.9]:
    print(s, labels[bisect.bisect(thresholds, s)])     # binary search: where would s go?
bisect.insort(thresholds, 0.5)                         # insert and keep it sorted
print(thresholds)
