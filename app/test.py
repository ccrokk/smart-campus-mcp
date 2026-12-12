import sys

student_id = 10567
average_grade = 86.75
temperature_reading = -12


# Compare the shallow memory size of the values created above.
sample_values = [
    ('int', student_id),
    ('float', average_grade),
    ('float', temperature_reading),
]

print(f"{'Data type':10} {'Value':12} {'Memory size'}")
print('-' * 38)

for data_type, value in sample_values:
    print(f'{data_type:10} {value!r:12} {sys.getsizeof(value):>4} bytes')