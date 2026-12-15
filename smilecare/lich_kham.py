"""Mục 4.3 và 4.4: danh sách lịch khám trong ngày, có nút Hoàn tác và Làm lại."""

class ArrayStack:

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichKham:
    def __init__(self):
        self.ds_kham = []             
        self._lich_su = ArrayStack()  
        self._lam_lai = ArrayStack()   

    def dat_kham(self, ma_ho_so):
        self.ds_kham.append(ma_ho_so)
        self._lich_su.push(("dat", ma_ho_so))
        self._lam_lai = ArrayStack()

    def huy_kham(self, ma_ho_so):
        for i, ma in enumerate(self.ds_kham):
            if ma == ma_ho_so:
                self.ds_kham.pop(i)
                self._lich_su.push(("huy", ma_ho_so, i))
                self._lam_lai = ArrayStack()
                return True
        return False

    def hoan_tac(self):
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        if thao_tac[0] == "dat":
            _, ma_ho_so = thao_tac
            self.ds_kham.pop()
        else:
            _, ma_ho_so, vi_tri = thao_tac
            self.ds_kham.insert(vi_tri, ma_ho_so)
        self._lam_lai.push(thao_tac)
        return ma_ho_so

    def lam_lai(self):
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        if thao_tac[0] == "dat":
            _, ma_ho_so = thao_tac
            self.ds_kham.append(ma_ho_so)
        else:
            _, ma_ho_so, vi_tri = thao_tac
            self.ds_kham.pop(vi_tri)
        self._lich_su.push(thao_tac)
        return ma_ho_so
