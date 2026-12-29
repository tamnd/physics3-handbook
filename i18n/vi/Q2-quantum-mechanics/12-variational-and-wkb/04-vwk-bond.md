---
title: Một electron, hai proton
source: content/Q2-quantum-mechanics/12-variational-and-wkb/04-vwk-bond.md
source_hash: "77985d60"
translator: agent
reviewed_by: ""
---

Hai proton đẩy nhau. Đặt một electron vào giữa chúng, và chúng ở lại bên nhau. Kết quả là ion $\mathrm{H_2^+}$, phân tử đơn giản nhất trong mọi phân tử. Nó có hai điện tích đẩy nhau, và chỉ một electron để giữ chúng lại. Vì sao nó không bung ra, và liên kết lấy năng lượng từ đâu?

## Hai chỗ cho một electron

Cho hai proton đứng yên, cách nhau một khoảng $R$. Đây là một phép gần đúng tốt, vì chúng nặng gấp 1836 lần electron và chuyển động chậm hơn nhiều. Electron có toán tử năng lượng
$$ \hat{H} = \hat{T} - \frac{e^2}{4\pi\varepsilon_0r_a} - \frac{e^2}{4\pi\varepsilon_0r_b} + \frac{e^2}{4\pi\varepsilon_0R} , $$ {#eq:vwk-ion}
trong đó $r_a$ và $r_b$ là khoảng cách từ nó đến hai proton. Số hạng cuối là lực đẩy giữa hai proton.

Lời đoán nào là hợp lí? Nếu hai proton ở xa nhau, electron ở bên một trong hai, trong trạng thái 1s $a$ của một nguyên tử hiđrô. Hoặc nó ở bên proton kia, trong trạng thái 1s $b$. Không proton nào có gì đặc biệt, nên electron thuộc về cả hai. Có hai hỗn hợp đối xử với chúng như nhau:
$$ \psi_+ = \frac{a + b}{\sqrt{2(1 + S)}} , \qquad \psi_- = \frac{a - b}{\sqrt{2(1 - S)}} . $$ {#eq:vwk-plus-minus}
Một trạng thái loại này, trải ra trên cả phân tử, gọi là **orbital phân tử**. Số $S = \langle a|b\rangle$ là độ chồng phủ của hai đám mây. Nó bằng 1 nếu hai proton nằm ở cùng một điểm, và tiến về không khi chúng ở xa nhau. Nó có mặt trong chuẩn vì $a$ và $b$ không trực giao với nhau.

::: figure fig:vwk-bond-states {fig=q2-12-bond-states width=1}
Hai hỗn hợp khi hai proton cách nhau $R = 2{,}5a_0$. (a) Các hàm sóng dọc theo đường thẳng qua hai proton. Các đường mảnh là hai trạng thái nguyên tử. (b) Các mật độ. Màu xám là trung bình của hai mật độ nguyên tử. Tổng có mật độ lớn hơn ở giữa hai proton, còn hiệu không có gì ở chính giữa.
:::

Hai dấu tạo nên một khác biệt lớn, @fig:vwk-bond-states. Trong tổng, hai sóng cộng vào nhau ở khoảng giữa hai proton. Ở chính giữa, mật độ cao gấp 1,37 lần trung bình của hai nguyên tử riêng biệt. Trong hiệu, chúng triệt tiêu nhau, và có một nút ở chính giữa.

Chương 2 từng cho bạn thấy một cặp như thế. Ở đó, một hạt có hai cái giếng với một rào ở giữa, và mỗi mức trở thành hai (@eq:sst-splitting). Hai proton chính là hai cái giếng. Trạng thái không có nút nằm thấp hơn.

## Năng lượng của lời đoán

::: derivation der:vwk-bond (Bốn tích phân)
*Dùng nguyên tử.* Trạng thái $a$ là lời giải cho nguyên tử hiđrô của proton riêng nó. Vậy $\hat{H}\,a$ cho $-E_\mathrm{R}\,a$, cộng với lực hút của proton kia, cộng với lực đẩy giữa hai proton:
$$ \hat{H}\,a = \left(-E_\mathrm{R} - \frac{e^2}{4\pi\varepsilon_0r_b} + \frac{e^2}{4\pi\varepsilon_0R}\right)a . $$
Với $b$ cũng thế, chỉ cần thay $r_b$ bằng $r_a$.

*Lấy trung bình.* Còn lại hai tích phân. Theo đơn vị $2E_\mathrm{R}$ và với $\rho = R/a_0$, chúng là
$$ C = \left\langle a\left|\frac{a_0}{r_b}\right|a\right\rangle = \frac1\rho - e^{-2\rho}\left(1 + \frac1\rho\right) , \qquad A = \left\langle a\left|\frac{a_0}{r_b}\right|b\right\rangle = e^{-\rho}(1 + \rho) . $$
$C$ là lực hút của proton ở xa lên đám mây $a$. Bạn đã biết nó từ đám mây trong heli (@ex:ptb-helium). $A$ thuộc về tích $a\,b$, và tích này chỉ lớn ở nơi hai đám mây chồng lên nhau.

*Độ chồng phủ.* Cũng theo cách ấy, $S = e^{-\rho}\left(1 + \rho + \frac13\rho^2\right)$.

*Ghép lại.* Năng lượng trung bình, tính từ một nguyên tử hiđrô và một proton ở xa, là
$$ \Delta E_\pm = 2E_\mathrm{R}\left(\frac1\rho - \frac{C \pm A}{1 \pm S}\right) . $$ {#eq:vwk-bond}
:::

Nếu @eq:vwk-bond âm ở một khoảng cách nào đó, định lí cho ta một chứng minh. Năng lượng thật còn nằm thấp hơn, nên ion được liên kết.

::: figure fig:vwk-bond-curve {fig=q2-12-bond-curve width=1 interactive=vwk-bond}
Năng lượng của ion $\mathrm{H_2^+}$ theo khoảng cách giữa hai proton, tính từ một nguyên tử hiđrô và một proton tự do. Nét liền: hai hỗn hợp của lời đoán đơn giản. Nét đứt: mức thấp nhất chính xác. Tổng có một điểm thấp nhất, nên hai proton ở lại bên nhau. Hiệu thì đẩy chúng ra xa ở mọi khoảng cách. Trên trang web, bạn tự tay dời hai proton.
:::

::: example ex:vwk-bond (Liên kết dài và bền đến đâu?)
Hãy tìm năng lượng của $\psi_+$ ở $R = 2{,}5a_0$, và so điểm thấp nhất của đường cong với liên kết đo được.

*Các tích phân.* $e^{-2{,}5} = 0{,}0821$ và $e^{-5} = 0{,}0067$. Vậy $C = 0{,}4 - 0{,}0067 \times 1{,}4 = 0{,}3906$ và $A = 0{,}0821 \times 3{,}5 = 0{,}2873$. Độ chồng phủ là $S = 0{,}0821 \times 5{,}583 = 0{,}4583$.

*Năng lượng.* $(C + A)/(1 + S) = 0{,}6779/1{,}4583 = 0{,}4648$. Dấu ngoặc bằng $0{,}4 - 0{,}4648 = -0{,}0648$, và $\Delta E_+ = -0{,}0648 \times \qty{27.21}{eV} = -\qty{1.76}{eV}$.

*Điểm thấp nhất.* Nó nằm ở $2{,}49a_0 = \qty{0.132}{nm}$, cũng với $\qty{1.76}{eV}$.

*Đo được.* Liên kết dài $\qty{0.106}{nm}$. Để phá vỡ nó từ dao động thấp nhất, cần $\qty{2.65}{eV}$ [@huber1979]. Năng lượng điểm không của dao động là $\qty{0.14}{eV}$, nên cái giếng sâu $\qty{2.79}{eV}$.

*Đọc kết quả.* Lời đoán tìm ra một liên kết, nhưng là một liên kết quá dài và quá yếu. Lời đoán này không có một số tự do nào. Dấu thì chắc chắn, còn độ lớn thì lệch hơn một phần ba.
:::

@fig:vwk-bond-curve kể toàn bộ câu chuyện của phân tử. Ở xa nhau, hai proton hầu như không nhận ra nhau. Lại gần hơn, $\psi_+$ được lợi về năng lượng, và ở những khoảng cách ngắn nhất thì lực đẩy giữa hai proton thắng. Trạng thái $\psi_-$ không có điểm thấp nhất. Một electron ở trạng thái ấy xua hai proton ra xa. Các nhà hoá học gọi chúng là orbital liên kết và orbital phản liên kết.

## Năng lượng đến từ đâu?

Câu trả lời thường gặp thì ngắn. Electron nằm giữa hai proton và kéo cả hai vào giữa. Điều này có phần đúng, nhưng chưa phải là tất cả. Hãy nhìn riêng từng loại năng lượng. Ở khoảng cách $2{,}49a_0$, lời đoán cho

| Trạng thái | Động năng (eV) | Thế năng (eV) | Tổng (eV) |
| --- | --- | --- | --- |
| nguyên tử và proton | 13.61 | $-27.21$ | $-13.61$ |
| $\psi_+$, không có số tự do, $2.49a_0$ | 10.41 | $-25.78$ | $-15.37$ |
| $\psi_+$, điện tích tự do $\zeta$, $2.00a_0$ | 15.96 | $-31.92$ | $-15.96$ |

: Động năng và thế năng trung bình của ion $\mathrm{H_2^+}$, với lực đẩy giữa hai proton tính vào phần thế năng. Hàng đầu là một nguyên tử hiđrô và một proton ở xa. {#tbl:vwk-bond-parts}

Trong lời đoán đơn giản, thế năng *tăng* $\qty{1.4}{eV}$. Toàn bộ phần được lợi đến từ động năng. Electron có hai chỗ để ở, nên nó rộng rãi hơn dọc theo đường nối hai proton. Hàm sóng của nó ở đó phẳng hơn, mà hàm phẳng thì rẻ. Cũng vì lí do này mà mức thấp nhất của một cái hộp rộng nằm dưới mức thấp nhất của một cái hộp hẹp.

Nhưng lời đoán đơn giản chưa phải là hết. Hãy cho hai đám mây co lại hoặc nở ra, với $\zeta$ trong cả hai trạng thái nguyên tử. Giá trị tốt nhất là $\zeta = 1{,}24$ ở $R = 2{,}00a_0$, và độ sâu trở thành $\qty{2.35}{eV}$. Bây giờ các đám mây được kéo sát vào cả hai proton. Động năng cao hơn trong nguyên tử, còn thế năng thì thấp hơn nhiều. Quy tắc của Chương 8 trở lại: thế năng bằng $-2$ lần động năng.

Vậy cả hai câu trả lời đều có chỗ của mình. Việc dùng chung electron cho nó thêm chỗ, và điều đó khởi đầu liên kết. Rồi electron dùng tự do của mình để đến gần hai proton hơn. Trong bảng cân đối cuối cùng, phần được lợi nằm ở lực hút. Bạn gọi phần nào là "lí do" thì tuỳ vào bước mà bạn đang nhìn.

## Từ một electron đến hai

Phân tử trung hoà $\mathrm{H_2}$ có electron thứ hai. Nó vào được cùng orbital $\psi_+$, nếu spin của nó ngược lại. Hai electron giữ tốt hơn một, dù chúng đẩy nhau. Liên kết ngắn hơn, chỉ $\qty{0.074}{nm}$, và cần $\qty{4.48}{eV}$ để phá vỡ nó [@huber1979].

::: figure fig:vwk-filling {fig=q2-12-filling width=0.9}
Hai orbital của một phân tử có hai nguyên tử giống nhau, chứa từ một đến bốn electron. Các mũi tên chỉ spin. Một electron ở orbital dưới thì liên kết, còn ở orbital trên thì xua hai nguyên tử ra xa.
:::

Electron thứ ba và thứ tư gặp $\psi_+$ đã đầy. Chúng phải vào $\psi_-$, và trạng thái này đẩy hai nguyên tử ra xa, @fig:vwk-filling. Hai nguyên tử heli có bốn electron, nên cặp thứ nhất được lợi bao nhiêu thì cặp thứ hai lại làm mất bấy nhiêu. Vì thế heli không tạo thành phân tử như hiđrô. Cũng cách đếm ấy, với nhiều orbital hơn, giải thích vì sao nitơ có một liên kết bền, còn neon không có liên kết nào. Đó là điểm xuất phát của hoá học về các phân tử.

::: check chk:vwk-bond
1. Vì sao $\psi_-$ nằm cao hơn $\psi_+$? Hãy nêu một lí do dựa vào động năng và một lí do dựa vào mật độ.
2. Ở khoảng cách $4a_0$, tổng nằm dưới nguyên tử tự do $\qty{1.00}{eV}$, còn hiệu nằm trên nó $\qty{1.50}{eV}$. Vì sao hai con số không bằng nhau?
3. Ion $\mathrm{He_2^+}$, với ba electron, có liên kết không? Hãy đếm các electron trong cả hai orbital.
:::
