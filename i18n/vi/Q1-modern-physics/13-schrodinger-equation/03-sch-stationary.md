---
title: Trạng thái dừng
source: content/Q1-modern-physics/13-schrodinger-equation/03-sch-stationary.md
source_hash: "d5bc6631"
translator: agent
reviewed_by: ""
---

Nguyên tử của Bohr có các trạng thái dừng, những quỹ đạo trên đó electron giữ nguyên năng lượng và không bức xạ (@sec:bhr-bohr-model). Ông không giải thích được vì sao chúng bền. Phương trình Schrödinger có những nghiệm mà mật độ hoàn toàn không thay đổi. Mục này tìm các nghiệm ấy, và cho thấy hình dạng của chúng do thế năng quyết định ra sao.

## Tách biến thời gian

Giả sử thế năng chỉ phụ thuộc vào vị trí. Khi đó phương trình có những nghiệm trong đó vị trí và thời gian nằm ở hai thừa số riêng.

::: derivation der:sch-separate (Một thừa số cho vị trí và một thừa số cho thời gian)
Thử $\Psi(x, t) = \psi(x)\,f(t)$ trong @eq:sch-schrodinger. Đạo hàm theo thời gian chỉ tác dụng lên $f$, còn đạo hàm theo không gian chỉ tác dụng lên $\psi$:
$$
i\hbar\,\psi\,\frac{\mathrm{d}f}{\mathrm{d}t} = \left(-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi\right)f.
$$
Chia cả hai vế cho $\psi f$:
$$
i\hbar\,\frac{1}{f}\,\frac{\mathrm{d}f}{\mathrm{d}t} = -\frac{\hbar^2}{2m}\,\frac{1}{\psi}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x).
$$
Vế trái chỉ phụ thuộc vào $t$, còn vế phải chỉ phụ thuộc vào $x$. Giữ $x$ cố định và cho $t$ chạy. Vế phải không đổi, nên vế trái là một hằng số. Hằng số ấy có đơn vị năng lượng, và ta gọi nó là $E$. Khi đó $\mathrm{d}f/\mathrm{d}t = -(iE/\hbar)f$, với nghiệm $f = e^{-iEt/\hbar}$. Vế phải, nhân với $\psi$, cho một phương trình trong đó chỉ có $\psi$.
:::

Phần phụ thuộc vị trí tuân theo **phương trình Schrödinger dừng**,
$$
-\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + U(x)\,\psi = E\,\psi,
$$ {#eq:sch-tise}
và nghiệm đầy đủ là
$$
\Psi(x, t) = \psi(x)\,e^{-iEt/\hbar}.
$$ {#eq:sch-stationary}
Thừa số thời gian quay với tần số góc $E/\hbar$, đúng như $E = \hbar\omega$ đòi hỏi, nên hằng số $E$ là năng lượng của trạng thái. Sóng phẳng @eq:sch-plane thuộc loại này, với $\psi = Ae^{ikx}$, $U = 0$ và $E = \hbar^2k^2/(2m)$.

::: theorem thm:sch-stationary (Trạng thái dừng) {lean="none: a target of the Lean list of Q1 that is not written yet"}
Cho $U$ chỉ phụ thuộc vào $x$, và cho $\psi$ là nghiệm của @eq:sch-tise với hằng số $E$. Khi đó $\Psi = \psi(x)\,e^{-iEt/\hbar}$ là nghiệm của @eq:sch-schrodinger, và $|\Psi(x, t)|^2 = |\psi(x)|^2$ ở mọi thời điểm.
:::

Mỗi nửa của chứng minh chỉ cần một dòng. Đạo hàm theo thời gian cho $i\hbar\,\partial\Psi/\partial t = E\Psi$, và theo @eq:sch-tise vế phải của @eq:sch-schrodinger cũng bằng $E\Psi$. Thừa số $e^{-iEt/\hbar}$ có giá trị tuyệt đối bằng 1, nên nó biến mất khỏi $|\Psi|^2$.

## Vì sao mật độ đứng yên

Thừa số $e^{-iEt/\hbar}$ quay giá trị của $\Psi$ ở mọi nơi một góc như nhau, với cùng tốc độ, và giữ nguyên độ lớn của nó. @fig:sch-phase-turn vẽ phần thực và phần ảo của một trạng thái như vậy ở ba thời điểm. Cả hai đều thay đổi, trong khi $|\Psi|^2$ giữ nguyên. Vì vậy mọi xác suất và mọi vị trí trung bình tính từ nó đều không đổi theo thời gian.

::: figure fig:sch-phase-turn {fig=q1-13-phase-turn width=1}
Trạng thái thấp nhất của một hộp, $\Psi = \psi_1(x)\,e^{-iE_1t/\hbar}$, ở ba thời điểm, với $T = h/E_1$. Nét liền: phần thực. Nét đứt: phần ảo. Nét chấm: $|\Psi|$, giống nhau ở mọi thời điểm. Các giá trị ở mọi nơi cùng quay trong mặt phẳng phức, nên hình dạng của $|\Psi|^2$ không bao giờ thay đổi.
:::

Đây là trạng thái dừng của Bohr trong hình thức mới. Một electron ở trạng thái như vậy có năng lượng xác định. Mật độ của nó không chuyển động, nên điện tích của nó không dao động qua lại, và một điện tích cổ điển đứng yên cũng không bức xạ. Phương trình chưa cho biết vì sao nguyên tử rời khỏi một trạng thái kích thích. Điều đó cần đến sự liên kết với ánh sáng, và Q2 sẽ bàn đến.

Bản thân sự quay không quan sát được, vì nó như nhau ở mọi nơi. Cộng thêm một hằng số $U_0$ vào thế năng ở mọi nơi. Khi đó @eq:sch-tise có cùng các nghiệm $\psi$, và mỗi $E$ tăng thêm $U_0$. Mọi trạng thái quay nhanh hơn, nhưng không phép đo nào thấy thay đổi. Chỉ hiệu giữa các năng lượng là đo được. Tổng của hai trạng thái dừng có năng lượng khác nhau thì không dừng, và Mục 4 cho thấy mật độ của nó chuyển động.

## Một bài toán giá trị riêng

Viết vế trái của @eq:sch-tise thành một phép toán tác dụng lên $\psi$:
$$
\hat{H}\psi = E\,\psi, \qquad \hat{H} = -\frac{\hbar^2}{2m}\,\frac{\mathrm{d}^2}{\mathrm{d}x^2} + U(x).
$$ {#eq:sch-eigen}
Phép toán $\hat{H}$ là toán tử Hamilton, và dấu mũ đánh dấu một phép toán tác dụng lên một hàm. @eq:sch-eigen có dạng $A\mathbf{v} = \lambda\mathbf{v}$ của bài toán giá trị riêng của một ma trận (math3:A1, Chương 8): $\hat{H}$ tác dụng lên $\psi$ trả lại $\psi$ nhân với một số. M2 đã gặp cùng dạng ấy ở các mode chuẩn của các dao động tử liên kết (@sec:cpl-eigenvalues).

Với mọi $E$, phương trình vi phân đều có nghiệm. Nhưng một nghiệm mô tả một hạt phải thoả mãn các điều kiện của phần tiếp theo, và phải chuẩn hoá được. Với một hạt bị thế năng giữ trong một miền hữu hạn, chỉ một số giá trị của $E$ vượt qua được phép thử này. Các giá trị riêng ấy là các mức năng lượng.

## Đọc hình dạng của nghiệm

Viết lại @eq:sch-tise thành
$$
\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = \frac{2m}{\hbar^2}\,\bigl(U(x) - E\bigr)\,\psi.
$$ {#eq:sch-curvature}
Đạo hàm bậc hai cho biết đồ thị của $\psi$ uốn cong ra sao. Nơi $E > U$, một hạt cổ điển có thể có mặt. Ở đó độ uốn có dấu ngược với $\psi$, nên đồ thị uốn về phía trục và dao động. Số sóng địa phương của nó là $k = \sqrt{2m(E - U)}/\hbar$. Số sóng lớn hơn ở nơi động năng $E - U$ lớn hơn, nên ở đó sóng ngắn hơn.

Nơi $E < U$, một hạt cổ điển không bao giờ có mặt. Ở đó độ uốn cùng dấu với $\psi$, nên đồ thị uốn ra xa trục. Nếu $U$ không đổi ở đó, các nghiệm là $e^{\kappa x}$ và $e^{-\kappa x}$, với
$$
\kappa = \frac{\sqrt{2m(U - E)}}{\hbar}.
$$ {#eq:sch-kappa}
Một nghiệm muốn chuẩn hoá được thì phải tắt dần, nên chỉ hàm mũ giảm còn lại ở sâu trong một miền như vậy. @fig:sch-curvature vẽ cả hai loại miền trong cùng một thế năng.

::: figure fig:sch-curvature {fig=q1-13-curvature width=1}
Một trạng thái dừng trong thế năng $U$ tăng theo đường thẳng. Bên trái điểm quay lui, động năng $E - U$ dương, và $\psi$ dao động. Càng sang trái động năng càng lớn và sóng càng ngắn. Bên phải điểm quay lui $E < U$, và $\psi$ uốn ra xa trục rồi tắt dần. Một hạt cổ điển sẽ quay lại tại điểm quay lui.
:::

## Điều kiện tại một bậc thế và tại một bức tường

Tại một bậc thế, nơi $U$ nhảy một lượng hữu hạn, @eq:sch-curvature cho biết độ uốn cũng nhảy, nhưng vẫn hữu hạn. Khi đó độ dốc $\mathrm{d}\psi/\mathrm{d}x$ thay đổi do một độ uốn hữu hạn trên một độ dài tiến tới không, nên nó không nhảy. Tại một bậc thế, cả $\psi$ và $\mathrm{d}\psi/\mathrm{d}x$ đều liên tục. Đồ thị không bị đứt và không có góc gãy, @fig:sch-step-wall (a).

Tại một bức tường mà hạt không thể vào được, $U$ vô hạn. Ở đó $\psi$ bằng không bên trong tường, và vì $\psi$ không bị đứt, nó cũng bằng không tại mặt tường. Độ dốc có thể nhảy tại một bức tường như vậy, nên đồ thị có thể có góc gãy ở đó, @fig:sch-step-wall (b). Bức tường như vậy là một giới hạn: một bậc thế có độ cao tăng mãi, với cái đuôi co lại đến hết.

::: figure fig:sch-step-wall {fig=q1-13-step-wall width=1}
Các điều kiện đối với $\psi$. (a) Một electron với $E = \qty{1}{eV}$ tại một bậc thế cao $\qty{5}{eV}$. Cả $\psi$ và độ dốc của nó đều liên tục tại $x = 0$, và cái đuôi bên trong bậc thế tắt dần trên khoảng $\qty{0.1}{nm}$. (b) Một bức tường vô hạn: $\psi = 0$ tại mặt tường và bên trong, còn độ dốc nhảy tại mặt tường.
:::

Các điều kiện này, cùng với yêu cầu $\psi$ chuẩn hoá được, là tất cả những gì phương trình cần ngoài $U$. Chúng cố định các năng lượng của một hạt bị giữ, như Mục 4 cho thấy với trường hợp đơn giản nhất.

::: example ex:sch-step-tail (Cái đuôi dưới một bậc thế)
Một electron có năng lượng $E = \qty{1.0}{eV}$ gặp một bậc thế có độ cao $U_0 = \qty{5.0}{eV}$. Tìm $\kappa$ bên trong bậc thế, và độ sâu tại đó $|\psi|^2$ giảm còn một phần trăm giá trị của nó tại mặt bậc.

Theo @eq:sch-kappa với $U_0 - E = \qty{4.0}{eV} = \qty{6.409e-19}{J}$,
$$
\kappa = \frac{\sqrt{2 \times \qty{9.109e-31}{kg} \times \qty{6.409e-19}{J}}}{\qty{1.0546e-34}{J.s}} = \qty{1.025e10}{m^{-1}},
$$
nên $\psi$ giảm $e$ lần trên quãng $1/\kappa = \qty{0.098}{nm}$. Bình phương $|\psi|^2 \propto e^{-2\kappa x}$ giảm còn một phần trăm tại $x = \ln 100/(2\kappa) = \qty{0.22}{nm}$. Electron có mặt bên trong bậc thế, một chút, nơi hạt cổ điển không bao giờ tới. Dù vậy mọi electron đều quay trở ra, vì sau cái đuôi không còn chỗ nào để đi. Mục 5 cắt bậc thế ở phía sau, và khi đó cái đuôi rò ra ngoài.
:::

::: check chk:sch-stationary
1. Một trạng thái dừng có năng lượng $\qty{2.0}{eV}$. Giá trị của $\Psi$ tại một chỗ mất bao lâu để quay hết một vòng?
2. Trong một miền mà electron có động năng $E - U = \qty{4.0}{eV}$, bước sóng địa phương của nó bằng bao nhiêu?
3. Đồ thị của $\psi$ có thể có góc gãy tại một bậc thế có độ cao hữu hạn không?
:::
