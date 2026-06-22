from abc import ABC, abstractmethod

class BaseVehicle(ABC):
    def __init__(self, plate):
        self.__odometer = 0
        self.plate = plate

    @property
    def odometer(self):
        return self.__odometer

    @abstractmethod
    def calculate_efficiency(self):
        pass

    def drive(self, distance):
        if distance > 0:
            self.__odometer += distance
        
        print("Lỗi: Khoảng cách di chuyển phải lớn hơn 0")
        return None

    def __lt__(self, other):
        if isinstance(other, BaseVehicle):
            return self.__odometer < other.__odometer
        
        return NotImplemented
    
    @staticmethod
    def validate_license_plate(plate: str):
        if (len(plate) == 9 and plate.startswith("29")):
            return True
        
        return None

class AutonomousFeature:
    def calculate_efficiency(self):
            result = 95.0
    
class ElectricBus(BaseVehicle):
    def __init__(self, plate):
        super().__init__(plate)

    def calculate_efficiency(self):
        result = 100 - (self.odometer * 0.005)

        if (result < 50):
            result = 50.0

class RoboBus(ElectricBus, AutonomousFeature):
    def __init__(self, plate):
        super().__init__(plate)

    def calculate_efficiency(self):
        result = (ElectricBus.calculate_efficiency() + AutonomousFeature.calculate_efficiency()) / 2

def menu():
    print("""
===== SMART TRANSIT MENU =====
1. Khởi tạo & Đăng ký xe lai RoboBus mới
2. Giả lặp vận hành & Kiểm tra hiệu suất""")
    
def main():
    current_vehicle = None

    while True:
        menu()

        choice = input("Chọn chức năng (1-2): ").strip()

        match choice:
            case "1":
                print("--- KHỞI TẠO XE LAI ROBOBUS ---")
                plate = input("Yêu cầu nhập biển số xe: ").strip().upper()

                if (BaseVehicle.validate_license_plate(plate)):
                    print("\n[Thành công]: Khởi tạo phương tiện RoboBus thành công!")
                    print("[MRO Architecture]: RoboBus -> ElectricBus -> BaseVehicle -> AutonomousFeature -> object")
                    current_vehicle = RoboBus(plate)
                else:
                    print("Lỗi: Bắt đầu bằng Chữ 29 và có 9 ký tự")
            case "2":
                if (not current_vehicle):
                    print("Chưa có xe khởi tạo cần phải khởi tạo!!")
                    continue
                
                print("--- GIẢ LẬP VẬN HÀNH PHƯƠNG TIỆN ---")
                try:
                    distance = int(input("Nhập số km di chuyển mới phát sinh: "))

                    if (BaseVehicle.drive(current_vehicle, distance)):
                        print("[Thành công]: Cập nhật lộ trình xe thành công.")

                except ValueError:
                    print("Lỗi: Phải nhập số nguyên dương!!")

            case "0":
                print("Thoát chương trình!!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ!!")

if __name__ == "__main__":
    main()