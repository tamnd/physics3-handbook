---
title: Mômen động lượng
source: content/M1-mechanics/09-angular-momentum/index.md
source_hash: "6921888f"
translator: agent:m1ch09
reviewed_by: ""
---

::: figure fig:opening-chair-gyro {fig=m1-09-opening-chair-gyro width=1}
Một người ngồi trên ghế xoay, mỗi tay cầm một chai nước, dang tay ra và quay chậm (a). Ở thời điểm $t = \qty{4}{s}$, người đó kéo hai chai sát vào ngực (b). Chiếc điện thoại đặt trên ngực ghi tốc độ quay $\omega_z$ bằng con quay hồi chuyển của nó (c). Trong chưa đến nửa giây, tốc độ quay tăng từ $1{,}9$ lên $\qty{4.4}{rad/s}$. Trước và sau khi kéo tay vào, ma sát ở ổ trục làm ghế quay chậm lại một chút. Số liệu này là số liệu mô phỏng: nó được tính từ một mô hình của một lần quay như vậy, với các số liệu của @lab:swivel-chair. Đây không phải là kết quả đo, và bài thực hành giúp bạn có số liệu của riêng mình.
:::

Bạn hãy ngồi trên một chiếc ghế xoay, mỗi tay cầm một chai nước đầy. Dang thẳng tay giữ hai chai ra xa, và nhờ một người bạn quay ghế chậm. Rồi kéo hai chai sát vào ngực. Ghế lập tức quay nhanh hơn, dù người bạn không đẩy thêm và sàn nhà cũng không đẩy gì. Đưa hai chai ra xa trở lại, ghế quay chậm đi. Vận động viên trượt băng nghệ thuật dùng chính mẹo này ở cuối một vòng xoay, còn vận động viên nhảy cầu và thể dục dụng cụ dùng nó khi đang ở trên không.

@fig:opening-chair-gyro cho thấy con quay hồi chuyển của chiếc điện thoại trên ngực bạn ghi được gì. Tốc độ quay tăng hơn gấp đôi khi hai chai được kéo vào. Không có ngoại lực nào tác dụng theo hướng quay, và không có gì từ bên ngoài đẩy vào ghế. Vậy cái gì làm ghế quay nhanh hơn? Hơn nữa, động năng của ghế và người ngồi tăng hơn hai lần. Năng lượng đó từ đâu ra?

Chương này trả lời cả hai câu hỏi bằng một đại lượng mới, mômen động lượng. Với một hạt, mômen động lượng đối với một điểm đã chọn là tích có hướng của vectơ vị trí và động lượng, $\mathbf{L} = \mathbf{r}\times\mathbf{p}$. Mômen lực làm thay đổi mômen động lượng, giống như lực làm thay đổi động lượng. Các nội lực của một hệ không thể làm thay đổi mômen động lượng toàn phần của hệ, nên một vật kéo khối lượng của nó lại gần trục thì phải quay nhanh hơn. Cũng định luật này giải thích vì sao một con quay quay nhanh không bị đổ, và vì sao trục của Trái Đất quay trên một mặt nón với chu kì 26 000 năm. Nó còn giải thích vì sao ngày dài thêm khi Mặt Trăng lùi ra xa.

## Mục tiêu

Sau chương này, bạn có thể:

- tính mômen động lượng của một hạt và của một vật rắn đối với một điểm, và thấy rằng nó phụ thuộc vào điểm được chọn;
- rút ra $\mathrm{d}\mathbf{L}/\mathrm{d}t = \boldsymbol{\tau}$ từ định luật 2 Newton, và chỉ ra khi nào mômen động lượng của một hệ được bảo toàn;
- dự đoán tốc độ quay của ghế xoay và người ngồi sau khi thay đổi tư thế với sai số 10 phần trăm, và đo nó bằng điện thoại;
- tìm động năng mà một sự thay đổi tư thế thêm vào hay lấy đi, và công đã tạo ra sự thay đổi đó;
- rút ra tốc độ tuế sai của con quay hồi chuyển, $\Omega = Mgd/(I\omega)$, và kiểm tra nó bằng một bánh xe đạp (@sec:precession);
- đọc những thay đổi của độ dài ngày từ dữ liệu của IERS, và giải thích chúng bằng sự trao đổi mômen động lượng.

Chương này có hai bài thí nghiệm. Trong @lab:swivel-chair bạn quay trên một chiếc ghế xoay với hai chai nước và đo sự thay đổi tốc độ quay của mình bằng điện thoại. Trong @lab:length-of-day bạn đọc số liệu về độ dài của ngày và tìm xem mômen động lượng của Trái Đất đi đâu.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích có hướng và đạo hàm của nó trong Toán 3.0, mômen lực và mômen quán tính ở Chương 8, và định luật bảo toàn động lượng ở Chương 5. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:ready-angular-momentum
1. Tính tích có hướng $\mathbf{a}\times\mathbf{b}$ của $\mathbf{a} = (2, 0, 0)$ và $\mathbf{b} = (1, 3, 0)$. Diện tích hình bình hành dựng trên $\mathbf{a}$ và $\mathbf{b}$ bằng bao nhiêu? (math3:A1, Chương 1)
2. Các vectơ $\mathbf{a}(t)$ và $\mathbf{b}(t)$ thay đổi theo thời gian. Viết đạo hàm của $\mathbf{a}\times\mathbf{b}$. Thứ tự của các thừa số có quan trọng không? (math3:N2, Chương 3)
3. Một lực $\qty{20}{N}$ đẩy vuông góc vào tay nắm của một cánh cửa, cách bản lề $\qty{0.80}{m}$. Độ lớn mômen lực của nó đối với bản lề bằng bao nhiêu? (Chương 8, mômen lực)
4. Một đĩa đồng chất có khối lượng $\qty{2.0}{kg}$ và bán kính $\qty{0.30}{m}$. Mômen quán tính của nó đối với trục của nó bằng bao nhiêu? (Chương 8, mômen quán tính)
5. Một người trượt băng $\qty{60}{kg}$ đang đứng yên trên mặt băng ném một quả bóng $\qty{2.0}{kg}$ về phía trước với tốc độ $\qty{5.0}{m/s}$. Người đó lùi lại với tốc độ bằng bao nhiêu? (@sec:conservation-of-momentum)
:::

## Dự đoán

Một bánh xe đạp quay nhanh trên trục của nó. Một sợi dây giữ một đầu trục, và trục nằm ngang, như @fig:predict-wheel cho thấy. Tay bạn giữ đầu kia của trục. Bây giờ bạn bỏ tay ra.

::: figure fig:predict-wheel {fig=m1-09-predict-wheel width=0.8}
Một bánh xe đạp quay nhanh treo vào một sợi dây buộc ở một đầu trục. Một bàn tay giữ đầu kia của trục nằm ngang. Bánh xe làm gì khi bàn tay buông ra?
:::

Trước khi đọc tiếp, hãy viết câu trả lời của bạn. Bánh xe rơi xuống, đung đưa trên sợi dây như một con lắc, hay làm điều gì khác? @sec:precession trả lời câu hỏi này, và cho biết trục bánh xe chuyển động nhanh đến đâu.
