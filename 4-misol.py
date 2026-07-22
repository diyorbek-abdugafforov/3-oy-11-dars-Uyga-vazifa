matritsa = [
    [3, 7, 2],
    [8, 1, 5],
    [4, 6, 9]
]

eng_katta_yigindi = 0
eng_katta_qator_nomeri = 0
qator_nomeri = 1
for qator in matritsa:
    qator_yigindisi = 0
    for son in qator:
        qator_yigindisi += son
    print(f"{qator_nomeri}-qator: {qator_yigindisi}")
    if qator_nomeri == 1 or qator_yigindisi>eng_katta_yigindi:
        eng_katta_yigindi=qator_yigindisi
        eng_katta_qator_nomeri=qator_nomeri
    qator_nomeri+=1
print(f"Eng katta: {eng_katta_qator_nomeri}-qator ({eng_katta_yigindi})")