---
title: Khí thực
source: content/T1-thermal-physics/13-real-gases/index.md
source_hash: "bd359bf6"
translator: agent
reviewed_by: ""
---

::: figure fig:rgs-opening {fig=t1-13-opening width=1}
Cacbon điôxit dưới áp suất ở Belfast, năm 1869. (a) Ống của Thomas Andrews. Một con vít đẩy nước, nước đẩy thuỷ ngân, và thuỷ ngân ép khí vào một lòng ống thuỷ tinh mảnh như cây kim. Một bể nước giữ nhiệt độ. (b) Số đọc của ông ở năm nhiệt độ, ghi theo thể tích của một mol khí [@andrews1869]. Ở \qty{13.1}{°C}, thể tích sụt hẳn xuống tại \qty{49}{atm}. Ở \qty{31.1}{°C}, chuyện đó không bao giờ xảy ra.
:::

Trong một phòng thí nghiệm ở Belfast vào thập niên 1860, Thomas Andrews vặn một con vít thép và nhìn qua ô cửa kính vào một ống thuỷ tinh. Ống được hàn kín ở đầu trên, và lòng ống mảnh như cây kim. Một cột thuỷ ngân dâng lên trong ống, ép một ít cacbon điôxit vào chỗ mỗi lúc một hẹp. Quanh ống có nước chảy, giữ ở \qty{13}{°C}. Lúc đầu khí co lại đúng như một chất khí phải thế. Nhưng khi áp suất lên tới 49 lần áp suất không khí, một điều mới bắt đầu. Bên dưới phần khí đang co lại xuất hiện một chất lỏng trong suốt. Vặn thêm một vòng nữa, áp suất gần như không tăng, còn cột thuỷ ngân cứ dâng lên cho tới khi cả ống đầy chất lỏng.

Bây giờ ông cho nước ấm hơn chảy quanh ống, ở \qty{31.1}{°C}, và vặn vít lần nữa. Khí co lại, và co rất nhanh ở gần \qty{74}{atm}. Ông chờ mặt chất lỏng hiện ra, nhưng nó không đến. Ở \qty{85}{atm}, cacbon điôxit đã bị nén chặt gần bằng chất lỏng lúc trước. Trên suốt con đường ấy, không có lúc nào một chất khí biến thành chất lỏng (@fig:rgs-opening).

Bạn có thể gặp chính giới hạn ấy, viết bằng lời khác, trên bình khí của máy làm nước có ga. Dưới \qty{31}{°C}, trong bình có chất lỏng, và bạn nghe thấy nó khi lắc bình. Trên nhiệt độ ấy, không áp suất nào trên đời cho bạn hai lớp. Vì sao việc nén có tác dụng ở phía này của nhiệt độ ấy mà vô hiệu ở phía kia?

Khí lí tưởng của Chương 2 không giúp được gì. Phân tử của nó là những điểm chẳng cảm thấy gì ở nhau, nên có nén mãi nó cũng không hoá lỏng. Phân tử thật có kích thước, và chúng hút nhau. Trong chương này, bạn đưa cả hai điều đó vào phương trình của chất khí. Bước thứ nhất chỉnh lại phương trình một chút, cho chất khí không quá đặc. Bước thứ hai táo bạo hơn. Năm 1873, một thầy giáo người Hà Lan gói cả hai điều vào một phương trình ngắn với hai con số, và phương trình của ông đúng cho cả chất khí lẫn chất lỏng. Nó có một nhiệt độ mà ở trên đó hai thứ chỉ là một. Nó còn nói ra một điều chẳng ai hỏi: đo bằng đơn vị thích hợp, mọi chất khí đơn giản đều giống nhau. Cuối chương, cũng hai con số ấy giải thích vì sao không khí trở thành chất lỏng.

Chương dùng khí lí tưởng của Chương 2, năng lượng Helmholtz của Chương 10 và phương trình năng lượng của Chương 11. Chương cũng mượn điểm tới hạn (@def:phs-critical-point) và sự cân bằng của hai pha (@sec:phs-equilibrium) từ Chương 12.

## Mục tiêu

Sau chương này bạn có thể:

- dùng hệ số nén và hệ số virial thứ hai để nói một chất khí khác khí lí tưởng bao xa, và chỉ ra lực nào giữa các phân tử gây ra từng độ lệch;
- dùng phương trình van der Waals, và giải thích hai hằng số của nó ứng với cái gì;
- tìm áp suất mà ở đó chất khí và chất lỏng cùng tồn tại, từ một đường đẳng nhiệt có chỗ uốn;
- tìm điểm tới hạn của khí van der Waals từ hai hằng số của nó, và tìm hai hằng số từ điểm tới hạn;
- dự đoán tính chất của chất khí này từ chất khí khác bằng định luật các trạng thái tương ứng;
- tìm $a$ và $b$ từ áp suất và thể tích đo được, và nói chúng đáng tin tới đâu;
- nói một chất khí lạnh đi hay nóng lên trong van tiết lưu, và giải thích một cỗ máy biến không khí thành chất lỏng như thế nào.

## Bạn đã sẵn sàng chưa?

Hãy thử các câu hỏi này trước. Nếu trả lời sai câu nào, hãy đọc lại @sec:gas-mixtures, @sec:fre-helmholtz hoặc @sec:mxr-uses.

::: check chk:rgs-ready
1. Một mol khí lí tưởng chiếm \qty{1.0}{L} ở \qty{300}{K}. Tìm áp suất của nó theo bar.
2. Làm thế nào tìm được áp suất từ năng lượng Helmholtz $F(T, V)$?
3. Với những chất khí nào thì $(\partial U/\partial V)_T$ bằng không?
4. Tìm $x$ mà ở đó độ dốc của $y = x^3 - 3x^2 + 3x$ bằng không. Đạo hàm cấp hai ở đó bằng bao nhiêu?
5. Một quả cầu có bán kính \qty{0.15}{nm}. Tìm thể tích của nó.
:::

## Dự đoán

Ba bình thép cùng cỡ đứng trong căn phòng ở \qty{300}{K} (@fig:rgs-predict). Mỗi bình được nạp 10 mol cho mỗi lít thể tích, một bình heli, một bình nitơ và một bình cacbon điôxit. Phương trình khí lí tưởng cho \qty{249}{bar} với cả ba. Áp kế nào chỉ nhiều hơn, áp kế nào chỉ ít hơn? Chênh bao nhiêu? Hãy viết ra ba con số. Lời đáp nằm ở @sec:rgs-virial và @sec:rgs-van-der-waals.

::: figure fig:rgs-predict {fig=t1-13-predict width=0.9}
Ba bình ở \qty{300}{K}, mỗi lít chứa \qty{10}{mol} khí. Phương trình khí lí tưởng cho cùng một giá trị \qty{249}{bar} với cả ba.
:::
