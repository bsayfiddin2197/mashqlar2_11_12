# 1
tub_sonlar = tuple(
    n for n in range(2, 31)
    if all(n % d != 0 for d in range(2, int(n**0.5) + 1))
)
print(tub_sonlar)

# 2
lst = [-5, 3, 0, 8, -2, 11]

musbatlar = tuple(x for x in lst if x > 0)
print(musbatlar)

# 3
juftliklar = tuple((n, n*n) for n in range(1, 16))
print(juftliklar)

# 4
matn = "Python tuple comprehension misoli"

oxirgi_harflar = tuple(soz[-1] for soz in matn.split())
print(oxirgi_harflar)

# 5
sonlar = list(range(1, 21))

toq_indeks_kv = tuple(sonlar[i]**2 for i in range(len(sonlar)) if i % 2 == 1)
print(toq_indeks_kv)
