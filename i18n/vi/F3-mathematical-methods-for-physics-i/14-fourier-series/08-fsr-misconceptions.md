---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/08-fsr-misconceptions.md
source_hash: "14e28923"
translator: agent
reviewed_by: ""
---

Sóng vuông và hai chiếc điện thoại đã cho bạn đủ bằng chứng để trả lời cả sáu quan niệm dưới đây. Hãy thử tự trả lời từng quan niệm trước khi đọc tiếp.

::: misconception mis:fsr-every-harmonic (Một sóng vuông có mọi hoạ âm)
Một sóng vuông bằng $+A$ trong nửa chu kì và $-A$ trong nửa kia chỉ có các hoạ âm lẻ. Nửa sau của nó là nửa đầu bị lật ngược, và theo @sec:fsr-coefficients, đối xứng nửa sóng này làm mọi hệ số chẵn bằng không. Trong @lab:fsr-square-wave các vạch ở 400, 800 và \qty{1200}{Hz} thấp hơn hoạ âm 3 từ 36 dB trở lên. Chúng do loa gây ra, chứ sóng không có. Một sóng vuông ở mức cao trong một phần ba chu kì thì khác: nó có cả các hoạ âm 2, 4 và 5 (@exr:fsr-pulse).
:::

::: misconception mis:fsr-more-terms (Thêm số hạng thì hết vọt lố)
Gần một bước nhảy, mọi tổng riêng đều vượt quá khoảng 0,09 bước nhảy, dù có 9, 49 hay 199 hoạ âm, và độ vọt lố tiến tới 0,0895 (@fig:fsr-gibbs). Thêm số hạng thì phần vọt lố hẹp lại và dời tới gần bước nhảy, nhưng không thấp đi. Cái mất dần khi thêm số hạng là sai số hiệu dụng, giảm như $N^{-1/2}$ với sóng vuông (@sec:fsr-three-waves). Một bộ lọc trơn cho các hệ số bỏ đi phần lớn độ vọt lố, đổi lại sườn lên chậm hơn (@sec:fsr-gibbs).
:::

::: misconception mis:fsr-smooth-only (Chuỗi Fourier chỉ dùng được cho tín hiệu trơn)
Sóng vuông và sóng răng cưa có các bước nhảy, và chuỗi của chúng hội tụ (@sec:fsr-three-waves). Tại một bước nhảy, chuỗi cho giá trị trung bình của hai phía. Nếu một tín hiệu bị chặn, mỗi chu kì chỉ có hữu hạn bước nhảy và góc nhọn, và trơn ở giữa các điểm đó, thì chuỗi Fourier của nó hội tụ tại mọi thời điểm. Các bước nhảy chỉ thể hiện ở tốc độ giảm của các hệ số: như $1/n$ khi có bước nhảy, như $1/n^2$ khi có góc nhọn, và nhanh hơn với tín hiệu trơn.
:::

::: misconception mis:fsr-pitch (Độ cao của một âm là nốt cao nhất trong âm đó)
Độ cao của một nốt ổn định do chu kì quyết định, tức là khoảng thời gian để toàn bộ sóng lặp lại. Vậy độ cao là tần số của hoạ âm cơ bản, ngay cả khi hoạ âm này yếu hoặc vắng mặt (@exr:fsr-missing-fundamental). Trong @lab:fsr-square-wave vạch ở \qty{200}{Hz} là vạch yếu nhất trong bốn vạch, và sóng mà micro ghi được không giống một sóng vuông (@fig:fsr-misc-pitch). Nó vẫn lặp lại sau mỗi \qty{5}{ms}, và bạn nghe một âm \qty{200}{Hz}.
:::

::: figure fig:fsr-misc-pitch {fig=f3-14-misc-pitch width=1}
Sóng vuông \qty{200}{Hz} của @lab:fsr-square-wave, mô phỏng. (a) Sóng do điện thoại A phát ra. (b) Sóng mà micro của điện thoại B ghi được, sau khi qua loa: một gai nhọn tại mỗi bước nhảy, rồi một dao động tắt dần. Hai dạng khác nhau, nhưng cả hai lặp lại sau mỗi \qty{5}{ms} (nét đứt), nên cả hai có độ cao \qty{200}{Hz}.
:::

::: misconception mis:fsr-phase (Pha của các hoạ âm không làm thay đổi dạng sóng)
Hai tín hiệu của @fig:fsr-predict có cùng các hoạ âm với cùng biên độ và chỉ khác nhau ở pha. Một tín hiệu có đỉnh $1{,}18\,A$, tín hiệu kia có đỉnh $2{,}57\,A$ (@sec:fsr-power). Vậy pha làm dạng sóng thay đổi nhiều. Theo đẳng thức Parseval, pha không làm công suất thay đổi, và tai hầu như không nhận ra pha: phát qua loa, hai tín hiệu nghe gần như giống nhau.
:::

::: misconception mis:fsr-true-spectrum (Một phổ đo được cho thấy biên độ thật của nguồn)
Một phổ cho thấy nguồn nhân với đáp ứng của mọi thứ giữa nguồn và màn hình. Trong @lab:fsr-square-wave loa điện thoại cho \qty{200}{Hz} đi qua yếu hơn \qty{1000}{Hz} gần mười hai lần. Vì vậy vạch của hoạ âm 3 cao gấp 3,2 lần hoạ âm cơ bản thay vì thấp hơn 3 lần. Chỉ khi đo thêm các sóng sin có độ lớn biết trước ở cùng các tần số, ta mới có các tỉ số thật, 0,327(7), 0,202(3) và 0,141(3), phù hợp với $1/n$.
:::
