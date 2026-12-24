---
title: Từ trường và hình dạng Trái Đất
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/06-lgd-earth.md
source_hash: "105349f2"
translator: agent
reviewed_by: ""
---

Tàu thủy, máy bay và điện thoại đều cần biết từ trường Trái Đất tại chỗ và vào lúc của mình. Không ai đo được nó ở khắp nơi, nên các đài quan sát và vệ tinh đo ở những chỗ có thể đo, rồi một phép khớp biến dữ liệu của họ thành các hệ số của @eq:lgd-general. Phần này đọc các hệ số ấy: trước hết là từ trường, sau đó là khai triển cùng loại cho lực hút của Trái Đất lên vệ tinh.

## Các hệ số của từ trường

Phía trên mặt đất, không khí hầu như không mang dòng điện, nên từ trường là $\mathbf{B} = -\nabla V$ với $\nabla^2 V = 0$. Trường Địa từ Quy chiếu Quốc tế viết thế của các nguồn bên trong Trái Đất là
$$ V = a\sum_{n=1}^{13}\left(\frac{a}{r}\right)^{n+1}\sum_{m=0}^{n}\left(g_n^m\cos m\varphi + h_n^m\sin m\varphi\right)S_n^m(\cos\theta) , $$ {#eq:lgd-igrf}
với bán kính quy chiếu $a = \qty{6371.2}{km}$ và các hàm Schmidt của @eq:lgd-schmidt [@beggan2026]. Các bảng gọi bậc là $n$, còn chương này gọi là $\ell$. Ở đây $\theta$ là góc cực, bằng $90°$ trừ vĩ độ, và $\varphi$ là kinh độ đông. Các số $g_n^m$ và $h_n^m$ là **hệ số Gauss địa từ**, tính bằng nanôtesla. Mỗi mô hình liệt kê chúng năm năm một lần, kèm tốc độ biến đổi cho năm năm sau, vì từ trường trôi dần.

Từ trường tại một chỗ suy ra bằng phép lấy đạo hàm. Thành phần hướng bắc là $X = -B_\theta$, hướng đông là $Y = B_\varphi$ và hướng xuống là $Z = -B_r$, với
$$ B_r = -\frac{\partial V}{\partial r} , \qquad B_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} , \qquad B_\varphi = -\frac{1}{r\sin\theta}\frac{\partial V}{\partial\varphi} . $$
Từ đó có độ lớn $F$ và thành phần nằm ngang $H = \sqrt{X^2 + Y^2}$. Độ lệch từ $D$ là góc của $H$ về phía đông so với hướng bắc thật, còn độ từ khuynh $I$ là góc của từ trường dưới mặt phẳng ngang.

## Lưỡng cực và độ nghiêng của nó

Bậc $n = 1$ có ba hệ số. Với $S_1^0 = \cos\theta$ và $S_1^1 = \sin\theta$, thế của nó là
$$ V_1 = \frac{a^3}{r^2}\left(g_1^0\cos\theta + g_1^1\sin\theta\cos\varphi + h_1^1\sin\theta\sin\varphi\right) = \frac{a^3}{r^2}\,\mathbf{g}\cdot\hat{\mathbf{r}} , $$
với $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ theo các trục $x$, $y$, $z$. Đó là thế $\mu_0\,\mathbf{m}\cdot\hat{\mathbf{r}}/(4\pi r^2)$ của một lưỡng cực đặt ở tâm, với $\mathbf{m} = 4\pi a^3\mathbf{g}/\mu_0$. Trên xích đạo của lưỡng cực này từ trường là $B_0 = \lvert\mathbf{g}\rvert$, còn ở hai cực của nó là $2B_0$.

::: example ex:lgd-earth-dipole (Nam châm trong lòng Trái Đất)
IGRF-14 cho năm 2025 các giá trị $g_1^0 = \qty{-29350.0}{nT}$, $g_1^1 = \qty{-1410.3}{nT}$ và $h_1^1 = \qty{4545.5}{nT}$. Tìm mômen lưỡng cực của Trái Đất, độ nghiêng của trục lưỡng cực và nơi trục ấy nhô ra ở phía bắc.

*Ước lượng.* Hệ số đầu lớn gấp mười hai hệ số kia, nên trục lưỡng cực gần trục quay. Với $B_0 \approx \qty{3e-5}{T}$ và $a^3 \approx \qty{2.6e20}{m^3}$, mômen vào cỡ $10^7 \times \qty{2.6e20}{} \times \qty{3e-5}{} \approx \qty{8e22}{A.m^2}$.

*Lời giải.* Độ lớn của $\mathbf{g}$ là $B_0 = \sqrt{29350.0^2 + 1410.3^2 + 4545.5^2}\ \unit{nT} = \qty{29733}{nT}$. Với $4\pi/\mu_0 = \qty{1e7}{A/(T.m)}$,
$$ m = \frac{4\pi a^3 B_0}{\mu_0} = 10^7 \times (\qty{6.3712e6}{m})^3 \times \qty{2.9733e-5}{T} = \qty{7.69e22}{A.m^2} . $$
Mômen hướng theo $\mathbf{g}$, chủ yếu về phía $-z$, nên nam châm trong lòng Trái Đất có cực nam ở phía bắc. Trục cắt bán cầu bắc theo hướng $-\mathbf{g}$, lệch khỏi trục quay một góc $\theta_0$ với $\cos\theta_0 = -g_1^0/B_0 = 0{,}98711$, nên độ nghiêng là $\theta_0 = \qty{9.21}{°}$. Kinh độ của nó là góc của $(-g_1^1, -h_1^1) = (1410{,}3; -4545{,}5)$, tức \qty{-72.76}{°}. Cực địa từ bắc nằm ở \qty{80.79}{°} vĩ bắc, \qty{72.76}{°} kinh tây, giữa Canada và Greenland.

*Kiểm tra.* Từ trường ở hai cực của lưỡng cực này là $2B_0 = \qty{59.5}{\mu T}$, giá trị lớn nhất trong hình (b) của @fig:lgd-opening.
:::

Cực địa từ là cực của lưỡng cực khớp nhất, không phải chỗ kim la bàn dựng đứng. Chỗ đó, gọi là cực từ, là nơi $H = 0$ trong toàn bộ mô hình. Năm 2025 nó nằm gần \qty{85.7}{°} vĩ bắc, \qty{138.8}{°} kinh đông, cách cực địa từ \qty{13}{°}, do các bậc cao đẩy tới đó. Lưỡng cực cũng thay đổi (@fig:lgd-dipole-history). Từ 1900 tới 2025, từ trường $B_0$ của nó giảm từ \qty{32176}{nT} xuống \qty{29733}{nT}, tức \qty{7.6}{\%}. Độ nghiêng tăng tới \qty{11.54}{°} vào năm 1955 và từ đó giảm dần, còn \qty{9.21}{°}.

::: figure fig:lgd-dipole-history {fig=f4-09-dipole-history width=1}
Lưỡng cực của Trái Đất theo 26 mô hình của IGRF-14, từ 1900 tới 2025, năm năm một chấm. (a) Từ trường $B_0$ trên xích đạo của nó, từ \qty{32176}{nT} xuống \qty{29733}{nT}. (b) Góc nghiêng của trục lưỡng cực so với trục quay, lớn nhất vào năm 1955 với \qty{11.54}{°}.
:::

## Mỗi bậc góp bao nhiêu

Có thể so các bậc theo công suất. Trung bình của $B^2$ trên mặt cầu $r = a$ tách thành mỗi bậc một số hạng, vì các hàm điều hòa trực giao. Theo thang Schmidt, số hạng bậc $n$ là
$$ R_n = (n + 1)\sum_{m=0}^{n}\left[\left(g_n^m\right)^2 + \left(h_n^m\right)^2\right] . $$ {#eq:lgd-lowes}
Với năm 2025, lưỡng cực cho $R_1 = \qty{1.768e9}{nT^2}$, chiếm \qty{92.9}{\%} tổng số. Tứ cực cho $R_2 = \qty{8.53e7}{nT^2}$, còn $R_{13}$ chỉ có \qty{127.5}{nT^2}. Trên thang logarit, công suất giảm dọc một đường gần thẳng (@fig:lgd-lowes).

Sự giảm này đến từ khoảng cách, như ở @sec:lgd-multipoles. Các nguồn nằm trong lõi lỏng, dưới bán kính $c = \qty{3485}{km}$. Theo @eq:lgd-igrf, khi đi xuống tới $r = c$, mỗi hệ số tăng theo $(a/c)^{n+2}$, nên $R_n$ tăng theo $(a/c)^{2n+4}$. Tại mặt trên của lõi, mọi bậc từ 2 tới 13 mang công suất xấp xỉ nhau, trong khoảng $4{,}5 \times 10^9$ tới $1{,}6 \times 10^{10}$ tính bằng $\unit{nT^2}$. Lớp manti dày \qty{2900}{km} lọc bỏ các hình mịn, giống như nửa bán kính đã lọc dải $\ell = 9$ ở @sec:lgd-spheres. Trên bậc 13, tại mặt đất, từ trường của đá nhiễm từ trong vỏ trội hơn, và mô hình dừng ở đó.

::: figure fig:lgd-lowes {fig=f4-09-lowes width=1}
Công suất của từ trường Trái Đất theo từng bậc $n$, tính từ @eq:lgd-lowes, trên thang logarit. (a) Tại mặt đất, $r = a$, năm 2025 (chấm), từ \qty{1.768e9}{nT^2} của lưỡng cực tới \qty{127.5}{nT^2} của $n = 13$. (b) Cũng các số ấy nhân với $(a/c)^{2n+4}$, tại mặt trên của lõi, $r = \qty{3485}{km}$. Từ $n = 2$ trở đi chúng chênh nhau không quá 4 lần.
:::

Việc cắt chuỗi hiện rõ trên bản đồ (@fig:lgd-degrees). Từ trường tới bậc 2 đã có một vùng yếu, ở \qty{11}{°} vĩ nam, \qty{53}{°} kinh tây trên Brazil; toàn bộ mô hình đặt vùng ấy ở \qty{26}{°} vĩ nam, \qty{60}{°} kinh tây. Dù vậy bậc 2 vẫn lệch khỏi toàn bộ mô hình \qty{5.1}{\mu T} theo căn bình phương trung bình. Tới bậc 4 độ lệch là \qty{1.1}{\mu T}, tới bậc 8 là \qty{91}{nT}. Tại Hà Nội, lưỡng cực cho \qty{31.5}{\mu T}, bậc 2 cho \qty{40.6}{\mu T}, và toàn bộ mô hình cho \qty{45.8}{\mu T}.

::: figure fig:lgd-degrees {fig=f4-09-degrees width=1 interactive=lgd-igrf}
Từ trường Trái Đất năm 2025 tính từ các hệ số tới bậc 2, trên bản đồ của @fig:lgd-opening. (a) Độ lớn, với màu xám đổi bậc sau mỗi \qty{5}{\mu T} và các đường 30, 40, 50 và \qty{60}{\mu T}. (b) Độ lệch so với toàn bộ mô hình tới bậc 13, với các đường $-10$, $-5$, $5$ và \qty{10}{\mu T} (màu nhấn ở nơi mô hình mạnh hơn). Chấm là Hà Nội. Trong hình động, bạn chọn bậc lớn nhất từ 1 tới 13 và xem độ lệch thu nhỏ lại.
:::

## Chỗ phình và quỹ đạo

Trọng trường bên ngoài Trái Đất tuân theo cùng phương trình Laplace, và trắc địa học khai triển nó theo cùng cách. Trái Đất quay nên phình ra ở xích đạo: độ dẹt của nó là $1/298{,}26$ [@petit2010]. Chỗ phình có trục đối xứng, nên số hạng chính của nó là số hạng đới, một $P_2$:
$$ U = -\frac{GM}{r}\left[1 - J_2\left(\frac{R}{r}\right)^2 P_2(\cos\theta) - \dots\right] , \qquad J_2 = \qty{1.0826e-3}{} , $$ {#eq:lgd-j2}
với $GM = \qty{3.986004e14}{m^3/s^2}$ và $R = \qty{6378.137}{km}$. Số này là **hệ số đới $J_2$**. Nó dương vì phần khối lượng dư nằm quanh xích đạo, nơi $P_2(\cos\theta) = -\tfrac{1}{2}$.

Vệ tinh trên quỹ đạo nghiêng bay qua chỗ phình, và chỗ phình kéo nó về phía mặt phẳng xích đạo. Lực kéo tạo một mômen lên quỹ đạo, và quỹ đạo quay như con quay hồi chuyển: mặt phẳng của nó tuế sai quanh trục Trái Đất. Lấy trung bình trên một vòng, @eq:lgd-j2 cho tốc độ quay của nút, tức điểm vệ tinh cắt xích đạo khi đi lên phía bắc:
$$ \dot\Omega = -\frac{3}{2}\,n\,J_2\left(\frac{R}{a}\right)^2\cos i , \qquad n = \sqrt{\frac{GM}{a^3}} , $$ {#eq:lgd-precession}
cho quỹ đạo tròn bán kính $a$ và góc nghiêng $i$. Ở đây $n$ là tốc độ góc của vệ tinh và $a$ là bán kính quỹ đạo của nó, không phải bậc và bán kính quy chiếu của @eq:lgd-igrf. Quỹ đạo đi về phía đông, với $i < 90°$, quay về phía tây. Quỹ đạo cực không quay, còn quỹ đạo vượt qua hai cực, $i > 90°$, quay về phía đông (@fig:lgd-precession).

::: example ex:lgd-sun-sync (Quỹ đạo giữ nhịp với Mặt Trời)
Một vệ tinh khí tượng bay ở độ cao \qty{800}{km} trên quỹ đạo tròn. Mặt phẳng quỹ đạo phải quay về phía đông \qty{360}{°} mỗi năm, để vệ tinh bay qua mỗi nơi vào cùng một giờ địa phương. Tìm góc nghiêng.

*Ước lượng.* Mặt phẳng phải quay về phía đông, nên quỹ đạo phải vượt qua hai cực, $i > 90°$. Tốc độ cần, cỡ \qty{1}{°} mỗi ngày, là nhỏ, nên $i$ phải gần \qty{90}{°}.

*Lời giải.* Bán kính là $a = \qty{7178.1}{km}$, nên $n = \sqrt{GM/a^3} = \qty{1.0381e-3}{rad/s}$ và chu kì là \qty{100.9}{min}. Với các số này
$$ \frac{3}{2}\,n\,J_2\left(\frac{R}{a}\right)^2 = \qty{1.3310e-6}{rad/s} = \qty{6.589}{°/d} . $$
Năm tính theo các mùa dài \qty{365.2422}{d}, nên tốc độ cần là $\dot\Omega = \qty{0.98565}{°/d}$. Khi đó $\cos i = -0{,}98565/6{,}589 = -0{,}14959$, và $i = \qty{98.60}{°}$.

*Kiểm tra.* Trạm vũ trụ, ở độ cao \qty{420}{km} và góc nghiêng \qty{51.64}{°}, có $\dot\Omega = \qty{-4.95}{°/d}$ theo @eq:lgd-precession. Mặt phẳng quỹ đạo của trạm quả thật quay về phía tây chừng \qty{5}{°} mỗi ngày.
:::

::: figure fig:lgd-precession {fig=f4-09-precession width=1}
Sự quay của mặt phẳng quỹ đạo do chỗ phình của Trái Đất. (a) Một quỹ đạo nghiêng quanh Trái Đất dẹt, với độ dẹt vẽ phóng to 40 lần. Chỗ phình kéo quỹ đạo về phía xích đạo, và nút $\Omega$ quay quanh trục. (b) Tốc độ $\dot\Omega$ theo @eq:lgd-precession, vẽ theo góc nghiêng $i$, cho các quỹ đạo tròn ở độ cao \qty{800}{km} (màu nhấn) và \qty{400}{km} (nét đứt). Đường mảnh là \qty{0.98565}{°/d}, tốc độ giữ nhịp với Mặt Trời; quỹ đạo \qty{800}{km} gặp nó tại \qty{98.60}{°} (chấm).
:::

::: check chk:lgd-earth
1. Vì sao thế IGRF bắt đầu từ $n = 1$ chứ không từ $n = 0$?
2. Năm 1900, $g_1^0 = \qty{-31543}{nT}$. Khi đó lưỡng cực mạnh hơn hay yếu hơn năm 2025, nếu hai hệ số kia thay đổi ít?
3. Với góc nghiêng nào thì mặt phẳng của quỹ đạo tròn hoàn toàn không quay?
:::
