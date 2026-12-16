"""Distinguish a terminal state from a time limit

A one-step update estimates a target from the observed reward and the predicted continuation. At a genuine terminal state the continuation has no value. If a simulator simply stopped collecting because its time budget expired, continuation can remain relevant.

With unit reward and next-state estimate five, the two targets differ by 4.5. The time-limit rule assumes an ongoing task and the last true observation before reset. In a finite-horizon task where reaching the deadline is itself the objective boundary, make that part of the state and terminal definition.
"""


def target(reward, next_value, terminated, gamma=0.9):
    return reward if terminated else reward + gamma * next_value


terminal = target(1, 5, True)
cutoff = target(1, 5, False)
print(terminal, cutoff)
assert terminal == 1 and cutoff == 5.5
