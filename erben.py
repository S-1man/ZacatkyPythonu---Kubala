with open("lavice.txt", "r", encoding="utf-8") as f:
    text = f.read()

slova = text.split()
print("pocet slov v textu", len(slova))

text_bez_mezer = text.replace(" ","").replace("\n", "")

pocty_pismen = {}

for pismeno in text_bez_mezer:
    if pismeno in pocty_pismen:
        pocty_pismen[pismeno] += 1
    else:
        pocty_pismen[pismeno] = 1



text_bez_mezer = text.replace(" ", "").replace("\n", "")
pocty_pismen = {}

for pismeno in text_bez_mezer:
    if pismeno in pocty_pismen:
        pocty_pismen[pismeno] += 1
    else:
        pocty_pismen[pismeno] = 1

serazena_pismena = sorted(pocty_pismen.items(), key=lambda x: x[1], reverse=True)

print("\nNejčastější písmena:")
for pismeno, pocet in serazena_pismena[:10]:
    print(pismeno, pocet)