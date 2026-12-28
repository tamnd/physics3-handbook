---
title: Nảy đến mức nào?
source: content/S15-energy-momentum-and-rotation/07-momentum-is-conserved/04-mom-restitution.md
source_hash: "d09706b6"
translator: agent
reviewed_by: ""
---

Thả quả bóng quần vợt xuống sàn cứng và lắng nghe. Tiếng cộp của các lần nảy dồn dập dần, như hồi trống dồn rồi lặng dần. Mục này dùng một con số để chỉ mức nảy của va chạm, và đọc con số đó từ chính những tiếng cộp ấy.

## Hệ số phục hồi

Phần lớn va chạm không mềm cũng không đàn hồi: các vật tách ra, nhưng chậm hơn lúc lại gần. Va chạm đàn hồi làm hai tốc độ này bằng nhau (@eq:mom-elastic-rel), nên ta so sánh chúng, @fig:mom-restitution. **Hệ số phục hồi** $e$ là tốc độ tách ra chia cho tốc độ lại gần:
$$ e = \frac{v_2' - v_1'}{v_1 - v_2} . $$ {#eq:mom-restitution}

Xe 1 là xe đi sau, nên $v_1 - v_2$ dương trong lúc hai xe lại gần nhau. Va chạm mềm có $e = 0$, vì hai xe chuyển động tiếp với cùng một vận tốc (@eq:mom-sticky), còn va chạm đàn hồi có $e = 1$. Giá trị của $e$ thuộc về một cặp vật: quả bóng quần vợt nảy tốt trên bê tông nhưng nảy kém trên cát.

Liệu $e$ có thể lớn hơn 1 không? Khi đó các vật tách ra nhanh hơn lúc lại gần, với động năng lớn hơn trước. Điều đó cần một kho năng lượng bên trong các vật, chẳng hạn một lò xo bị nén được va chạm giải phóng.

::: figure fig:mom-restitution {fig=s15-07-restitution width=0.9}
Các tốc độ dùng để định nghĩa $e$. (a) Hai xe lăn trước (hàng trên) và sau (hàng dưới) va chạm. (b) Quả bóng rơi xuống sàn rồi bay lên trở lại.
:::

## Quả bóng trên sàn

Khi quả bóng nảy, vật thứ hai là sàn, gắn liền với Trái Đất. Lấy hệ gồm quả bóng và Trái Đất. Lực hút của Trái Đất và lực đẩy của sàn là nội lực, nên hệ là hệ kín. Trái Đất nhận độ biến thiên động lượng ngược chiều. Khối lượng Trái Đất lớn tới mức vận tốc của Trái Đất thay đổi quá ít, không thể thấy được. Vậy trong @eq:mom-restitution, $v_2 = v_2' = 0$, và
$$ e = -\frac{v_1'}{v_1} . $$
Quả bóng đi xuống trước khi nảy và đi lên sau khi nảy, nên $e$ dương. Hệ số này là tốc độ đi lên sau lần nảy chia cho tốc độ đi xuống trước lần nảy.

Đo thời gian và độ cao dễ hơn đo tốc độ. Ta bỏ qua lực cản của không khí, nên quả bóng trở lại sàn với đúng tốc độ $v$ lúc rời sàn. Quả bóng ở trên không trong thời gian $t = 2v/g$ (@eq:ffa-time-in-air) và lên tới độ cao $h = v^2/(2g)$ (@eq:ffa-max-height). Vậy tỉ số của hai khoảng thời gian liên tiếp giữa các lần nảy là $e$, còn tỉ số của hai độ cao là $e^2$. Quả bóng ở @ex:cen-bounce rơi từ \qty{1.0}{m} và nảy lên \qty{0.60}{m}, nên quả bóng có $e$ bằng $\sqrt{0{,}60}$, khoảng 0,77. Kết hợp hai phương trình, ta được độ cao của một lần nảy theo thời gian bay của lần nảy đó:
$$ h = \frac{g t^2}{8} . $$ {#eq:mom-bounce-height}

Thí nghiệm "Inelastic Collision" của phyphox ghi lại các tiếng cộp bằng micrô của điện thoại. Từ các khoảng thời gian, thí nghiệm tìm ra các độ cao [@phyphox-inelastic-collision]. Không khí làm chậm quả bóng nhẹ như quả bóng bàn nhiều hơn, nên với loại bóng này, phương pháp kém chính xác hơn.

::: example ex:mom-tennis-e (Lần nảy của quả bóng quần vợt)
Quả bóng quần vợt được thả không vận tốc đầu từ độ cao \qty{1.00}{m} trên sàn cứng, @fig:mom-bounce. Khoảng thời gian giữa ba tiếng cộp đầu tiên là \qty{0.677}{s} và \qty{0.508}{s}. Đây là số đọc mô phỏng, nhưng điển hình. Tìm $e$ từ hai khoảng thời gian, rồi tìm lại từ các độ cao.

Dữ kiện: $h_0 = \qty{1.00}{m}$; $t_1 = \qty{0.677}{s}$; $t_2 = \qty{0.508}{s}$; $g = \const{g}$.

Ước lượng: lần bay thứ hai dài khoảng ba phần tư lần thứ nhất, nên $e$ gần 0,75.

*Từ các khoảng thời gian.* Tốc độ rời sàn ở lần nảy thứ hai bằng $e$ lần tốc độ ở lần nảy thứ nhất, nên
$$ e = \frac{t_2}{t_1} = 0.750 . $$

*Từ các độ cao.* Theo @eq:mom-bounce-height, sau lần nảy thứ nhất quả bóng lên tới
$$ h_1 = \frac{g t_1^2}{8} = \qty{0.562}{m} . $$
Quả bóng chạm sàn với tốc độ $\sqrt{2 g h_0}$ và rời sàn với tốc độ $\sqrt{2 g h_1}$, nên
$$ e = \sqrt{\frac{h_1}{h_0}} = 0.750 . $$

Đơn vị: $\mathrm{m/s^2} \times \mathrm{s^2} = \mathrm{m}$, và $e$ không có đơn vị.

Kiểm tra: hai giá trị lấy từ những lần nảy khác nhau mà vẫn trùng nhau. Vậy $e$ gần như không đổi qua các lần nảy. Lần nảy thứ hai lên tới $h_2 = g t_2^2/8 = \qty{0.316}{m}$, bằng $e^2 h_1$. Luật quần vợt yêu cầu bóng thả từ \qty{254}{cm} xuống bê tông phải nảy lên từ \qty{134.62}{cm} đến \qty{147.32}{cm} [@itf2024]. Như vậy $e$ từ 0,73 đến 0,76, và quả bóng của ta nằm trong khoảng đó.
:::

::: figure fig:mom-bounce {fig=s15-07-bounce width=0.9 interactive=mom-bounce}
Độ cao của quả bóng ở @ex:mom-tennis-e theo thời gian; mỗi chấm là một tiếng cộp. Mỗi khoảng thời gian giữa hai tiếng cộp bằng $e$ lần khoảng trước đó, và mỗi độ cao bằng $e^2$ lần độ cao trước đó.
:::

Trong hình động của @fig:mom-bounce, bạn đặt $e$ và xem các độ cao cùng các khoảng thời gian thay đổi. Bài thực hành của chương này đo $e$ bằng điện thoại theo cách đó. Tập B1, Chương 3, tìm $e$ cho bóng của bốn môn thể thao, và Tập M1 Cơ học, Chương 7, trình bày sâu hơn.

::: check chk:mom-restitution
1. Quả bóng chạm sàn với tốc độ \qty{5.0}{m/s} và rời sàn với tốc độ \qty{4.0}{m/s}. Tìm $e$.
2. Xe lăn chạy với tốc độ \qty{0.60}{m/s} đâm vào xe lăn đang đứng yên. Sau va chạm, hai xe chuyển động tiếp với tốc độ \qty{0.10}{m/s} và \qty{0.40}{m/s}. Tìm $e$.
3. Quả bóng thả từ độ cao \qty{2.0}{m} nảy lên tới \qty{1.28}{m}. Tìm $e$.
4. Khoảng thời gian giữa ba tiếng cộp đầu tiên của quả bóng nảy là \qty{0.80}{s} và \qty{0.60}{s}. Tìm $e$ và độ cao của lần nảy thứ nhất.
5. Hai xe lăn dính vào nhau thì $e$ bằng bao nhiêu? Vì sao với các xe không có kho năng lượng, $e$ không thể lớn hơn 1?
:::
