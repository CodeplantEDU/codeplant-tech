from main import compare, step_state

assert step_state(33_000, False) is False
assert step_state(33_000, True) is True
for raw, previous, expected in [
    (36_000, False, True),
    (35_999, False, False),
    (30_000, True, False),
    (30_001, True, True),
    (0, True, False),
    (65_535, False, True),
]:
    assert step_state(raw, previous) is expected

inputs = [29_000, 33_000, 32_000, 34_000, 32_000, 36_000, 33_000, 32_000, 30_000]
state = False
single_results = []
hysteresis_results = []
for raw in inputs:
    single, state = compare(raw, state)
    single_results.append(int(single))
    hysteresis_results.append(int(state))

assert single_results == [0, 1, 0, 1, 0, 1, 1, 0, 0]
assert hysteresis_results == [0, 0, 0, 0, 0, 1, 1, 1, 0]
print("PASS: inclusive thresholds, startup OFF, hold state, comparison trace")
