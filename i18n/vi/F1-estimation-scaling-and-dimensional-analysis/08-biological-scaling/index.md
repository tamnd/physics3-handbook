---
title: Tỉ lệ trong sinh học
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/index.md
source_hash: "71152c69"
translator: agent:f1
reviewed_by: ""
---

::: figure fig:bio-opening {fig=f1-08-opening width=1 interactive=bio-mouse-elephant}
Công suất lúc nghỉ của 422 loài thú theo khối lượng, trên các trục logarit, lấy từ cơ sở dữ liệu AnAge. Đường màu nhấn là định luật Kleiber năm 1932. Đường chấm là công suất nếu nó tăng tỉ lệ với khối lượng, vẽ qua điểm của con người.
:::

Chuột chù lùn nặng 4 g, còn voi châu Á nặng gần gấp một triệu lần. Lúc nghỉ, chuột chù dùng 0,18 W, voi dùng 2,3 kW. Vậy voi chỉ dùng công suất gấp khoảng 13 000 lần chuột chù. Mỗi gam chuột chù đốt năng lượng nhanh gấp 70 lần mỗi gam voi. Vì sao?

@fig:bio-opening đặt 422 loài thú lên cùng một đồ thị. Trên các trục logarit chúng nằm thành một dải, mà dải ấy là một đường thẳng: công suất tăng theo một lũy thừa của khối lượng. Độ dốc gần 3/4. Nó nhỏ hơn 1, nên con vật lớn dùng ít công suất hơn cho mỗi kilôgam. Nhưng nó cũng lớn hơn 2/3, độ dốc mà bề mặt ở Chương 7 dự đoán. Chương này hỏi con số 3/4 từ đâu ra, và dữ liệu xác định nó chắc đến đâu.

Chương 7 giữ nguyên hình dạng của vật và chỉ đổi kích thước. Sinh vật thì không giữ hình dạng. So với chiều dài, xương voi dày hơn xương chuột. Càng cua lớn nhanh hơn thân cua. Chương này đo những thay đổi ấy bằng các luật lũy thừa, khớp chúng với dữ liệu thật kèm độ bất định, rồi hỏi mô hình nào giải thích được chúng. Bạn sẽ khớp chính bảng năm 1932 của Kleiber và một bảng hiện đại gồm 422 loài thú. Sau đó bạn tìm nhịp tim, tuổi thọ, và đếm số nhịp tim trong một đời.

Chương này dùng các số mũ tỉ lệ và định luật bình phương-lập phương của Chương 7. Nó dùng phép khớp đường thẳng bằng bình phương tối thiểu, độ bất định và phần dư của phép khớp ấy, từ bài thực hành của Chương 4. Math 3.0 trình bày bình phương tối thiểu ở math3:A1 và logarit của một lũy thừa ở math3:N1.

## Mục tiêu

Sau chương này bạn có thể:

- viết một định luật dị tốc $y = C m^{\alpha}$ và đọc số mũ của nó trên đồ thị với các trục logarit;
- khớp dữ liệu năm 1932 của Kleiber và một bảng hiện đại về các loài thú, rồi cho số mũ kèm độ bất định;
- giải thích vì sao hai con vật cho số mũ kém tin cậy, và vì sao không được dùng một định luật khớp từ dữ liệu ở xa ngoài phạm vi dữ liệu ấy;
- nêu các giả thiết của mô hình bề mặt, của sự đồng dạng đàn hồi và của mô hình mạng, và những câu hỏi nào còn bỏ ngỏ;
- tìm nhịp tim, tuổi thọ và số nhịp tim trong một đời từ các định luật của chúng, rồi kiểm tra chúng trên dữ liệu.

## Bạn đã sẵn sàng chưa?

Chương này dùng logarit, luật lũy thừa và phép khớp trên các trục logarit. Hãy thử các câu hỏi. Nếu sai câu nào, hãy đọc lại @sec:scl-square-cube và phần về logarit trong math3:N1.

::: check chk:bio-ready
1. Tìm $\log_{10} 2000$ và $\log_{10} 0.05$.
2. Cho $y = 4 m^{3/4}$. Khi $m$ tăng 16 lần thì $y$ tăng bao nhiêu lần?
3. Trên các trục logarit, một đường thẳng đi qua $(m, y) = (1, 3)$ và $(100, 30)$. Tìm độ dốc của nó.
:::

## Dự đoán

Một con voi nặng khoảng gấp 200 000 lần một con chuột nhắt. Hãy đoán mỗi ngày nó ăn nhiều gấp bao nhiêu lần: khoảng 200 000, khoảng 10 000, khoảng 3000 hay khoảng 60? @sec:bio-life-times cho câu trả lời.
