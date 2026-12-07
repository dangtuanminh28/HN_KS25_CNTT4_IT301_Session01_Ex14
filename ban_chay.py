"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""

def top_k_v1(sales, k):
    """Giải pháp 1: sắp xếp toàn bộ bản sao rồi cắt k phần tử đầu
    Ý tưởng: Dùng sorted() để tạo list mới không làm đổi thứ tự list gốc
    Độ phức tạp: Thời gian O(n log n), bộ nhớ phụ O(n) (không phụ thuộc k)
    """
    if k <= 0 or not sales:
        return []
    ranked = sorted(sales, key=lambda product: -product["sold"])
    return [(p["code"], p["sold"]) for p in ranked[:k]]


def top_k_v2(sales, k):
    """Giải pháp 2: giữ sẵn một list nhỏ gồm tối đa k chỉ số sản phẩm tốt nhất, chèn dần
    Ý tưởng: Duyệt từng sản phẩm kèm vị trí gốc, loại sớm các sản phẩm không đủ tốt khi list đã đủ k phần tử
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(k)
    """
    if k <= 0 or not sales:
        return []
    best = []
    for position, product in enumerate(sales):
        sold = product["sold"]
        if len(best) == k and sold <= sales[best[-1]]["sold"]:
            continue
        index = len(best)
        while index > 0 and (
            sales[best[index - 1]]["sold"] < sold
            or (sales[best[index - 1]]["sold"] == sold and best[index - 1] > position)): index -= 1
        best.insert(index, position)
        if len(best) > k:
            best.pop()
    return [(sales[p]["code"], sales[p]["sold"]) for p in best]


def top_message(sales, k):
    """Trả về thông báo bảng xếp hạng, dùng giải pháp 2."""
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."
    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."
    top = top_k_v2(sales, k)
    parts = ", ".join(f"{code} ({sold})" for code, sold in top)
    return f"Top {len(top)} bán chạy: {parts}"


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])