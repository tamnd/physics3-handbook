---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/summary.md
source_hash: "88cefbda"
translator: agent
reviewed_by: ""
---

- Bay khi không có không khí. Khi không có không khí, một quả bóng từ mặt đất phẳng rơi xuống ở $R_0 = v_0^2 \sin 2\theta/g$ (@sec:kck-flight-without-air). Lực cản lên một quả bóng ở tốc độ $v$ bằng $(v/v_t)^2$ lần trọng lượng của nó (@eq:kck-drag-weight). Từ $\qty{30}{°}$ đến $\qty{60}{°}$, với lực cản bậc hai, một $C_\mathrm{D}$ không đổi và không xoáy, không khí lấy đi ít hơn 10 phần trăm tầm xa khi $(v_0/v_t)^2$ nhỏ hơn khoảng $0{,}13$ (@est:kck-air-small). Quả tạ qua được phép thử; một quả bóng đá, một quả bóng bàn và một quả bóng bãi biển thì không. Một cú sút ở $\qty{25}{m/s}$ đi xa nhất $\qty{40.1}{m}$ với $C_\mathrm{D} = 0{,}25$, so với $\qty{63.7}{m}$ khi không có không khí.
- Độ dài cản. Trên một đường nằm ngang với một $C_\mathrm{D}$ không đổi, tốc độ giảm theo $v = v_0 e^{-x/L_\mathrm{D}}$ với $L_\mathrm{D} = 2m/(\rho C_\mathrm{D} A) = v_t^2/g$ (@der:kck-drag-length). Một quả bóng đá có $L_\mathrm{D} = \qty{75.4}{m}$ và một quả tạ có $\qty{2140}{m}$ (@sec:kck-drag).
- Khủng hoảng lực cản. Dòng chảy quanh một quả bóng phụ thuộc vào $\mathrm{Re} = \rho v d/\eta$. Với một quả cầu nhẵn, $C_\mathrm{D}$ khoảng 0,4 đến 0,5 từ $\mathrm{Re} = 10^3$ đến $2 \times 10^5$. Nó giảm xuống khoảng một phần tư giá trị đó gần $3 \times 10^5$, khi lớp biên chuyển sang chảy rối và vùng xoáy phía sau hẹp lại. Các mảnh của một quả bóng đá dời khủng hoảng tới $\mathrm{Re} = \qty{2.2e5}{}$ đến $\qty{3.0e5}{}$, và các vết lõm của một quả bóng golf dời nó xuống thấp hơn nữa, dưới tốc độ của một cú phát bóng.
- Lực Magnus. Một quả bóng xoáy làm vùng xoáy phía sau lệch sang một bên và bị đẩy sang bên kia: $\vec F_\mathrm{M} = \tfrac12 \rho C_\mathrm{L} A v^2 (\hat\omega \times \hat v)$, với $C_\mathrm{L}$ là một hàm của tham số quay $S = r\omega/v$ (@mod:kck-magnus). Với một quả bóng đá, $C_\mathrm{L}$ khoảng 0,25 gần $S = 0{,}18$ (@sec:kck-magnus). Xoáy ngược nâng lên, xoáy xuôi đẩy xuống, và xoáy quanh một trục thẳng đứng đẩy về phía mà mặt trước của quả bóng quay tới.
- Đường cong. Lực Magnus không sinh công. Với một $C_\mathrm{L}$ không đổi và không có lực nào khác trong mặt phẳng của chỗ rẽ, nó làm quả bóng rẽ trên một đường tròn bán kính $R = 2m/(\rho C_\mathrm{L} A)$ (@der:kck-no-work). Độ dịch ngang là $y = R - \sqrt{R^2 - x^2} \approx x^2/(2R)$ (@der:kck-shift). Một cú sút phạt với $C_\mathrm{L} = 0{,}25$ có $R = \qty{75.4}{m}$ và cong khoảng $\qty{4}{m}$ trên $\qty{25}{m}$. Gần khủng hoảng lực cản, ở một độ xoáy thấp, lực có thể đổi chiều.
- Đường đi với lực cản và xoáy. Trọng lượng, lực cản và lực Magnus cho sáu phương trình bậc nhất, @eq:kck-motion, với không khí đứng yên và một trục quay giữ nguyên hướng. RK4 lấy bốn độ dốc trong mỗi bước và trung bình của chúng với các trọng số $1, 2, 2, 1$ (@eq:kck-rk4). Chia đôi bước làm sai số giảm khoảng 16 lần, và điều đó kiểm tra bước tính (@sec:kck-spinning-paths). Ở một độ xoáy không đổi, $C_\mathrm{L}$ tăng khi quả bóng chậm lại, và đường tròn trở thành một đường xoắn ốc, $\theta = (L_\mathrm{D}/R_\mathrm{k})(e^{s/L_\mathrm{D}} - 1)$, khi bỏ qua trọng lực (@der:kck-spiral). Một quả bóng gần như không xoáy có thể đi zíc zắc, một quả bóng không xoáy, với độ dài $\lambda$ của @eq:kck-knuckle-length, khoảng $\qty{13.5}{m}$ với một quả bóng đá.
- Năm môn thể thao. Lực cản mở rộng khoảng góc nâng của một cú sút phạt đi qua trên hàng rào và dưới xà ngang. Xoáy xuôi đẩy một cú đánh tennis xuống và mở rộng khoảng góc của nó từ $\qty{3.8}{°}$ tới $\qty{6.4}{°}$ trong mô hình của chúng ta. Đường may của một quả bóng cricket cho một lực ngang khi không xoáy, độ lượn $y = (\rho A/4m)\,C_\mathrm{S}\,l^2$ (@eq:kck-swing), về phía đường may khi lượn thuận và về phía nhẵn khi lượn ngược. Xoáy ngược nâng một cú phát bóng golf với một lực lớn hơn trọng lượng của nó (@ex:kck-golf-lift). Khi không có không khí, góc tốt nhất của một cú ném từ độ cao $h$ có $\tan\theta^* = v/\sqrt{v^2 + 2gh}$ (@eq:kck-best-angle); một người ném thật chậm hơn ở các góc lớn, và góc tốt nhất giảm xuống khoảng $\qty{31}{°}$ (@sec:kck-sports).
- Bài thực hành. Ở đỉnh đường đi, một quả bóng có xoáy ngược rơi với $a_z$ nhỏ hơn $g$, và $C_\mathrm{L} = 2m(g + a_z)/(\rho A v^2)$ (@eq:kck-lab-lift). Bản ghi mẫu mô phỏng cho $C_\mathrm{L} = 0{,}252 \pm 0{,}005$ với một quả bóng nhẹ ở $S = 0{,}34$ tới $0{,}38$, và lần ném không xoáy kiểm tra thang đo (@lab:kck-spinning-ball).
- Các quan niệm sai. Góc tốt nhất không phải lúc nào cũng là $\qty{45}{°}$, và một quả bóng không xoáy không nhất thiết bay thẳng. Một quả bóng xoáy không giữ trên một đường tròn, và lực cản có thể giúp một cú sút vượt qua hàng rào (@sec:kck-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| tầm xa khi không có không khí | $R_0$ | $v_0^2 \sin 2\theta/g$ | $\mathrm{m}$ |
| tỉ số của lực cản với trọng lượng | $F_\mathrm{D}/mg$ | $(v/v_t)^2$ | $1$ |
| độ dài cản | $L_\mathrm{D}$ | $2m/(\rho C_\mathrm{D} A)$ | $\mathrm{m}$ |
| tốc độ trên một đường nằm ngang | $v$ | $v_0 e^{-x/L_\mathrm{D}}$ | $\mathrm{m/s}$ |
| số Reynolds | $\mathrm{Re}$ | $\rho v d/\eta$ | $1$ |
| tham số quay | $S$ | $r\omega/v$ | $1$ |
| lực Magnus | $F_\mathrm{M}$ | $\tfrac12 \rho C_\mathrm{L} A v^2$ | $\mathrm{N}$ |
| bán kính của đường cong | $R$ | $2m/(\rho C_\mathrm{L} A)$ | $\mathrm{m}$ |
| độ dịch ngang | $y$ | $x^2/(2R)$ | $\mathrm{m}$ |
| trạng thái của quả bóng | $\vec r, \vec v$ | $\mathrm{d}\vec v/\mathrm{d}t = \vec g - (v/L_\mathrm{D})\vec v + (v/R)(\hat\omega \times \vec v)$ | $\mathrm{m}$, $\mathrm{m/s}$ |
| bước RK4 | $v_{n+1}$ | $v_n + (h/6)(a_1 + 2a_2 + 2a_3 + a_4)$ | $\mathrm{m/s}$ |
| góc quay trên đường xoắn ốc | $\theta$ | $(L_\mathrm{D}/R_\mathrm{k})(e^{s/L_\mathrm{D}} - 1)$ | $\mathrm{rad}$ |
| độ dài của một zíc zắc | $\lambda$ | $2\pi d\sqrt{4\rho_\mathrm{b}/(3\rho)}$ | $\mathrm{m}$ |
| độ lượn của một quả bóng cricket | $y$ | $(\rho A/4m)\,C_\mathrm{S}\,l^2$ | $\mathrm{m}$ |
| góc tốt nhất từ một độ cao | $\theta^*$ | $\arctan\left(v/\sqrt{v^2 + 2gh}\right)$ | $\mathrm{rad}$ |
| hệ số nâng từ bài thực hành | $C_\mathrm{L}$ | $2m(g + a_z)/(\rho A v^2)$ | $1$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C_\mathrm{D}$ | hệ số cản | @sec:kck-flight-without-air |
| $L_\mathrm{D}$ | độ dài cản | @sec:kck-drag |
| $\mathrm{Re}$ | số Reynolds | @sec:kck-drag |
| $\eta$ | độ nhớt của không khí | @sec:kck-drag |
| $S$ | tham số quay | @sec:kck-magnus |
| $C_\mathrm{L}$ | hệ số nâng | @sec:kck-magnus |
| $F_\mathrm{M}$ | lực Magnus | @sec:kck-magnus |
| $h$ | bước thời gian | @sec:kck-spinning-paths |
| $a_i$ | bốn độ dốc $a_1$ tới $a_4$ của một bước RK4 | @sec:kck-spinning-paths |
| $R_\mathrm{k}$ | bán kính của đường cong lúc sút | @sec:kck-spinning-paths |
| $\lambda$ | độ dài của một zíc zắc của một quả bóng không xoáy | @sec:kck-spinning-paths |
| $\rho_\mathrm{b}$ | khối lượng riêng trung bình của một quả bóng | @sec:kck-spinning-paths |
| $C_\mathrm{S}$ | hệ số lượn | @sec:kck-sports |
| $\theta^*$ | góc tốt nhất của một cú ném | @sec:kck-sports |
| $a_z$ | gia tốc theo phương thẳng đứng ở đỉnh đường đi | @sec:kck-ball-lab |
