"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()
    for ma in ["HS-111", "HS-222", "HS-333"]:
        q.enqueue(ma)

    # Bệnh nhân cuối hàng rời đi
    assert q.roi_hang("HS-333") is True
    assert q.to_list() == ["HS-111", "HS-222"]
    assert q.size() == 2
    assert q.head.value == "HS-111"
    assert q.tail.value == "HS-222"
    assert q.tail.next is None

    # Thêm bệnh nhân mới: nếu tail còn trỏ vào node đã rời hàng thì HS-444 sẽ mất
    q.enqueue("HS-444")
    assert q.to_list() == ["HS-111", "HS-222", "HS-444"]
    assert q.size() == 3
    assert q.tail.value == "HS-444"


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()
    for ma in ["HS-111", "HS-222", "HS-333"]:
        q.enqueue(ma)

    # Bệnh nhân đầu hàng rời đi
    assert q.roi_hang("HS-111") is True
    assert q.to_list() == ["HS-222", "HS-333"]
    assert q.size() == 2
    assert q.head.value == "HS-222"
    assert q.tail.value == "HS-333"

    # Người đứng đầu mới phải là HS-222
    assert q.dequeue() == "HS-222"