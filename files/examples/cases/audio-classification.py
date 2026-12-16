"""Turn overlapping detections into events

A stream is divided into two-second windows starting once per second. A single sustained sound can activate many consecutive windows. For an event counter, merge touching positive intervals before counting them. This exercise uses seconds from the beginning of the recording and a threshold of 0.6.

The first three windows combine into one four-second interval. The final detection becomes a second event. Change the comparison to strict overlap and add a window that only touches a boundary. For a real counter estimate the minimum gap from annotations. A long merge tolerance can erase separate short events.
"""

scores = [0.8, 0.75, 0.64, 0.3, 0.2, 0.9]
events = []
for start, score in enumerate(scores):
    if score < 0.6:
        continue
    end = start + 2
    if events and start <= events[-1][1]:
        events[-1][1] = end
    else:
        events.append([start, end])
print(events)
assert events == [[0, 4], [5, 7]]
