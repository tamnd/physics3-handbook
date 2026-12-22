---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/14-fourier-series/08-fsr-misconceptions.md
source_hash: "798119b1"
translator: agent
reviewed_by: ""
---

Mỗi quan niệm sai thường gặp trong sáu quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:fsr-every-harmonic (Một sóng vuông có mọi hoạ âm)
Một sóng vuông bằng $+A$ trong nửa chu kì và $-A$ trong nửa kia chỉ có các hoạ âm lẻ. Nửa sau của nó là nửa đầu bị lật ngược, và theo @sec:fsr-coefficients, đối xứng nửa sóng này làm mọi hệ số chẵn bằng không. Trong @lab:fsr-square-wave các vạch ở 400, 800 và \qty{1200}{Hz} thấp hơn hoạ âm 3 từ 36 dB trở lên. Chúng đến từ loa, không phải từ sóng. Một sóng vuông ở mức cao trong một phần ba chu kì thì khác: nó có cả các hoạ âm 2, 4 và 5 (@exr:fsr-pulse).
:::

::: misconception mis:fsr-more-terms (Thêm số hạng thì hết vọt lố)
Gần một bước nhảy, mọi tổng riêng phần đều vọt lố khoảng 0,09 bước nhảy, với 9, 49 hay 199 hoạ âm, và vọt lố tiến tới 0,0895 (@fig:fsr-gibbs). Thêm số hạng làm vọt lố hẹp hơn và dời nó lại gần bước nhảy, nhưng không làm nó thấp đi. Điều mà thêm số hạng loại bỏ được là sai số hiệu dụng, giảm như $N^{-1/2}$ với sóng vuông (@sec:fsr-three-waves). Một bộ lọc trơn của các hệ số loại bỏ phần lớn vọt lố, với cái giá là một sườn chậm hơn (@sec:fsr-gibbs).
:::

::: misconception mis:fsr-smooth-only (Chuỗi Fourier chỉ dùng được cho tín hiệu trơn)
Sóng vuông và sóng răng cưa có các bước nhảy, và chuỗi của chúng hội tụ (@sec:fsr-three-waves). Tại một bước nhảy, chuỗi cho giá trị trung bình của hai phía. Một tín hiệu bị chặn có một số hữu hạn bước nhảy và góc trong mỗi chu kì, và trơn giữa chúng, có một chuỗi Fourier hội tụ tại mọi thời điểm. Các bước nhảy chỉ thể hiện ở tốc độ giảm của các hệ số: như $1/n$ khi có bước nhảy, như $1/n^2$ khi có góc, và nhanh hơn với một tín hiệu trơn.
:::

::: misconception mis:fsr-pitch (Nốt cao nhất trong một âm là độ cao của nó)
Độ cao của một nốt ổn định do chu kì của nó quyết định, khoảng thời gian sau đó toàn bộ sóng lặp lại. Đó là tần số của hoạ âm cơ bản, hoạ âm thấp nhất, ngay cả khi hoạ âm cơ bản yếu hoặc vắng mặt (@exr:fsr-missing-fundamental). Trong @lab:fsr-square-wave vạch ở \qty{200}{Hz} là vạch yếu nhất trong bốn vạch, và sóng mà micrô ghi lại không giống một sóng vuông (@fig:fsr-misc-pitch). Nó vẫn lặp lại sau mỗi \qty{5}{ms}, và bạn nghe một âm \qty{200}{Hz}.
:::

::: figure fig:fsr-misc-pitch {fig=f3-14-misc-pitch width=1}
Sóng vuông \qty{200}{Hz} của @lab:fsr-square-wave, mô phỏng. (a) Như điện thoại A phát nó. (b) Như micrô của điện thoại B ghi lại nó, qua loa: một gai nhọn tại mỗi bước nhảy và một dao động ngân sau đó. Hai dạng khác nhau, nhưng cả hai lặp lại sau mỗi \qty{5}{ms} (nét đứt), nên cả hai có độ cao \qty{200}{Hz}.
:::

::: misconception mis:fsr-phase (Pha của các hoạ âm không làm thay đổi dạng sóng)
Hai tín hiệu của @fig:fsr-predict có cùng các hoạ âm với cùng biên độ và chỉ khác nhau ở pha. Một tín hiệu có đỉnh $1{,}18\,A$, tín hiệu kia $2{,}57\,A$ (@sec:fsr-power). Các pha làm dạng sóng thay đổi nhiều. Chúng không làm công suất thay đổi, theo đẳng thức Parseval, và tai chỉ nghe thấy chúng một chút: qua một loa hai tín hiệu nghe gần như giống nhau.
:::

::: misconception mis:fsr-true-spectrum (Một phổ đo được cho thấy biên độ thật của nguồn)
Một phổ cho thấy nguồn nhân với đáp ứng của mọi thứ giữa nguồn và màn hình. Trong @lab:fsr-square-wave loa của một điện thoại cho \qty{200}{Hz} đi qua yếu hơn gần mười hai lần so với \qty{1000}{Hz}. Vì vậy vạch của hoạ âm 3 cao gấp 3,2 lần hoạ âm cơ bản thay vì thấp hơn 3 lần. Chỉ các số đọc với các sóng sin có độ lớn biết trước ở cùng các tần số mới cho các tỉ số thật, 0,327(7), 0,202(3) và 0,141(3), phù hợp với $1/n$.
:::
