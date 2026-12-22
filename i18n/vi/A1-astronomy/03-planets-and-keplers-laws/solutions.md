---
title: Lời giải
source: content/A1-astronomy/03-planets-and-keplers-laws/solutions.md
source_hash: "700767e4"
translator: agent:m1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kep-ready
1. Góc đó là $\qty{90}{°}$: đường thẳng tiếp xúc với đường tròn thì vuông góc với bán kính tại tiếp điểm. Bán kính, đường thẳng đó và đường nối tới tâm tạo thành một tam giác vuông có cạnh huyền $\qty{5.0}{cm}$, nên đường thẳng đó dài $\sqrt{5{,}0^2 - 3{,}0^2}\ \mathrm{cm} = \qty{4.0}{cm}$.
2. $\cos\theta = 0{,}50$ cho $\theta = \qty{60}{°}$, và $\sin\theta = 0{,}72$ cho $\theta = \qty{46}{°}$.
3. Hoàng đạo là đường đi của Mặt Trời giữa các sao trong một năm, tức mặt phẳng quỹ đạo của Trái Đất nhìn trên bầu trời. Mặt Trời đi dọc theo nó khoảng $\qty{1}{°}$ mỗi ngày, $\qty{360}{°}$ trong 365 ngày.
4. $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/T_\mathrm{yr}$. Mặt Trời đi về phía đông giữa các sao trong khi Mặt Trăng đi một vòng, nên Mặt Trăng cần thêm khoảng hai ngày để đuổi kịp nó.
5. $T^2 = a^3$ theo năm và đơn vị thiên văn, nên $T = 4^{3/2} = 8$ năm.
6. Một đường thẳng có hệ số góc $3/2$, vì $\log y = \tfrac{3}{2}\log x$.
:::

::: answer chk:kep-wanderers
1. Một hành tinh ngoài ở hoặc gần vị trí xung đối: Trái Đất nằm giữa nó và Mặt Trời. Một hành tinh trong không bao giờ ở xa Mặt Trời, nên không bao giờ ở cao lúc nửa đêm.
2. Nó ở phía đông Mặt Trời, nên lúc Mặt Trời lặn nó đứng cao ở phía tây, và nó lặn sau Mặt Trời, muộn hơn đến khoảng ba giờ.
3. Theo @eq:kep-synodic-outer, $1/T_\mathrm{syn} = 1/\qty{365.256}{d} - 1/(11{,}86 \times \qty{365.256}{d})$, nên $T_\mathrm{syn} = \qty{399}{d}$.
4. Ngược chiều kim đồng hồ, như mọi khi. Chỉ đường ngắm từ Trái Đất, đi nhanh hơn, là quay ngược lại.
:::

::: answer chk:kep-copernicus-scale
1. Theo @eq:kep-inner-radius, $a = \qty{1}{au} \times \sin\qty{30}{°} = \qty{0.50}{au}$.
2. Sao Hỏa là một hành tinh ngoài. Quỹ đạo của nó bao quanh Trái Đất, nên không đường ngắm nào từ Trái Đất tiếp xúc với nó, và ly giác của Sao Hỏa nhận mọi giá trị đến $\qty{180}{°}$.
3. $\theta = \qty{360}{°} \times 90/400 = \qty{81}{°}$, và $a = \qty{1}{au}/\cos\qty{81}{°} = \qty{6.4}{au}$.
4. Mỗi giá trị cho khoảng cách của Sao Thủy đến Mặt Trời vào ngày đó, bằng $\sin\qty{18}{°} = 0{,}31$ và $\sin\qty{27}{°} = 0{,}45$ lần khoảng cách của Trái Đất. Hai giá trị khác nhau, nên khoảng cách của Sao Thủy đến Mặt Trời thay đổi: quỹ đạo của nó không phải là một đường tròn quanh Mặt Trời.
:::

::: answer chk:kep-kepler-laws
1. Định luật thứ hai. Trái Đất gần Mặt Trời nhất vào đầu tháng 1, nên khi đó nó chuyển động nhanh nhất trên quỹ đạo, và đường nối Trái Đất với Mặt Trời quay nhanh nhất giữa các ngôi sao.
2. Theo @eq:kep-third-years, $a = 8^{2/3}\ \mathrm{au} = \qty{4}{au}$.
3. Khoảng cách nhỏ nhất là $a(1 - e) = \qty{1.5}{au}$, ở điểm cận nhật, và lớn nhất là $a(1 + e) = \qty{4.5}{au}$, ở điểm viễn nhật.
4. Cơ sở dữ liệu tính chu kì của mỗi thiên thể nhỏ từ bán trục lớn của nó bằng chính định luật thứ ba, nên các điểm nằm trên đường thẳng do cách dựng. Chúng kiểm tra các đơn vị. Chu kì của các hành tinh được đo thời gian, nên các điểm của chúng kiểm tra định luật.
:::

::: answer chk:kep-au
1. Sao Kim ở gần hơn Mặt Trời, nên độ dịch của nó giữa hai người quan sát lớn hơn, và nó được đo trên nền đĩa Mặt Trời, mà cả hai người quan sát đều thấy. Việc đo thời gian của lần đi qua biến độ dịch thành các phút, và tỉ số $a/a_\oplus$ của Kepler biến độ dịch thành thị sai Mặt Trời.
2. $B/a_\oplus = \qty{8000}{km}/\qty{1.496e8}{km} = 5{,}35 \times 10^{-5}$ radian, tức $\qty{11.04}{″}$. Theo @eq:kep-transit-shift, $\delta = 2{,}61 \times \qty{11.04}{″} = \qty{28.8}{″}$.
3. Xung đi tới đó rồi quay về, nên khoảng cách là quãng đường ánh sáng đi trong 5,00 phút, $\qty{300}{s}$. Ánh sáng đi hết $\qty{1}{au}$ trong $\qty{499.0}{s}$, nên Sao Kim cách $300/499{,}0 = \qty{0.601}{au}$.
4. Không. Từ năm 2012 đơn vị thiên văn đúng bằng $\qty{149597870700}{m}$ theo định nghĩa. Điều được đo, mỗi năm một chính xác hơn, là khoảng cách đến từng hành tinh tính bằng mét.
:::

::: answer chk:kep-weighing
1. Theo @eq:kep-mass-ratio tính bằng đơn vị thiên văn và năm, $M/M_\odot = 0{,}02^3/0{,}05^2 = 3{,}2 \times 10^{-3}$.
2. Quỹ đạo của Trái Đất cho tổng $M_\odot + M_\oplus$, và Trái Đất chỉ bằng 3 phần triệu của tổng, nhỏ hơn nhiều so với các sai số. Để cân Trái Đất bạn cần một vật đi quanh Trái Đất, như Mặt Trăng hoặc một vệ tinh nhân tạo.
3. Với Trái Đất, tỉ số $a/a_\mathrm{p}$ là khoảng cách đến Mặt Trăng tính bằng đơn vị thiên văn, $60{,}3\,\pi_\odot$, nên khối lượng Trái Đất tỉ lệ với $\pi_\odot^3$, và $1{,}19^3 = 1{,}7$. Với Sao Mộc, tỉ số là một góc nhìn từ Trái Đất, được hiệu chỉnh bằng các khoảng cách tính theo đơn vị thiên văn: không có độ dài nào tính bằng mét tham gia, và thị sai cũng vậy.
4. Một quỹ đạo đo bằng mét và giây cho tích $GM_\odot$, và việc theo dõi các tàu vũ trụ đo được tích đó đến khoảng một phần $10^{10}$. Riêng khối lượng thì cần $G$, đến từ phòng thí nghiệm với sai số 2 phần $10^5$.
:::

::: answer chk:kep-solar-system
1. Hành tinh đá. Theo @eq:kep-density khối lượng riêng tỉ lệ với $M/R^3$, nên nó bằng $8/2^3 = 1$ lần khối lượng riêng của Trái Đất, $\qty{5500}{kg/m^3}$. Một hành tinh khổng lồ sẽ có khối lượng riêng nhỏ hơn bốn lần.
2. Theo @eq:kep-resonance, $a = \qty{5.203}{au} \times (1/4)^{2/3} = \qty{2.06}{au}$, ở mép trong của vành đai.
3. Các khe nằm trong bán trục lớn. Một tiểu hành tinh trên một quỹ đạo có tâm sai lớn đi ra đi vào qua các khoảng cách của các khe, nên vào bất kì lúc nào cũng có tiểu hành tinh ở mọi khoảng cách tới Mặt Trời.
4. Điều kiện (a) và (b): nó đi quanh Mặt Trời và gần như tròn. Nó chưa dọn sạch vành đai, nên nó là một hành tinh lùn.
:::

## Bài tập

::: answer exr:kep-venus-period
(a) $\qty{224.7}{d}$. (b) Sao Kim 2,60 vòng, Trái Đất 1,60 vòng. (c) Sao Kim lặp lại các vị trí của nó trên bầu trời cứ tám năm một lần, sớm 2,5 ngày.
:::

::: solution exr:kep-venus-period
(a) $1/T_\mathrm{sid} = 1/\qty{583.9}{d} + 1/\qty{365.256}{d}$, nên $T_\mathrm{sid} = \qty{224.7}{d}$. (b) Sao Kim đi $583{,}9/224{,}7 = 2{,}60$ vòng, Trái Đất $583{,}9/365{,}256 = 1{,}60$ vòng: Sao Kim vượt lên đúng một vòng. (c) Năm chu kì giao hội là $\qty{2919.5}{d}$, và tám năm là $\qty{2922.0}{d}$. Sau tám năm, vào cùng ngày đó, Sao Kim trở lại gần như cùng vị trí so với Mặt Trời và các sao, chỉ sớm 2,5 ngày. Chuỗi các lần xuất hiện buổi tối và buổi sáng của nó lặp lại cứ tám năm một lần, như người Maya và người Babylon đã biết.
:::

::: answer exr:kep-ceres
(a) $\qty{467}{d}$. (b) $\qty{100}{°}$. (c) Xa hơn khoảng ba chòm sao về phía đông.
:::

::: solution exr:kep-ceres
(a) $1/T_\mathrm{syn} = 1/\qty{1}{yr} - 1/\qty{4.60}{yr}$ cho $T_\mathrm{syn} = \qty{1.278}{yr} = \qty{467}{d}$. (b) Ceres đi được $\qty{360}{°} \times 1{,}278/4{,}60 = \qty{100}{°}$. (c) Vị trí xung đối dịch $\qty{100}{°}$ về phía đông dọc theo hoàng đạo, xa hơn khoảng ba chòm sao hoàng đạo.
:::

::: answer exr:kep-jupiter-gaps
(a) $\qty{4310}{d}$ và $\qty{4333}{d}$. (b) 118 với Sao Mộc và 0,78 với Sao Hỏa. (c) Đo thời gian nó trở lại cùng một ngôi sao trong 12 hoặc 83 năm.
:::

::: solution exr:kep-jupiter-gaps
(a) $1/T_\mathrm{sid} = 1/\qty{365.256}{d} - 1/\qty{399.08}{d}$ cho $\qty{4310}{d}$, và 398,88 ngày cho $\qty{4333}{d}$, tức 11,86 năm. (b) Lấy vi phân $1/T_\mathrm{sid} = 1/T_\mathrm{yr} - 1/T_\mathrm{syn}$: $\delta T_\mathrm{sid}/T_\mathrm{sid}^2 = \delta T_\mathrm{syn}/T_\mathrm{syn}^2$. Hệ số $(T_\mathrm{sid}/T_\mathrm{syn})^2$ bằng $(4333/398{,}9)^2 = 118$ với Sao Mộc và $(687/780)^2 = 0{,}78$ với Sao Hỏa. Một độ dịch 0,2 ngày của khoảng cách trung bình làm chu kì của Sao Mộc lệch 23 ngày. (c) Theo dõi Sao Mộc so với các sao trong 12 năm, hoặc tốt hơn trong 83 năm, gần như đúng bằng bảy vòng quỹ đạo của Sao Mộc. Thời gian để nó trở lại cùng ngôi sao, ở cùng phía của Mặt Trời, cho trực tiếp chu kì thiên văn.
:::

::: answer exr:kep-retrograde-rate
(a) $\qty{5.7}{km/s}$, đi lùi. (b) $\qty{0.36}{°}$ mỗi ngày, về phía tây. (c) Các tốc độ thực chênh nhau nhiều hơn. (d) $\qty{0.13}{°}$ mỗi ngày.
:::

::: solution exr:kep-retrograde-rate
(a) Sao Hỏa đi chậm hơn Trái Đất $\qty{29.8}{km/s} - \qty{24.1}{km/s} = \qty{5.7}{km/s}$, nên so với Trái Đất nó đi lùi, ngược chiều chuyển động của cả hai. (b) Khoảng cách là $\qty{0.524}{au} = \qty{7.84e7}{km}$. Góc mỗi giây là $\qty{5.7}{km/s}/\qty{7.84e7}{km} = \qty{7.3e-8}{rad/s}$, tức $\qty{0.36}{°}$ mỗi ngày, về phía tây. (c) Vào tháng 1 năm 2025, Trái Đất ở gần điểm cận nhật và đi với tốc độ $\qty{30.3}{km/s}$, còn Sao Hỏa, ba tháng trước điểm viễn nhật và cách Mặt Trời $\qty{1.63}{au}$, đi với $\qty{22.6}{km/s}$. Hiệu, $\qty{7.7}{km/s}$, lớn hơn ở (a) một phần ba, và nó lấn át khoảng cách lớn hơn. (d) Khoảng cách là $\qty{4.20}{au} = \qty{6.28e8}{km}$, và $(\qty{29.8}{km/s} - \qty{13.1}{km/s})/\qty{6.28e8}{km} = \qty{2.66e-8}{rad/s}$, tức $\qty{0.13}{°}$ mỗi ngày. Horizons cho $\qty{0.14}{°}$ mỗi ngày ở lần xung đối ngày 8 tháng 12 năm 2024.
:::

::: answer exr:kep-mercury-ellipse
(a) $\qty{0.307}{au}$ và $\qty{0.467}{au}$. (b) $a = \qty{0.387}{au}$, $e = 0{,}207$. (c) Các quỹ đạo không phải là đường tròn.
:::

::: solution exr:kep-mercury-ellipse
(a) $\sin\qty{17.86}{°} = 0{,}307$ và $\sin\qty{27.83}{°} = 0{,}467$: từ $\qty{0.307}{au}$ đến $\qty{0.467}{au}$. (b) $a$ bằng nửa tổng, $\qty{0.387}{au}$, và $e = (0{,}467 - 0{,}307)/(0{,}467 + 0{,}307) = 0{,}207$. Cả hai khớp với các giá trị ngày nay. (c) Phép suy luận coi cả hai quỹ đạo là đường tròn. Trên một elip, đường ngắm tiếp xúc với quỹ đạo nói chung không vuông góc với đường nối tới Mặt Trời. Quỹ đạo của Sao Thủy vẫn gần như là một đường tròn ở gần mỗi điểm, nên sai số nhỏ; quỹ đạo của Trái Đất làm khoảng cách của Trái Đất thay đổi đến 1,7 phần trăm, thêm vào một chút phân tán.
:::

::: answer exr:kep-saturn-quadrature
(a) $\qty{9.75}{au}$ và $\qty{10.49}{au}$. (b) Cao hơn 2 và 10 phần trăm. (c) 17 phần trăm, khoảng $\qty{1.6}{au}$, với một ngày. (d) Với Sao Hỏa $\tan\theta$ nhỏ.
:::

::: solution exr:kep-saturn-quadrature
(a) Phía đông: $\theta = \qty{360}{°} \times 88{,}34/378{,}09 = \qty{84.113}{°}$, $a = \qty{1}{au}/\cos\qty{84.113}{°} = \qty{9.75}{au}$. Phía tây: $\theta = \qty{84.532}{°}$, $a = \qty{10.49}{au}$. (b) Giá trị thứ nhất cao hơn 2 phần trăm và giá trị thứ hai cao hơn 10 phần trăm, dù hai khoảng thời gian chênh nhau chưa đến nửa ngày. (c) $a = a_\oplus/\cos\theta$ cho $\delta a/a = \tan\theta\,\delta\theta$, với $\delta\theta = \qty{360}{°} \times \delta t/T_\mathrm{syn}$. Một ngày cho $\delta\theta = \qty{0.952}{°} = \qty{0.0166}{rad}$, và $\tan\qty{84.3}{°} = 10{,}0$: sai số là 17 phần trăm, khoảng $\qty{1.6}{au}$. (d) Với Sao Hỏa $\theta = \qty{49}{°}$, $\tan\theta = 1{,}15$, và sai số một ngày chỉ làm $a$ lệch 0,9 phần trăm. Các vị trí vuông góc của nó cũng ở xa Mặt Trời trên bầu trời và dễ xác định thời điểm.
:::

::: answer exr:kep-earth-from-mars
(a) Một hành tinh trong. (b) $\qty{41.0}{°}$. (c) 780 ngày. (d) Ở vị trí xung đối.
:::

::: solution exr:kep-earth-from-mars
(a) Một hành tinh trong: quỹ đạo của nó nằm bên trong quỹ đạo của Sao Hỏa. (b) $\sin\varepsilon_\mathrm{max} = \qty{1}{au}/\qty{1.524}{au} = 0{,}656$, nên $\varepsilon_\mathrm{max} = \qty{41.0}{°}$. (c) 780 ngày, bằng chu kì giao hội của Sao Hỏa nhìn từ Trái Đất: đó là thời gian để cùng ba thiên thể đó trở lại thẳng hàng. (d) Trái Đất nằm giữa Sao Hỏa và Mặt Trời, nên Sao Hỏa, nhìn từ Trái Đất, ở vị trí xung đối.
:::

::: answer exr:kep-seasons
(a) Dải nằm giữa đường thẳng đó và trục nhỏ có diện tích $2b \times ae$, đến bậc một theo $e$. (b) $4eT/\pi$. (c) 7,8 ngày, so với 7,6 ngày năm 2025.
:::

::: solution exr:kep-seasons
(a) Trục nhỏ cắt elip thành hai nửa, mỗi nửa có diện tích $\pi ab/2$. Đường thẳng qua tiêu điểm song song với trục nhỏ, cách nó một khoảng $ae$. Giữa hai đường là một dải rộng $ae$; khi $e$ nhỏ, chiều cao của dải gần bằng cả $2b$, nên diện tích của nó là $2abe$ đến bậc một theo $e$. Dải này chuyển từ nửa xa sang nửa gần, nên hai phần là $\pi ab/2 - 2abe$ và $\pi ab/2 + 2abe$. Chúng chênh nhau $4abe$. (b) Theo định luật thứ hai, thời gian quét một diện tích bằng diện tích đó chia cho $\pi ab$, nhân với $T$. Hai khoảng thời gian là $T(1/2 \mp 2e/\pi)$, và chúng chênh nhau $4eT/\pi$. (c) $4 \times 0{,}0167 \times \qty{365.26}{d}/\pi = \qty{7.8}{d}$. Giá trị đo được 7,6 ngày nhỏ hơn một chút, vì đường nối hai điểm phân lệch $\qty{13}{°}$ so với đường vuông góc với trục lớn. Nửa dài hơn là nửa chứa điểm viễn nhật, mùa hè ở bắc bán cầu.
:::

::: answer exr:kep-sedna
(a) 12 700 năm. (b) $e = 0{,}860$, $Q = \qty{1012}{au}$. (c) 13,3. (d) 5,8 ngày.
:::

::: solution exr:kep-sedna
(a) Theo @eq:kep-third-years, $T = 544^{3/2}\ \mathrm{yr} = 12\,700\ \mathrm{yr}$. (b) $q = a(1 - e)$ cho $e = 1 - 76{,}2/544 = 0{,}860$. Khi đó $Q = a(1 + e) = 2a - q = \qty{1012}{au}$. (c) Ở mỗi đầu của trục lớn, diện tích quét trong một khoảng thời gian ngắn $\mathrm{d}t$ là $\tfrac12 rv\,\mathrm{d}t$, và định luật thứ hai làm nó bằng nhau ở cả hai đầu. Vậy $v_q/v_Q = Q/q = 1012/76{,}2 = 13{,}3$. (d) Ánh sáng cần $\qty{499.0}{s}$ cho mỗi đơn vị thiên văn, nên $1012 \times \qty{499.0}{s} = \qty{5.05e5}{s}$, tức 5,8 ngày.
:::

::: answer exr:kep-mars-parallax
(a) $\qty{5.78e7}{km}$. (b) $\qty{1.52e8}{km}$ và $\qty{8.65}{″}$. (c) 8 phần trăm.
:::

::: solution exr:kep-mars-parallax
(a) Độ dịch tính bằng radian là $25/206\,265 = 1{,}212 \times 10^{-4}$, và khoảng cách là $\qty{7000}{km}/(1{,}212 \times 10^{-4}) = \qty{5.78e7}{km}$. (b) Đó là 0,38 au, nên $\qty{1}{au} = \qty{5.78e7}{km}/0{,}38 = \qty{1.52e8}{km}$. Thị sai Mặt Trời là $\qty{6378}{km}/\qty{1.52e8}{km} = 4{,}196 \times 10^{-5}$ radian, tức $\qty{8.65}{″}$. (c) Khoảng cách tỉ lệ nghịch với độ dịch, nên một sai số 2 phần 25 là một sai số 8 phần trăm: bất kì giá trị nào từ 141 đến 165 triệu km. Giá trị $\qty{9.5}{″}$ của Cassini và Richer cao hơn giá trị thật 8 phần trăm, một sai số cỡ đó.
:::

::: answer exr:kep-radar-power
(a) Khoảng 1700 lần. (b) Tiếng vọng mạnh nhất ở đó, và ở lần giao hội trên Sao Kim còn ở sau Mặt Trời. (c) $\qty{499.005}{s}$.
:::

::: solution exr:kep-radar-power
(a) $(1{,}73/0{,}27)^4 = 6{,}41^4 = 1700$. (b) Tiếng vọng năm 1961 chỉ vừa vượt lên trên nhiễu ở khoảng cách nhỏ nhất. Gần lần giao hội trên nó còn yếu hơn 1700 lần nữa, và chùm sóng phải đi sát Mặt Trời, một nguồn nhiễu vô tuyến mạnh. (c) $\qty{149597870700}{m}/\qty{299792458}{m/s} = \qty{499.005}{s}$, một số không có sai số, vì cả hai số đều cố định theo định nghĩa.
:::

::: answer exr:kep-mars-mass
(a) $\qty{6.43e23}{kg}$. (b) $3{,}23 \times 10^{-7}$, một phần 3,1 triệu. (c) 0,108 khối lượng Trái Đất.
:::

::: solution exr:kep-mars-mass
(a) $T = 0{,}3187 \times \qty{86400}{s} = \qty{2.754e4}{s}$. Theo @eq:kep-mass,
$$ M = \frac{4\pi^2 \times (\qty{9.375e6}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.754e4}{s})^2} = \qty{6.43e23}{kg} . $$
Khối lượng của Phobos không đáng kể. (b) $a = 9375/(1{,}496 \times 10^8) = \qty{6.267e-5}{au}$ và $T = 0{,}3187/365{,}256 = \qty{8.725e-4}{yr}$. Khi đó $M/M_\odot = (6{,}267 \times 10^{-5})^3/(8{,}725 \times 10^{-4})^2 = 3{,}23 \times 10^{-7}$. (c) $6{,}43 \times 10^{23}/5{,}972 \times 10^{24} = 0{,}108$. Sao Hỏa có khối lượng khoảng một phần mười khối lượng Trái Đất.
:::

::: answer exr:kep-newton-earth
(a) $3{,}03 \times 10^{-6}$, khoảng $1/330\,000$. (b) $5{,}16 \times 10^{-6}$, khoảng $1/194\,000$. (c) 1,70. (d) Không: nó giải thích phần lớn sai số, nhưng không phải toàn bộ.
:::

::: solution exr:kep-newton-earth
(a) Tỉ số giữa bán kính quỹ đạo của Mặt Trăng và đơn vị thiên văn là $60{,}27\,\pi_\odot = 60{,}27 \times 8{,}794/206\,265 = 0{,}002\,570$. Chu kì là $27{,}32/365{,}26 = \qty{0.07480}{yr}$. Khi đó $M/M_\odot = 0{,}002\,570^3/0{,}074\,80^2 = 3{,}03 \times 10^{-6}$. (b) Với $\qty{10.5}{″}$ tỉ số là $0{,}003\,068$, và $M/M_\odot = 0{,}003\,068^3/0{,}074\,80^2 = 5{,}16 \times 10^{-6}$. (c) $5{,}16/3{,}03 = 1{,}70$, và $(10{,}5/8{,}794)^3 = 1{,}70$. Chỉ có bán kính phụ thuộc vào thị sai, và nó vào phép tính dưới dạng lập phương. (d) Thị sai làm Trái Đất nặng gấp 1,7 lần giá trị thật, còn giá trị $1/169\,282$ của Newton bằng 1,97 lần giá trị thật. Phần còn lại của sai số đến từ các số liệu khác của ông, và riêng thị sai cho $1/194\,000$, không phải giá trị của ông.
:::

::: answer exr:kep-saturn-density
(a) $\qty{687}{kg/m^3}$. (b) Bằng 0,69 khối lượng riêng của nước: Sao Thổ có thể nổi. (c) Gấp 95 lần về khối lượng và 764 lần về thể tích.
:::

::: solution exr:kep-saturn-density
(a) Thể tích là $\tfrac43\pi(\qty{5.8232e7}{m})^3 = \qty{8.271e23}{m^3}$, nên $\rho = \qty{5.683e26}{kg}/\qty{8.271e23}{m^3} = \qty{687}{kg/m^3}$. (b) $687/1000 = 0{,}69$. Trong một đại dương đủ lớn Sao Thổ sẽ nổi, dù chính lực hấp dẫn của nó sẽ xé nó ra trước. (c) $5{,}683 \times 10^{26}/5{,}972 \times 10^{24} = 95{,}2$, và $(58\,232/6371)^3 = 9{,}140^3 = 764$. Sao Thổ chứa được 764 Trái Đất nhưng chỉ nặng bằng 95, nên khối lượng riêng của nó nhỏ hơn tám lần.
:::

::: answer exr:kep-resonances
(a) $\qty{2.065}{au}$, $\qty{2.501}{au}$, $\qty{2.825}{au}$, $\qty{2.958}{au}$, $\qty{3.278}{au}$ và $\qty{3.971}{au}$. (b) Các tỉ số 4:1 và 2:1, ở khoảng $\qty{2.06}{au}$ và $\qty{3.28}{au}$. (c) $\qty{5.93}{yr}$, một nửa chu kì của Sao Mộc.
:::

::: solution exr:kep-resonances
(a) Theo @eq:kep-resonance, $a = \qty{5.203}{au} \times (T/T_\mathrm{J})^{2/3}$ với $T/T_\mathrm{J} = 1/4$, $1/3$, $2/5$, $3/7$, $1/2$ và $2/3$: $(1/4)^{2/3} = 0{,}3969$ cho $\qty{2.065}{au}$, và tương tự $\qty{2.501}{au}$, $\qty{2.825}{au}$, $\qty{2.958}{au}$, $\qty{3.278}{au}$ và $\qty{3.971}{au}$. (b) Các tỉ số 3:1, 5:2, 7:3 và 2:1 là các khe của @fig:kep-kirkwood. Vành đai bắt đầu gần tỉ số 4:1 và kết thúc ở tỉ số 2:1; xa hơn, còn lại rất ít tiểu hành tinh cho đến tỉ số 3:2 gần $\qty{4.0}{au}$, nơi một nhóm tiểu hành tinh được giữ lại, như Sao Diêm Vương được Sao Hải Vương giữ. (c) Tiểu hành tinh có $T = 11{,}862/3 = \qty{3.954}{yr}$. Nó vượt Sao Mộc một vòng trong thời gian $T_\mathrm{syn}$ với $1/T_\mathrm{syn} = 1/\qty{3.954}{yr} - 1/\qty{11.862}{yr}$, nên $T_\mathrm{syn} = \qty{5.931}{yr}$, một nửa chu kì của Sao Mộc. Trong thời gian đó tiểu hành tinh đi 1,5 vòng, nên mỗi lần giao hội rơi cách lần trước nửa vòng, và cứ cách một lần thì giao hội lại rơi vào cùng một điểm. Lực kéo của Sao Mộc ở hai điểm đó cộng dồn từ lần gặp này sang lần gặp sau.
:::

::: answer exr:kep-oort-comet
(a) $a = \qty{25000}{au}$, $e = 0{,}99996$. (b) 4,0 triệu năm. (c) Khoảng 1200 lần. (d) $\qty{0.84}{m/s}$.
:::

::: solution exr:kep-oort-comet
(a) $a = (Q + q)/2 = \qty{25000}{au}$, và $e = 1 - q/a = 1 - 1{,}0/25\,000 = 0{,}99996$. (b) Theo @eq:kep-third-years, $T = 25\,000^{3/2}\ \mathrm{yr} = 3{,}95 \times 10^6\ \mathrm{yr}$. (c) $4{,}6 \times 10^9/3{,}95 \times 10^6 = 1160$, khoảng 1200 lần. Thực ra các ngôi sao đi ngang qua làm thay đổi một quỹ đạo như thế từ lâu trước khi nó khép lại, nên sao chổi rơi vào lần đầu tiên. (d) Ở cả hai đầu của trục lớn, vận tốc vuông góc với bán kính, nên định luật thứ hai cho $v_Q = v_q\,q/Q = \qty{42.1}{km/s} \times 1{,}0/50\,000 = \qty{0.84}{m/s}$, chậm hơn bước đi bộ.
:::

::: answer exr:kep-callisto
(a) Ngày 7,32 và 15,70 tháng 2, nên $T = \qty{16.8}{d}$. (b) $A = 13{,}2$ đường kính. (c) $a = \qty{1.88e6}{km}$ và $M = \qty{1.88e27}{kg}$. (d) 5,53 và 5,48, bằng nhau trong phạm vi sai số.
:::

::: solution exr:kep-callisto
(a) Callisto đi ngang từ tây sang đông giữa ngày 7 tháng 2 ($-1{,}5$) và ngày 8 tháng 2 ($3{,}2$), vào ngày $7 + 1{,}5/4{,}7 = 7{,}32$ của tháng 2, và từ đông sang tây giữa ngày 15 tháng 2 ($3{,}9$) và ngày 16 tháng 2 ($-1{,}7$), vào ngày $15 + 3{,}9/5{,}6 = 15{,}70$. Hai lần đi ngang cách nhau nửa chu kì, nên $T = 2 \times 8{,}38 = \qty{16.8}{d}$. (b) $A = (13{,}3 + 13{,}0)/2 = 13{,}15$ đường kính. (c) $a = 13{,}15 \times \qty{142984}{km} = \qty{1.880e6}{km}$. Với $T = 16{,}75 \times \qty{86400}{s} = \qty{1.447e6}{s}$, @eq:kep-mass cho
$$ M = \frac{4\pi^2 \times (\qty{1.880e9}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{1.447e6}{s})^2} = \qty{1.88e27}{kg} , $$
lệch 1 phần trăm so với giá trị của các tàu vũ trụ. Chu kì thật là 16,69 ngày. (d) $(13{,}15/7{,}437)^3 = 5{,}53$ và $(16{,}75/7{,}155)^2 = 5{,}48$. Chúng khác nhau 1 phần trăm, cỡ sai số của hai biên độ. Cả hai vệ tinh đi quanh cùng một Sao Mộc, nên $a^3/T^2$ như nhau cho cả hai; $G$ và $M$ triệt tiêu trong tỉ số, và đường kính Sao Mộc, đơn vị của cả hai biên độ, cũng vậy.
:::

::: answer exr:kep-galileo-field
(a) Io $\qty{2.1}{′}$, Europa $\qty{3.0}{′}$, Ganymede $\qty{4.9}{′}$ về phía tây, Callisto $\qty{10.1}{′}$ về phía đông. (b) Ít nhất $\qty{20}{′}$, hai phần ba Mặt Trăng. (c) Chẳng hạn một thị trường hẹp hoặc mờ, và một vệ tinh mờ hơn ở xa chỗ ông đang nhìn. (d) $\qty{12}{″}$.
:::

::: solution exr:kep-galileo-field
(a) Một đường kính là $\qty{46.0}{″}$, nên các khoảng cách là $2{,}72 \times \qty{46.0}{″} = \qty{125}{″} = \qty{2.1}{′}$, $\qty{182}{″} = \qty{3.0}{′}$, $\qty{297}{″} = \qty{4.9}{′}$ và $\qty{603}{″} = \qty{10.1}{′}$. (b) Callisto cách tâm $\qty{10.1}{′}$, nên thị trường phải rộng ít nhất $\qty{20}{′}$, khoảng hai phần ba Mặt Trăng tròn. (c) Thị trường của một kính thiên văn thời đầu hẹp, và mờ ở mép. Galileo đang nhìn ba ngôi sao gần Sao Mộc mà ông đã thấy đêm hôm trước. Callisto, cấp sao 5,6, là vệ tinh mờ nhất trong bốn vệ tinh. Hai lí do bất kì trong số này đều được. (d) $(3{,}22 - 2{,}95) \times \qty{46.1}{″} = \qty{12}{″}$. Thấu kính kém của kính thiên văn đã làm nhòe hai điểm gần nhau như thế thành một.
:::
