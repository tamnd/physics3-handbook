---
title: Lời giải
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/solutions.md
source_hash: "8c2bfb64"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:oom-ready
1. $4 \times 5 = 20$ và $10^{3} \times 10^{-7} = 10^{-4}$, nên tích là $20 \times 10^{-4} = 2 \times 10^{-3}$.
2. $\log_{10} 1000 = 3$ và $\log_{10} 0.01 = -2$.
3. $\log_{10} 20 = \log_{10} 2 + 1 = 1.301$ và $\log_{10} 5 = 1 - \log_{10} 2 = 0.699$.
:::

::: answer chk:oom-powers-of-ten
1. $10^{4}$, vì 2,9 nhỏ hơn 3,16; $10^{5}$, vì 3,3 lớn hơn 3,16; và $0.007 = 7 \times 10^{-3}$ có bậc $10^{-2}$.
2. $4.50 \times 10^{-7}$ m, $1.3 \times 10^{10}$ W và $2.5 \times 10^{-12}$ s.
3. $40 \times 10^{4} = 4 \times 10^{5}$, và $\sqrt{9 \times 10^{-7}} = \sqrt{90 \times 10^{-8}} = 9.49 \times 10^{-4}$.
:::

::: answer chk:oom-log-scales
1. Cường độ gấp đôi cộng thêm $10 \log_{10} 2 = 3$ dB, nên hai máy tạo ra 83 dB.
2. $\log_{10} 300 = 2.477$ trên 5 bậc, nên khoảng cách là $2.477/5 \times 10$ cm $= 4.95$ cm.
3. Diện tích là $\pi r^{2}$, một luật lũy thừa với số mũ 2, nên hệ số góc là 2.
:::

::: answer chk:oom-ladders
1. $\log_{10}(4.35 \times 10^{17}/4.6 \times 10^{-25}) = 42.0$, nên cách nhau 42 bậc độ lớn.
2. Thời gian là $1.496 \times 10^{11}/(3.00 \times 10^{8}) = 499$ s, hơn 8 phút một chút. Bậc độ lớn của nó là $10^{3}$ s, vì 4,99 lớn hơn 3,16. Nó nằm giữa một nhịp tim và một ngày.
3. $70/(1.73 \times 10^{-7}) = 4.0 \times 10^{8}$ hạt cát.
:::

::: answer chk:oom-natural-scales
1. $a_0$ tỉ lệ với $1/m_\mathrm{e}$, nên nó nhỏ đi một nửa.
2. Đơn vị là J s nhân m/s chia cho m³/(kg s²). Với J = kg m²/s², đó là kg m² s⁻¹ nhân m s⁻¹ nhân kg s² m⁻³, tức là kg².
3. $1.7 \times 10^{-15}/(1.6 \times 10^{-35})$ vào khoảng $10^{20}$.
:::

## Bài tập

::: answer exr:oom-prefixes
(a) 4,7 µm. (b) 32 GW. (c) 5,97 Rg. (d) 160 zC.
:::

::: solution exr:oom-prefixes
(a) $4.7 \times 10^{-6}$ m với micrô, $10^{-6}$, là 4,7 µm. (b) $3.2 \times 10^{10}$ W là $32 \times 10^{9}$ W, tức là 32 GW với giga. (c) $5.97 \times 10^{24}$ kg là $5.97 \times 10^{27}$ g, và ronna là $10^{27}$, nên khối lượng là 5,97 Rg. (d) $1.6 \times 10^{-19}$ C là $160 \times 10^{-21}$ C, tức là 160 zC với zeptô.
:::

::: answer exr:oom-order-rule
Với quy tắc $\sqrt{10}$: $10^{3}$, $10^{4}$, $10^{-3}$ và $10^{-11}$. Với số mũ: $10^{3}$, $10^{3}$, $10^{-4}$ và $10^{-12}$. Hai quy tắc khác nhau ở ba số cuối, lệch các thừa số 3,5, 9,9 và 7,8.
:::

::: solution exr:oom-order-rule
Với $2.5 \times 10^{3}$, hệ số nhỏ hơn 3,16, nên cả hai quy tắc cho $10^{3}$. Với $3.5 \times 10^{3}$, $9.9 \times 10^{-4}$ và $7.8 \times 10^{-12}$, hệ số lớn hơn 3,16. Vì vậy quy tắc $\sqrt{10}$ tăng lên một lũy thừa của mười, còn quy tắc số mũ thì không. Khi đó quy tắc số mũ lệch đúng bằng hệ số: 3,5, 9,9 và 7,8. Quy tắc $\sqrt{10}$ lệch nhiều nhất là $\sqrt{10} = 3.16$, và ở đây lệch $10/3.5 = 2.9$, $10/9.9 = 1.01$ và $10/7.8 = 1.28$.
:::

::: answer exr:oom-atoms-body
(a) Khoảng $7 \times 10^{27}$ nguyên tử, bậc $10^{28}$. (b) Nhỏ hơn. (c) Khoảng $1.3 \times 10^{9}$ hạt cát.
:::

::: solution exr:oom-atoms-body
(a) Cơ thể chứa $70/0.018 = 3.89 \times 10^{3}$ mol nước, nên nó có $3 \times 3.89 \times 10^{3} \times 6.02 \times 10^{23} = 7.0 \times 10^{27}$ nguyên tử. Hệ số 7,0 lớn hơn 3,16, nên bậc độ lớn là $10^{28}$. (b) Các nguyên tử nặng hơn đặt ít nguyên tử hơn vào cùng một khối lượng, nên số thật nhỏ hơn một chút. Cơ thể phần lớn là nước, nên thay đổi là nhỏ. (c) Một hạt cát có $5.2 \times 10^{18}$ nguyên tử. Vậy cơ thể có số nguyên tử bằng $7.0 \times 10^{27}/(5.2 \times 10^{18}) = 1.3 \times 10^{9}$ hạt cát, khoảng 230 kg cát.
:::

::: answer exr:oom-kepler-loglog
(a) Sao Hỏa: $2.28 \times 10^{8}$ km và 687 ngày. Sao Hải Vương: $4.5 \times 10^{9}$ km và $6.0 \times 10^{4}$ ngày. (b) 1,50. (c) Hai giá trị khớp nhau.
:::

::: solution exr:oom-kepler-loglog
(a) Theo `nasa-planets`, Sao Hỏa có $a = 2.28 \times 10^{8}$ km và chu kì 687 ngày, còn Sao Hải Vương có $a = 4.515 \times 10^{9}$ km và 59 800 ngày. Một số đọc từ đồ thị chính xác đến khoảng 10 %. (b) Hệ số góc là
$$ \frac{\log_{10}(59\,800/687)}{\log_{10}(4.515 \times 10^{9}/2.28 \times 10^{8})} = \frac{1.940}{1.297} = 1.496 . $$
(c) Hệ số góc bằng 3/2 trong phạm vi 0,3 %. Cả tám hành tinh nằm trên một đường thẳng, nên chu kì tỉ lệ với $a^{3/2}$. Chương 4 tìm số mũ này từ đơn vị của $G M$.
:::

::: answer exr:oom-decibel
(a) 80 dB. (b) Một thừa số 31,6. (c) $10^{3}$ W/m².
:::

::: solution exr:oom-decibel
(a) Mười máy có cường độ âm gấp mười lần, điều đó cộng thêm $10 \log_{10} 10 = 10$ dB. (b) Chênh lệch 15 dB là một thừa số $10^{15/10} = 10^{1.5} = 31.6$ về cường độ âm. (c) Theo @eq:oom-decibel, $I = I_0 \times 10^{L/10} = 10^{-12} \times 10^{15} = 10^{3}$ W/m².
:::

::: answer exr:oom-loglog-slopes
(a) A: 2, B: $-1/2$, C: 3. (b) $y = 2 x^{2}$, $y = 100 x^{-1/2}$ và $y = 0.1 x^{3}$. (c) C.
:::

::: solution exr:oom-loglog-slopes
(a) Đọc hai điểm của mỗi đường và chia độ thay đổi của $\log_{10} y$ cho độ thay đổi của $\log_{10} x$. Đường A đi từ 2 tại $x = 1$ đến $2 \times 10^{4}$ tại $x = 100$: 4 bậc trên 2, hệ số góc 2. Đường B đi từ 100 xuống 10: $-1$ bậc trên 2, hệ số góc $-1/2$. Đường C đi từ 0,1 đến $10^{5}$: 6 bậc trên 2, hệ số góc 3. (b) Tại $x = 1$, lũy thừa $x^{p}$ bằng 1, nên ở đó $y = A$. (c) Thể tích của một hình lập phương tỉ lệ với lập phương của cạnh, nên đó là đường C, với hệ số góc 3.
:::

::: answer exr:oom-slide-rule
(a) 7,0. (b) Các độ dài cộng lại, và logarit của một tích là tổng các logarit. (c) Đặt số 4 của C trên số 8 của D, và đọc 2 trên D bên dưới số 1 của C. (d) $2 \times 3.5 = 7$, và các lũy thừa của mười cho $7 \times 10^{3}$.
:::

::: solution exr:oom-slide-rule
(a) Thang D chỉ $2 \times 3.5 = 7.0$. (b) Khoảng cách từ một số $x$ đến số 1 của mỗi thang tỉ lệ với $\log_{10} x$. Đặt số 1 của C tại số 2 của D cộng thêm độ dài $\log_{10} 2$. Bên dưới số 3,5 của C, tổng độ dài là $\log_{10} 2 + \log_{10} 3.5 = \log_{10} 7$, nên D chỉ 7. (c) Phép chia trừ các độ dài. Khoảng cách từ số 4 của C lùi về số 1 của C là $\log_{10} 4$, nên số 1 của C đứng trên $\log_{10} 8 - \log_{10} 4 = \log_{10} 2$ của D. (d) Viết $20 \times 350 = (2 \times 10^{1}) \times (3.5 \times 10^{2})$. Thước cho hệ số 7, và các số mũ cộng lại thành 3, nên tích là 7000.
:::

::: answer exr:oom-light-times
(a) 1,28 s. (b) 499 s. (c) $1.5 \times 10^{4}$ s, khoảng 4,2 giờ. (d) $1.1 \times 10^{5}$ năm.
:::

::: solution exr:oom-light-times
Mỗi thời gian bằng khoảng cách chia cho $c = \qty{3.00e8}{m/s}$. (a) $3.84 \times 10^{8}/(3.00 \times 10^{8}) = 1.28$ s, nấc của một nhịp tim trên thang. (b) 499 s, giữa một nhịp tim và một ngày. (c) $1.50 \times 10^{4}$ s, một phần của một ngày. (d) $3.3 \times 10^{12}$ s, tức là $3.3 \times 10^{12}/(3.16 \times 10^{7}) = 1.1 \times 10^{5}$ năm, nhiều hơn một nghìn đời người.
:::

::: answer exr:oom-planck-energy
(a) $2.18 \times 10^{-6}$ J. (b) Khoảng 15 bậc độ lớn. (c) Chu vi khoảng $2.4 \times 10^{19}$ m, tức 2600 năm ánh sáng.
:::

::: solution exr:oom-planck-energy
(a) $13.6 \times 10^{12} \times 1.602 \times 10^{-19} = 2.18 \times 10^{-6}$ J. (b) Tỉ số là $1.956 \times 10^{9}/(2.18 \times 10^{-6}) = 9.0 \times 10^{14}$, và $\log_{10}$ của nó là 14,95, nên vào khoảng 15 bậc độ lớn. (c) Một vòng lớn hơn $9.0 \times 10^{14}$ lần có chu vi $27\ \mathrm{km} \times 9.0 \times 10^{14} = 2.4 \times 10^{19}$ m. Ánh sáng cần 2600 năm để đi hết một vòng. Không máy va chạm nào sẽ đạt tới năng lượng Planck, và đó là lí do cỡ Planck chưa có lí thuyết nào được kiểm chứng.
:::

::: answer exr:oom-gravity-electric
(a) $4.4 \times 10^{-40}$. (b) Khoảng 39 bậc độ lớn. (c) Vật chất ở dạng khối không có điện tích tổng, và hấp dẫn luôn cộng dồn.
:::

::: solution exr:oom-gravity-electric
(a) Tỉ số là
$$ \frac{F_\mathrm{g}}{F_\mathrm{e}} = \frac{4\pi\varepsilon_0 G m_\mathrm{e} m_\mathrm{p}}{e^{2}} = 4.41 \times 10^{-40} . $$
Cả hai lực đều tỉ lệ với $1/r^{2}$, nên $r$ bị triệt tiêu. (b) $\log_{10}(4.41 \times 10^{-40}) = -39.4$, nên lực điện mạnh hơn khoảng 39 bậc độ lớn. (c) Một hành tinh có số điện tích dương và âm gần bằng nhau, nên các lực điện của các phần của nó triệt tiêu nhau. Hấp dẫn chỉ có một dấu: mỗi kilôgam hút mọi kilôgam khác. Với một vật lớn, tổng các khối lượng thắng.
:::

::: answer exr:oom-leaf-spots
(a) Mỗi khe là một lỗ kim, và đốm sáng là một ảnh của Mặt Trời. (b) 6,45 m. (c) Mặt Trời ở độ cao $60.4^{\circ}$, và khe ở độ cao 5,61 m so với mặt đất.
:::

::: solution exr:oom-leaf-spots
(a) Một khe nhỏ so với khoảng cách từ nó đến mặt đất hoạt động như một lỗ kim. Đốm sáng là ảnh của Mặt Trời tròn, không phải của khe. Mặt đất nằm nghiêng so với các tia, nên ảnh tròn bị kéo dài theo một hướng thành một elip. (b) Trục ngắn không bị kéo dài, nên theo @eq:oom-pinhole, khoảng cách dọc theo tia là $0.060/0.00930 = 6.45$ m. (c) Sin của độ cao Mặt Trời là $6.0/6.9 = 0.870$, nên độ cao là $60.4^{\circ}$. Khe ở độ cao $6.45 \times 0.870 = 5.61$ m so với mặt đất.
:::

::: answer exr:oom-sort-program
Các độ dài của @sec:oom-ladders rơi vào tám nhóm. Bốn nhóm nhỏ là $10^{-15}$ m (proton), $10^{-10}$ m (nguyên tử), $10^{-5}$ m (tế bào) và $10^{0}$ m (người). Bốn nhóm lớn là $10^{7}$ m (Trái Đất), $10^{11}$ m (khoảng cách đến Mặt Trời), $10^{21}$ m (Dải Ngân Hà) và $10^{27}$ m (vũ trụ).
:::

::: hint exr:oom-sort-program
Tách mỗi mục tại dấu cách. Giữ một bảng các tiền tố và lũy thừa của mười của chúng. Chỉ coi chữ cái đầu của đơn vị là một tiền tố khi phần còn lại là một đơn vị đã biết: `m` là mét, nhưng `mm` là milimét. Tìm bậc bằng `round(math.log10(x))`, hàm này đặt ranh giới ở $\sqrt{10}$.
:::

::: solution exr:oom-sort-program
Trong Python, một từ điển ánh xạ mỗi kí hiệu tiền tố tới lũy thừa của mười của nó, và một tập hợp chứa các đơn vị cơ bản. Với mỗi mục, giá trị là con số nhân với $10^{k}$ của tiền tố. Bậc độ lớn là số nguyên gần $\log_{10}$ của giá trị nhất, và `round` cho ra số đó. Sắp xếp các mục theo giá trị, và in một tiêu đề ở mỗi bậc mới. Trái Đất, $1.3 \times 10^{7}$ m, rơi vào nhóm $10^{7}$, vì 1,3 nhỏ hơn 3,16. Khoảng cách đến Mặt Trời, $1.5 \times 10^{11}$ m, rơi vào nhóm $10^{11}$.
:::
