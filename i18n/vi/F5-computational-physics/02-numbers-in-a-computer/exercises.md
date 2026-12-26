---
title: Bài tập
source: content/F5-computational-physics/02-numbers-in-a-computer/exercises.md
source_hash: "e2b2e745"
translator: agent
reviewed_by: ""
---

## Số nguyên và số dấu phẩy động

::: exercise exr:flt-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Một chương trình được gì khi cộng 0,1 vào một tổng mười lần, bắt đầu từ 0? (b) Sai số của một tổng một triệu số gần 0,5 bằng `float64` lớn cỡ nào, và ước lượng nào của @sec:flt-roundoff cho ra nó? (c) Nên cộng các số hạng của $\sum 1/k^2$ theo thứ tự nào, và vì sao?
:::

::: exercise exr:flt-clocks {level=1 kind=computation}
Nhiều máy tính nhỏ đếm số mili giây kể từ khi được bật trong một `uint32`. (a) Sau bao nhiêu ngày thì số đếm quay vòng? (b) Một số đếm giây có dấu kể từ ngày 1 tháng 1 năm 1970 trong 32 bit quay vòng vào ngày 19 tháng 1 năm 2038. Một số đếm không dấu 32 bit sẽ quay vòng vào ngày nào? (c) Một chương trình lưu tốc độ theo xentimét trên giây trong một `int16`. Tốc độ lớn nhất nó chứa được là bao nhiêu? Nó có chứa được tốc độ âm thanh trong không khí, 343 m/s, không?
:::

::: exercise exr:flt-fields {level=1 kind=computation}
Tìm bằng tay bit dấu, trường số mũ $e$ và phần phân số trong hệ mười sáu của ba số `float64`: 1, $-0{,}75$ và $10^8$. Sau đó kiểm tra chúng bằng `Parts`. Vì sao mỗi phần phân số kết thúc bằng một dãy chữ số không?
:::

::: exercise exr:flt-third {level=2 kind=computation}
(a) Tìm trường số mũ và phần phân số của số `float64` gần 1/3 nhất. Nó được làm tròn lên hay xuống? (b) Chứng tỏ rằng số được lưu là $\tfrac13 (1 - 2^{-54})$, và nêu sai số tương đối của nó dưới dạng một bội của $\epsilon_\mathrm{m}$. (c) Trong Go, với `x := 1.0 / 3`, phép thử `3*x == 1` cho kết quả đúng. Tìm tích chính xác của 3 với số được lưu, và dùng quy tắc của @sec:flt-floats để giải thích vì sao tích đã làm tròn bằng 1.
:::

::: exercise exr:flt-physics-gaps {level=1 kind=computation}
(a) Tìm khoảng cách giữa các số `float64` lân cận gần mỗi độ lớn trong ba độ lớn sau. Đó là bán kính Trái Đất, $6{,}371 \times 10^{6}$ m; đơn vị thiên văn, $1{,}496 \times 10^{11}$ m; và tuổi của vũ trụ, $4{,}355 \times 10^{17}$ s. (b) Tìm các khoảng cách đó cho `float32`. (c) Một chương trình lưu vị trí của Trái Đất trên quỹ đạo theo mét tính từ Mặt Trời. Nó có dùng được `float32` không nếu vị trí phải đúng tới 1 km?
:::

## Sai số làm tròn

::: exercise exr:flt-kahan-toy {level=1 kind=computation}
Một máy tính thập phân giữ 4 chữ số có nghĩa và làm tròn tới số gần nhất. Nó cộng 1000; 0,4; 0,4 và 0,4. (a) Tổng thường cho kết quả gì? (b) Theo dõi tổng Kahan từng bước, với $y$, $t$, $c$ và $s$ sau mỗi số hạng. Nó cho kết quả gì? (c) So cả hai với tổng chính xác làm tròn tới 4 chữ số.
:::

::: exercise exr:flt-harmonic {level=2 kind=computation}
Sửa `Basel32` để nó cộng $1/k$ thay vì $1/k^2$, theo chiều xuôi bằng `float32`. Tổng riêng chính xác gần bằng $\ln k + 0{,}5772$. (a) Gần $k = 2 \times 10^{6}$, tổng nằm giữa hai lũy thừa nào của 2? Từ $k$ nào trở đi thì $1/k$ nhỏ hơn nửa khoảng cách ở đó? (b) Chạy vòng lặp cho tới khi tổng ngừng thay đổi. Nó dừng ở $k$ nào, và ở giá trị nào? So với $\ln k + 0{,}5772$. (c) Ước lượng xem cùng tổng đó bằng `float64` sẽ dừng ở đâu, và mất bao lâu để tới đó với $10^{9}$ phép cộng mỗi giây.
:::

::: exercise exr:flt-walk-ratio {level=2 kind=derivation}
Lấy $n$ số hạng đều bằng $\bar x > 0$, và lấy mỗi khoảng cách bằng $\epsilon_\mathrm{m} \hat S_k$, đầu trên của @eq:flt-gap. (a) Chứng tỏ rằng cận của @eq:flt-sum-bound gần bằng $\epsilon_\mathrm{m} n^2 \bar x/4$ khi $n$ lớn. (b) Chứng tỏ rằng ước lượng của @eq:flt-walk gần bằng $\epsilon_\mathrm{m} \bar x\, n^{3/2}/6$. (c) Tìm tỉ số của hai đại lượng đó. Vì sao nó không phụ thuộc vào độ lớn của các khoảng cách? So sánh nó với $n = 10^6$ với tỉ số giữa cận và ước lượng trong @sec:flt-roundoff.
:::
