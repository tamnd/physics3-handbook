---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/11-monte-carlo/summary.md
source_hash: "eca3ee0b"
translator: agent
reviewed_by: ""
---

- Lan truyền Monte Carlo rút một giá trị của mỗi đầu vào từ phân bố của nó, tính đầu ra, và lặp lại việc đó $M$ lần. Giá trị trung bình $\tilde{y}$ của các đầu ra là ước lượng, và độ lệch chuẩn $u(\tilde{y})$ của chúng là độ bất định chuẩn của ước lượng đó. Theo luật số lớn, chúng tiến tới kì vọng và độ lệch chuẩn của đầu ra, với một độ tản số trị $u/\sqrt{M}$. Với hai điện trở mắc nối tiếp, $10^6$ cặp mô phỏng cho phân bố tam giác của tổng và khoảng $\pm 1{,}552$ Ω, so với $\pm 1{,}600$ Ω của luật lan truyền.
- JCGM 101 ấn định các bước: mô hình, một phân bố cho mỗi đầu vào, số lần thử, các lần rút, các đầu ra và danh sách đã sắp xếp. Một phân bố chữ nhật cần một số ngẫu nhiên đều, một phân bố tam giác cần hai, và hai lần rút có phân bố chuẩn cũng cần hai, theo quy tắc của Box và Muller. Dung sai số trị là nửa đơn vị của chữ số cuối cùng được báo cáo của $u$. Hai đầu của một khoảng 95 phần trăm tản cỡ $2{,}7\,u/\sqrt{M}$ với một đầu ra có phân bố chuẩn, nên chúng cần nhiều lần thử nhất. Quy trình thích nghi chạy các lô cho tới khi $2s_\mathrm{b} \le \delta$ với cả bốn kết quả: với tòa tháp ở 80 độ, cần 56 lô, mỗi lô $10^4$ lần thử.
- Một khoảng phủ chứa giá trị của đại lượng đo với một xác suất phủ đã nêu. Từ các đầu ra đã sắp xếp, khoảng phủ đối xứng về xác suất chạy từ $y_{(r)}$ đến $y_{(r+q)}$ với $q = pM$ và $r = (M - q)/2$. Khoảng phủ ngắn nhất là cửa sổ hẹp nhất chứa $q$ đầu ra. Hai khoảng trùng nhau với một đầu ra đối xứng. Với cường độ $10^{\Delta L/10}$ có $u(\Delta L) = 3{,}0$ dB, khoảng đối xứng mô phỏng chạy từ 0,256 đến 3,847 và khoảng ngắn nhất từ 0,116 đến 3,113. Luật lan truyền cho một đầu dưới mang giá trị âm.
- Luật lan truyền thất bại ở nơi một mô hình uốn trên dải của một đầu vào, hoặc một mẫu số tiến gần không. Nó cũng thất bại ở nơi một độ dốc bằng không, hoặc một đầu vào không có phân bố Gauss chiếm ưu thế. Tòa tháp ở 80 độ cho một khoảng mô phỏng có hai đầu cao hơn hai đầu khoảng của luật lần lượt 1,85 m và 2,68 m. Tốc độ $s/t$ với $u(t)/t = 0{,}2$ có các đầu của khoảng ổn định, nhưng giá trị trung bình và độ lệch chuẩn dao động từ hạt giống này sang hạt giống khác. Hãy báo cáo trung vị và một khoảng.
- Các đầu vào có tương quan được rút theo hai cách: với sai số chung là một đầu vào riêng, hoặc từ hệ số tương quan dưới dạng $x_2 = \mu_2 + u_2(r z_1 + \sqrt{1 - r^2}\,z_2)$. Với đồng xu của Chương 7, cả hai cho $u(\rho) = \qty{0.0525}{g/cm^3}$, như luật lan truyền có hiệp phương sai. Chỉ số không chung rút từ phân bố chữ nhật cho khoảng đúng, $\pm 0{,}090$ g/cm³ thay vì $\pm 0{,}103$ g/cm³.
- Luật lan truyền được xác nhận khi cả hai đầu của khoảng $y \pm U_p$ của nó nằm trong phạm vi $\delta$ quanh các đầu mô phỏng. Điều đó chỉ đúng cho mô hình đó, các đầu vào đó và số chữ số đó. Các điện trở và con lắc đạt tới một chữ số và không đạt tới hai. Tòa tháp không đạt ở 60 và 80 độ, và một tổng có một hình chữ nhật rộng cho $\pm 17{,}0$ so với $\pm 19{,}9$. Khi luật lan truyền cho $u = 0$, như với một tổn hao tại không, không dung sai nào có thể xác nhận nó.
- Bài thực hành mô phỏng chạy $10^6$ lần thử của con lắc điện thoại, với thước dây dùng chung và chu kì trung bình rút từ một phân bố $t$. Chúng cho $\tilde{y} = \qty{9.8085}{m/s^2}$ và $u(\tilde{y}) = \qty{0.0193}{m/s^2}$. Khoảng chạy từ 9,7716 m/s² đến 9,8455 m/s², ngắn hơn khoảng của luật lan truyền 0,0018 m/s², vì hình chữ nhật của điểm cân bằng chiếm ưu thế.
- Sáu quan niệm sai thường gặp. Một kết quả Monte Carlo không chính xác tuyệt đối, và nhiều lần thử hơn không làm độ bất định của đại lượng đo nhỏ hơn. Phương pháp cần một phán đoán cho mỗi đầu vào, và khoảng của nó có thể ngắn hơn khoảng của luật lan truyền. Một bộ sinh kém đặt các số của nó trên các đường thẳng hoặc các mặt phẳng. Khi hai phương pháp không khớp, mô phỏng của một chương trình đúng là chỉ dẫn tốt hơn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M$ | số lần thử của một lan truyền Monte Carlo | @sec:mcp-idea |
| $y_r$ | đầu ra của lần thử $r$ | @sec:mcp-idea |
| $\tilde{y}$ | ước lượng của đầu ra theo Monte Carlo, giá trị trung bình của các lần thử | @sec:mcp-idea |
| $u(\tilde{y})$ | độ bất định chuẩn theo Monte Carlo, độ lệch chuẩn của các lần thử | @sec:mcp-idea |
| $U$ | một số ngẫu nhiên đều giữa 0 và 1 | @sec:mcp-method |
| $z$ | một lần rút ngẫu nhiên có phân bố chuẩn tắc | @sec:mcp-method |
| $G$ | hàm phân bố của một đại lượng | @sec:mcp-method |
| $n_\mathrm{dig}$ | số chữ số có nghĩa được báo cáo cho $u$ | @sec:mcp-method |
| $\kappa$ | số mũ của lũy thừa mười ứng với chữ số cuối cùng được báo cáo của $u$ | @sec:mcp-method |
| $\delta$ | dung sai số trị của một kết quả Monte Carlo | @sec:mcp-method |
| $n_\mathrm{b}$ | số lô của quy trình thích nghi | @sec:mcp-method |
| $s_\mathrm{b}$ | độ lệch chuẩn của giá trị trung bình của một kết quả qua các lô | @sec:mcp-method |
| $p$ | xác suất phủ | @sec:mcp-coverage |
| $r$ | vị trí của một đầu ra trong danh sách các lần thử hoặc trong danh sách đã sắp xếp | @sec:mcp-coverage |
| $y_{(r)}$ | đầu ra ở vị trí $r$ của danh sách đã sắp xếp | @sec:mcp-coverage |
| $q$ | số đầu ra đã sắp xếp mà một khoảng phủ chứa, $pM$ | @sec:mcp-coverage |
| $U_p$ | nửa độ rộng của khoảng phủ của luật lan truyền ứng với xác suất $p$ | @sec:mcp-validation |
| $d_\mathrm{low}$ | khoảng cách giữa hai đầu dưới của hai khoảng | @sec:mcp-validation |
| $d_\mathrm{high}$ | khoảng cách giữa hai đầu trên của hai khoảng | @sec:mcp-validation |
