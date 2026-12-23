---
title: Các đầu vào tương quan
source: content/F2-measurement-and-uncertainty/11-monte-carlo/05-mcp-correlated.md
source_hash: "dbc70b03"
translator: agent
reviewed_by: ""
---

Hai chiều dài đọc bằng cùng một thước kẹp có chung sai số của số không của thước, và Chương 7 đã tìm ra rằng điều này làm thay đổi độ bất định của một khối lượng riêng (@sec:cov-coin-lab). Một mô phỏng rút hai chiều dài một cách độc lập sẽ làm mất mối liên hệ đó. Nó phải rút chúng sao cho chúng cũng có chung sai số, và có hai cách để làm điều này.

## Hai cách rút các cặp tương quan

*Mô hình hóa sai số chung.* Hãy viết sai số chung thành một đầu vào riêng. Với thước kẹp, $D = D' - Z_0 - E_D$ và $H = H' - Z_0 - E_H$. Ở đây $D'$ và $H'$ là các số đọc, $Z_0$ là sai số của số không, còn $E_D$, $E_H$ là sai số của hai lần đọc. Mỗi lần thử rút $Z_0$ một lần và dùng nó cho cả hai chiều dài. Khi đó sự tương quan tự xuất hiện, với hình dạng đúng cho mọi đầu vào.

*Rút từ hệ số tương quan.* Đôi khi chỉ biết $u_1$, $u_2$ và hệ số tương quan $r$. Khi đó hãy lấy hai giá trị rút chuẩn tắc độc lập $z_1$ và $z_2$, rồi lập
$$ x_1 = \mu_1 + u_1 z_1 , \qquad x_2 = \mu_2 + u_2 \bigl( r z_1 + \sqrt{1 - r^2}\, z_2 \bigr) . $$ {#eq:mcp-pairs}
Giá trị rút thứ hai có phương sai $u_2^2 \bigl(r^2 + 1 - r^2\bigr) = u_2^2$. Hiệp phương sai của cặp là $u_1 u_2 r \langle z_1^2 \rangle = r u_1 u_2$, đúng như cần có. JCGM 101 dùng cùng ý tưởng đó cho số đầu vào bất kì, với ma trận độ bất định của @sec:cov-matrix thay cho $r$ [@jcgm2008mc].

Nên chọn cách nào? Cách thứ nhất tốt hơn khi đã biết nguyên nhân của sai số chung. Cách thứ hai chỉ cố định các phương sai và hiệp phương sai, và nó làm cho cặp có phân bố Gauss, bất kể các đầu vào ban đầu ra sao.

## Đồng xu của Chương 7

Đồng xu của @ex:cov-coin có $D = \qty{21.21}{mm}$, $H = \qty{1.95}{mm}$ và $m = \qty{5.000}{g}$ với $u(m) = \qty{0.005}{g}$. Khối lượng riêng của nó là $\rho = 4m/(\pi D^2 H) = \qty{7.2571}{g/cm^3}$. Số không của thước kẹp nằm trong phạm vi $\pm 0{,}02$ mm, một hình chữ nhật với $u = \qty{0.011547}{mm}$ mà cả hai chiều dài cùng chia sẻ. Mỗi lần đọc thêm vào một hình chữ nhật $\pm 0{,}005$ mm, với $u = \qty{0.0028868}{mm}$. Vậy $u(D) = u(H) = \qty{0.011902}{mm}$, hiệp phương sai là $u(D, H) = 0{,}011547^2\ \mathrm{mm^2} = \qty{1.3333e-4}{mm^2}$, và $r = 0{,}941$. Luật lan truyền cho $u(\rho) = \qty{0.05254}{g/cm^3}$ khi có hiệp phương sai và 0,04562 g/cm³ khi không có nó.

| Cách rút | $\tilde{y}$ (g/cm³) | $u(\tilde{y})$ (g/cm³) | Khoảng 95 % (g/cm³) |
| --- | --- | --- | --- |
| Các cặp chuẩn, $r = 0{,}941$ | 7,2575 | 0,05254 | 7,1554 đến 7,3614 |
| Các cặp chuẩn, $r = 0$ | 7,2574 | 0,04559 | 7,1687 đến 7,3474 |
| Số không chung và các lần đọc dạng hình chữ nhật | 7,2575 | 0,05251 | 7,1678 đến 7,3484 |

: Khối lượng riêng của đồng xu từ $10^6$ lần thử mô phỏng cho mỗi cách rút $D$ và $H$, với khối lượng có phân bố chuẩn. {#tbl:mcp-coin}

@tbl:mcp-coin cho $10^6$ lần thử với mỗi cách rút. Các cặp chuẩn với $r = 0{,}941$ tái tạo kết quả của luật lan truyền có hiệp phương sai, 0,05254 g/cm³. Các cặp độc lập tái tạo kết quả của luật lan truyền không có hiệp phương sai. Số không chung cho cùng $u$ như các cặp tương quan, 0,05251 g/cm³, nên hai cách thống nhất về độ bất định chuẩn. Chúng có thống nhất cả về khoảng không? Không. Khi rút sai số $Z_0$ từ phân bố chữ nhật, khoảng 95 phần trăm là $\pm 0{,}090$ g/cm³ quanh giá trị trung bình. Khoảng đó ngắn hơn 12 phần trăm so với $\pm 0{,}103$ g/cm³ của các cặp chuẩn.

Lí do nằm ở hình dạng. Số không chiếm ưu thế trong bảng tổng hợp, và hình chữ nhật của nó truyền sang $\rho$. Khi đó khoảng 95 phần trăm của $\rho$ vào khoảng $\pm 1{,}72\,u$ thay vì $\pm 1{,}96\,u$. Các cặp chuẩn chỉ giữ lại $r$ nên mất hình dạng (@fig:mcp-coin-rho). Cả hai cách đều cho $u$ đúng, nhưng chỉ mô hình số không chung mới cho khoảng đúng.

::: figure fig:mcp-coin {fig=f2-11-coin width=1}
Đồng xu của Chương 7 bằng mô phỏng. (a) 2000 cặp chuẩn mô phỏng của $D - \qty{21.21}{mm}$ và $H - \qty{1.95}{mm}$ với $r = 0{,}941$, từ $-0{,}045$ mm đến $+0{,}045$ mm trên cả hai trục. Chúng tạo thành một elip điểm dọc theo đường chéo đi lên. (b) 2000 cặp mô phỏng từ số không chung và hai lần đọc dạng hình chữ nhật. Chúng tạo thành một dải hẹp dọc theo cùng đường chéo đó, với các cạnh thẳng kết thúc tại $\pm 0{,}025$ mm.
:::

::: figure fig:mcp-coin-rho {fig=f2-11-coin-rho width=1}
Khối lượng riêng của đồng xu từ các lần thử của @fig:mcp-coin. Các biểu đồ tần suất của $\rho$ từ $10^6$ lần thử mô phỏng của mỗi cách, vẽ như mật độ từ 7,0 g/cm³ đến 7,5 g/cm³. Các cặp chuẩn cho một hình chuông, số không chung cho một hình dạng phẳng hơn với hai sườn dốc hơn, và các cặp độc lập cho một hình chuông hẹp hơn. Các thanh dưới các biểu đồ tần suất đánh dấu ba khoảng 95 phần trăm của @tbl:mcp-coin.
:::

::: check chk:mcp-correlated
1. Trong @eq:mcp-pairs, $r = 1$ và $r = -1$ cho những cặp nào?
2. Vì sao số không chung làm tăng $u(\rho)$, dù nó là cùng một sai số trong cả hai chiều dài?
3. Một mô phỏng rút $D$ và $H$ độc lập, mỗi đại lượng với $u = \qty{0.011902}{mm}$. Nó cho giá trị $u(\rho)$ nào, và nó bỏ sót hiệu ứng nào?
:::
