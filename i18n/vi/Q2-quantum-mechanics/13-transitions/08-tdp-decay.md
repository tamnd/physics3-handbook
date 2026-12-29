---
title: Một trạng thái tàn dần
source: content/Q2-quantum-mechanics/13-transitions/08-tdp-decay.md
source_hash: "99afd475"
translator: agent
reviewed_by: ""
---

Một nguyên tử đã bị kích thích từ lâu. Nó có già không? Nó sắp rơi xuống chưa? Câu hỏi thứ sáu ở đầu chương hỏi điều này. Bây giờ quy tắc vàng trả lời được.

## Không có trí nhớ

Quy tắc vàng cho một tốc độ $\Gamma$. Trong một thời gian ngắn $\mathrm{d}t$, một nguyên tử bị kích thích rơi xuống với xác suất $\Gamma\,\mathrm{d}t$. Tốc độ ấy chứa liên kết và mật độ trạng thái, ngoài ra không có gì khác. Nó không chứa tuổi của nguyên tử. Vậy xác suất $P$ để nguyên tử vẫn còn bị kích thích tuân theo
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = -\Gamma P , \qquad P(t) = e^{-\Gamma t} . $$ {#eq:tdp-decay}

Sau mười lần thời gian sống, trong 100 000 nguyên tử chỉ còn 5. Nhưng mỗi nguyên tử trong số 5 ấy vẫn mới như ngày đầu. Xác suất để nó rơi trong nanogiây tới cũng bằng của một nguyên tử vừa được kích thích một thoáng trước. Nguyên tử không già đi. Người và xe thì có, vì chúng mòn dần. Trong một nguyên tử bị kích thích không có gì để mòn cả.

Thời gian sống $\tau = 1/\Gamma$ là một giá trị trung bình, và không nguyên tử nào phải sống tới đó. Đến lúc ấy, 63 trong 100 nguyên tử đã rơi. Một nửa đã rơi sau $\tau\ln2$, tức chu kì bán rã của @sec:dcy-half-life.

## Độ rộng đi kèm theo

Năng lượng đi đâu? Trong phép thử với 200 mức, bạn nhìn được vào dải sau khi phân rã. Các mức cuối không được đổ đầy như nhau. Những mức gần $E_i$ có nhiều nhất, và xác suất giảm về hai phía theo dạng của @eq:cmt-line. Độ rộng toàn phần ở nửa chiều cao là $\hbar\Gamma$. Vậy một trạng thái có tốc độ phân rã thì không có năng lượng thật xác định, và photon của nó cũng không.

Với trạng thái 2p của hiđrô
$$ \Delta f = \frac{\Gamma}{2\pi} = \frac{\qty{6.27e8}{s^{-1}}}{2\pi} = \qty{99.7}{MHz} . $$ {#eq:tdp-natural}
Đó là $4 \times 10^{-8}$ của tần số ánh sáng. Các đồng hồ của @sec:tdp-pulses dùng những mức sống hàng nghìn năm, để độ rộng này không đáng kể.

## Khoảnh khắc đầu tiên

Hàm mũ không thể đúng ngay từ khoảnh khắc đầu tiên. Tại $t = 0$, chưa trạng thái cuối nào có biên độ. Trong một thời gian ngắn, mỗi biên độ tăng như $t$, nên xác suất đã rời đi tăng như $t^2$, chứ không như $t$. @fig:tdp-early cho thấy điều này với dải của ta. Đường cong khởi đầu nằm ngang. Sau khoảng $\qty{0.1}{ns}$, nó chạy bên cạnh hàm mũ.

::: figure fig:tdp-early {fig=q2-13-early width=1}
Những khoảnh khắc đầu của sự phân rã vào dải 200 mức. Đen: máy tính. Đỏ: $e^{-\Gamma t}$. Đường cong chính xác khởi đầu nằm ngang, như một parabol. Về sau nó chạy bên cạnh hàm mũ.
:::

Đoạn nằm ngang lúc đầu kéo dài khoảng $\hbar$ chia cho độ rộng của dải. Với ánh sáng của một nguyên tử, thời gian này quá ngắn để nhìn thấy. Nhưng năm 1997, một nhóm ở Texas nhốt các nguyên tử natri trong một sóng ánh sáng rồi cho sóng ấy tăng tốc. Các nguyên tử rò ra khỏi các thung lũng của nó nhờ hiệu ứng đường hầm. Trong những micrôgiây đầu tiên, số nguyên tử không giảm theo hàm mũ [@wilkinson1997].

Đoạn nằm ngang này có một hệ quả lạ. Nếu ai đó nhìn đi nhìn lại trong khoảng thời gian này, trạng thái bắt đầu lại từ đầu sau mỗi lần nhìn, và nó hầu như không phân rã. Bạn đã tính ra điều này cho một phân tử trong @exr:brk-zeno.

::: check chk:tdp-decay
1. Xác suất để một nguyên tử vẫn còn bị kích thích sau $\qty{10}{ns}$ là 0,20. Sau $\qty{20}{ns}$, nó là bao nhiêu?
2. Một trạng thái có thời gian sống $\qty{16}{ns}$. Vạch của nó rộng bao nhiêu héc?
3. Một trạng thái rơi được theo hai cách, với các tốc độ $\Gamma_1$ và $\Gamma_2$. Thời gian sống của nó là bao nhiêu?
:::
