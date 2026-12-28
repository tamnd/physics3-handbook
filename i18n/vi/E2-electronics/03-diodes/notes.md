---
title: Ghi chú
source: content/E2-electronics/03-diodes/notes.md
source_hash: "fe8547de"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Năm 1874, Ferdinand Braun phát hiện rằng một mũi kim loại tì lên một số tinh thể sunfua kim loại cho dòng điện đi qua theo chiều này dễ hơn chiều kia. Không ai giải thích được điều đó. Dù vậy, đến năm 1906, những tiếp xúc tinh thể như vậy, gọi là "râu mèo", đã tách sóng tín hiệu cho những máy thu vô tuyến đầu tiên. Năm 1904, John Ambrose Fleming được cấp bằng sáng chế cho một bóng đèn có thêm điện cực thứ hai, chỉ cho dòng điện đi theo một chiều. Ông gọi nó là van, cái tên mà người Anh vẫn dùng cho đèn điện tử chân không. Năm 1940, Russell Ohl ở Bell Labs tìm thấy một thanh silic tạo ra hiệu điện thế khi được chiếu sáng. Khi thanh tinh thể được nuôi, hai đầu của nó đã nhận lượng tạp chất vết khác nhau, và ông đã tình cờ tạo ra lớp chuyển tiếp pn đầu tiên. Năm 1949, William Shockley công bố lí thuyết về lớp chuyển tiếp: vùng nghèo, hàng rào thế, và dòng điện tăng theo $\mathrm{e}^{V/V_\mathrm{T}}$ [@shockley1949]. Cũng bài báo đó mô tả tranzito lưỡng cực, mà Chương 4 sẽ đề cập.
:::

## Đi tiếp về đâu

Nửa sau của chương này dùng hiện tượng đánh thủng lớp chuyển tiếp để làm nguồn điện áp chuẩn. Nó biến lớp chuyển tiếp thành nguồn sáng và đầu thu ánh sáng, rồi đo đường đặc trưng của điốt bằng một vi điều khiển. Chương 4 ghép hai lớp chuyển tiếp thành một tranzito, và định luật hàm mũ của tranzito chính là định luật của chương này. Chương 5 biến dòng điện của điốt quang thành hiệu điện thế. Chương 7 chỉ ra rằng dòng điện qua lớp chuyển tiếp có tính hạt, và dùng nhiễu của nó để đo điện tích của electron. Vật lí của lớp chuyển tiếp, cùng các vùng năng lượng mà chương này mới chỉ nêu tên, được trình bày ở C5.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 1] coi điốt là một linh kiện để dùng trong thực tế, với các mạch chỉnh lưu và những quy tắc kinh nghiệm của người làm nguồn điện. Họ trở lại với nguồn xung trong chương về nguồn điện. Sedra và Smith [@sedra2015, Chương 4] trình bày định luật điốt, các mô hình và điện trở tín hiệu nhỏ với nhiều bài giải mẫu, cho người đọc muốn theo từng bước.
