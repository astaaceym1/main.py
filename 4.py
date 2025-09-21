m = float(input("Введіть масу пирога в кг: "))

total_mass_g = m * 1000

apples_g = total_mass_g * 0.60

dough_g = total_mass_g - apples_g

flour_g = dough_g * 0.70

print(f'Маса борошна в пирозі: {flour_g:.1f} г')
