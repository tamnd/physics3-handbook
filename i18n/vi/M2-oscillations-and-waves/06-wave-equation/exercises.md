---
title: Bài tập
source: content/M2-oscillations-and-waves/06-wave-equation/exercises.md
source_hash: "f9415e93"
translator: agent:m1ch10
reviewed_by: ""
---

::: exercise exr:weq-necklace {level=1 kind=computation}
Một chuỗi vòng cổ có các hạt khối lượng $m = \qty{1.0}{g}$, xâu cách nhau $a = \qty{2.0}{cm}$ trên một sợi chỉ nhẹ. Nó nằm trên một mặt bàn nhẵn, được kéo căng với lực căng $F_\mathrm{T} = \qty{4.9}{N}$. (a) Tìm $\mu$, và tốc độ truyền sóng $v$ của một sợi dây trơn có cùng $\mu$ và $F_\mathrm{T}$. (b) Tìm độ cứng $\kappa$ của một liên kết và tần số góc cao nhất $2\sqrt{\kappa/m}$ của chuỗi vòng cổ. (c) Tìm tốc độ và tần số của một sóng điều hoà có bước sóng \qty{0.20}{m} trên chuỗi vòng cổ, và so sánh chúng với sợi dây trơn.
:::

::: exercise exr:weq-dimensions {level=1 kind=derivation}
Giả sử bạn không biết @eq:weq-speed. Bạn chỉ biết rằng tốc độ của một sóng trên một sợi dây có thể phụ thuộc vào lực căng $F_\mathrm{T}$, mật độ khối lượng dài $\mu$ và biên độ $A$ của sóng. (a) Viết $v = C\,F_\mathrm{T}^{p}\,\mu^{q}A^{r}$ với một số $C$, và tìm $p$, $q$ và $r$ từ các đơn vị. (b) Bây giờ cho tốc độ phụ thuộc cả vào chiều dài $L$ của sợi dây. Hãy chỉ ra rằng các đơn vị không còn loại trừ được sự phụ thuộc vào biên độ. Lập luận nào của @sec:weq-string vẫn loại trừ nó?
:::

::: exercise exr:weq-guitar-strings {level=1 kind=context}
Sáu dây của một cây đàn ghi ta có cùng chiều dài dao động và lực căng gần như bằng nhau. Dây thấp nhất phát âm ở \qty{82.4}{Hz} và dây cao nhất ở \qty{329.6}{Hz}, cao hơn hai quãng tám. Một dây phát âm ở tần số $v/(2L)$, như @ex:weq-guitar nói. (a) $\mu$ của dây thấp phải lớn hơn $\mu$ của dây cao bao nhiêu lần? (b) Nếu cả hai dây đều bằng thép đặc, tỉ số các đường kính của chúng là bao nhiêu? (c) Một bộ dây thông dụng có các đường kính \qty{0.25}{mm} và \qty{1.17}{mm}. Dây thấp là một lõi thép có một sợi dây quấn quanh. Hãy nêu hai lí do vì sao tỉ số các đường kính lớn hơn trong (b).
:::

::: exercise exr:weq-rail {level=1 kind=computation}
Một công nhân dùng búa gõ vào một thanh ray thép dài. Bạn đứng cách đó \qty{12}{m} với một tai áp vào thanh ray, và nghe tiếng gõ hai lần. Dùng @eq:weq-rod-speed, đúng cho một thanh mảnh, và tốc độ \qty{343}{m/s} của âm thanh trong không khí. (a) Tìm thời gian mỗi âm cần để tới bạn, và khoảng thời gian giữa chúng. (b) Coi như tai nghe hai âm là tách rời khi chúng cách nhau ít nhất \qty{0.10}{s}. Bạn phải đứng cách búa bao xa để nghe được như vậy?
:::

::: exercise exr:weq-read-wave {level=1 kind=computation}
@fig:weq-exr-read cho một ảnh chụp tức thời của một sóng điều hoà trên một sợi dây tại $t = 0$, và diễn biến theo thời gian của điểm tại $x = 0$. (a) Hãy đọc biên độ, bước sóng và chu kì, rồi tìm $k$, $\omega$ và tốc độ truyền sóng. (b) Sóng truyền theo chiều nào? Hãy so sánh độ dốc của ảnh chụp tại $x = 0$ với vận tốc của điểm ở đó. (c) Viết $y(x, t)$. (d) Tìm tốc độ lớn nhất của một điểm trên sợi dây.
:::

::: figure fig:weq-exr-read {fig=m2-06-exr-read width=1}
(a) Một ảnh chụp tức thời của một sóng điều hoà trên một sợi dây tại $t = 0$. (b) Diễn biến theo thời gian của điểm tại $x = 0$. Cả hai có một lưới mịn để đọc.
:::

::: exercise exr:weq-which-solve {level=1 kind=derivation}
Lấy $v = \qty{2.0}{m/s}$, với $x$ tính bằng mét và $t$ tính bằng giây. Những hàm nào sau đây là nghiệm của @eq:weq-wave? Hãy viết mỗi hàm là nghiệm dưới dạng của @eq:weq-general. (a) $(x - 2t)^2$. (b) $\sin x\cos 2t$. (c) $x^2 + 4t^2$. (d) $e^{-(x^2 - 4t^2)}$. (e) $\ln(x + 2t)$, ở nơi $x + 2t > 0$.
:::

::: exercise exr:weq-one-way {level=2 kind=derivation}
Bạn muốn tạo một xung có hình dạng $y_0(x)$ chỉ truyền theo chiều $+x$. (a) Dùng @der:weq-initial để chỉ ra rằng sợi dây phải có vận tốc $u_0(x) = -v\,y_0'(x)$ tại $t = 0$. (b) Vẽ $u_0$ cho một tam giác cao $h$ và nửa bề rộng $w$. Phần nào của sợi dây chuyển động lên lúc đầu? (c) Điều gì xảy ra nếu thay vào đó bạn truyền cho sợi dây vận tốc $u_0 = +v\,y_0'$?
:::

::: exercise exr:weq-meet {level=2 kind=computation}
@fig:weq-exr-meet cho hai xung tam giác trên một sợi dây dài tại $t = 0$. Mỗi xung chuyển động với tốc độ $v = \qty{1.0}{m/s}$ theo chiều mũi tên của nó. (a) Vẽ sợi dây tại $t = \qty{0.75}{s}$, \qty{1.0}{s} và \qty{2.0}{s}. (b) Tại $t = \qty{1.0}{s}$, tìm vận tốc của sợi dây từ $x = \qty{-0.50}{m}$ đến $x = \qty{0.50}{m}$.
:::

::: figure fig:weq-exr-meet {fig=m2-06-exr-meet width=1}
Hai xung tam giác trên một sợi dây dài tại $t = 0$, một xung hướng lên chuyển động sang phải và một xung hướng xuống chuyển động sang trái. Lưới giúp bạn vẽ sợi dây ở các thời điểm sau.
:::

::: exercise exr:weq-sharp {level=2 kind=estimation}
Một cú gảy mạnh làm tăng lực căng của một dây theo @eq:weq-tension-rise, nên cao độ tăng. (a) Hãy chỉ ra rằng một độ tăng nhỏ $\Delta F_\mathrm{T}$ làm tần số của dây tăng một phần $\Delta f/f = \Delta F_\mathrm{T}/(2F_\mathrm{T})$. (b) Bạn phải kéo điểm giữa của dây thép của @ex:weq-guitar lệch đi bao xa để nốt của nó cao hơn 1 phần trăm? (c) Một dây nylon của đàn ghi ta cổ điển có cùng chiều dài, $d = \qty{0.70}{mm}$, $Y = \qty{4.0}{GPa}$ và $F_\mathrm{T} = \qty{60}{N}$. Với cùng độ kéo lệch, cao độ của nó tăng một phần bao nhiêu? Dây nào giữ cao độ tốt hơn?
:::

::: exercise exr:weq-lab-weight {level=2 kind=data}
Dùng các số đọc mô phỏng của @lab:weq-pulse-speed, hoặc số đọc của chính bạn. (a) Một người đọc không có cân hành lí và lấy lực căng bằng trọng lượng của tải. Với $\const{g}$, năm tải cho các trọng lượng 9,8; 19,6; 29,4; 39,2 và \qty{49.1}{N}. Đường thẳng khớp với $v^2$ theo các lực căng này có hệ số góc \qty{12.15}{m/kg}, với sai số chuẩn \qty{0.16}{m/kg}. Người đọc tìm được giá trị nào của $\mu$? So sánh nó với cân nhà bếp. (b) Tìm tỉ số giữa số đọc của cân hành lí và tải ở mỗi hàng của bảng. Nó cho bạn biết gì về cán chổi? (c) Đề xuất một thay đổi trong cách bố trí để lực căng bằng trọng lượng của tải.
:::

::: exercise exr:weq-grid-exact {level=2 kind=derivation}
Một máy tính giải phương trình sóng trên một lưới gồm các điểm cách nhau $\Delta x$, tại các thời điểm cách nhau $\Delta t$, với quy tắc
$$ y_j^{n+1} = 2y_j^n - y_j^{n-1} + \left(\frac{v\,\Delta t}{\Delta x}\right)^2\left(y_{j+1}^n - 2y_j^n + y_{j-1}^n\right) , $$
trong đó $y_j^n$ là độ dịch chuyển của điểm $j$ ở bước $n$ (xem phần ghi chú của chương này). Lấy $v\,\Delta t = \Delta x$. (a) Chứng tỏ rằng quy tắc trở thành $y_j^{n+1} + y_j^{n-1} = y_{j+1}^n + y_{j-1}^n$. (b) Cho $y_j^n = f(j\,\Delta x - nv\,\Delta t)$ với một hàm $f$ bất kì. Chứng tỏ rằng nó thỏa mãn chính xác quy tắc của (a). Làm tương tự cho $g(j\,\Delta x + nv\,\Delta t)$. Điều này nói gì về sai số của lưới tại các điểm đó? (c) Một chương trình theo dõi một sợi dây có $v = \qty{100}{m/s}$ trên 200 ô dài tổng cộng \qty{1.0}{m}. Tìm bước thời gian lớn nhất để quy tắc ổn định.
:::

::: exercise exr:weq-hammer-energy {level=3 kind=derivation}
Một sợi dây có động năng $\tfrac12\mu\,(\partial y/\partial t)^2$ trên một đơn vị chiều dài, và thế năng $\tfrac12 F_\mathrm{T}\,(\partial y/\partial x)^2$ trên một đơn vị chiều dài, là công thực hiện để kéo giãn nó (Chương 7 dẫn ra điều này). (a) Tìm năng lượng mà búa của @fig:weq-hit truyền cho sợi dây. (b) Tìm động năng và thế năng của sợi dây tại một thời điểm muộn, từ hình dạng và các vận tốc của @chk:weq-dalembert. (c) So sánh (a) và (b).
:::

::: exercise exr:weq-spring-mass {level=3 kind=derivation}
Một lò xo khối lượng $M$, chiều dài $L$ và độ cứng $k_\mathrm{s}$ treo vào một giá cố định tại $x = 0$ và mang một vật khối lượng $m$ tại $x = L$. Gọi $s(x, t)$ là độ dịch chuyển của mỗi vòng khỏi vị trí cân bằng của nó, để trọng lực không còn xuất hiện, như trong Chương 1. (a) Hãy chỉ ra rằng $s = B\sin(kx)\cos(\omega t)$ với $\omega = vk$ là nghiệm của phương trình sóng của lò xo và bằng không tại giá. (b) Tại $x = L$ lò xo kéo vật với lực $-k_\mathrm{s}L\,\partial s/\partial x$ theo trục $x$. Dùng định luật hai Newton cho vật để chỉ ra rằng $\beta = kL$ thoả mãn $\beta\tan\beta = M/m$, với $\omega^2 = \beta^2 k_\mathrm{s}/M$. (c) Với một lò xo nhẹ, $\beta$ nhỏ. Dùng $\tan\beta \approx \beta + \beta^3/3$ để được $\omega^2 \approx k_\mathrm{s}/(m + M/3)$, kết quả của @eq:sho-spring-mass. (d) Với $M = m$, giải $\beta\tan\beta = 1$ bằng cách thử, và tìm khối lượng hiệu dụng của lò xo.
:::
