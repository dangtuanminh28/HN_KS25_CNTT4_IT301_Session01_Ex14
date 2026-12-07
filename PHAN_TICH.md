# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `top_k_v1(sales, k)` | danh sách list sales chứa các dict "code": str, "sold": int, k: int | VD:k = 3 -> [('SP03', 120), ('SP01', 95), ('SP05', 95)]| Bẫy 1: Giữ nguyên thứ tự trong sales <br> Bẫy 2: trả về len(sales) sản phẩm đã xếp hạng <br> Bẫy 3: (k <= 0>) Trả về [] <br> Bẫy 4: (sales == []) Trả về [] <br> Bẫy 5: Thứ tự trong sales giữ nguyên|
| `top_k_v2(sales, k)` | danh sách list sales chứa các dict "code": str, "sold": int, k: int | Giống top_k_v1(sales, k) | Giống top_k_v1(sales, k) |
| `top_message(sales, k)` | danh sách list sales chứa các dict "code": str, "sold": int, k: int | Trả về chuỗi thông báo | Bẫy 1: Liệt kê các sản phẩm đăng trước lên trước <br> Bẫy 2: (k > len(sales)): Ghi đúng số lượng <br> Bẫy 3: (k <= 0): "Số sản phẩm cần xếp hạng phải lớn hơn 0" <br> Bẫy 4: (sales == [] và k > 0): "Gian hàng chưa bán được sản phẩm nào" <br> Bẫy 5: Thứ tự trong sales giữ nguyên|

## 2. Giải pháp 1: sorted()
- Ý tưởng: Dùng sorted() để tạo list mới không làm đổi thứ tự list gốc
- Minh họa trên ví dụ ở mục 1: (k = 3) 
    + Danh sách gốc có 6 sản phẩm: SP01 (95), SP02 (40), SP03 (120), SP04 (7), SP05 (95), SP06 (60)
    + Sắp xếp bản sao giảm dần theo sold (giữ thứ tự khi bằng nhau): SP03 (120), SP01 (95), SP05 (95), SP06 (60), SP02 (40), SP04 (7)
    + Lấy 3 phần tử đầu: [('SP03', 120), ('SP01', 95), ('SP05', 95)]
- Mã giả:
```
HÀM top_k_v1(sales, k):
    NẾU k <= 0 HOẶC sales rỗng THÌ:
        TRẢ VỀ []
    ranked <- sắp_xếp_bản_sao(sales, khóa = -product["sold"])
    TRẢ VỀ [(p["code"], p["sold"]) VỚI MỖI p TRONG ranked[0 : k]]
```
## 3. Giải pháp 2: Duy trì list best
- Ý tưởng: Duyệt từng sản phẩm kèm vị trí gốc, loại sớm các sản phẩm không đủ tốt khi list đã đủ k phần tử
- Minh họa trên ví dụ ở mục 1: (k = 3)
    + SP01 (95) vào đầu danh sách best
    + SP02 (40) xếp sau SP01; SP03 (120) xếp đầu danh sách, lúc này best đủ 3 phần tử
    + SP04 (7) bị bỏ qua vì 7 <= 40; SP05 (95) đẩy SP02 (40) ra khỏi top 3 và đứng sau SP01 (95); SP06 (60) bị bỏ qua vì 60 <= 40
    + Ánh xạ best sang (code, sold) được [('SP03', 120), ('SP01', 95), ('SP05', 95)]
- Mã giả:
```
HÀM top_k_v2(sales, k):
    NẾU k <= 0 HOẶC sales rỗng THÌ:
        TRẢ VỀ []
    best <- []
    VỚI MỖI (position, product) TRONG enumerate(sales) THÌ:
        sold <- product["sold"]
        NẾU độ_dài(best) == k VÀ sold <= sales[best[-1]]["sold"] THÌ:
            TIẾP TỤC
        index <- độ_dài(best)
        KHI index > 0 VÀ (sales[best[index - 1]]["sold"] < sold HOẶC
            (sales[best[index - 1]]["sold"] == sold VÀ best[index - 1] > position)) THÌ:
            index <- index - 1
        chèn_vào(best, index, position)
        NẾU độ_dài(best) > k THÌ:
            xóa_cuối(best)
    TRẢ VỀ [(sales[p]["code"], sales[p]["sold"]) VỚI MỖI p TRONG best]
```
## 4. Đo thời gian bằng timeit

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---|---|---|
|200.000 | 0.0573s | 0.0306s
|200.000 | 0.0995s | 0.0309s
|200.000 | 0.0644s | 1.1064s

Phiên bản Python và máy đo: Python 3.13.13

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n log n), không phụ thuộc k | O(n log k)|
| Bộ nhớ phụ (Big-O) | O(n) | O(k)|
| Kết quả đo | 0.05s mọi k (dữ liệu ngẫu nhiên) | 0,007 s (k = 3) <br> 0,007 s (k = 100) <br> 0,012 s (k = 2.000)|
| Dễ đọc, dễ bảo trì | Dễ đọc, khi biết sorted()| Ngắn gọn, khi biết heapq.nlargest |
| Phù hợp với bối cảnh | Khi xem toàn bộ bảng | Khi k nhỏ (3, 10), là trường hợp của phần lớn người bán |

Giải pháp 2: Vì Phần lớn người bán chỉ xem k = 3 hoặc 10, khi đó giải pháp 2 gần O(n), dùng O(k) bộ nhớ thay vì O(n)

## 6. Chạy tay

| Sản phẩm được xét | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| SP01 | [SP01 95]| Giữ {SP01}, chưa đủ 3 nên thêm
| SP02 (40) | [SP01 95, SP02 40] | Giữ {SP01, SP02}, chưa đủ 3 nên thêm
| SP03 (120) | [SP03 120, SP01 95, SP02 40]	| Giữ {SP01, SP02, SP03}, đỉnh = SP02 (40)
| SP04 (7) | [SP03 120, SP01 95, SP02 40, SP04 7] | 7 < 40 nên bỏ
| SP05 (95)	| [SP03 120, SP01 95, SP05 95, SP02 40, SP04 7]	| 95 > 40 nên thay SP02, giữ {SP01, SP03, SP05}, đỉnh = SP05
| SP06 (60) | [SP03 120, SP01 95, SP05 95, SP06 60, SP02 40, SP04 7] | 60 < 95 nên bỏ
Kết quả | Cắt 3 đầu: SP03, SP01, SP05 | Sắp giảm dần 3 sản phẩm đang giữ: SP03, SP01, SP05