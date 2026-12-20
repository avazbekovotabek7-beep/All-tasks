import os
os.system("cls")

class Pharmacy:
    def __init__(self, pharmacy_name: str, pharmacy_address: str) -> None:
        self.medicines = {}
        self.__cash_balance = 0.0
        self.__pharmacy_name = pharmacy_name
        self.__pharmacy_address = pharmacy_address
    def get_medicines_info(self) -> str:
        info = "Dorixonada mavjud dori-darmonlar:"
        for name, data in self.medicines.items():
            info += f"\n{name} - {data['price']} so'm, {data['quantity' ]} dona"
        return info

    def add_medicine(self, medicine: str, price: float, quantity: int) -> None:
        if medicine in self.medicines:
            self.medicines[medicine]["quantity"] += quantity
            self.medicines[medicine]["price"] = price
        else:
            self.medicines[medicine] = {"price": price, "quantity": quantity}
        print(f"{quantity} dona {medicine} dori qo'shildi.")

    def remove_medicine(self, medicine: str) -> None:
        if medicine in self.medicines:
            del self.medicines[medicine]
            print(f"{medicine} dori o'chirildi.")
        else:
            print(f"{medicine} dori topilmadi.")

    def add_money(self, amount: float):
        self .__cash_balance += amount
        print(f"Hisobga {amount} so'm qo'shildi. Joriy balans: {self .__cash_balance} so'm")

    def sell_medicine(self, medicine: str, quantity: int) -> None:
        if medicine not in self.medicines:
            print(f"{medicine} dori topilmadi.")
            return
        if self.medicines[medicine]["quantity"] < quantity:
            print(f"{medicine} dori yetarli emas.")
            return

        total = self.medicines[medicine]["price"] * quantity
        self.medicines[medicine]["quantity"] -= quantity
        print(f"{quantity} dona {medicine} dori sotildi. Jami: {total} so'm")
        self.add_money(total)

    def update_medicine_price(self, medicine: str, new_price: float) -> None:
        if medicine in self.medicines:
            self.medicines[medicine]["price"] = new_price
            print(f" {medicine} dori narxi yangilandi. Yangi narx: {new_price} so'm")
        else:
            print(f"{medicine} dori topilmadi.")

    def check_medicine_stock(self, medicine: str) -> int:
        if medicine in self.medicines:
            return self.medicines[medicine]["quantity"]
        return 0

    def total_medicines_value(self) -> float:
        total = sum(d["price"] * d["quantity"] for d in self.medicines.values())
        print(f"Dorixonadagi jami dorilar qiymati: {total} so'm")
        return total
    
    
    
dorixona = Pharmacy(pharmacy_name="Shifokor Dorixonasi", pharmacy_address="Toshkent, O'zbekiston")

dorixona.add_medicine(medicine="Paracetamol", price=2000, quantity=50)
{"Paracetamol": {"price" : 2000, "quantity" : 50}}

dorixona.add_medicine(medicine="Ibuprofen", price=3000, quantity=30)

print(dorixona.get_medicines_info())

dorixona.sell_medicine(medicine="Paracetamol", quantity=10)

print(dorixona.get_medicines_info())

dorixona.remove_medicine(medicine="Ibuprofen")

print(dorixona.get_medicines_info())

dorixona.update_medicine_price(medicine="Paracetamol", new_price=2500)

print(dorixona.check_medicine_stock(medicine="Paracetamol"))

dorixona.total_medicines_value()
