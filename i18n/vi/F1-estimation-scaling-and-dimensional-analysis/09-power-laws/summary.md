---
title: Tóm tắt
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/summary.md
source_hash: "cc3992b8"
translator: agent:f1
reviewed_by: ""
---

- Một luật lũy thừa $y = C x^{\alpha}$ là một đường thẳng có độ dốc $\alpha$ trên các trục log-log. Hai điểm ở xa nhau cho số mũ, là tỉ số của độ thay đổi các logarit, với mọi cơ số. Với luật của các chu kì, Trái Đất và Sao Hải Vương cho $1.496$, gần 3/2. Một luật lũy thừa không có kích thước riêng: một hệ số $k$ ở $x$ làm $y$ thay đổi $k^{\alpha}$ lần ở mọi $x$. Một đường thẳng trên một bậc mười là bằng chứng yếu của một luật lũy thừa. Một đường log-chuẩn và một luật lũy thừa có ngưỡng cắt trông thẳng trên một bậc mười và tách xa nhau trên bốn bậc mười. Độ dốc cục bộ $\mathrm{d} \ln y / \mathrm{d} \ln x$ chỉ không đổi với một luật lũy thừa. Mọi luật của tự nhiên chỉ đúng trên một khoảng, và số mũ của nó thuộc về khoảng đó.
- Phép khớp bằng bình phương tối thiểu trên các thang logarit làm cho tổng bình phương các phần dư của $\log y$ nhỏ nhất có thể. Nó cho độ dốc $b = S_{XY}/S_{XX}$, và đường thẳng đi qua điểm của các giá trị trung bình. Độ bất định của độ dốc là $u(b) = s/\sqrt{S_{XX}}$, nên dữ liệu ít tản mát hơn trên nhiều bậc mười hơn xác định nó tốt hơn. Năm loài thú cho số mũ $0.709 \pm 0.010$. Các con số này đúng với bốn điều kiện. Mọi độ tản mát nằm ở $y$, các điểm tản mát độc lập, độ tản mát của $\log y$ có cùng một cỡ, và luật là đường thẳng trên khoảng của dữ liệu. Đồ thị phần dư kiểm tra hai điều kiện cuối. Dải 95 % của đường thẳng rộng ra khi đi xa khỏi trung bình của dữ liệu. Với năm loài thú, nó đạt hệ số 1,45 ở cá voi xanh. Nó không kiểm tra được luật ở nơi không có dữ liệu.
- Độ lớn $M$ của một trận động đất là một logarit: một đơn vị nghĩa là năng lượng gấp khoảng 32 lần. Định luật Gutenberg-Richter nói rằng số trận động đất mỗi năm có độ lớn từ $M$ trở lên là $\log_{10} N = a - b M$, với $b$ gần 1. Nó đúng ở trên độ lớn mà từ đó danh mục đầy đủ. Nó là một luật lũy thừa theo năng lượng, với số mũ $-b/1.5$. Năm năm của ComCat, khớp từ 5,5 đến 7,5, cho $b = 1.030 \pm 0.007$ và dự đoán 1,2 trận động đất có độ lớn từ 8 trở lên mỗi năm, so với 0,8 trận quan sát được. Các điểm của một số đếm tích lũy dùng chung dữ liệu, nên độ bất định từ bình phương tối thiểu quá nhỏ. Từng năm riêng cho $b$ từ 0,94 đến 1,13. Chu kì lặp lại $T = 1/N$ là một giá trị trung bình, khoảng 4 tuần với độ lớn từ 7 trở lên, và nó không dự báo trận động đất tiếp theo.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x, y$ | hai đại lượng của một luật lũy thừa | @sec:pwl-log-log |
| $C$ | hằng số của một luật lũy thừa | @sec:pwl-log-log |
| $\alpha$ | số mũ của một luật lũy thừa | @sec:pwl-log-log |
| $k$ | một hệ số mà $x$ tăng lên | @sec:pwl-log-log |
| $a$ | kích thước của một quỹ đạo, hoặc tung độ gốc của một đường khớp | @sec:pwl-log-log |
| $T$ | chu kì của một quỹ đạo, hoặc chu kì lặp lại của động đất | @sec:pwl-log-log |
| $\alpha_\text{loc}$ | độ dốc cục bộ của một đường cong trên đồ thị log-log | @sec:pwl-log-log |
| $\lambda$ | bước sóng của một sóng trên mặt nước | @sec:pwl-log-log |
| $X, Y$ | logarit của $x$ và của $y$ | @sec:pwl-least-squares |
| $n$ | số điểm của dữ liệu | @sec:pwl-least-squares |
| $b$ | độ dốc của một đường khớp, hoặc giá trị $b$ của động đất | @sec:pwl-least-squares |
| $S$ | tổng bình phương các phần dư | @sec:pwl-least-squares |
| $S_{XX}$ | tổng bình phương của $X - \bar X$ | @sec:pwl-least-squares |
| $S_{XY}$ | tổng các tích $(X - \bar X)(Y - \bar Y)$ | @sec:pwl-least-squares |
| $r_i$ | phần dư của một điểm | @sec:pwl-least-squares |
| $s$ | độ lệch chuẩn của các phần dư | @sec:pwl-least-squares |
| $u$ | độ bất định chuẩn của một giá trị khớp | @sec:pwl-least-squares |
| $t$ | hệ số Student cho một dải 95 % | @sec:pwl-least-squares |
| $m$ | khối lượng của một con vật | @sec:pwl-least-squares |
| $P$ | công suất lúc nghỉ của một con vật | @sec:pwl-least-squares |
| $M$ | độ lớn của một trận động đất | @sec:pwl-gutenberg-richter |
| $E$ | năng lượng của một trận động đất | @sec:pwl-gutenberg-richter |
| $N$ | số trận động đất mỗi năm có độ lớn từ $M$ trở lên | @sec:pwl-gutenberg-richter |
