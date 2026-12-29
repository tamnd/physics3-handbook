---
title: Tán sắc của thủy tinh và nước
source: content/E3-optics/13-light-in-matter/03-lim-dispersion.md
source_hash: "c91cfee0"
translator: agent
reviewed_by: ""
---

Một cộng hưởng cho đúng dạng của $n(\lambda)$ trong vùng nhìn thấy, nhưng không còn đúng trong vùng hồng ngoại (@sec:lim-resonance-glass). Các nhà sản xuất thủy tinh cần chiết suất chính xác tới năm chữ số thập phân trên toàn bộ khoảng mà thủy tinh trong suốt. Họ mô tả chiết suất như thế nào, và một con số duy nhất như số Abbe cho ta biết gì về các electron?

## Công thức Cauchy

Năm 1836, Cauchy đề xuất một chuỗi theo lũy thừa của $1/\lambda^2$ cho chiết suất [@cauchy1836]. Hai số hạng đầu của nó là
$$ n = A + \frac{B_\mathrm{c}}{\lambda^2} , $$ {#eq:lim-cauchy}
với hai hằng số $A$ và $B_\mathrm{c}$ cho mỗi chất. Mô hình electron gắn với lò xo cho thấy công thức này từ đâu mà có.

::: derivation der:lim-cauchy (Công thức Cauchy từ một cộng hưởng)
Xuất phát từ @eq:lim-one-term và xét $\lambda$ dài hơn nhiều so với $\lambda_0$. Khi đó $\lambda_0^2/\lambda^2$ nhỏ, và $1/(1 - \lambda_0^2/\lambda^2) \approx 1 + \lambda_0^2/\lambda^2$. Vậy
$$ n^2 \approx 1 + B + \frac{B\lambda_0^2}{\lambda^2} . $$
Viết $n_\infty = \sqrt{1 + B}$, chiết suất đối với sóng dài trong mô hình này. Số hạng cuối nhỏ so với $n_\infty^2$, và $\sqrt{a^2 + \epsilon} \approx a + \epsilon/(2a)$. Ta được
$$ n \approx n_\infty + \frac{B\lambda_0^2}{2n_\infty}\,\frac{1}{\lambda^2} , $$
chính là @eq:lim-cauchy với $A = n_\infty$ và $B_\mathrm{c} = B\lambda_0^2/(2n_\infty)$.
:::

Với N-BK7, $B = 1{,}2646$ và $\lambda_0 = \qty{97.5}{nm}$ cho $A = 1{,}5049$ và $B_\mathrm{c} = 0{,}00400\ \mu\mathrm{m}^2$. Khớp trực tiếp @eq:lim-cauchy qua vạch F và vạch C cho $A = 1{,}50453$ và $B_\mathrm{c} = 0{,}00422\ \mu\mathrm{m}^2$. Phép khớp này dự đoán $n_\mathrm{d} = 1{,}51675$, so với giá trị đo được 1,51680. Trong vùng nhìn thấy, hai số hạng của Cauchy tốt ngang một cộng hưởng. Chúng cũng sai ở cùng một chỗ, vùng hồng ngoại. Ở \qty{1014}{nm} phép khớp cao hơn $0{,}0013$, và ở \qty{1550}{nm} nó cao hơn $0{,}0056$.

## Công thức Sellmeier

Năm 1871, Sellmeier giải thích thứ tự lạ của các màu mà một số thuốc nhuộm cho khi đặt trong lăng kính. Ông gán cho các phân tử những tần số dao động riêng của chúng [@sellmeier1871]. Công thức chiết suất của ông là tổng của các số hạng giống @eq:lim-one-term, mỗi số hạng ứng với một cộng hưởng:
$$ n^2 - 1 = \sum_i \frac{B_i\lambda^2}{\lambda^2 - C_i} . $$ {#eq:lim-sellmeier}
Đây là **công thức Sellmeier**. Mỗi số hạng có độ mạnh $B_i$ và hằng số $C_i = \lambda_i^2$, bình phương bước sóng cộng hưởng của nó. Catalô của các nhà sản xuất thủy tinh cho ba số hạng cho mỗi loại thủy tinh [@schott2017catalogue].

| Chất | $\lambda_1$ | $\lambda_2$ | $\lambda_3$ | Nguồn |
| --- | --- | --- | --- | --- |
| N-BK7 | \qty{77.5}{nm} | \qty{141.5}{nm} | \qty{10.18}{\mu m} | [@schott2014nbk7] |
| silica nung chảy | \qty{68.4}{nm} | \qty{116.2}{nm} | \qty{9.90}{\mu m} | [@malitson1965] |
| N-SF11 | \qty{114.8}{nm} | \qty{249.6}{nm} | \qty{12.46}{\mu m} | [@schott2017catalogue] |

: Các cộng hưởng của ba phép khớp Sellmeier, $\lambda_i = \sqrt{C_i}$. Daimon và Masumura khớp nước ở \qty{20}{°C} bằng bốn số hạng, ở \qty{71.4}{nm}, \qty{135.0}{nm}, \qty{161.9}{nm} và \qty{3.27}{\mu m} [@daimon2007]. {#tbl:lim-resonances}

Hai số hạng của mỗi loại thủy tinh nằm trong vùng tử ngoại. Chúng đại diện cho các dải hấp thụ của electron. Số hạng thứ ba nằm gần \qty{10}{\mu m}, trong vùng hồng ngoại. Nó đại diện cho dao động của các nguyên tử nặng, vốn hấp thụ mạnh ở đó. Với nước, số hạng cuối nằm gần \qty{3}{\mu m}, nơi liên kết giữa ôxi và hiđrô dao động.

Số hạng hồng ngoại chính là thứ mà một cộng hưởng còn thiếu. Dưới bước sóng của chính nó, $\lambda^2 - C_3$ âm, nên số hạng này âm. Ở \qty{1550}{nm}, số hạng thứ ba của N-BK7 cộng thêm $-0{,}0240$ vào $n^2$, làm $n$ giảm $0{,}0080$ (@fig:lim-sellmeier). Con số này cỡ độ lệch của một cộng hưởng trong @sec:lim-resonance-glass.

::: figure fig:lim-sellmeier {fig=e3-13-sellmeier width=1}
Công thức Sellmeier cho các chất thật. (a) Chiết suất của N-BK7 và silica nung chảy từ \qty{0.3}{\mu m} đến \qty{1.6}{\mu m}, và của nước tới \qty{1.13}{\mu m}, nơi phép khớp của nó kết thúc, theo @eq:lim-sellmeier với các hệ số của bộ dữ liệu `refractive-index`. Các chấm là chiết suất trong bảng của bộ dữ liệu, ở 14 bước sóng từ \qty{404.7}{nm} đến \qty{1550}{nm} cho các loại thủy tinh và ở 12 bước sóng cho nước. (b) Ba số hạng của N-BK7, $B_i\lambda^2/(\lambda^2 - C_i)$, theo bước sóng. Hai số hạng tử ngoại giảm chậm về giá trị của chúng ở bước sóng dài, $B_1$ và $B_2$. Số hạng hồng ngoại âm và có độ lớn tăng theo bước sóng.
:::

Các số hạng khớp được không phải là những cộng hưởng đo được. Chúng đại diện cho nhiều dải hấp thụ, như một cộng hưởng đã làm, và công thức chỉ đúng trong khoảng mà nó được khớp. SCHOTT khớp N-BK7 từ \qty{0.3}{\mu m} đến \qty{2.5}{\mu m} [@schott2014nbk7]. Gần một cộng hưởng, công thức tiến ra vô cùng, trong khi chất thật thì hấp thụ. Tuy vậy, bên trong cửa sổ, chiết suất trong bảng thông số suy ra được từ ba số hạng tới chữ số thập phân cuối cùng trong năm chữ số của chúng.

## Số Abbe

Chương 3 đã gặp **số Abbe**, đại lượng đo mức thay đổi của chiết suất từ lam đến đỏ (@eq:lns-abbe). $V_\mathrm{d}$ lớn nghĩa là các màu tách ra ít.

::: example ex:lim-bk7-abbe (Số Abbe của N-BK7)
Bảng thông số của N-BK7 cho $n_\mathrm{F} = 1{,}52238$, $n_\mathrm{d} = 1{,}51680$ và $n_\mathrm{C} = 1{,}51432$ [@schott2014nbk7]. Tìm $V_\mathrm{d}$, và tìm xem việc làm tròn các chiết suất có thể làm nó thay đổi bao nhiêu.

*Ước lượng.* Chiết suất giảm khoảng 0,008 từ lam đến đỏ, và $n_\mathrm{d} - 1 \approx 0{,}5$. Vậy $V_\mathrm{d} \approx 0{,}5/0{,}008 \approx 60$.

*Lời giải.* Theo @eq:lns-abbe,
$$ V_\mathrm{d} = \frac{1.51680 - 1}{1.52238 - 1.51432} = \frac{0.51680}{0.00806} = 64.12 . $$
Mỗi chiết suất được làm tròn tới năm chữ số thập phân, nên có thể sai tới $5 \times 10^{-6}$. Khi đó hiệu $n_\mathrm{F} - n_\mathrm{C}$ có thể sai tới $1 \times 10^{-5}$, tức $0{,}12\,\%$ của nó. Vậy $V_\mathrm{d}$ có thể sai tới $0{,}08$.

*Kiểm tra.* SCHOTT cho $V_\mathrm{d} = 64{,}17$, tính từ các chiết suất trước khi làm tròn. Độ chênh $0{,}05$ nằm trong khoảng $0{,}08$ mà việc làm tròn cho phép. Hiệu của hai số gần nhau cần nhiều chữ số hơn chính các số đó.
:::

Cùng công thức đó cho $V_\mathrm{d} = 67{,}8$ với silica nung chảy, $55{,}8$ với nước và $25{,}7$ với thủy tinh flint nặng N-SF11. Các nhà sản xuất thủy tinh xếp các loại thủy tinh của họ trên giản đồ Abbe, $n_\mathrm{d}$ theo $V_\mathrm{d}$, với $V_\mathrm{d}$ tăng về bên trái (@fig:lim-abbe). Thủy tinh crown có $V_\mathrm{d}$ lớn hơn khoảng 50, còn thủy tinh flint nằm dưới.

Điều gì quyết định $V_\mathrm{d}$? Lại dùng một cộng hưởng, ở xa $\lambda_0$, như trong @der:lim-cauchy. Khi đó $n^2 \approx 1 + B + B\lambda_0^2/\lambda^2$. Hiệu các bình phương ở F và C là
$$ n_\mathrm{F}^2 - n_\mathrm{C}^2 \approx B\lambda_0^2\,\Delta_\mathrm{FC} , \qquad \Delta_\mathrm{FC} = \frac{1}{\lambda_\mathrm{F}^2} - \frac{1}{\lambda_\mathrm{C}^2} = 1.910\ \mu\mathrm{m}^{-2} . $$
Vì $n_\mathrm{F}^2 - n_\mathrm{C}^2 = (n_\mathrm{F} + n_\mathrm{C})(n_\mathrm{F} - n_\mathrm{C})$ và $n_\mathrm{F} + n_\mathrm{C} \approx 2n_\mathrm{d}$, độ tách màu là $n_\mathrm{F} - n_\mathrm{C} \approx B\lambda_0^2\Delta_\mathrm{FC}/(2n_\mathrm{d})$. Tương tự, $n_\mathrm{d} - 1 = (n_\mathrm{d}^2 - 1)/(n_\mathrm{d} + 1) \approx B/(n_\mathrm{d} + 1)$. Chia hai biểu thức cho nhau, $B$ bị triệt tiêu:
$$ V_\mathrm{d} \approx \frac{2n_\mathrm{d}}{n_\mathrm{d} + 1}\,\frac{1}{\lambda_0^2\,\Delta_\mathrm{FC}} . $$ {#eq:lim-abbe-resonance}
Thừa số thứ nhất thay đổi ít, từ 1,20 đến 1,32 với các loại thủy tinh của @fig:lim-abbe. Vậy số Abbe chủ yếu phụ thuộc vào vị trí của cộng hưởng, chứ không vào độ mạnh của nó.

Catalô xác nhận điều này. Khớp một cộng hưởng qua chiết suất F và C của từng loại trong 26 loại thủy tinh của bộ dữ liệu. Giá trị $\lambda_0$ khớp được trải từ \qty{85}{nm} với N-FK51A đến \qty{172}{nm} với N-SF66. Thế nhưng $V_\mathrm{d}\lambda_0^2$ nằm trong khoảng từ $0{,}606$ đến $0{,}640\ \mu\mathrm{m}^2$ với tất cả các loại. @eq:lim-abbe-resonance cho giá trị cao hơn từ \qty{3}{\%} đến \qty{12}{\%}, vì nó bỏ đi các lũy thừa bậc cao của $\lambda_0^2/\lambda^2$. Vậy thủy tinh flint tán sắc mạnh vì cộng hưởng của nó nằm gần vùng nhìn thấy hơn. Độ mạnh $B$ của nó quyết định chiết suất. Các thủy tinh lantan cho thấy hai đại lượng này tách biệt nhau: N-LAK33B có $n_\mathrm{d} = 1{,}755$, cao như một thủy tinh flint, nhưng $V_\mathrm{d} = 52{,}3$, cao như một thủy tinh crown.

::: figure fig:lim-abbe {fig=e3-13-abbe width=1}
Giản đồ Abbe của 26 loại thủy tinh SCHOTT [@schott2017catalogue]. (a) $n_\mathrm{d}$ theo $V_\mathrm{d}$, với $V_\mathrm{d}$ tăng về bên trái, như cách các nhà sản xuất thủy tinh vẽ. Thủy tinh crown phần lớn nằm bên trái đường $V_\mathrm{d} = 50$, còn thủy tinh flint nằm bên phải. (b) Cộng hưởng $\lambda_0$ của một số hạng, khớp qua vạch F và vạch C của từng loại thủy tinh, theo $V_\mathrm{d}$. Đường cong là $V_\mathrm{d}\lambda_0^2 = 0{,}617\ \mu\mathrm{m}^2$, giá trị trung bình của 26 loại thủy tinh. Loại thủy tinh có cộng hưởng gần vùng nhìn thấy hơn thì tách các màu ra xa hơn.
:::

## Độ tách màu của lăng kính

Một lăng kính mỏng có góc chiết quang nhỏ $A$ làm lệch tia sáng một góc $\delta = (n - 1)A$ (@sec:rfr-plates-prisms). Khi đó tia lam và tia đỏ lệch khác nhau $(n_\mathrm{F} - n_\mathrm{C})A$. Chia cho góc lệch của ánh sáng vàng, $\delta_\mathrm{d} = (n_\mathrm{d} - 1)A$:
$$ \delta_\mathrm{F} - \delta_\mathrm{C} = \frac{\delta_\mathrm{d}}{V_\mathrm{d}} . $$ {#eq:lim-thin-spread}
Một lăng kính mỏng bằng N-BK7 với $A = 10^\circ$ làm lệch ánh sáng vàng $5{,}17^\circ$ và tách lam khỏi đỏ $0{,}081^\circ$. Cũng lăng kính đó bằng N-SF11 làm lệch ánh sáng vàng $7{,}85^\circ$, nhưng tách các màu $0{,}306^\circ$, xa gần gấp bốn lần.

Lăng kính $60^\circ$ không mỏng. Ở góc lệch cực tiểu, tia sáng đi qua nó đối xứng, và $n\sin(A/2) = \sin\theta_1$ (@eq:rfr-min-deviation). Thay đổi $n$ một lượng $\mathrm{d}n$ với $A$ không đổi. Khi đó $\sin(A/2)\,\mathrm{d}n = \cos\theta_1\,\mathrm{d}\theta_1$. Góc lệch là $\delta_\mathrm{m} = 2\theta_1 - A$, nên $\mathrm{d}\delta_\mathrm{m} = 2\,\mathrm{d}\theta_1$, và
$$ \frac{\mathrm{d}\delta_\mathrm{m}}{\mathrm{d}n} = \frac{2\sin(A/2)}{\cos\theta_1} . $$ {#eq:lim-prism-dn}
Với N-BK7 ở $60^\circ$, $\theta_1 = 49{,}3^\circ$, và $\mathrm{d}\delta_\mathrm{m}/\mathrm{d}n = 1{,}53$ radian, tức $88^\circ$, cho mỗi đơn vị chiết suất. Độ tách từ C đến F là $0{,}709^\circ$, và với N-SF11 là $3{,}94^\circ$ (@fig:lim-prism-spread). Vì vậy lăng kính của kính quang phổ tốt nhất nên làm bằng thủy tinh flint có số Abbe nhỏ, còn thấu kính đơn nên làm bằng thủy tinh crown có số Abbe lớn.

::: figure fig:lim-prism-spread {fig=e3-13-prism-spread width=1 interactive=lim-prism}
Độ tách màu của lăng kính $60^\circ$, với mỗi màu ở góc lệch cực tiểu của chính nó, từ các hệ số Sellmeier của SCHOTT. (a) Lăng kính N-BK7 với các tia của vạch C, d và F. Chùm tia được vẽ rộng gấp mười lần thực tế. (b) Độ tách $\delta_\mathrm{F} - \delta_\mathrm{C}$ theo $V_\mathrm{d}$ cho 26 loại thủy tinh của @fig:lim-abbe. Nó trải từ $0{,}49^\circ$ với N-FK51A đến gần $10^\circ$ với N-SF66, loại có các tia ló ra gần như dọc theo mặt lăng kính. Trong hình động, hãy chọn một loại thủy tinh và xem chùm tia và góc lệch thay đổi.
:::

::: check chk:lim-dispersion
1. Một loại thủy tinh có $A = 1{,}5000$ và $B_\mathrm{c} = 0{,}0040\ \mu\mathrm{m}^2$ trong @eq:lim-cauchy. Tìm chiết suất của nó ở \qty{400}{nm} và ở \qty{700}{nm}.
2. Vì sao số hạng hồng ngoại của @eq:lim-sellmeier âm trong vùng nhìn thấy?
3. Thủy tinh P có $n_\mathrm{d} = 1{,}62$ và $V_\mathrm{d} = 60$, còn thủy tinh Q có $n_\mathrm{d} = 1{,}62$ và $V_\mathrm{d} = 36$. Loại nào có cộng hưởng gần vùng nhìn thấy hơn? Dùng $V_\mathrm{d}\lambda_0^2 \approx 0{,}62\ \mu\mathrm{m}^2$ để ước lượng cho cả hai.
4. Một lăng kính mỏng làm lệch ánh sáng vàng $4{,}0^\circ$, và thủy tinh của nó có $V_\mathrm{d} = 40$. Tia F và tia C cách nhau bao xa?
:::
