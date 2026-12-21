---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/03-integrals/exercises.md
source_hash: "741780f7"
translator: agent
reviewed_by: ""
---

## Đại lượng toàn phần và phần tử

::: exercise exr:itg-predict-check {level=1 kind=computation}
Ba định luật lực của @fig:itg-predict là, với $F_1 = \qty{20}{N}$ và $x_1 = \qty{0.10}{m}$: (A) $F = F_1\bigl[1 - (1 - x/x_1)^2\bigr]$, (B) $F = F_1 x/x_1$ và (C) $F = F_1 (x/x_1)^2$. (a) Kiểm tra rằng mỗi lực bắt đầu từ không và kết thúc ở $F_1$. (b) Tìm công của mỗi lực từ $x = 0$ đến $x = x_1$, và so sánh với các dự đoán của bạn. (c) Chứng tỏ rằng công của (A) và (C) cộng lại bằng $F_1 x_1$, và giải thích điều này bằng hình vẽ.
:::

::: exercise exr:itg-strips-curve {level=1 kind=computation}
Với lực (C) của @exr:itg-predict-check, tìm tổng trái và tổng phải của @eq:itg-sum với 4 dải. Công chính xác có nằm giữa chúng không? So sánh trung bình của hai tổng với công chính xác, và nói vì sao trung bình quá lớn.
:::

::: exercise exr:itg-bat {level=2 kind=computation}
Một cây gậy gỗ dài $L = \qty{0.84}{m}$ mảnh ở tay cầm và dày ở đầu xa (@fig:itg-exr-bat). Hãy mô hình hoá mật độ của nó là $\lambda(x) = 0{,}30 + 0{,}60(x/L)^2$, tính bằng kg/m, với $x$ tính từ đầu tay cầm. (a) Tìm khối lượng của nó. (b) Tìm khối tâm của nó, tính bằng mét và dưới dạng một phần của $L$. (c) Tìm mômen quán tính của nó đối với đầu tay cầm, trục mà người chơi vung gậy quanh đó.
:::

::: figure fig:itg-exr-bat {fig=f3-03-exr-bat width=0.8}
Một cây gậy được coi như một thanh có mật độ tăng dọc theo nó, và mật độ $\lambda(x)$ của nó từ tay cầm đến đầu xa.
:::

::: exercise exr:itg-hemisphere {level=2 kind=derivation}
Một bán cầu đặc có khối lượng riêng đều và bán kính $R$ đặt trên mặt phẳng của nó. Cắt nó thành các đĩa mỏng song song với mặt phẳng đó. (a) Viết bán kính của đĩa ở độ cao $z$, và khối lượng $\mathrm{d}m$ của nó. (b) Chứng tỏ rằng khối tâm ở $z = \tfrac38 R$. (c) So sánh với hình nón của @eq:itg-cone-cm, quay sao cho đáy của nó ở dưới. Vật nào có khối tâm thấp hơn, tính theo phần chiều cao của nó, và vì sao?
:::

::: exercise exr:itg-discharge {level=1 kind=computation}
Một tụ điện phóng điện qua một điện trở, và dòng điện giảm theo $I = I_0 e^{-t/\tau}$, với $I_0 = \qty{2.0}{mA}$ và $\tau = \qty{0.50}{s}$. (a) Tìm điện tích chạy qua trong \qty{1.0}{s} đầu tiên. (b) Tìm toàn bộ điện tích chạy qua, dưới dạng một tích phân suy rộng. (c) Phần nào của điện tích vẫn còn trên tụ điện sau \qty{1.0}{s}?
:::

## Các phương pháp và tích phân suy rộng

::: exercise exr:itg-mean-power {level=1 kind=computation}
(a) Tìm giá trị trung bình của $\sin^2(\omega t)$ trên một chu kì $2\pi/\omega$, với bảng của @sec:itg-techniques và @eq:itg-mean. (b) Một dòng điện $I = I_0\sin(\omega t)$ với $I_0 = \qty{2.0}{A}$ chạy trong một điện trở \qty{10}{\ohm}. Tìm công suất trung bình. (c) Dòng điện không đổi nào cho cùng công suất trung bình?
:::

::: exercise exr:itg-second-moment {level=2 kind=computation}
Với sự phân rã của @ex:itg-mean-life, tìm giá trị trung bình của $t^2$ trên mọi lần phân rã, $\int_0^\infty (t^2/\tau)\,e^{-t/\tau}\,\mathrm{d}t$, bằng tích phân từng phần hai lần. Tìm độ lệch chuẩn của thời gian sống của một hạt nhân. Một hạt nhân sống được $3\tau$ có hiếm không?
:::

::: exercise exr:itg-moon-escape {level=1 kind=computation}
Mặt Trăng có $GM = \qty{4.9028e12}{m^3/s^2}$ và bán kính \qty{1737.4}{km}. (a) Tìm tốc độ để thoát khỏi bề mặt của nó. (b) Một tàu thăm dò rời bề mặt Mặt Trăng với tốc độ \qty{3.0}{km/s}, thẳng đứng lên trên. Tìm tốc độ của nó ở rất xa Mặt Trăng, bỏ qua lực hút của Trái Đất.
:::

::: exercise exr:itg-sheet {level=2 kind=derivation}
Một tấm phẳng mang điện tích $\sigma$ trên một đơn vị diện tích, và rộng đến mức các mép của nó ở rất xa (@fig:itg-exr-sheet). Cắt nó thành các dải dài mảnh có độ rộng $\mathrm{d}x$, mỗi dải là một sợi dây tích điện với $\lambda = \sigma\,\mathrm{d}x$. (a) Dùng @eq:itg-line-field để viết trường của dải tại $x$ ở một điểm cách tấm một khoảng $d$, và thành phần của nó vuông góc với tấm. (b) Cộng các dải với dòng cho $1/(a^2 + x^2)$ trong bảng tích phân, và chứng tỏ rằng $E = \sigma/(2\varepsilon_0)$, không chứa $d$. (c) Tìm $E$ với $\sigma = \qty{1.0}{µC/m^2}$.
:::

::: figure fig:itg-exr-sheet {fig=f3-03-exr-sheet width=0.8}
Một tấm tích điện rộng nhìn từ cạnh, được cắt thành các dải mảnh, và trường của một dải tại một điểm ở khoảng cách $d$.
:::

::: exercise exr:itg-wire-potential {level=1 kind=computation}
Sợi dây của @ex:itg-line-field mang \qty{5.0}{nC/m}. Tìm hiệu điện thế giữa các điểm cách nó \qty{1.0}{cm} và \qty{10}{cm}, với @eq:itg-line-potential. Điểm nào có điện thế cao hơn?
:::

## Hàm Gauss và máy tính

::: exercise exr:itg-resistors {level=2 kind=computation}
Một cái máy làm ra các điện trở với giá trị trung bình \qty{100.0}{\ohm} và độ lệch chuẩn \qty{1.5}{\ohm}, theo một phân bố chuẩn. Trên hộp ghi "100 ohm, 2 phần trăm". Phần nào của các điện trở nằm ngoài khoảng ghi trên hộp? Máy phải cải thiện đến độ lệch chuẩn nào để 99,73 phần trăm nằm bên trong?
:::

::: exercise exr:itg-helium {level=1 kind=computation}
Tìm tốc độ có xác suất lớn nhất của các nguyên tử heli, có khối lượng mol \qty{4.002602}{g/mol}, ở \qty{300}{K}. So sánh với nitơ của @ex:itg-nitrogen, và cho tỉ số từ hai khối lượng mol, không cần dữ liệu nào khác.
:::

::: exercise exr:itg-air-half {level=2 kind=data}
Áp suất ở một độ cao là trọng lượng của không khí phía trên một mét vuông ở đó. Vậy một nửa không khí nằm dưới độ cao mà tại đó áp suất là $p_0/2$. Dùng các áp suất của bộ dữ liệu `ussa1976`, \qty{54048.3}{Pa} ở \qty{5}{km} và \qty{47217.6}{Pa} ở \qty{6}{km}, để tìm độ cao này bằng một đường thẳng giữa hai hàng. So sánh với @fig:itg-air-column b.
:::

::: exercise exr:itg-pendulum {level=3 kind=computation}
Một con lắc dài $L$ dao động với biên độ $\theta_0$ có chu kì
$$ T = 4\sqrt{\frac{L}{g}}\,K , \qquad K = \int_0^{\pi/2} \frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}} , \qquad k = \sin\frac{\theta_0}{2} . $$
(a) Chứng tỏ rằng $T$ tiến tới $2\pi\sqrt{L/g}$ khi biên độ nhỏ. (b) Với $\theta_0 = 90^\circ$, tìm $K$ bằng quy tắc Simpson với 2 dải và với 4 dải. Ước lượng sai số của kết quả thứ hai từ hiệu của hai kết quả. (c) Chu kì ở $90^\circ$ dài hơn chu kì của một dao động nhỏ bao nhiêu phần trăm (@fig:itg-exr-pendulum)?
:::

::: figure fig:itg-exr-pendulum {fig=f3-03-exr-pendulum width=0.8}
Hàm dưới dấu tích phân của $K$ cho một dao động $90^\circ$ theo $\varphi$, với năm giá trị mà quy tắc Simpson với 4 dải dùng. Đường nét đứt là hàm dưới dấu tích phân cho một dao động nhỏ.
:::
