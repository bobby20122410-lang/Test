class HocSinh:
    def __init__(self, ho_ten, dia_chi, chieu_cao, can_nang, hoc_luc):
        self.ho_ten = ho_ten
        self.dia_chi = dia_chi
        self.chieu_cao = chieu_cao
        self.can_nang = can_nang
        self.hoc_luc = hoc_luc
    def cap_nhap_dia_chi(self, dia_chi_moi):
        self.dia_chi = dia_chi_moi
    def kham_suc_khoe(self, chieu_cao_moi, can_nang_moi):
        self.chieu_cao = chieu_cao_moi
        self.can_nang = can_nang_moi
    def cap_nhap_hoc_luc(self, dia_chi_moi):
        self.dia_chi = dia_chi_moi
    def xuat_thong_tin(self):
        print(f"Họ tên: {self.ho_ten}")
        print(f"Địa chỉ: {self.dia_chi}")
        print(f"Chiều cao: {self.chieu_cao}")
        print(f"Cân nặng: {self.can_nang}")
        print(f"Học lực: {self.hoc_luc}")
ho_ten = input("Nhập họ và tên: ")
dia_chi = input("Nhập địa chỉ: ")
chieu_cao = float(input("Nhập chiều cao: "))
can_nang = float(input("Nhập cân nặng: "))
hoc_luc = input("Nhập học lực: ")
hs = HocSinh(ho_ten, dia_chi, chieu_cao, can_nang, hoc_luc)
hs.xuat_thong_tin()
dia_chi_moi = input("Nhập địa chỉ mới: ")
chieu_cao_moi = float(input("Nhập chiều cao mới:    "))
can_nang_moi = float(input("Nhập cân nặng mới: "))
hoc_luc_moi = input("Nhập học lực_mới: ")
hs.xuat_thong_tin()





