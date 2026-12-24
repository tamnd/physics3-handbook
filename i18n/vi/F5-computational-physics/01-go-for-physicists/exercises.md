---
title: Bài tập
source: content/F5-computational-physics/01-go-for-physicists/exercises.md
source_hash: "4df4fcb8"
translator: agent
reviewed_by: ""
---

## Chương trình, hàm và kiểu

::: exercise exr:gop-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Bạn tin được bao nhiêu chữ số của một con số do một chương trình biên dịch được và chạy được in ra? (b) Quả bóng tính theo bước bằng phương pháp Euler với $\Delta t = 0{,}1$ s chạm đất sớm hay muộn, và bao nhiêu? (c) Một phép kiểm thử thời điểm chạm đất tính được nên dùng dung sai nào?
:::

::: exercise exr:gop-drop-heights {level=1 kind=computation}
Sửa chương trình của @sec:gop-first-program để nó lặp qua các độ cao 1, 5, 20 và 45 m và in một dòng cho mỗi độ cao, gồm độ cao, thời gian và tốc độ. (a) Nó in ra gì? (b) Định luật nào liên hệ bốn thời gian đó, và đầu ra cho thấy điều đó như thế nào?
:::

::: exercise exr:gop-half {level=1 kind=computation}
Một sinh viên viết `y := h - 1/2*g*t*t` trong Go, với `h`, `g` và `t` kiểu `float64`. (a) Chương trình biên dịch được. `y` nhận giá trị nào, và vì sao? (b) Cho hai cách viết dòng này cho đúng. (c) Cùng dòng đó trong một ngôn ngữ chia số nguyên ra số thập phân có cho đáp số đúng không?
:::

::: exercise exr:gop-steps-by-hand {level=1 kind=computation}
Tính theo @eq:gop-euler lần thả từ 20 m với $\Delta t = 0{,}5$ s, bằng tay hoặc bằng máy tính bỏ túi. (a) Liệt kê $t_n$, $y_n$ và $v_n$ cho tới khi độ cao xuống dưới mặt đất. (b) Tìm thời điểm chạm đất $t_\mathrm{L}$ bằng phép nội suy của `Land`. (c) Kiểm tra rằng sai số nằm trong cửa sổ của @eq:gop-bound.
:::

::: exercise exr:gop-euler-path {level=2 kind=derivation}
(a) Từ @eq:gop-euler, chứng tỏ rằng $v_n = -g t_n$ với mọi $n$. (b) Chứng minh bằng quy nạp rằng $y_n = h - g t_n (t_n - \Delta t)/2$, và biến đổi thành bình phương đủ để được @eq:gop-euler-path. (c) Vận tốc chính xác tại $t_n$ cũng bằng $-g t_n$. Vậy vì sao độ cao của các bước vẫn sai?
:::

::: exercise exr:gop-feet {level=2 kind=computation}
Một cao kế báo theo feet còn một mô hình làm việc theo mét. (a) Viết hai kiểu định nghĩa, `Metre` và `Foot`, và một phương thức đổi một `Foot` thành một `Metre`, với 1 ft = 0,3048 m đúng chính xác. (b) Viết một phép kiểm thử so 1000 ft với 304,8 m. Dung sai nào là phù hợp, và vì sao nó không bằng không? (c) Bây giờ trình biên dịch sẽ từ chối dòng nào của chương trình?
:::

## Gói và tệp

::: exercise exr:gop-moon {level=1 kind=computation}
Chạy `go run ./F5/fallcsv -h 20 -dt 0.1 -g 1.62` cho một lần thả trên Mặt Trăng. (a) Tệp chứa bao nhiêu trạng thái, và hai trạng thái cuối là gì? (b) Tìm thời gian rơi chính xác và thời điểm chạm đất của các bước. (c) So sánh sai số với sai số trên Trái Đất trong @ex:gop-euler-landing.
:::

::: exercise exr:gop-read-csv {level=2 kind=computation}
Viết một chương trình Go đọc tệp của `fallcsv` bằng gói `encoding/csv`, bỏ qua dòng tiêu đề và in ra hiệu lớn nhất giữa cột `y_m` và độ cao chính xác $h - g t^2/2$. (a) Nó in ra gì với tệp của @sec:gop-packages-output? (b) Hiệu lớn nhất xảy ra ở trạng thái nào, và vì sao ở đó? Dùng @eq:gop-euler-path.
:::

## Kiểm thử

::: exercise exr:gop-window {level=2 kind=computation}
Dùng @eq:gop-bound. (a) Cho cửa sổ của sai số của `Land` với lần thả 56 m từ tòa tháp với $\Delta t = 0{,}01$ s, tính bằng giây. (b) Một phiên bản của `Land` chạm đất tại thời gian chính xác cộng $\qty{0.0049}{s}$. Nó có qua được dung sai $\Delta t$ không? Có qua được cửa sổ không? (c) Viết phép kiểm tra cửa sổ bằng Go, cho một trường hợp.
:::

::: exercise exr:gop-version-c {level=2 kind=derivation}
Phiên bản C của @ex:gop-tolerance cập nhật $v_{n+1} = v_n - g\,\Delta t$ trước rồi mới tới $y_{n+1} = y_n + v_{n+1}\,\Delta t$. (a) Chứng tỏ rằng độ cao của nó là $y_n = h - g t_n (t_n + \Delta t)/2$. (b) Chứng tỏ rằng nó chạm đất sớm khoảng $\Delta t/2$. (c) Giải thích vì sao nó qua được `TestOrder`, và nêu tên một phép kiểm thử của chương mà nó thất bại.
:::

::: exercise exr:gop-self-convergence {level=3 kind=derivation}
Một mô hình cho kết quả $x(\Delta t) = x_0 + C\,\Delta t^p + O(\Delta t^{p+1})$, trong đó $x_0$ chưa biết. (a) Chứng tỏ rằng $[x(\Delta t) - x(\Delta t/2)]/[x(\Delta t/2) - x(\Delta t/4)] \to 2^p$ khi $\Delta t \to 0$. (b) Với $p = 1$, chứng tỏ rằng $2x(\Delta t/2) - x(\Delta t)$ khử được sai số đầu. (c) `Land` cho 2,0697162; 2,0447162 và 2,0321271 s với lần thả 20 m ở $\Delta t = 0{,}1$; 0,05 và 0,025 s. Tìm tỉ số của (a) và ước lượng của (b) từ hai giá trị cuối. So sánh ước lượng với $T$.
:::

::: exercise exr:gop-chord {level=3 kind=derivation}
Bất đẳng thức @eq:gop-bound dựa trên một tính chất của dây cung. (a) Cho $P(t)$ có $P'' = -g$, và $\ell(t)$ là đường thẳng qua $(t_n, P(t_n))$ và $(t_n + \Delta t, P(t_n + \Delta t))$. Chứng tỏ rằng $P(t) - \ell(t) = (g/2)(t - t_n)(t_n + \Delta t - t)$. (b) Chứng tỏ rằng khoảng cách này nhiều nhất là $g\,\Delta t^2/8$ và nói nó đạt ở đâu. (c) Với một bước dài hơn cả chuyển động rơi, $h = 0{,}8$ m và $\Delta t = 1$ s, `Land` trả về 1,081577 s. Kiểm tra rằng sai số nằm trong cửa sổ.
:::

## Lỗi, lịch sử và bài thực hành

::: exercise exr:gop-bisect-count {level=1 kind=computation}
Dùng cách đếm của @ex:gop-bisect. (a) `git bisect` cần bao nhiêu lần chạy với 20, 1000 và $10^6$ commit còn nghi ngờ? (b) Một bộ kiểm thử chạy mất 3 phút. So thời gian của phép chia đôi với thời gian của cách tìm từng commit một, khi có 1000 commit còn nghi ngờ.
:::

::: exercise exr:gop-version-a {level=2 kind=computation}
Phiên bản A của @ex:gop-tolerance trả về thời điểm của trạng thái đầu tiên nằm tại hoặc dưới mặt đất, không nội suy. (a) Tính từng bước bằng tay với $h = 0{,}8$ m và $\Delta t = 0{,}2$ s, và tìm giá trị nó trả về. (b) Nó có qua được dung sai $\Delta t$ của `TestLand` với trường hợp này không? Nó có qua được cửa sổ của @eq:gop-bound không? (c) Viết một phép kiểm thử hồi quy cho phiên bản A bằng Go, và nói vì sao `TestOrder` sẽ là một phép kiểm thử hồi quy kém.
:::

::: exercise exr:gop-drop-air {level=3 kind=derivation}
Bài thực hành của @sec:gop-drop-lab bỏ qua không khí. Một điện thoại rơi nằm ngang có $\ddot{y} = -g + k\,\dot{y}^2$ với $k = g/v_\mathrm{t}^2$, trong đó $v_\mathrm{t}$ là tốc độ giới hạn của nó. (a) Coi lực cản là nhỏ. Thay vận tốc rơi tự do $\dot{y} = -gt$ vào số hạng lực cản. Chứng tỏ rằng tại thời điểm $t$ điện thoại cao hơn so với khi rơi tự do một đoạn $k g^2 t^4/12$. (b) Chứng tỏ rằng nó chạm đệm muộn hơn $g^2 T^3/(12 v_\mathrm{t}^2)$. (c) Lấy một điện thoại 0,2 kg có mặt 0,15 m nhân 0,07 m, hệ số cản 1,2 và không khí 1,2 kg/m³. Tìm $v_\mathrm{t}$ và độ trễ với $h = 0{,}800$ m. Nêu điều kiện để (a) đúng, và kiểm tra điều kiện đó.
:::
