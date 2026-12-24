---
title: Ghi chú
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/notes.md
source_hash: "5137b754"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Bernard Welch đưa ra số bậc tự do gần đúng của một tổ hợp các phương sai vào năm 1947 [@welch1947]. Ông mở rộng phép so sánh hai giá trị trung bình sang trường hợp nhiều phương sai khác nhau. Franklin Satterthwaite đã tìm ra cùng công thức đó một năm trước, cho các ước lượng của các thành phần phương sai [@satterthwaite1946]. GUM tiếp nhận nó năm 1993 cho hệ số phủ của một bảng ngân sách [@jcgm2008gum]. Bản bổ sung năm 2008 của GUM về phương pháp Monte Carlo cho các khoảng phủ mà không cần $k$ nào [@jcgm2008mc].
:::

::: note {for=history}
Công thức dạng đóng cho trọng lực trên một elipxoit đang quay là của Carlo Somigliana. Hệ Quy chiếu Trắc địa 1980 đã chọn nó cùng các hằng số của hệ [@moritz2000], và WGS 84 giữ nó với các hằng số riêng [@nima2000]. Bản đồ nhiễu trọng lực dùng ở đây, GGMplus, ra đời năm 2013 [@hirt2013]. Nó kết hợp trọng lực đo từ vệ tinh và trên mặt đất với hình dạng của địa hình.
:::

## Đi tiếp về đâu

Mô hình trọng lực chuẩn là bước đầu tiên của trắc địa vật lí, ngành vẽ bản đồ trường trọng lực của Trái Đất từ vệ tinh và trọng lực kế. Các hệ quy chiếu GRS80 [@moritz2000] và WGS 84 [@nima2000] cố định elipxoit mà bản đồ và điện thoại dùng. Phân bố $t$ và các khoảng của nó được suy ra trong math3:S22, Chương 9. Phân bố của một phương sai mẫu, từ đó suy ra @eq:rpt-uu, được bàn trong math3:P2, Chương 5.

## Các sách khác

GUM [@jcgm2008gum] cho các quy tắc của chương này trong Mục 7 và Phụ lục G. Phụ lục E của nó chứa bảng độ bất định của một độ bất định. Taylor [@taylor1997] làm tròn một độ bất định tới một chữ số có nghĩa, hoặc hai khi chữ số đầu là 1, trong Mục 2.2 của ông. Quy tắc hai chữ số an toàn hơn khi người khác sẽ tính toán với kết quả của bạn. VIM [@jcgm2012vim] định nghĩa độ bất định mở rộng, hệ số phủ, khoảng phủ và xác suất phủ, mỗi khái niệm trong vài dòng.
