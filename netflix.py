from datetime import datetime

class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str, password: str):
        self.email = email
        self.__plan = "Basic"
        self.profiles = []
        self.password = password

    @property
    def password(self) -> str:
        return "********"

    @password.setter
    def password(self, new_password: str):
        if len(new_password) < 6:
            raise ValueError("Mat khau qua ngan! Do dai mat khau phai tu 6 ky tu tro len.")
        self._NetflixAccount__password = new_password

    @property
    def plan(self) -> str:
        return self.__plan

    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int):
        if new_limit < 0:
            print("Gioi han so luong profile khong the la so am!")
            return
        cls.max_profiles = new_limit

    def add_profile(self, profile_name: str):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(f"Da dat gioi han so luong Profile ({NetflixAccount.max_profiles}) tren tai khoan nay.")
        else:
            self.profiles.append(profile_name)
            print(f"Da them nguoi xem '{profile_name}' thanh cong.")

    def upgrade_plan(self, new_plan: str):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nang cap goi cuoc thanh cong! Goi hien tai cua ban la: {self.__plan}.")
        else:
            print(f"Goi cuoc '{new_plan}' khong hop le. Vui long chon: Basic, Standard hoac Premium.")

    def display_info(self):
        print("\n--- THONG TIN TAI KHOAN NETFLIX ---")
        print(f"Nen tang: {self.platform_name}")
        print(f"Email:    {self.email}")
        print(f"Mat khau: {self.password}")
        print(f"Goi cuoc: {self.plan}")
        print(f"Profiles: {', '.join(self.profiles) if self.profiles else '[Trong]'}")
        print("-" * 35)


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Dang ky tai khoan moi")
        print("2. Xem thong tin tai khoan")
        print("3. Them nguoi xem")
        print("4. Nang cap goi cuoc")
        print("5. Cap nhat chinh sach Netflix (Admin Only)")
        print("6. Thoat chuong trinh")
        print("===================================")
        
        choice = input("Chon chuc nang (1-6): ").strip()

        if choice == "1":
            print("\n--- DANG KY TAI KHOAN ---")
            email = input("Nhap Email: ").strip()
            
            if not NetflixAccount.validate_email(email):
                print("Loi: Email khong hop le, vui long chua ky tu '@' va '.'.")
                continue
                
            password = input("Nhap Mat khau (Toi thieu 6 ky tu): ").strip()
            
            try:
                current_account = NetflixAccount(email, password)
                print(f"Dang ky thanh cong tai khoan Netflix cho email: {email}!")
            except ValueError as e:
                print(f"Loi bao mat: {e}")

        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("Canh bao: Vui long dang ky tai khoan truoc (Chuc nang 1).")
                continue

            if choice == "2":
                current_account.display_info()

            elif choice == "3":
                print("\n--- THEM NGUOI XEM (PROFILE) ---")
                print(f"Gioi han toi da hien tai: {NetflixAccount.max_profiles} profiles.")
                p_name = input("Nhap ten nguoi xem moi: ").strip()
                if p_name:
                    current_account.add_profile(p_name)
                else:
                    print("Tên người xem không được để trống!")

            elif choice == "4":
                print("\n--- NANG CAP GOI CUOC ---")
                print("Cac goi hien co: Basic | Standard | Premium")
                new_plan = input("Nhap ten goi cuoc muon doi: ").strip()
                current_account.upgrade_plan(new_plan)

        elif choice == "5":
            print("\n--- CAP NHAT CHINH SACH NETFLIX (ADMIN ONLY) ---")
            try:
                new_limit = int(input("Nhap so luong Profile toi da moi cho toan cau: ").strip())
                NetflixAccount.update_max_profiles(new_limit)
                print(f"He thong: Da cap nhat gioi han Profile toan he thong thanh [{NetflixAccount.max_profiles}].")
            except ValueError:
                print("Loi: Vui long nhap vao mot so nguyen hop le!")

        elif choice == "6":
            print("Cam on ban da su dung he thong quan ly Netflix Account. Tam biet!")
            break
        else:
            print("Lua chon khong hop le! Vui long nhap so tu 1 doan 6.")


if __name__ == "__main__":
    main()
