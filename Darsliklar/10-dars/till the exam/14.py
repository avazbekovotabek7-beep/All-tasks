import os
os.system("cls")

def sonni_bo_lish(a, b):
    try:
        natija = a / b
        print(f"Natija: {natija}")

    except ZeroDivisionError:
        # Nolga bo'linganda
        print("❌ Nolga bo'lib bo'lmaydi!")

    except TypeError:
        # Noto'g'ri tip berilganda (masalan, string + int)
        print("❌ Faqat sonlar bilan ishlayman!")

    except Exception as e:
        # Boshqa barcha kutilmagan xatolar
        print(f"❌ Kutilmagan xato: {e}")

# Sinov:
sonni_bo_lish(10, 2)    # ✅ Natija: 5.0
sonni_bo_lish(10, 0)    # ❌ Nolga bo'lib bo'lmaydi!
sonni_bo_lish("a", 2)  # ❌ Faqat sonlar bilan ishlayman!