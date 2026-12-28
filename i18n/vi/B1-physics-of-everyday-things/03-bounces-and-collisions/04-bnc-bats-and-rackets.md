---
title: Gậy và vợt
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/04-bnc-bats-and-rackets.md
source_hash: "d0fa9448"
translator: agent
reviewed_by: ""
---

Đánh một quả bóng bằng gậy gần đầu thân gậy thì tay bạn bị tê. Đánh quá gần cán thì gậy giật trong tay bạn. Ở đâu đó giữa hai chỗ này cú đánh cảm thấy êm, và quả bóng bay tốt. Người chơi gọi vùng này là điểm ngọt. Vật lí tìm thấy nhiều hơn một điểm đặc biệt trên một cây gậy, và điểm ngọt nằm gần các điểm đó.

## Tâm va chạm

Cầm lỏng một thanh ở một đầu, để nó có thể quay quanh bàn tay bạn, và để một quả bóng đập vào nó ở khoảng cách $q$ tính từ bàn tay. Quả bóng truyền cho thanh xung lượng $J$, vuông góc với thanh. Bàn tay bạn có thể cũng phải truyền một xung lượng $J_\mathrm{P}$, để giữ đầu thanh tại chỗ. Cho thanh có khối lượng $m$, khối tâm ở khoảng cách $d$ tính từ bàn tay, và mômen quán tính $I_\mathrm{P}$ quanh bàn tay.

::: derivation der:bnc-percussion (Xung lượng tại bàn tay)
Ngay sau cú đánh thanh quay quanh bàn tay với tốc độ góc $\omega$, và khối tâm của nó chuyển động với tốc độ $d\omega$. Xung lượng của quả bóng đối với bàn tay cho mômen động lượng: $I_\mathrm{P}\,\omega = Jq$. Hai xung lượng cùng nhau cho động lượng của khối tâm, theo @eq:impulse-momentum: $m d \omega = J + J_\mathrm{P}$. Thay $\omega$ vào:
$$ J_\mathrm{P} = J\left(\frac{m d q}{I_\mathrm{P}} - 1\right) . $$ {#eq:bnc-hand-impulse}
:::

Xung lượng tại bàn tay bằng không tại một điểm:
$$ q_\mathrm{c} = \frac{I_\mathrm{P}}{m d} . $$ {#eq:bnc-percussion}
Điểm này là **tâm va chạm** của thanh đối với vị trí cầm đó. Một quả bóng đập vào đó làm thanh quay quanh bàn tay mà không đẩy hay kéo bàn tay. Một quả bóng đập gần bàn tay hơn, $q < q_\mathrm{c}$, cho $J_\mathrm{P}$ ngược chiều với $J$: bàn tay phải giữ cán lại. Một quả bóng đập xa hơn tâm va chạm cho $J_\mathrm{P}$ cùng chiều với $J$: cán có xu hướng lùi về phía sau, và bàn tay phải đẩy nó về phía trước. @fig:bnc-percussion cho thấy xung lượng tại bàn tay theo điểm đánh.

Tâm va chạm phụ thuộc vào chỗ cầm thanh. Nếu bạn dịch bàn tay, $d$ và $I_\mathrm{P}$ thay đổi, và điểm này dịch chuyển. Cặp điểm này có một quy tắc đối xứng. Theo @eq:parallel-axis, $I_\mathrm{P} = I_\mathrm{cm} + md^2$, nên $q_\mathrm{c} - d = I_\mathrm{cm}/(md)$: khoảng cách từ bàn tay và từ tâm va chạm tới khối tâm, ở hai phía của nó, có tích bằng $I_\mathrm{cm}/m$.

::: example ex:bnc-rod-percussion (Tâm va chạm của một thanh)
Một thanh đồng chất dài $L = \qty{0.90}{m}$ được cầm ở một đầu. Tâm va chạm của nó ở đâu? Bàn tay phải truyền xung lượng bao nhiêu nếu quả bóng đập vào giữa thanh, và nếu nó đập vào đầu xa?

*Ước lượng.* Tâm va chạm phải nằm xa hơn khối tâm, vì một cú đánh vào khối tâm đẩy cả thanh về phía trước, cả bàn tay. Một phỏng đoán là ở đâu đó giữa $L/2$ và $L$.

*Lời giải.* Theo @eq:i-rod-centre và @eq:parallel-axis, $I_\mathrm{P} = \frac{1}{12}mL^2 + m(L/2)^2 = \frac13 mL^2$, và $d = L/2$. Vậy theo @eq:bnc-percussion
$$ q_\mathrm{c} = \frac{\frac13 mL^2}{m\,L/2} = \frac23 L = \qty{0.60}{m} . $$
@eq:bnc-hand-impulse trở thành $J_\mathrm{P} = J\,(3q/(2L) - 1)$. Một cú đánh vào giữa, $q = L/2$, cho $J_\mathrm{P} = -0{,}25\,J$. Một cú đánh vào đầu xa, $q = L$, cho $J_\mathrm{P} = +0{,}5\,J$.

*Kiểm tra.* Một cú đánh tại bàn tay, $q = 0$, cho $J_\mathrm{P} = -J$: bàn tay nhận toàn bộ xung lượng, đúng như phải thế. Kết quả $2L/3$ không phụ thuộc vào khối lượng của thanh.
:::

::: figure fig:bnc-percussion {fig=b1-03-percussion width=0.8 interactive=bnc-sweet-spot}
Xung lượng tại bàn tay, $J_\mathrm{P}/J$, theo điểm đánh, $q/L$, đối với một thanh đồng chất được cầm ở một đầu, từ @eq:bnc-hand-impulse. Đường thẳng cắt không tại tâm va chạm, $q = 2L/3$. Bên trái điểm này bàn tay phải giữ thanh lại; bên phải điểm này bàn tay phải đẩy thanh về phía trước, và cán đẩy ngược lại vào bàn tay. Trong hình động, các thanh trượt đặt điểm đánh và chỗ cầm. Xung lượng tại bàn tay, tâm va chạm và dao động của thanh thay đổi theo.
:::

## Quả bóng bật ra nhanh tới mức nào

Trong một cú đánh, quả bóng tiếp xúc với gậy khoảng một mili giây. Trong thời gian đó gậy xử sự gần như một vật tự do, và bàn tay ít ảnh hưởng tới quả bóng [@cross1998]. Vậy chúng ta có thể coi gậy là tự do và hỏi nó có vẻ nặng bao nhiêu đối với quả bóng tại điểm đánh. Một xung lượng $J$ ở khoảng cách $s$ tính từ khối tâm làm thay đổi tốc độ của tâm một lượng $J/m$, và tốc độ góc một lượng $Js/I_\mathrm{cm}$. Điểm đánh chuyển động thêm $J/m + Js^2/I_\mathrm{cm}$. Gậy tác dụng lên quả bóng như một chất điểm có khối lượng hiệu dụng
$$ m_\mathrm{eff} = \frac{m}{1 + m s^2/I_\mathrm{cm}} . $$ {#eq:bnc-effective-mass}
Tại khối tâm, $s = 0$, quả bóng gặp toàn bộ khối lượng của gậy. Xa hơn ra ngoài gậy quay dễ hơn, và nó có vẻ nhẹ hơn. Một quả bóng đập vào một cây gậy đứng yên bật ra nhanh nhất từ một cú đánh tại khối tâm. Một cây gậy đang vung chuyển động nhanh hơn ở xa hơn ra ngoài, và điều này kéo điểm cho quả bóng nhanh nhất ra phía ngoài dọc theo thân gậy. Với một cú vung thật, điểm tốt nhất nằm giữa khối tâm và đầu gậy.

## Dao động của một cây gậy

Một cây gậy không cứng tuyệt đối. Một cú đánh làm nó uốn cong và dao động, và các dao động lấy đi năng lượng mà quả bóng không nhận lại. Gậy dao động theo các mode, như một sợi dây (M2, @sec:stw-string-modes), nhưng một thanh bị uốn có tập hợp mode riêng của nó. Trong mode thứ nhất của một thanh đồng chất có hai đầu tự do, hai đầu chuyển động theo một chiều và phần giữa chuyển động theo chiều kia, trong khi hai điểm đứng yên. Các điểm này là các nút của mode, ở $0{,}224$ chiều dài tính từ mỗi đầu [@fletcher1998].

::: figure fig:bnc-bat-mode {fig=b1-03-bat-mode width=0.9}
Hình dạng của mode uốn thứ nhất của một thanh đồng chất có hai đầu tự do, được vẽ lớn hơn thực tế rất nhiều. Hai nút, ở $0{,}224L$ tính từ mỗi đầu, đứng yên. Một quả bóng đập vào một nút không kích thích mode này.
:::

Một quả bóng đập vào một nút của một mode không kích thích mode đó, vì nó đẩy vào một điểm không chuyển động trong mode đó. Vậy một cú đánh vào nút của mode thứ nhất để lại ít năng lượng dao động nhất và làm tê tay ít nhất. Một cây gậy thật có thân to và cán nhỏ, nên các nút của nó không nằm đúng ở $0{,}224L$. Cross treo tự do một cây gậy gỗ dài $\qty{84}{cm}$ và nặng $\qty{0.885}{kg}$ và tìm thấy mode thứ nhất của nó ở $\qty{167}{Hz}$. Các nút ở cách đầu thân gậy $\qty{17}{cm}$ và cách đầu cán $\qty{16}{cm}$ [@cross1998]. Với một thanh đồng chất có cùng chiều dài, $0{,}224L$ bằng $\qty{18.8}{cm}$.

## Điểm ngọt

Bây giờ chúng ta có ba điểm đặc biệt trên một cây gậy hay một cây vợt. Điểm thứ nhất là tâm va chạm, nơi bàn tay không cảm thấy cú giật. Điểm thứ hai là nút của mode thứ nhất, nơi bàn tay cảm thấy ít dao động nhất. Điểm thứ ba là điểm mà quả bóng bật ra nhanh nhất. **Điểm ngọt** là vùng của gậy hay vợt nơi một cú đánh cảm thấy tốt nhất và đưa quả bóng đi tốt; nó nằm gần các điểm này. Trên một cây gậy chúng nằm gần nhau trong thân gậy. Với cây gậy của Cross, tâm va chạm đối với bàn tay đặt ở nút gần cán nằm gần nút gần đầu thân gậy. Người chơi cảm nhận điểm ngọt là một vùng rộng khoảng $\qty{3}{cm}$, từ $15$ tới $\qty{18}{cm}$ tính từ đầu thân gậy [@cross1998]. Trên một cây vợt quần vợt các điểm này cách xa nhau hơn, và Brody chỉ ra rằng mỗi định nghĩa của điểm ngọt cho một điểm riêng trên mặt lưới [@brody1981].

::: check chk:bnc-bats-and-rackets
1. Một thanh đồng chất dài $\qty{1.20}{m}$ được cầm ở một đầu. Tâm va chạm của nó ở đâu?
2. Một quả bóng đập vào một cây gậy được cầm ở cán, giữa bàn tay và tâm va chạm. Cán đẩy bàn tay theo chiều nào?
3. Vì sao một cú đánh vào một nút của mode thứ nhất làm tê tay ít?
:::
