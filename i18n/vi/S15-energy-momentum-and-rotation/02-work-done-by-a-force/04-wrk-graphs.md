---
title: Công từ đồ thị
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/04-wrk-graphs.md
source_hash: "f93c6a4b"
translator: agent
reviewed_by: ""
---

Kéo giãn lò xo, và lực kéo của lò xo lên tay bạn tăng khi lò xo dài ra. Lực nào được đưa vào $W = F d$: lực nhỏ lúc đầu hay lực lớn lúc cuối? Không lực nào cho đáp án đúng. Mục này tìm công của lực thay đổi từ diện tích dưới đồ thị. Tập S14 đã tìm quãng đường theo cùng cách đó, từ diện tích dưới đồ thị vận tốc (@sec:acc-area).

## Diện tích dưới đồ thị

Vẽ đồ thị lực dọc theo độ dịch chuyển theo quãng đường đi được, @fig:wrk-areas. Lực không đổi cho đường nằm ngang ở độ cao $F$. Trên quãng đường $d$, vùng dưới đường này là hình chữ nhật cao $F$, rộng $d$. Diện tích hình chữ nhật là $F d$, chính là công ở @eq:wrk-along. Vậy với lực không đổi, công là diện tích dưới **đồ thị lực theo quãng đường**.

::: figure fig:wrk-areas {fig=s15-02-areas width=1}
Lực theo quãng đường. (a) Lực $F$ không đổi trên quãng đường $d$: hình chữ nhật tô màu có diện tích $F d$, chính là công. (b) Lực thay đổi, được cắt thành các dải mảnh. Trên mỗi dải, lực gần như không đổi, nên mỗi dải là hình chữ nhật nhỏ. Các dải cùng nhau lấp đầy diện tích dưới đường cong.
:::

Lực thay đổi có thể được cắt thành các dải mảnh, như ở @fig:wrk-areas (b). Trên dải hẹp, lực hầu như không đổi, nên công trên dải gần bằng diện tích hình chữ nhật mảnh. Công của cả quá trình đẩy là tổng của các dải. Dải càng mảnh, tổng của chúng càng gần diện tích dưới đường cong. Vậy với mọi lực dọc theo chuyển động,
$$ W = \text{diện tích dưới đồ thị lực theo quãng đường} . $$ {#eq:wrk-area}

Quy tắc này đúng khi đồ thị biểu diễn thành phần của lực dọc theo độ dịch chuyển. Diện tích nằm dưới trục, nơi thành phần đó âm, được tính là công âm. Diện tích có đơn vị bằng đơn vị lực nhân đơn vị quãng đường. Vậy đồ thị tính bằng niutơn và mét cho công tính bằng jun.

## Công kéo giãn lò xo

Bàn tay kéo giãn chậm lò xo từ chiều dài tự nhiên, @fig:wrk-spring. Theo định luật Hooke, @eq:spr-hooke, bàn tay kéo với lực $F = k x$ khi độ giãn là $x$. Đồ thị của $F$ theo $x$ là đường thẳng đi qua gốc tọa độ. Vùng dưới đường thẳng, tới độ giãn $x$, là tam giác có đáy $x$ và chiều cao $k x$. Diện tích tam giác bằng nửa đáy nhân chiều cao:
$$ W = \tfrac12 \times x \times k x = \tfrac12 k x^2 . $$ {#eq:wrk-spring}

Đây là công của bàn tay lên lò xo. Quy tắc này đúng với lò xo tuân theo định luật Hooke trên toàn bộ độ giãn, được kéo chậm từ chiều dài tự nhiên. Theo định luật 3, lò xo kéo ngược lại bàn tay với lực cùng độ lớn. Lò xo thực hiện công $-\tfrac12 k x^2$ lên bàn tay.

::: figure fig:wrk-spring {fig=s15-02-spring width=0.9 interactive=wrk-area}
(a) Bàn tay kéo lò xo giãn ra đoạn $x$. (b) Lực kéo của bàn tay theo độ giãn: đường thẳng $F = k x$. Tam giác tô màu dưới đường thẳng có diện tích $\tfrac12 k x^2$, chính là công của bàn tay.
:::

Trong hình động của @fig:wrk-spring, một thanh trượt đặt độ cứng $k$, thanh trượt kia kéo giãn lò xo. Lực kéo và tam giác tô màu lớn dần khi lò xo giãn, và công là diện tích tam giác. Khi độ giãn bằng không, tam giác và công đều biến mất.

::: example ex:wrk-spring (Kéo giãn lò xo)
Lò xo có $k = \qty{200}{N/m}$. (a) Tìm công kéo chậm lò xo giãn \qty{0.10}{m} từ chiều dài tự nhiên. (b) Tìm công kéo tiếp, từ \qty{0.10}{m} tới \qty{0.20}{m}.

Dữ kiện: $k = \qty{200}{N/m}$; $x_1 = \qty{0.10}{m}$; $x_2 = \qty{0.20}{m}$.

Ước lượng: trên \qty{0.10}{m} đầu tiên, lực kéo tăng từ 0 tới \qty{20}{N}, trung bình khoảng \qty{10}{N}, nên công khoảng \qty{1}{J}.

(a) Theo @eq:wrk-spring,
$$ W_1 = \tfrac12 k x_1^2 = \tfrac12 \times \qty{200}{N/m} \times (\qty{0.10}{m})^2 = \qty{1.0}{J} . $$

(b) Lực kéo tăng từ $k x_1 = \qty{20}{N}$ tới $k x_2 = \qty{40}{N}$, @fig:wrk-ex-spring. Vùng dưới đường thẳng là hình thang, nên diện tích bằng trung bình hai chiều cao nhân với bề rộng:
$$ W_2 = \frac{\qty{20}{N} + \qty{40}{N}}{2} \times \qty{0.10}{m} = \qty{3.0}{J} . $$

Đơn vị: niutơn trên mét nhân mét bình phương cho niutơn mét, tức là jun.

Kiểm tra: cả quá trình kéo giãn tới \qty{0.20}{m} cần $\tfrac12 \times \qty{200}{N/m} \times (\qty{0.20}{m})^2 = \qty{4.0}{J}$. Số này bằng $\qty{1.0}{J} + \qty{3.0}{J}$, đúng như mong đợi. Đoạn \qty{0.10}{m} thứ hai cần công gấp ba đoạn thứ nhất, vì lực kéo lớn hơn trên suốt đoạn đó.
:::

::: figure fig:wrk-ex-spring {fig=s15-02-ex-spring width=0.9}
Lực kéo của bàn tay lên lò xo ở @ex:wrk-spring theo độ giãn. Tam giác từ 0 tới \qty{0.10}{m} có diện tích \qty{1.0}{J}. Hình thang từ \qty{0.10}{m} tới \qty{0.20}{m} có diện tích \qty{3.0}{J}.
:::

Mỗi xentimét giãn thêm cần nhiều công hơn xentimét trước, vì lực kéo tăng khi lò xo giãn. Công thay đổi thế nào khi độ giãn tăng gấp đôi? Công tăng gấp bốn, vì $x$ được bình phương trong @eq:wrk-spring. Chương 3 trở lại với công này, được lò xo tích trữ dưới dạng năng lượng đàn hồi.

## Lực đẩy thay đổi

Làm sao tìm diện tích dưới đồ thị có chỗ gấp khúc? Quy tắc diện tích dùng được cho mọi đồ thị mà bạn cắt được thành các hình đã biết diện tích. Tam giác, hình chữ nhật và hình thang là đủ cho các đồ thị trong sách này (math3:S7, Chương 7).

::: example ex:wrk-push (Lực đẩy tăng dần)
Người đi siêu thị bắt đầu đẩy chiếc xe đẩy nặng từ trạng thái đứng yên. Lực đẩy dọc theo sàn tăng đều từ 0 tới \qty{40}{N} trên \qty{0.50}{m} đầu tiên. Sau đó lực đẩy giữ ở \qty{40}{N} cho tới \qty{2.00}{m}, @fig:wrk-ex-push. Tìm công của lực đẩy trên quãng đường \qty{2.00}{m}.

Dữ kiện: đồ thị ở @fig:wrk-ex-push.

Ước lượng: lực đẩy \qty{40}{N} không đổi trên cả \qty{2.00}{m} sẽ thực hiện \qty{80}{J}. Lúc đầu lực đẩy tăng chậm, nên công nhỏ hơn \qty{80}{J} một chút.

*Tam giác.* Từ 0 tới \qty{0.50}{m}, diện tích là $\tfrac12 \times \qty{0.50}{m} \times \qty{40}{N} = \qty{10}{J}$.

*Hình chữ nhật.* Từ \qty{0.50}{m} tới \qty{2.00}{m}, diện tích là $\qty{1.50}{m} \times \qty{40}{N} = \qty{60}{J}$.

*Công.* Toàn bộ diện tích là
$$ W = \qty{10}{J} + \qty{60}{J} = \qty{70}{J} . $$

Đơn vị: mét nhân niutơn cho jun.

Kiểm tra: công nhỏ hơn \qty{80}{J} của lực đẩy không đổi một lượng \qty{10}{J}. Phần thiếu là tam giác nằm trên đoạn dốc của đồ thị, có diện tích bằng tam giác nằm dưới đoạn đó.
:::

::: figure fig:wrk-ex-push {fig=s15-02-ex-push width=0.9}
Lực đẩy lên xe đẩy ở @ex:wrk-push theo quãng đường. Tam giác tô màu, từ 0 tới \qty{0.50}{m}, có diện tích \qty{10}{J}. Hình chữ nhật tô màu, từ \qty{0.50}{m} tới \qty{2.00}{m}, có diện tích \qty{60}{J}.
:::

::: check chk:wrk-graphs
1. Lực \qty{25}{N} tác dụng dọc theo chuyển động trên quãng đường \qty{3.0}{m}. Phác họa đồ thị của lực, và tìm công từ diện tích.
2. Tìm công kéo lò xo có $k = \qty{500}{N/m}$ giãn \qty{0.040}{m} từ chiều dài tự nhiên.
3. Độ giãn của lò xo tăng gấp đôi. Công kéo giãn lò xo tăng gấp mấy lần?
4. Lực đẩy tăng đều từ \qty{10}{N} tới \qty{30}{N} trên quãng đường \qty{2.0}{m}. Tìm công của lực đẩy.
5. Trên đồ thị lực theo quãng đường, diện tích nằm dưới trục có nghĩa gì?
:::
