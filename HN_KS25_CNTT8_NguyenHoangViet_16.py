class DeliveryOrder:
    def __init__(self, id, customer_name, delivery_address, distance_km, cost_per_km, package_weight, extra_fee):
        self.__id = id
        self.__customer_name = customer_name
        self.__delivery_address = delivery_address
        self.__distance_km=distance_km
        self.__cost_per_km = cost_per_km
        self.__package_weight = package_weight
        self.__extra_fee = extra_fee
        self.__total_delivery_fee = 0
        self.__delivery_type = ""
        self.calculate_delivery_fee()
        self.classify_delivery()

    @property
    def id(self):
        return self.__id

    @property
    def customer_name(self):
        return self.__customer_name
    @customer_name.setter
    def customer_name(self, value):
        self.__customer_name = value

    @property
    def delivery_address(self):
        return self.__delivery_address
    @delivery_address.setter
    def delivery_address(self, value):
        self.__delivery_address = value

    @property
    def distance_km(self):
        return self.__distance_km
    @distance_km.setter
    def distance_km(self, value):
        self.__distance_km = value

    @property
    def cost_per_km(self):
        return self.__cost_per_km
    @cost_per_km.setter
    def cost_per_km(self, value):
        self.__cost_per_km = value

    @property
    def package_weight(self):
        return self.__package_weight
    @package_weight.setter
    def package_weight(self, value):
        self.__package_weight = value

    @property
    def extra_fee(self):
        return self.__extra_fee
    @extra_fee.setter
    def extra_fee(self, value):
        self.__extra_fee = value

    @property
    def total_delivery_fee(self):
        return self.__total_delivery_fee

    @property
    def delivery_type(self):
        return self.__delivery_type

    def __str__(self):
        return f"{self.id:<10}{self.customer_name:<20}{self.delivery_address:<20}{self.distance_km:<20}{self.cost_per_km:<20}{self.package_weight:<20}{self.extra_fee:<20}{self.total_delivery_fee:<20}{self.delivery_type:<10}"

    def calculate_delivery_fee(self):
        fee = self.distance_km * self.cost_per_km + self.extra_fee
        if fee > 0:
            self.__total_delivery_fee = fee
        else:
            self.__total_delivery_fee = 0

    def classify_delivery(self):
        if self.total_delivery_fee <= 0:
            self.__delivery_type = "Gan"
        elif self.total_delivery_fee <50000:
            self.__delivery_type = "Gan"
        elif self.total_delivery_fee<150000:
            self.__delivery_type = "Trung binh"
        elif self.total_delivery_fee<500000:
            self.__delivery_type = "Xa"
        else:
            self.__delivery_type = "Rat xa"


class DeliveryOrderManager:
    def __init__(self):
        self.orders = []
    def check_id(self, id):
        return any(order.id==id for order in self.orders)
    def find_order(self, id):
        for order in self.orders:
            if order.id==id:
                return order
        return None
    def show_all(self):
        if not self.orders:
            print("Danh sach rong")
            return
        print(f"{'ID':<10}{'Ten khach hang':<20}{'Dia chi giao hang':<20}{'Khoang cach':<20}{'Don gia':<20}{'Khoi luong':<20}{'Phu phi':<20}{'Phi giao hang':<20}{'Phan loai':<10}")
        print("-" * 160 )
        for order in self.orders:
            print(order)

    def add_order(self):
        id = input("Nhap id khach hang: ").strip()
        if not id:
            print("ID khong duoc de trong")
            return
        if self.check_id(id):
            print("ID da ton tai")
            return
        customer_name = input("Nhap ten khach hang: ").strip().upper()
        if not customer_name:
            print("Khong duoc de trong")
            return
        delivery_address = input("Nhap dia chi giao hang: ").strip()
        if not delivery_address:
            print("Khong duoc de trong")
            return
        try:
            distance_km = float(input("Nhap khoang cach: "))
            cost_per_km = float(input("Nhap don gia: "))
            package_weight = float(input("Nhap khoi luong hang: "))
            extra_fee = float(input("Nhap phu phi: "))
            if distance_km<0 or cost_per_km<0 or package_weight<0 or extra_fee<0:
                print("Cac gia tri phai lon hon hoac bang 0")
                return
        except ValueError:
            print("Loi dinh dang")
            return
        order = DeliveryOrder(id, customer_name, delivery_address, distance_km, cost_per_km, package_weight, extra_fee)
        self.orders.append(order)
        print("Them don giao hang thanh cong")

    def update_order(self):
        id = input("Nhap id don giao hang can cap nhat: ").strip()
        order = self.find_order(id)
        if not order:
            print("Khong tim thay don giao hang")
            return
        customer_name = input("Ten khach hang moi: ").strip()
        if customer_name:
            order.customer_name = customer_name.upper()
        delivery_address = input("Dia chi giao hang moi: ").strip()
        if delivery_address:
            order.delivery_address = delivery_address
        distance_km = input("Khoang cach moi ").strip()
        if distance_km:
            try:
                distance_km = float(distance_km)
                if distance_km < 0:
                    print("Gia tri phai lon hon hoac bang 0")
                    return
                order.distance_km = distance_km
            except ValueError:
                print("Loi dinh dang")
                return
        cost_per_km = input("Don gia moi: ").strip()
        if cost_per_km:
            try:
                cost_per_km = float(cost_per_km)
                if cost_per_km < 0:
                    print("Gia tri phai lon hon hoac bang 0")
                    return
                order.cost_per_km = cost_per_km
            except ValueError:
                print("Loi dinh dang")
                return
        package_weight = input("Khoi luong moi : ").strip()
        if package_weight:
            try:
                package_weight = float(package_weight)
                if package_weight < 0:
                    print("Gia tri phai lon hon hoac bang 0")
                    return
                order.package_weight = package_weight
            except ValueError:
                print("Loi dinh dang")
                return
        extra_fee = input("Phu phi moi: ").strip()
        if extra_fee:
            try:
                extra_fee = float(extra_fee)
                if extra_fee < 0:
                    print("Gia tri phai lon hon hoac bang 0")
                    return
                order.extra_fee = extra_fee
            except ValueError:
                print("Loi dinh dang")
                return
        order.calculate_delivery_fee()
        order.classify_delivery()
        print("Cap nhat thanh cong")

    def delete_order(self):
        id = input("Nhap id don giao hang can xoa: ").strip()
        order = self.find_order(id)
        if not order:
            print("Khong tim thay don giao hang")
            return
        self.orders.remove(order)
        print("Xoa thanh cong")
        choice = input("Ban co chac chan muon xoa khong: ").upper()
        if choice == "Y":
            self.orders.remove(order)
            print("Xoa thanh cong")
        elif choice == "N":
            return
        else:
            print("Lua chon khong hop le")
            return
        

    def search_order(self):
        id = input("Nhap id can tim kiem: ").strip()
        order = self.find_order(id)
        if not order:
            print("Khong tim thay don hang")
            return
        
        

ac = DeliveryOrderManager()

while True:
    print(
        """
1. Hien thi danh sach don giao hang
2. Them don giao hang moi 
3. Cap nhat don giao hang
4. Xoa don giao hang
5. Tim kiem don giao hang
6. Thoat
"""
    )
    choice = input("Nhap lua chon cua ban: ").strip()
    if choice == "1":
        ac.show_all()
    elif choice == "2":
        ac.add_order()
    elif choice == "3":
        ac.update_order()
    elif choice == "4":
        ac.delete_order()
    elif choice == "5":
        ac.search_order()    
    elif choice == "6":
        print("Thoat chuong trinh")
        break
    else:
        print("Lua chon khong hop le")