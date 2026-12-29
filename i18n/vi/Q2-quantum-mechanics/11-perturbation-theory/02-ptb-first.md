---
title: Bậc một
source: content/Q2-quantum-mechanics/11-perturbation-theory/02-ptb-first.md
source_hash: "73472f54"
translator: agent
reviewed_by: ""
---

Lời đoán của mục trước dùng trạng thái cũ để tìm năng lượng mới. Đó là may mắn hay là một quy tắc? Muốn biết, ta cần một cách xếp các hiệu chỉnh theo độ lớn. Khi ấy ta nói được hiệu chỉnh thứ nhất là gì, hiệu chỉnh thứ hai là gì, và mỗi hiệu chỉnh bỏ qua điều gì.

## Bật từ từ

Hãy gắn cho số hạng nhỏ một cái núm vặn. Nhân nó với một số $\eta$ mà bạn vặn được từ 0 đến 1:
$$ \hat{H} = \hat{H}_0 + \eta\,\hat{H}' . $$ {#eq:ptb-knob}
Ở $\eta = 0$ bạn có bài toán đã giải, và ở $\eta = 1$ bạn có bài toán thật. Khi bạn vặn núm, mức và trạng thái của nó thay đổi trơn tru. Vậy hãy viết cả hai thành chuỗi luỹ thừa của $\eta$ (math3:N1):
$$ E_n = E_n^{(0)} + \eta E_n^{(1)} + \eta^2E_n^{(2)} + \dots , $$ {#eq:ptb-series}
$$ \lvert\psi_n\rangle = \lvert n\rangle + \eta\,\lvert n^{(1)}\rangle + \eta^2\,\lvert n^{(2)}\rangle + \dots $$ {#eq:ptb-state-series}
Ở đây $\lvert n\rangle$ là trạng thái của bài toán đã giải. Các số trong ngoặc đếm bậc. $E_n^{(1)}$ là thay đổi bậc một, $E_n^{(2)}$ là thay đổi bậc hai. Cách giải bài toán theo từng bậc như thế là **lí thuyết nhiễu loạn**. Chữ "nhiễu loạn" là một chữ cũ của thiên văn học. Các hành tinh quấy rầy nhau một chút trên đường đi quanh Mặt Trời, và người ta đã tính quỹ đạo của chúng theo cách này.

::: figure fig:ptb-orders {fig=q2-11-orders width=1}
Phương trình $\hat{H}\lvert\psi_n\rangle = E_n\lvert\psi_n\rangle$, xếp theo các luỹ thừa của $\eta$. Mỗi lớp tự nó đã đúng. Lớp có $\eta^0$ là bài toán đã giải. Màu đỏ đánh dấu các số hạng chứa trạng thái mới và mức mới của một lớp, còn các lớp phía trên cho tất cả phần còn lại.
:::

Đặt cả hai chuỗi vào $\hat{H}\lvert\psi_n\rangle = E_n\lvert\psi_n\rangle$ rồi nhân ra. Hai vế phải bằng nhau với mọi $\eta$ nhỏ, nên chúng phải bằng nhau ở từng luỹ thừa riêng của $\eta$, @fig:ptb-orders. Các số hạng có $\eta$ luỹ thừa một cho
$$ \hat{H}_0\,\lvert n^{(1)}\rangle + \hat{H}'\,\lvert n\rangle = E_n^{(0)}\,\lvert n^{(1)}\rangle + E_n^{(1)}\,\lvert n\rangle . $$ {#eq:ptb-order-one}
Chỉ một phương trình này chứa cả thay đổi đầu tiên của mức lẫn thay đổi đầu tiên của trạng thái.

## Thay đổi của mức

::: derivation der:ptb-first (Trung bình của số hạng nhỏ)
*Hỏi về phần dọc theo trạng thái cũ.* Nhân @eq:ptb-order-one từ bên trái với $\langle n\rvert$. Số hạng đầu là $\langle n\rvert\hat{H}_0\lvert n^{(1)}\rangle$. Cho $\hat{H}_0$ tác dụng sang trái, như bạn được phép làm với một đại lượng đo được (@eq:brk-hermitian-bracket). Nó cho $E_n^{(0)}\langle n|n^{(1)}\rangle$. Số hạng y như thế đứng ở vế phải, và hai số hạng triệt tiêu nhau.

*Còn lại gì?* Ở vế trái chỉ còn $\langle n\rvert\hat{H}'\lvert n\rangle$, và ở vế phải còn $E_n^{(1)}\langle n|n\rangle = E_n^{(1)}$.
:::

::: theorem thm:ptb-first (Thay đổi đầu tiên của một mức) {lean="none: the case of a finite matrix is a target of the Lean list of Q2, not written yet"}
Nếu không có trạng thái nào khác chung mức $E_n^{(0)}$, độ dịch bậc một của mức là giá trị trung bình của số hạng nhỏ trong trạng thái cũ,
$$ E_n^{(1)} = \langle n\rvert\hat{H}'\lvert n\rangle . $$ {#eq:ptb-first}
:::

Vậy lời đoán không phải là may mắn. Thay đổi chưa biết của trạng thái đã biến khỏi phương trình. Một sai số bậc một của trạng thái không làm hại gì đến năng lượng ở bậc một. Bạn đã gặp điều này ở Chương 8, khi ta kéo giãn một đám mây một chút mà năng lượng trung bình của nó không đổi (@der:hyd-balance).

Nếu số hạng nhỏ là một thế năng $V(x)$, giá trị trung bình là một tích phân trên mật độ cũ:
$$ E_n^{(1)} = \int V(x)\,|\psi_n(x)|^2\,\mathrm{d}x . $$ {#eq:ptb-first-integral}
Hãy đọc nó thế này: electron có mặt ở mỗi nơi thường xuyên đến đâu, và ở đó nó phải trả bao nhiêu?

## Một cái gờ ở chính giữa

Bây giờ bạn trả lời được câu hỏi đầu tiên của chương. Một cái gờ rộng $b$ và cao $V$ đứng ở chính giữa hộp, @fig:ptb-bump. Tích phân của $\sin^2$ trên cái gờ cho
$$ E_n^{(1)} = V\left(\frac{b}{L} \pm \frac{1}{n\pi}\sin\frac{n\pi b}{L}\right) , $$ {#eq:ptb-bump}
với dấu cộng cho $n = 1, 3, 5, \dots$ và dấu trừ cho $n = 2, 4, 6, \dots$

::: example ex:ptb-bump (Nó làm mức nào dời đi?)
Hộp dài $\qty{1.00}{nm}$. Cái gờ rộng $\qty{0.10}{nm}$ và cao $\qty{0.20}{eV}$. Hãy tìm độ dịch của ba mức đầu.

*Mức thứ nhất.* Với $b/L = 0{,}1$, giá trị của sin là $\sin 18° = 0{,}309$, và $0{,}309/\pi = 0{,}0984$. Dấu ngoặc bằng $0{,}1984$, và độ dịch là $\qty{39.7}{meV}$. Nếu electron có mặt ở mọi nơi như nhau, dấu ngoặc sẽ bằng $0{,}1$. Ở trạng thái thấp nhất, nó ở chính giữa thường xuyên gấp đôi mức ấy.

*Mức thứ hai.* Giá trị của sin là $\sin 36° = 0{,}588$, và $0{,}588/2\pi = 0{,}0935$. Dấu ngoặc bằng $0{,}1 - 0{,}0935 = 0{,}0065$, và độ dịch là $\qty{1.3}{meV}$. Nó chỉ bằng khoảng một phần ba mươi độ dịch thứ nhất, vì trạng thái 2 có một nút ở chính giữa.

*Mức thứ ba.* Dấu ngoặc bằng $0{,}1 + 0{,}0858 = 0{,}1858$, và độ dịch là $\qty{37.2}{meV}$.

*Kiểm tra.* Các độ dịch chính xác là 38,9, 1,3 và $\qty{37.3}{meV}$.
:::

::: figure fig:ptb-bump {fig=q2-11-bump width=1 interactive=ptb-bump}
Một cái gờ ở chính giữa hộp. (a) đến (c) Mật độ của ba trạng thái đầu. Vùng đỏ là phần nằm trên cái gờ, và độ dịch là diện tích ấy nhân với độ cao $V$. Trên trang web, bạn kéo cái gờ đi khắp hộp, và các mức chính xác được vẽ cùng với các mức bậc một.
:::

Vậy mức thứ nhất dời nhiều nhất, mức thứ ba gần bằng thế, còn mức thứ hai hầu như không nhúc nhích. Một cái gờ ở nơi khác sẽ cho một danh sách khác. Nếu biết độ dịch của nhiều mức, bạn tìm ra được cái gờ nằm ở đâu.

## Thay đổi của trạng thái

Cũng phương trình ấy cho biết trạng thái thay đổi ra sao. Lần này hãy hỏi về phần dọc theo một trạng thái khác.

::: derivation der:ptb-state (Mỗi hàng xóm một chút)
Nhân @eq:ptb-order-one từ bên trái với $\langle m\rvert$, trong đó $m$ là một trạng thái khác $n$. Bây giờ $\hat{H}_0$ cho $E_m^{(0)}$ khi tác dụng sang trái, và $\langle m|n\rangle = 0$. Vậy
$$ E_m^{(0)}\,\langle m|n^{(1)}\rangle + \langle m\rvert\hat{H}'\lvert n\rangle = E_n^{(0)}\,\langle m|n^{(1)}\rangle . $$
Giải ra biên độ $\langle m|n^{(1)}\rangle$, rồi cộng theo mọi $m$.
:::

Kết quả là
$$ \lvert n^{(1)}\rangle = \sum_{m \ne n}\frac{\langle m\rvert\hat{H}'\lvert n\rangle}{E_n^{(0)} - E_m^{(0)}}\,\lvert m\rangle . $$ {#eq:ptb-state}
Phần dọc theo chính $\lvert n\rangle$ thì còn để ngỏ. Ta cho nó bằng không, và khi đó chuẩn của trạng thái chỉ thay đổi ở bậc hai.

Hai điều quyết định hàng xóm $m$ góp vào bao nhiêu. Điều thứ nhất là con số $\langle m\rvert\hat{H}'\lvert n\rangle$ ở tử số. Nó cho biết số hạng nhỏ nối hai trạng thái mạnh đến đâu. Điều thứ hai là khoảng cách giữa hai mức ở mẫu số. Hàng xóm gần thì dễ vào, hàng xóm xa thì khó. Đây là dạng chính xác của điều mà Mục 1 gọi là nhỏ: mọi phân số trong tổng phải nhỏ hơn 1 nhiều.

::: figure fig:ptb-neighbours {fig=q2-11-neighbours width=1}
Trạng thái thấp nhất của hộp có một cái gờ ở chính giữa. Cái gờ rộng $\qty{0.10}{nm}$ và cao $\qty{3.0}{eV}$. (a) Trạng thái cũ $\psi_1$ và phần của $\psi_3$ được nhận vào, với biên độ 0,19. (b) Tổng của chúng (đỏ) và trạng thái chính xác (đen). Electron tránh xa cái gờ.
:::

Với cái gờ của @ex:ptb-bump, trạng thái 2 hoàn toàn không vào, vì nó có sai tính đối xứng. Trạng thái 3 vào với biên độ $0{,}013$, và mọi trạng thái khác vào ít hơn thế. Để hiệu ứng nhìn thấy được, @fig:ptb-neighbours vẽ một cái gờ cao gấp 15 lần.

## Hai electron của heli

Phương pháp không bận tâm có bao nhiêu hạt. Nguyên tử heli có hai electron, và chỉ có lực đẩy giữa chúng là cản trở lời giải chính xác. Vậy hãy lấy lực đẩy ấy làm số hạng nhỏ. Nó có nhỏ không? Cứ thử xem.

::: example ex:ptb-helium (Heli trong một bước)
Nếu không có lực đẩy, mỗi electron sẽ ở một trạng thái 1s quanh điện tích $Z = 2$. Hãy tìm năng lượng của nguyên tử ở bậc một.

*Bậc không.* Mỗi electron có $-Z^2E_\mathrm{R} = -\qty{54.4}{eV}$, và cả hai có $-\qty{108.8}{eV}$.

*Năng lượng đẩy trung bình.* Một electron chuyển động trong trường của đám mây electron kia. Điện tích của một đám mây 1s cho thế năng
$$ U(\rho) = 2ZE_\mathrm{R}\left[\frac1\rho - e^{-2\rho}\left(1 + \frac1\rho\right)\right] , \qquad \rho = \frac{Zr}{a_0} . $$
Ở xa bên ngoài, đó là năng lượng do một điện tích điểm gây ra, còn ở giữa thì nó vẫn hữu hạn. Bây giờ lấy trung bình trên đám mây thứ hai, với mật độ theo vỏ $4\rho^2e^{-2\rho}$ (@eq:hyd-shell). Ba số hạng cho $1$, $\frac18$ và $\frac14$. Vậy trung bình là
$$ E^{(1)} = 2ZE_\mathrm{R}\left(1 - \tfrac18 - \tfrac14\right) = \tfrac54ZE_\mathrm{R} . $$ {#eq:ptb-helium}
Với $Z = 2$, đó là $\qty{34.0}{eV}$.

*Kết quả.* Năng lượng là $-108{,}8 + 34{,}0 = -\qty{74.8}{eV}$. Giá trị đo được là năng lượng để tách cả hai electron, $24{,}6 + 54{,}4 = \qty{79.0}{eV}$, lấy với dấu trừ [@kramida2026].

*Đọc kết quả.* Năng lượng đẩy bằng một phần ba toàn bộ năng lượng, nên nó không nhỏ. Dù vậy, một bước đã đưa ta đến cách giá trị thật khoảng 5 phần trăm. Và kết quả nằm *trên* giá trị thật, cũng như với cái hộp có bậc. Ở Chương 12, bạn sẽ thấy vì sao phải như thế, và làm sao để đến gần hơn.
:::

::: check chk:ptb-first
1. Số hạng nhỏ là một thế năng phản đối xứng qua chính giữa hộp, chẳng hạn một cái sàn nghiêng có giá trị không ở giữa. Độ dịch bậc một của mọi mức là bao nhiêu?
2. Một cái gờ đứng ở một phần ba chiều dài hộp. Trong bốn mức đầu, mức nào dời ít nhất?
3. Hai trạng thái cách nhau $\qty{0.50}{eV}$, và số hạng nhỏ nối chúng với $\langle m\rvert\hat{H}'\lvert n\rangle = \qty{0.02}{eV}$. Trạng thái $m$ vào trạng thái $n$ với biên độ nào? Khi đo, bạn gặp trạng thái $m$ thường xuyên đến đâu?
:::
