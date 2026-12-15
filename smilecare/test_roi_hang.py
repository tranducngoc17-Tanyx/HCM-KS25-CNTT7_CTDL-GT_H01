"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục smilecare: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("BN01")
    q.enqueue("BN02")
    q.enqueue("BN03")

    # Bệnh nhân cuối hàng rời hàng
    assert q.roi_hang("BN03") is True

    # Kiểm tra tail và số lượng
    assert q.tail.value == "BN02"
    assert q.tail.next is None
    assert q._size == 2


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()

    q.enqueue("BN01")
    q.enqueue("BN02")
    q.enqueue("BN03")

    # Bệnh nhân đầu hàng rời hàng
    assert q.roi_hang("BN01") is True

    # Kiểm tra head và số lượng
    assert q.head.value == "BN02"
    assert q.tail.value == "BN03"
    assert q._size == 2
