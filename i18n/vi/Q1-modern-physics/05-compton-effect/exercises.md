---
title: Bài tập
source: content/Q1-modern-physics/05-compton-effect/exercises.md
source_hash: "bfc24155"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, bài tập mức 2 kết hợp hai hoặc ba ý, và bài tập mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương.

## Tia X: cách tạo ra chúng và phổ của chúng

::: exercise exr:xry-dental (Một ống nha khoa) {level=1 kind=computation}
Một ống tia X nha khoa chạy ở $\qty{70}{kV}$. Tìm bước sóng ngắn nhất của tia X của nó, năng lượng lớn nhất của một photon, và tốc độ của các electron khi chúng tới bia.
:::

::: exercise exr:xry-kramers-change (Từ tần số sang bước sóng) {level=2 kind=derivation}
Trong mô hình Kramers, cường độ trên một đơn vị tần số là $I_\nu = KZ(\nu_\mathrm{max} - \nu)$ với $\nu < \nu_\mathrm{max}$, với một hằng số $K$. (a) Dùng $I_\lambda\,|\mathrm{d}\lambda| = I_\nu\,|\mathrm{d}\nu|$ để được @eq:xry-kramers. (b) Chứng tỏ rằng $I_\lambda$ có giá trị lớn nhất tại $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. (c) Lấy tích phân $I_\nu$ theo mọi tần số, và chứng tỏ rằng công suất dưới dạng tia X tăng như $ZV^2$. Công suất của chùm electron là $IV$ với một dòng điện $I$. Hiệu suất của ống phụ thuộc thế nào vào $V$ và $Z$?
:::

::: exercise exr:xry-duane-hunt-fit (Lại các điểm của Duane và Hunt) {level=3 kind=data}
Dùng tệp `duane-hunt1915/extract/duane-hunt.csv`, với khoảng cách giữa các mặt phẳng $d = \qty{304}{pm}$ của canxit và $\lambda_0 = 2d\sin\theta$. (a) Tính sáu $\lambda_0$ với các góc được in, và tính lại với 2,5 phút cung được cộng vào mỗi góc. (b) Với cả hai bộ, làm khớp $\lambda_0$ theo $1/V_0$ bằng một đường thẳng đi qua gốc, và tìm $h$ cùng sai số chuẩn của nó. (c) Làm khớp một đường thẳng có tung độ gốc tự do với bộ đã hiệu chỉnh. Cho $h$ và tung độ gốc cùng các sai số chuẩn của chúng. (d) Phép khớp nào phù hợp với $h$ chính xác? Điều này cho biết gì về sai số 1,6 phần trăm trong @sec:xry-xrays?
:::

## Định luật Bragg

::: exercise exr:xry-kcl (Kali clorua) {level=1 kind=computation}
Kali clorua có cấu trúc của muối mỏ, khối lượng riêng $\qty{1.984}{g/cm^3}$ và khối lượng mol $\qty{74.55}{g/mol}$. Tìm cạnh $a$ của ô lập phương của nó, khoảng cách $d$ giữa các mặt phẳng song song với một mặt, và góc trượt của phản xạ bậc một của vạch K-alpha của đồng, $\qty{154.2}{pm}$.
:::

::: exercise exr:xry-separate (Tách hai vạch K-alpha) {level=2 kind=computation}
Một máy quang phổ có tinh thể muối mỏ, $d = \qty{281.94}{pm}$, tách được hai vạch khi các góc trượt của chúng khác nhau ít nhất $\qty{0.25}{°}$. Ở những bậc nào nó tách được K-alpha 1 của molypđen, $\qty{70.93}{pm}$, khỏi K-alpha 2, $\qty{71.36}{pm}$? Bậc cao nhất của mỗi vạch là bao nhiêu?
:::

::: exercise exr:xry-three-rays (Ba tia của cha con Bragg) {level=2 kind=data}
Các đỉnh A, B và C của cha con Bragg ở các vị trí đặt của buồng $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ và $\qty{19.9}{°}$ với muối mỏ [@bragg1913]. (a) Tìm bước sóng của chúng với $d = \qty{281.94}{pm}$, và năng lượng của các photon của chúng. (b) Cha con Bragg nhận thấy rằng nghịch đảo của sin của các góc gần như tạo thành một cấp số cộng, nên các năng lượng cũng vậy. Hãy kiểm tra điều này. (c) Cơ sở dữ liệu NIST cho L-alpha 1 của bạch kim tại $\qty{9442.39}{eV}$. Đó là đỉnh nào, và góc đo được khác góc mà vạch này cho bao nhiêu?
:::

## Định luật Moseley

::: exercise exr:xry-hafnium (Các vạch của hafni) {level=1 kind=computation}
Dùng @eq:xry-moseley để tiên đoán năng lượng và bước sóng của vạch K-alpha của hafni, $Z = 72$. Cơ sở dữ liệu NIST cho giá trị trung bình của K-alpha 1 và K-alpha 2, với các trọng số 2 và 1, tại $\qty{55.40}{keV}$. Định luật sai bao nhiêu phần trăm?
:::

::: exercise exr:xry-screening (Chắn bao nhiêu?) {level=2 kind=computation}
Viết năng lượng K-alpha dưới dạng $E = \frac{3}{4}h\nu_\mathrm{R}(Z - b)^2$ với $\frac{3}{4}h\nu_\mathrm{R} = \qty{10.2043}{eV}$, và tìm $b$ với sắt ($Z = 26$, $E = \qty{6399.7}{eV}$), đồng ($Z = 29$, $E = \qty{8041.2}{eV}$) và molypđen ($Z = 42$, $E = \qty{17444.3}{eV}$). Sự chắn bởi một điện tích có đúng với cả ba không? Điều gì khác có thể thay đổi năng lượng ở $Z$ lớn?
:::

::: exercise exr:xry-moseley-l (Vạch L của Moseley) {level=3 kind=data}
Dùng tệp `moseley1914/extract/l-series.csv`. (a) Tính $\sqrt{\nu}$ của vạch L-alpha với 24 nguyên tố, và làm khớp một đường thẳng $\sqrt{\nu} = a + bZ$. (b) Tìm $Z_0 = -a/b$ cùng sai số chuẩn của nó, có và không có hiệp phương sai của $a$ và $b$. (c) So sánh $b$ với $\sqrt{\frac{5}{36}\nu_\mathrm{R}}$ và $Z_0$ với giá trị 7,4 của Moseley. (d) Xem các phần dư. Đường thẳng có phải là một mô hình tốt của các điểm này không?
:::
