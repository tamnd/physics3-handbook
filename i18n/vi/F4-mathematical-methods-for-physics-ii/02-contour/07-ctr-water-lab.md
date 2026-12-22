---
title: "Thực hành: chiết suất của nước từ sự hấp thụ của nó"
source: content/F4-mathematical-methods-for-physics-ii/02-contour/07-ctr-water-lab.md
source_hash: "01ec67f1"
translator: agent
reviewed_by: ""
---

Nước trong suốt trong vùng khả kiến. Ở màu lam, tại \qty{0.480}{\mu m}, hệ số tắt của nó là $\kappa = 7{,}1 \times 10^{-10}$, nên biên độ của một sóng chỉ giảm theo thừa số $e$ sau $\lambda/(2\pi\kappa) = \qty{108}{m}$. Trong vùng tử ngoại, dưới khoảng \qty{0.17}{\mu m}, nó hấp thụ mạnh, và trong vùng hồng ngoại sự hấp thụ của nó tăng dần từ khoảng \qty{1}{\mu m} trở đi, với các dải mạnh gần \qty{3}{\mu m} và \qty{6}{\mu m} (@fig:ctr-water-nk). Hệ thức @eq:ctr-kk-index nói rằng chiết suất của nước trong vùng khả kiến, gần $1{,}333$, do sự hấp thụ này ở các bước sóng khác quyết định. Bài thực hành này kiểm tra khẳng định đó trên một bảng số liệu đo.

::: figure fig:ctr-water-nk {fig=f4-02-water-nk width=1}
Bảng của nước lỏng trong `water-optical`, theo bước sóng trong chân không từ \qty{0.034}{\mu m} tới \qty{10}{cm}, trên các thang lôgarit, với vùng khả kiến được tô màu. (a) Hệ số tắt $\kappa$, với một lưới tại các lũy thừa của 10. (b) Chiết suất $n$, trũng xuống ở phía sóng ngắn của mỗi dải và giảm xuống dưới 1 trong vùng tử ngoại xa, như ở phía trên vạch của @fig:ctr-kk-lorentz; ở các bước sóng dài nó leo lên về phía $8{,}8$.
:::

Hệ thức được viết với $\omega$, nhưng số sóng $\tilde\nu = 1/\lambda$ tỉ lệ với $\omega$, và thừa số tỉ lệ triệt tiêu. Vậy @eq:ctr-kk-index vẫn đúng với $\tilde\nu$ thay cho $\omega$. Hệ thức *có trừ* là hiệu của @eq:ctr-kk-index tại $\tilde\nu$ và tại một số sóng $\tilde\nu_1$ ở đó $n$ đã biết:
$$ n(\tilde\nu) = n(\tilde\nu_1) + \frac{2}{\pi}\,(\tilde\nu^2 - \tilde\nu_1^2)\;\mathrm{P}\!\int_0^\infty\frac{\tilde\nu'\kappa(\tilde\nu')}{(\tilde\nu'^2 - \tilde\nu^2)(\tilde\nu'^2 - \tilde\nu_1^2)}\,\mathrm{d}\tilde\nu' . $$ {#eq:ctr-kk-subtracted}
Ở xa $\tilde\nu$ và $\tilde\nu_1$, trọng số của nó giảm như $1/\tilde\nu'^4$, trong khi trọng số của @eq:ctr-kk-index giảm như $1/\tilde\nu'^2$, nên các dải ở xa có ảnh hưởng ít hơn.

::: lab lab:ctr-water-index (Chiết suất của nước từ sự hấp thụ của nó) {kind=data data=water-optical}
*Mục tiêu.* Tính chiết suất của nước tại \qty{0.590}{\mu m}, hàng của bảng nằm cạnh vạch vàng của natri, từ $\kappa$ đo được bằng @eq:ctr-kk-index, rồi bằng @eq:ctr-kk-subtracted, và so sánh cả hai với giá trị đo $n = 1{,}3336$ của bảng.

*Dữ liệu.* `water-optical`, bảng của Segelstein [@segelstein1981] cho nước lỏng ở \qty{25}{°C}, lấy từ cơ sở dữ liệu refractiveindex.info [@polyanskiy2024]: $n$ và $\kappa$ tại 1247 bước sóng từ \qty{0.034}{\mu m} tới \qty{10}{m}. Từ \qty{0.2}{\mu m} tới \qty{200}{\mu m} bảng theo các phép đo của Hale và Querry [@hale1973]. Cơ sở dữ liệu thuộc phạm vi công cộng.

*Các bước.*

1. Vẽ $\kappa$ và $n$ theo $\lambda$ trên các thang lôgarit, và tìm các dải.
2. Chuyển sang $\tilde\nu = 1/\lambda$, và nội suy $\ln\kappa$ theo $\ln\tilde\nu$ trên một lưới mịn, cách đều theo $\ln\tilde\nu$, trên toàn bộ bảng.
3. Tính giá trị chính của @eq:ctr-kk-index tại $\tilde\nu = 1/\qty{0.590}{\mu m}$. Viết hàm dưới dấu tích phân thành $\bigl(\tilde\nu'\kappa(\tilde\nu') - \tilde\nu\kappa(\tilde\nu)\bigr)/(\tilde\nu'^2 - \tilde\nu^2)$, hữu hạn tại $\tilde\nu' = \tilde\nu$, cộng với $\tilde\nu\kappa(\tilde\nu)$ nhân $\mathrm{P}\!\int_a^b\mathrm{d}\tilde\nu'/(\tilde\nu'^2 - \tilde\nu^2) = \ln\bigl|(b - \tilde\nu)(a + \tilde\nu)/\bigl((b + \tilde\nu)(a - \tilde\nu)\bigr)\bigr|/(2\tilde\nu)$, trong đó $a$ và $b$ là hai đầu của bảng.
4. Tách kết quả thành các phần đến từ các bước sóng dưới và trên \qty{0.5}{\mu m}.
5. Nhân $\kappa$ dưới \qty{0.2}{\mu m} với 0,9, và tính lại.
6. Tính @eq:ctr-kk-subtracted với điểm neo $n = 1{,}3217$ của bảng tại \qty{1.000}{\mu m}, với cùng cách tách hàm dưới dấu tích phân, và lặp lại bước 5 cho nó.
7. Lặp lại các bước 3 và 6 tại \qty{0.400}{\mu m} và \qty{0.700}{\mu m}, và so sánh độ thay đổi của $n$ giữa hai bước sóng đó với bảng.
:::

## Hệ thức trực tiếp

Tích phân của bước 3 cho $n = 1{,}3791$ tại \qty{0.590}{\mu m}, cao hơn bảng $0{,}0455$, một sai số 3,4 % (@fig:ctr-water-kk). Trong $n - 1$, sự hấp thụ dưới \qty{0.5}{\mu m} cho $0{,}3804$ và sự hấp thụ phía trên bước sóng đó cho $-0{,}0014$; các phần đã được làm tròn. Gần như toàn bộ $n - 1$ đến từ vùng tử ngoại dưới \qty{0.2}{\mu m}, dải của @fig:ctr-water-nk nơi $\kappa$ đạt $0{,}66$, chứ không từ các dải hồng ngoại, dù chúng gần vùng khả kiến hơn.

Hệ thức là chính xác; bảng thì không. Tại \qty{0.106}{\mu m} bảng có $\kappa = 0{,}47$, nên biên độ của ánh sáng giảm theo thừa số $e$ trong vòng $\lambda/(2\pi\kappa) = \qty{0.036}{\mu m}$, và ở đó khó đo $\kappa$ bằng cách cho ánh sáng đi qua một lớp chất. Ở bước 5, một $\kappa$ thấp hơn 10 % dưới \qty{0.2}{\mu m} cho $n = 1{,}3410$, đi được phần lớn quãng đường tới giá trị của bảng. Bảng cũng dừng lại tại \qty{0.034}{\mu m}. Quy tắc tổng $\int\omega'\kappa\,\mathrm{d}\omega' = (\pi/4)\,\omega_\mathrm{p}^2$ của @sec:ctr-kramers-kronig, với $\omega_\mathrm{p}^2 = N_\mathrm{e}e^2/(\varepsilon_0 m_\mathrm{e})$ cho $N_\mathrm{e}$ electron trong một đơn vị thể tích, cùng với $3{,}33 \times 10^{28}$ phân tử trong một mét khối nước có khối lượng riêng \qty{997}{kg/m^3}, cho biết bảng chứa sự hấp thụ của 5,1 trong số 10 electron của mỗi phân tử. Các electron còn lại hấp thụ ở các bước sóng ngắn hơn. Theo dấu của trọng số của @eq:ctr-kk-index, chúng sẽ làm $n$ tăng thêm nữa, nên khoảng chênh không đến từ đầu bảng bị thiếu. Hệ thức trực tiếp cần $\kappa$ trong vùng tử ngoại xa với độ chính xác tốt hơn 10 %, và phần này của bảng không đạt được điều đó.

::: figure fig:ctr-water-kk {fig=f4-02-water-kk width=1}
(a) Chiết suất của nước từ \qty{0.2}{\mu m} tới \qty{2}{\mu m}: bảng (màu mực), hệ thức trực tiếp @eq:ctr-kk-index (nét đứt) và hệ thức có trừ @eq:ctr-kk-subtracted với điểm neo tại \qty{1.000}{\mu m} (màu nhấn, điểm neo là một chấm rỗng); các chấm đánh dấu \qty{0.590}{\mu m}. (b) Phần của kết quả tại \qty{0.590}{\mu m} đến từ các bước sóng dưới $\lambda'$, theo $\lambda'$: với hệ thức trực tiếp (nét đứt) và với hệ thức có trừ (màu nhấn).
:::

## Hệ thức có trừ

Bước 6 cho $n = 1{,}3303$, thấp hơn bảng $0{,}0033$, một sai số 0,25 %. Với $\kappa$ thấp hơn 10 % dưới \qty{0.2}{\mu m} nó cho $1{,}3297$: thay đổi ở vùng tử ngoại xa đã dịch kết quả trực tiếp đi $0{,}038$ thì dịch kết quả này đi $0{,}0006$. Điểm neo mang phần mà các dải ở xa thêm vào tại cả hai số sóng. Hình (b) của @fig:ctr-water-kk cho thấy sự chuyển dịch đó: trong hệ thức trực tiếp, các bước sóng dưới \qty{0.2}{\mu m} cho toàn bộ $n - 1$, còn trong hệ thức có trừ chúng cho hai phần ba của hiệu nhỏ hơn nhiều $n - n(\tilde\nu_1) = 0{,}0086$, và các dải hồng ngoại giữa \qty{2}{\mu m} và \qty{10}{\mu m} cho một phần tư. Một điểm neo khác cho kết quả tương tự: tại \qty{2.000}{\mu m} nó cho $1{,}3264$, và tại \qty{0.400}{\mu m} cho $1{,}3378$.

Mức giá trị ra đúng; độ dốc thì kém đúng hơn. Bước 7 cho $n = 1{,}3422$ tại \qty{0.400}{\mu m} và $1{,}3271$ tại \qty{0.700}{\mu m}, giảm $0{,}0151$, trong khi bảng giảm $0{,}0210$ từ $1{,}3498$ xuống $1{,}3288$. Sự tán sắc trong vùng khả kiến chủ yếu đến từ mép của dải tử ngoại, gần \qty{0.17}{\mu m}, sự hấp thụ mạnh gần nhất phía trên vùng khả kiến, và hệ thức có trừ không loại bỏ trọng số của mép đó.

*Bài thực hành cho thấy gì.* Chiết suất của nước trong vùng khả kiến là dấu vết của sự hấp thụ của nó trong vùng tử ngoại. Chỉ từ $\kappa$ đo được, hệ thức trực tiếp cho chiết suất với sai số 3,4 %; với một chiết suất đo được làm điểm neo, hệ thức có trừ cho nó với sai số 0,25 %. @exr:ctr-lab-prism dùng các chiết suất tính được cho một lăng kính nước.
