---
title: Gia tốc
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/index.md
source_hash: "4584ec13"
translator: agent
reviewed_by: ""
---

::: figure fig:acc-opening {fig=s14-03-opening width=1}
Một chiếc ô tô rời đèn đỏ và nhanh lên trên một con đường thẳng (tình huống giả định, không theo tỉ lệ). Mặt đồng hồ phía trên mỗi chiếc xe là đồng hồ tốc độ của nó tại thời điểm đó. Hãy nhìn các khoảng cách giữa các xe, và các chấm của đồ thị dưới con đường: mỗi mặt đồng hồ ứng với một chấm.
:::

Đèn giao thông chuyển sang xanh, và một chiếc ô tô rời vạch dừng, @fig:acc-opening. Hai giây sau, đồng hồ tốc độ của nó chỉ \qty{18}{km/h}, và sau tám giây nó chỉ \qty{72}{km/h}. Số chỉ tăng thêm \qty{18}{km/h} trong mỗi hai giây. Người ngồi trong xe cảm thấy sự thay đổi này như một lực đẩy vào ghế. Nhưng mỗi mặt đồng hồ chỉ cho biết tốc độ tại một thời điểm. Nó không cho biết tốc độ thay đổi nhanh đến đâu, và nó không cho biết chiều chuyển động.

Câu hỏi của chương này là: một đồ thị vận tốc theo thời gian cho bạn biết điều gì mà một đồng hồ tốc độ không cho biết? Tốc độ thay đổi của vận tốc là gia tốc. Trên một đồ thị vận tốc theo thời gian, gia tốc là độ dốc, và diện tích dưới đồ thị là độ dịch chuyển. Từ diện tích đó ta có bốn phương trình cho một chuyển động có gia tốc không đổi, và chúng cho quãng đường dừng xe của một chiếc ô tô. Bài thực hành ở cuối chương đo gia tốc của một quả bóng lăn xuống một tấm dốc.

::: note {for=teachers}
Mục tiêu: gia tốc là độ dốc của một đồ thị vận tốc theo thời gian, và độ dịch chuyển là diện tích dưới đồ thị đó. Những ý mà học sinh mang tới: nhiều em hiểu "gia tốc" là "nhanh lên", và hiểu một gia tốc âm là "chậm lại". Nhiều em cũng lẫn vận tốc với sự thay đổi của vận tốc [@trowbridge1981]. Cách giúp: cho mỗi nhóm tám tấm thẻ. Bốn tấm có một chiếc ô tô với các mũi tên vận tốc và gia tốc. Bốn tấm còn lại có dấu của $v$ và $a$ cùng với chữ "nhanh lên" hoặc "chậm lại". Cho các nhóm ghép cặp chúng, rồi so sánh với @fig:acc-signs. Trước khi lớp học tới @sec:acc-area, hãy yêu cầu mỗi học sinh phác đồ thị vận tốc theo thời gian của một quả bóng được ném thẳng lên, từ lúc ném tới lúc bắt. Hãy giữ các bản phác này cho Chương 4, chương nói về chuyển động đó.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tính gia tốc từ sự thay đổi của vận tốc, có dấu;
- từ dấu của $v$ và $a$, nói được một vật nhanh lên hay chậm lại;
- đọc gia tốc như độ dốc của một đồ thị vận tốc theo thời gian, ở một phần thẳng và tại một thời điểm;
- tìm độ dịch chuyển như diện tích dưới một đồ thị vận tốc theo thời gian, với dấu âm cho mỗi phần nằm dưới trục thời gian;
- rút ra bốn phương trình của gia tốc không đổi từ diện tích đó, và chọn phương trình hợp với một bài toán;
- chia quãng đường dừng xe của một ô tô thành quãng đường phản xạ và quãng đường phanh;
- đo gia tốc của một quả bóng lăn xuống một tấm dốc.

## Bạn đã sẵn sàng chưa?

Chương này dùng độ dốc của một đường thẳng, hệ hai phương trình hai ẩn, công thức nghiệm của phương trình bậc hai, và vận tốc của Chương 2. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:acc-ready
1. Một đường thẳng đi qua các điểm (0; 4) và (5; 14). Tìm độ dốc của nó, và viết phương trình của nó ở dạng $y = mx + b$. (math3:S14, Chương 2 và 3)
2. Tìm $x$ và $y$ khi $y = 3x$ và $x + y = 8$. (math3:S14, Chương 6 và 8)
3. Giải $t^2 + 2t - 8 = 0$ bằng công thức nghiệm. (math3:S15, Chương 8)
4. Phác đồ thị của $y = x^2$ với $x$ từ 0 tới 3. Nó có phải là một đường thẳng không? (math3:S15, Chương 9)
5. Một đồ thị vị trí theo thời gian thẳng đi từ \qty{10}{m} lúc \qty{0}{s} tới \qty{70}{m} lúc \qty{4}{s}. Tìm vận tốc. (@sec:vel-instantaneous)
:::

## Dự đoán

Hai chiếc ô tô phanh trên một con đường thẳng, @fig:acc-predict. Xe A chạy về phía đông, xe B chạy về phía tây, và trục $x$ hướng về phía đông. Cả hai xe đều chậm lại. Mỗi xe có một gia tốc âm không? Hãy viết ra câu trả lời của bạn cho mỗi xe và một lí do trước khi đọc tiếp. @sec:acc-changing-velocity cho câu trả lời.

::: figure fig:acc-predict {fig=s14-03-predict width=0.9}
Hai chiếc ô tô phanh trên cùng một con đường thẳng, với trục $x$ hướng về phía đông. Các mũi tên rỗng là vận tốc của chúng. Gia tốc nào trong hai gia tốc là âm?
:::
