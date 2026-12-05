from hw_06_08 import lenght_run
from hw_06_08 import range_totals

# H2.1

def test_p1_duplicate_counts_preserved():
    values = [1, 2, 2, 3, 3, 3, 2, 1]
    threshold = 1

    assert lenght_run(values, threshold) == 4

def test_p1_duplicates_vs_sets():
    values_duplicate = [5, 5, 5, 5] 
    threshold = 4

    assert lenght_run(values_duplicate, threshold) == 4

def test_p2_range_totals_contract():
    

