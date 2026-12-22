---
title: Lời giải
source: content/A1-astronomy/06-distances-to-the-stars/solutions.md
source_hash: "68a96908"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dst-ready
1. $\qty{1}{°} = \qty{60}{′} = \qty{3600}{″}$, và $\qty{1}{″} = \pi/648000 = \qty{4.848e-6}{rad}$.
2. $\tan \qty{1}{°} = 0{,}017455$ và $\qty{1}{°} = \qty{0.017453}{rad}$. Chúng khác nhau một phần mười nghìn, $1{,}0 \times 10^{-4}$.
3. $\qty{2.3}{cm} / \qty{2.5}{m} = \qty{0.0092}{rad} = \qty{0.527}{°} = \qty{31.6}{′}$, cỡ kích thước của Mặt Trăng tròn.
4. Trong một năm $\qty{365.26}{d}$ Trái Đất đi được $2\pi \times \qty{1}{au}$, nên tốc độ của nó là $\qty{29.8}{km/s}$.
5. $\const[4]{au} / \const[4]{c} = \qty{499.0}{s}$, hơn 8 phút một chút.
6. Khoảng 21 tháng 6 với $\qty{90}{°}$, ngày hạ chí, và khoảng 21 tháng 12 với $\qty{270}{°}$, ngày đông chí.
:::

::: answer chk:dst-parallax
1. $\qty{6.4}{cm} / \qty{30}{cm} = \qty{0.213}{rad} = \qty{12.2}{°}$. Giá trị chính xác $2\arctan(3{,}2/30)$ là $\qty{12.18}{°}$.
2. $\varpi = \qty{0.10}{″} = \qty{4.85e-7}{rad}$, nên $d = \qty{1}{au}/\varpi = \qty{2.1e6}{au}$.
3. Ngôi sao trên hoàng đạo chuyển động tới lui dọc theo một đoạn thẳng ngắn, dài $2\varpi$, dọc theo hoàng đạo. Ngôi sao ở cực chuyển động quanh một đường tròn bán kính $\varpi$.
4. Quang sai chỉ phụ thuộc vào tốc độ của Trái Đất và tốc độ ánh sáng. Mọi ngôi sao theo một hướng cho trước đều có cùng $\kappa = \qty{20.49}{″}$, dù gần hay xa.
5. Trên một góc nhỏ, sự khúc xạ ánh sáng trong không khí, quang sai và nhiều sai số của dụng cụ gần như như nhau đối với 61 Cygni và các sao so sánh của nó. Chúng triệt tiêu trong các góc nhỏ giữa các sao, và nhật kế đo các góc nhỏ tốt nhất.
:::

::: answer chk:dst-parsec
1. $d = 1/0{,}050 = \qty{20}{pc}$, và $20 \times \qty{3.2616}{ly} = \qty{65}{ly}$.
2. Thị sai 2,5 mas là $\qty{0.0025}{″}$, nên $d = 1/0{,}0025 = \qty{400}{pc}$.
3. Năm 2015 IAU định nghĩa parsec là khoảng cách mà từ đó $\qty{1}{au}$ chắn đúng $\qty{1}{″}$ theo quy tắc góc nhỏ. Một giây cung là $\pi/648000$ radian, nên $\qty{1}{pc} = 648000/\pi \,\unit{au} = \qty{206264.806}{au}$, không phải một số nguyên.
4. $2{,}64 \times \qty{3.2616}{ly} = \qty{8.61}{ly}$, nên ánh sáng của nó đi mất 8,61 năm.
:::

::: answer chk:dst-gaia
1. $d = 1/(4{,}0\ \mathrm{mas}) = \qty{250}{pc}$, và sai số tương đối 10 phần trăm cho $\qty{250}{pc} \pm \qty{25}{pc}$. Các thị sai 4,4 mas và 3,6 mas cho $\qty{227}{pc}$ và $\qty{278}{pc}$, hơi lệch về một phía. Ở 10 phần trăm, độ lệch của $1/\varpi$ vào khoảng 1 phần trăm, nên dùng $1/\varpi$ là an toàn.
2. Không. Một chuẩn tinh ở xa đến mức thị sai thật của nó bằng không. Giá trị đo được tản ra quanh không theo sai số ngẫu nhiên, và bị dịch đi bởi điểm không khoảng $-17$ µas. Một thị sai âm là một phép đo hợp lệ, nhưng nó không cho khoảng cách nào.
3. Sai số ngẫu nhiên của các ngôi sao độc lập với nhau, và phần độ bất định do chúng gây ra đúng là giảm 100 lần. Các ngôi sao của một cụm nằm trong một vùng nhỏ của bầu trời, và ở đó sai số của Gaia tương quan với nhau. Phần chung của chúng không bị trung bình hóa đi, và nó đặt ra một mức sàn.
:::

::: answer chk:dst-motions
1. Theo @eq:dst-tangential, $v_\mathrm{t} = 4{,}74\,\mu d$. Với cùng $\mu$, ngôi sao ở xa gấp đôi có vận tốc tiếp tuyến gấp đôi.
2. Không hẳn. Một ngôi sao có $v_\mathrm{r} = 0$ không đi về phía Mặt Trời cũng không đi ra xa nó, nhưng nó vẫn có thể chuyển động vuông góc với đường ngắm. Chỉ khi chuyển động riêng của nó cũng bằng không thì nó mới đứng yên đối với Mặt Trời.
3. Dịch chuyển Doppler đổi trực tiếp một thay đổi bước sóng thành một tốc độ tính bằng kilômét trên giây, dù khoảng cách là bao nhiêu. Chuyển động riêng là một góc trên năm, và một góc chỉ trở thành một độ dài khi biết khoảng cách.
:::

::: answer chk:dst-luminosity
1. $m_V - M_V = 5{,}0$, nên $\log_{10}(d/\qty{10}{pc}) = 1$ và $d = \qty{100}{pc}$.
2. Ngôi sao ở 5 pc trông sáng hơn. Môđun của nó là $5 \log_{10} 0{,}5 = -1{,}5$ và môđun của ngôi kia là $5 \log_{10} 5 = 3{,}5$, nên nó sáng hơn 5 cấp sao, gấp 100 lần về thông lượng. Gần hơn mười lần luôn cho 5 cấp sao.
3. $10^{0{,}4 \times (4{,}81 + 0{,}2)} = 10^{2{,}00} = 100$ lần, xấp xỉ.
4. Quá lớn. Bụi làm ngôi sao trông mờ hơn, nên $m_V - M_V$ lớn hơn 1 cấp sao, và khoảng cách lớn quá $10^{1/5} = 1{,}58$ lần.
:::

## Bài tập

::: answer exr:dst-thumb
(a) $\qty{0.0857}{rad} = \qty{4.91}{°}$. (b) $\qty{206}{m}$. (c) $\qty{19.7}{cm}$.
:::

::: solution exr:dst-thumb
(a) Theo @eq:dst-small-angle, $\theta = \qty{6.0}{cm} / \qty{70}{cm} = \qty{0.0857}{rad} = \qty{4.91}{°}$. (b) Một phút cung là $\qty{2.909e-4}{rad}$, nên $d = \qty{0.060}{m} / (2{,}909 \times 10^{-4}) = \qty{206}{m}$. (c) Các đường từ hai mắt cắt nhau ở ngón tay cái rồi lại tách ra phía sau nó. Ở bức tường, cách ngón tay cái $\qty{3.0}{m} - \qty{0.70}{m} = \qty{2.3}{m}$ về phía sau, chúng cách nhau $\qty{6.0}{cm} \times 2{,}3/0{,}70 = \qty{19.7}{cm}$, theo các tam giác đồng dạng.
:::

::: answer exr:dst-small-angle
(a) $1{,}0 \times 10^{-4}$, $0{,}0025$, $0{,}0103$ và $0{,}103$. (b) $1{,}0 \times 10^{-4}$, $0{,}0025$, $0{,}0102$ và $0{,}091$. (c) Gần $\qty{9.9}{°}$. (d) $4{,}6 \times 10^{-12}$.
:::

::: solution exr:dst-small-angle
(a) Với $\qty{1}{°}$, $\tan\varpi = 0{,}017455$ và $\varpi = \qty{0.017453}{rad}$, nên sai số là $1{,}0 \times 10^{-4}$. Tương tự, sai số là $0{,}0025$ ở $\qty{5}{°}$, $0{,}0103$ ở $\qty{10}{°}$ và $0{,}103$ ở $\qty{30}{°}$. (b) $\varpi^2/3$ cho $1{,}02 \times 10^{-4}$, $2{,}54 \times 10^{-3}$, $1{,}02 \times 10^{-2}$ và $0{,}091$. Nó khớp tốt với (a) đến $\qty{10}{°}$. Ở $\qty{30}{°}$ nó hụt một phần mười, vì số hạng tiếp theo của chuỗi, $2\varpi^4/15$, không còn nhỏ. (c) $\varpi^2/3 = 0{,}01$ cho $\varpi = \qty{0.173}{rad} = \qty{9.9}{°}$; máy tính cho $\qty{9.86}{°}$. (d) $\qty{0.768}{″} = \qty{3.72e-6}{rad}$, và $\varpi^2/3 = 4{,}6 \times 10^{-12}$. Đối với một ngôi sao, quy tắc góc nhỏ là chính xác cho mọi mục đích.
:::

::: answer exr:dst-ellipse
(a) $\varpi = \qty{0.200}{″}$ và $d = \qty{5.00}{pc}$. (b) $\beta = \qty{30}{°}$ về phía bắc hoặc phía nam; hình dạng không cho biết phía nào. (c) Một đường tròn ở một cực hoàng đạo, một đoạn thẳng trên hoàng đạo.
:::

::: solution exr:dst-ellipse
(a) Dọc theo hoàng đạo ngôi sao dịch $\varpi$ về mỗi phía, dù hoàng vĩ của nó là bao nhiêu, nên $\varpi$ là nửa bề rộng của elip, $\qty{0.200}{″}$. Khi đó $d = 1/0{,}200 = \qty{5.00}{pc}$. (b) Theo phương vuông góc với hoàng đạo, nửa chiều cao là $\varpi \sin\beta = \qty{0.100}{″}$, nên $\sin\beta = 0{,}500$ và $\beta = \qty{30}{°}$. Một ngôi sao ở $\beta = \qty{-30}{°}$ vạch nên cùng hình dạng đó. Nó chạy quanh elip theo chiều ngược lại, nên ngày tháng của các chấm phân biệt được bắc với nam, nhưng hình dạng thì không. (c) Ở một cực hoàng đạo, $\sin\beta = 1$ và đường đi là một đường tròn bán kính $\varpi$. Trên hoàng đạo, $\sin\beta = 0$ và đường đi khép lại thành một đoạn thẳng dài $2\varpi$.
:::

::: answer exr:dst-bessel
(a) Bessel: $\qty{3.19}{pc} = \qty{10.4}{ly}$; Gaia: $\qty{3.497}{pc} = \qty{11.41}{ly}$. (b) Từ $\qty{3.00}{pc}$ đến $\qty{3.41}{pc}$; không. (c) 1,4. (d) 2,7.
:::

::: solution exr:dst-bessel
(a) $1/0{,}3136 = \qty{3.19}{pc}$ và $3{,}19 \times 3{,}2616 = \qty{10.4}{ly}$. Gaia cho $1/0{,}28599 = \qty{3.497}{pc}$ và $\qty{11.41}{ly}$. (b) Các thị sai $0{,}3136 + 0{,}0202 = \qty{0.3338}{″}$ và $0{,}3136 - 0{,}0202 = \qty{0.2934}{″}$ cho $\qty{3.00}{pc}$ và $\qty{3.41}{pc}$. Giá trị $\qty{3.497}{pc}$ của Gaia nằm ngoài khoảng này. (c) $(0{,}3136 - 0{,}28599)/0{,}0202 = 1{,}37$, nên giá trị của ông cách giá trị của Gaia 1,4 lần độ bất định của ông. Một độ lệch từ 1 đến 2 lần độ bất định thường xảy ra do ngẫu nhiên, nên kết quả của ông khá phù hợp với Gaia. (d) Hiệu là $0{,}3690 - 0{,}2605 = \qty{0.1085}{″}$. Độ bất định của nó là $\sqrt{0{,}0283^2 + 0{,}0278^2} = \qty{0.0397}{″}$. Hai giá trị khác nhau 2,7 lần độ bất định này, nhiều hơn mức ngẫu nhiên thường cho: một sai số nào đó mà Bessel không biết đã ảnh hưởng đến các phép đo của ông.
:::

::: answer exr:dst-aberration
(a) $\qty{29.78}{km/s}$ và $\kappa = \qty{20.49}{″}$. (b) 26,7 lần. (c) $\qty{0.048}{″}$, một phần sáu thị sai. Nó đã biết trước và có thể loại bỏ, và chu kì hằng năm của nó lệch một phần tư năm so với chu kì của thị sai.
:::

::: solution exr:dst-aberration
(a) $v = 2\pi \times \const[4]{au} / (365{,}26 \times \qty{86400}{s}) = \qty{29.78}{km/s}$. Khi đó $\kappa = v/c = 9{,}935 \times 10^{-5}$ radian, hay $\qty{20.49}{″}$. (b) $20{,}49/0{,}768 = 26{,}7$. (c) $\qty{8}{′}$ là $\qty{2.327e-3}{rad}$, nên giới hạn là $\qty{20.49}{″} \times 2{,}327 \times 10^{-3} = \qty{0.048}{″}$. Đó là 16 phần trăm của $\qty{0.29}{″}$, không nhỏ. Nhưng hiệu của quang sai suy ra được từ $\kappa$ và vị trí của hai sao, nên Bessel có thể tính và loại nó ra. Và nó theo vận tốc của Trái Đất, nên nó đạt cực đại cách thị sai một phần tư năm, như trong @fig:dst-aberration. Một năm đo đạc phân biệt được hai hiệu ứng.
:::

::: answer exr:dst-mars
(a) $\qty{1.1705}{″}$. (b) $\qty{1.524}{pc}$. (c) Xa hơn 1,524 lần.
:::

::: solution exr:dst-mars
(a) Thị sai là đường đáy chia cho khoảng cách, nên nó tăng theo đường đáy. Từ Trái Đất Proxima có thị sai $1/1{,}302 = \qty{0.7680}{″}$, và từ Sao Hỏa $1{,}524/1{,}302 = \qty{1.1705}{″}$. (b) Một đường đáy dài hơn 1,524 lần chắn $\qty{1}{″}$ từ xa hơn 1,524 lần, nên parsec của Sao Hỏa là $\qty{1.524}{pc}$. (c) Cùng độ bất định tương đối với cùng độ bất định của góc đòi hỏi cùng thị sai. Từ Sao Hỏa một ngôi sao xa hơn 1,524 lần có cùng thị sai, nên kính thiên văn trên Sao Hỏa với tới xa hơn 1,524 lần.
:::

::: answer exr:dst-neighbourhood
(a) $\qty{0.090}{pc^{-3}}$. (b) $\qty{11}{pc^3}$, một hình lập phương cạnh $\qty{2.2}{pc}$. (c) 0,82. (d) 0,44; không.
:::

::: hint exr:dst-neighbourhood
(a) Hình cầu bán kính $\qty{10}{pc}$ có thể tích $\frac{4}{3}\pi \times 10^3 = \qty{4189}{pc^3}$. (c) Nhân số sao trong mỗi parsec khối với thể tích của hình cầu bán kính $\qty{1.30}{pc}$. (d) Nếu xác suất để không có sao nào trong phạm vi $\qty{1.30}{pc}$ gần bằng một nửa, thì một láng giềng gần như Proxima là trường hợp thường gặp.
:::

::: solution exr:dst-neighbourhood
(a) $375/\qty{4189}{pc^3} = \qty{0.0895}{pc^{-3}}$. (b) Mỗi ngôi sao có $1/0{,}0895 = \qty{11.2}{pc^3}$, một hình lập phương cạnh $11{,}2^{1/3} = \qty{2.24}{pc}$. (c) Hình cầu bán kính $\qty{1.30}{pc}$ có thể tích $\qty{9.20}{pc^3}$, nên $N = 0{,}0895 \times 9{,}20 = 0{,}82$. (d) $e^{-0{,}82} = 0{,}44$. Trong 44 trường hợp trên 100, ngôi sao gần một điểm nhất nằm xa hơn $\qty{1.30}{pc}$, và trong 56 trường hợp nó nằm gần hơn. Láng giềng gần nhất của Mặt Trời ở một khoảng cách thường gặp, không gần cũng không xa. Ước lượng này coi các sao là sao đơn, phân bố ngẫu nhiên; nhiều sao nằm trong các cặp và nhóm, điều này làm khoảng trống giữa các hệ lớn hơn một chút.
:::

::: answer exr:dst-relative-error
(a) $\qty{400}{pc} \pm \qty{8}{pc}$. (b) 2 phần trăm và 30 phần trăm. (c) $\qty{1.92}{kpc}$ và $\qty{3.57}{kpc}$, so với $1/\varpi_2 = \qty{2.50}{kpc}$.
:::

::: solution exr:dst-relative-error
(a) $d = 1/(2{,}50\ \mathrm{mas}) = \qty{400}{pc}$. Sai số tương đối của khoảng cách bằng sai số tương đối của thị sai, $0{,}05/2{,}50 = 0{,}02$, nên $\delta d = \qty{8}{pc}$. (b) $0{,}05/2{,}50 = 2$ phần trăm và $0{,}12/0{,}40 = 30$ phần trăm. (c) $1/(0{,}52\ \mathrm{mas}) = \qty{1.92}{kpc}$ và $1/(0{,}28\ \mathrm{mas}) = \qty{3.57}{kpc}$. Khoảng này kéo dài $\qty{0.58}{kpc}$ dưới $\qty{2.50}{kpc}$ và $\qty{1.07}{kpc}$ trên nó, nên không một con số "cộng hoặc trừ" nào khớp với nó. Ở 30 phần trăm, đường cong $1/\varpi$ uốn mạnh trên khoảng thanh sai số, nên $1/\varpi$ bị lệch lên. Một thị sai thấp hơn giá trị thật 3,3 thanh sai số sẽ bằng không, và không cho khoảng cách nào cả.
:::

::: answer exr:dst-dr4
(a) $0{,}022\ \mathrm{mas}$. (b) $\qty{4.5}{kpc}$, so với $\qty{3.2}{kpc}$ trong DR3. (c) 2,7 lần. (d) Không.
:::

::: solution exr:dst-dr4
(a) $0{,}031\ \mathrm{mas} \times \sqrt{34/66} = 0{,}031\ \mathrm{mas} \times 0{,}718 = 0{,}0223\ \mathrm{mas}$. (b) Một thị sai bằng mười lần sai số, $0{,}223\ \mathrm{mas}$, ứng với $d = \qty{4.49}{kpc}$. Trong @ex:dst-gaia-g15 giới hạn là $\qty{3.2}{kpc}$, nên nó lùi ra xa $\sqrt{66/34} = 1{,}39$ lần. (c) $1{,}393^3 = 2{,}7$. (d) Điểm không là một sai số hệ thống của thiết bị, không phải nhiễu, nên nó không giảm theo nghịch đảo căn bậc hai của thời gian. Một ngôi sao ở $\qty{5}{kpc}$ có $\varpi = 0{,}2\ \mathrm{mas}$. Sai số ngẫu nhiên của nó trong DR4 là $0{,}022/0{,}2 = 11$ phần trăm, và một điểm không $-17$ µas không được hiệu chỉnh sẽ thêm một độ lệch 8,5 phần trăm. Ở xa, việc hiệu chỉnh điểm không quan trọng ngang với những tháng đo thêm.
:::

::: answer exr:dst-hyades-data
(a) $\bar\varpi = 20{,}78\ \mathrm{mas}$, $s = 1{,}30\ \mathrm{mas}$, độ bất định $0{,}37\ \mathrm{mas}$. (b) $\qty{48.1}{pc} \pm \qty{0.9}{pc}$. (c) $\qty{48.3}{pc}$. (d) Chúng phù hợp trong phạm vi 1,1 độ lệch chuẩn kết hợp. (e) Độ trải là chiều sâu của cụm.
:::

::: solution exr:dst-hyades-data
(a) Tổng của 12 thị sai là 249,34 mas, nên $\bar\varpi = 20{,}778\ \mathrm{mas}$. Độ lệch chuẩn của chúng là $s = 1{,}297\ \mathrm{mas}$, và độ bất định của trung bình là $s/\sqrt{12} = 0{,}374\ \mathrm{mas}$. (b) $d = 1/(20{,}778\ \mathrm{mas}) = \qty{48.13}{pc}$. Sai số tương đối là $0{,}374/20{,}778 = 1{,}8$ phần trăm, nên $\delta d = \qty{0.87}{pc}$. (c) Trung bình của 12 giá trị $1/\varpi_i$ là $\qty{48.31}{pc}$, lớn hơn 0,4 phần trăm. Đường cong $1/\varpi$ uốn lên, nên một ngôi sao có thị sai nhỏ thêm vào nhiều khoảng cách hơn so với phần mà một ngôi sao có thị sai lớn bớt đi, @fig:dst-inverse-bias. (d) $(48{,}13 - 47{,}15)/\sqrt{0{,}87^2 + 0{,}24^2} = 0{,}98/0{,}90 = 1{,}1$, nên chúng phù hợp. (e) Thanh sai số trung vị là $0{,}09\ \mathrm{mas}$, nhưng các thị sai trải ra $1{,}30\ \mathrm{mas}$. Độ trải đến từ chiều sâu của cụm: các ngôi sao của nó ở gần hơn hoặc xa hơn tâm cụm vài parsec. Độ bất định của trung bình đến từ độ trải đó, không phải từ các thanh sai số.
:::

::: answer exr:dst-61cyg
(a) $\qty{3.497}{pc}$. (b) $\qty{87.6}{km/s}$. (c) $\qty{109.6}{km/s}$ ở góc $\qty{53.0}{°}$. (d) 682 năm.
:::

::: solution exr:dst-61cyg
(a) $d = 1/(286{,}0\ \mathrm{mas}) = \qty{3.497}{pc}$. (b) Theo @eq:dst-tangential, $v_\mathrm{t} = 4{,}74 \times 5{,}282 \times 3{,}497 = \qty{87.55}{km/s}$. (c) Theo @eq:dst-space-velocity,
$$ v = \sqrt{(\qty{65.97}{km/s})^2 + (\qty{87.55}{km/s})^2} = \qty{109.6}{km/s} , $$
và $\tan\theta = 87{,}55/65{,}97$ cho $\theta = \qty{53.0}{°}$. Ngôi sao tiến về phía ta theo góc này so với đường ngắm. (d) Một độ là $\qty{3600}{″}$, và $3600/5{,}282 = 682$ năm.
:::

::: answer exr:dst-barnard-close
(a) $\qty{142.6}{km/s}$. (b) $\qty{1.16}{pc}$. (c) Khoảng 9700 năm. (d) $\qty{26.0}{″}$ mỗi năm. (e) Lực hút của Thiên Hà và của các ngôi sao gần đó.
:::

::: solution exr:dst-barnard-close
(a) $v = \sqrt{110{,}47^2 + 90{,}1^2}\ \mathrm{km/s} = \qty{142.6}{km/s}$. (b) Mặt Trời, ngôi sao hiện nay và điểm gần nhất tạo thành một tam giác vuông, với góc vuông ở điểm gần nhất, @fig:dst-exr-barnard-path. Cạnh huyền của nó là $d$, và góc tại ngôi sao giữa đường đi và đường nối đến Mặt Trời là góc $\theta$ giữa $v$ và $v_\mathrm{r}$. Vậy $d_\mathrm{min} = d \sin\theta = d\,v_\mathrm{t}/v = \qty{1.828}{pc} \times 90{,}1/142{,}6 = \qty{1.155}{pc}$. (c) Ngôi sao còn phải đi hết cạnh thứ ba, $d \cos\theta = d\,|v_\mathrm{r}|/v = \qty{1.417}{pc} = \qty{4.37e13}{km}$. Với $\qty{142.6}{km/s}$, việc này mất $\qty{3.07e11}{s}$, khoảng 9700 năm. (d) Tại điểm gần nhất, toàn bộ vận tốc vuông góc với đường ngắm, nên $\mu = v/(4{,}74\,d_\mathrm{min}) = 142{,}6/(4{,}74 \times 1{,}155) = \qty{26.0}{″}$ mỗi năm, gấp 2,5 lần giá trị hiện nay. (e) Mô hình coi đường đi là thẳng. Trong 9700 năm, lực hút của Thiên Hà làm nó cong đi một chút, và bản thân các vận tốc cũng có sai số, nên khoảng cách gần nhất chỉ chính xác đến vài phần trăm là cùng.
:::

::: answer exr:dst-moving-cluster
(a) Xem gợi ý. (b) $\qty{46.2}{pc}$. (c) $\qty{45.7}{pc}$, nhỏ hơn 1 phần trăm. (d) Khoảng $\qty{1.7}{pc}$.
:::

::: hint exr:dst-moving-cluster
(a) Các đường song song trong không gian gặp nhau tại một điểm trên bầu trời, giống như hai thanh ray có vẻ gặp nhau ở chân trời. Vì vậy vận tốc của ngôi sao hướng về điểm hội tụ, và góc giữa vận tốc và đường ngắm là góc trên bầu trời giữa ngôi sao và điểm đó. Sau đó tách $v$ thành thành phần dọc theo đường ngắm và thành phần vuông góc với nó. (d) Tìm xem $\tan\theta$ thay đổi bao nhiêu khi $\theta$ thay đổi một lượng nhỏ $\delta\theta$, tính bằng radian.
:::

::: solution exr:dst-moving-cluster
(a) Vận tốc $v$ của ngôi sao song song với đường từ Mặt Trời đến điểm hội tụ, @fig:dst-exr-convergent. Đường ngắm đến ngôi sao hợp với đường đó góc $\theta$, nên nó hợp với $v$ cùng góc đó. Khi đó $v_\mathrm{r} = v \cos\theta$, $v_\mathrm{t} = v \sin\theta$, và
$$ v_\mathrm{t} = v_\mathrm{r} \tan\theta . $$
(b) $v_\mathrm{t} = \qty{39.83}{km/s} \times \tan(\qty{30.28}{°}) = \qty{23.26}{km/s}$. Theo @eq:dst-tangential, $d = v_\mathrm{t}/(4{,}74\,\mu) = 23{,}26/(4{,}74 \times 0{,}1063) = \qty{46.2}{pc}$. (c) $1/(21{,}87\ \mathrm{mas}) = \qty{45.7}{pc}$. Hai phương pháp phù hợp với nhau đến 1 phần trăm. (d) $\delta\theta = \qty{0.9}{°} = 0{,}0157$ radian, và $\delta(\tan\theta)/\tan\theta = \delta\theta/(\sin\theta \cos\theta) = 0{,}0157/(0{,}504 \times 0{,}864) = 0{,}036$. Khoảng cách có cùng sai số tương đối, $0{,}036 \times \qty{46.2}{pc} = \qty{1.7}{pc}$, và khoảng cách từ thị sai nằm gọn trong khoảng đó.
:::

::: answer exr:dst-vega
(a) $\qty{7.679}{pc}$, tức $\qty{25.04}{ly}$. (b) $m_V - M_V = -0{,}574$ và $M_V = 0{,}604$. (c) Khoảng 48 lần.
:::

::: solution exr:dst-vega
(a) $d = 1/0{,}13023 = \qty{7.679}{pc}$, và $7{,}6787 \times 3{,}2616 = \qty{25.04}{ly}$. (b) Theo @eq:dst-distance-modulus, $m_V - M_V = 5 \log_{10} 0{,}7679 = -0{,}574$, nên $M_V = 0{,}03 + 0{,}574 = 0{,}604$. Sai số của thị sai cho $2{,}17 \times 0{,}00036/0{,}13023 = 0{,}006$ cấp sao. (c) Theo @eq:dst-absolute-luminosity, $L_V/L_{V,\odot} = 10^{-0{,}4 \times (0{,}604 - 4{,}81)} = 10^{1{,}683} = 48$. Vega phát ra ánh sáng trong dải $V$ gấp khoảng 48 lần Mặt Trời.
:::

::: answer exr:dst-sun-limit
(a) $\qty{17.3}{pc}$. (b) $m_V = 0{,}38$. (c) $m_V = 13{,}0$; không.
:::

::: solution exr:dst-sun-limit
(a) Mặt Trời ở đúng giới hạn khi $6 - 4{,}81 = 5 \log_{10}(d/\qty{10}{pc})$, nên $d = \qty{10}{pc} \times 10^{1{,}19/5} = \qty{17.3}{pc}$. Đó là chỗ đường thẳng của @fig:dst-exr-sun-limit cắt đường đứt nét. Phần lớn các sao của @fig:dst-neighbourhood ở gần hơn khoảng cách này, vậy mà phần lớn chúng quá mờ để thấy, vì chúng phát ra ít ánh sáng hơn Mặt Trời. (b) $m_V = 4{,}81 + 5 \log_{10} 0{,}130 = 4{,}81 - 4{,}43 = 0{,}38$. Từ Proxima, Mặt Trời sẽ là một trong những ngôi sao sáng nhất của bầu trời, gần như Procyon. (c) $m_V = 4{,}81 + 5 \log_{10} 43{,}3 = 4{,}81 + 8{,}18 = 13{,}0$. Đó là 7 cấp sao quá giới hạn của mắt, nên một con mắt ở Deneb không thể thấy Mặt Trời. Theo @eq:tel-gain, một kính thiên văn phải hơn đồng tử $\qty{7}{mm}$ 7 cấp sao, nên nó cần độ mở $\qty{7}{mm} \times 10^{7/5} = \qty{18}{cm}$.
:::

::: answer exr:dst-alpha-cen
(a) $\qty{1.346}{pc}$ và $-4{,}35$. (b) $M_V = 4{,}34$ cho A và $5{,}68$ cho B. (c) A phát ra gấp 1,54 lần và B gấp 0,45 lần Mặt Trời; A phát ra gấp 3,4 lần B. (d) $4{,}06$ theo cả hai cách.
:::

::: solution exr:dst-alpha-cen
(a) $d = 1/0{,}7430 = \qty{1.346}{pc}$, và $5 \log_{10} 0{,}1346 = -4{,}35$. (b) $M_V = -0{,}01 + 4{,}35 = 4{,}34$ cho A và $M_V = 1{,}33 + 4{,}35 = 5{,}68$ cho B. (c) $10^{-0{,}4 \times (4{,}34 - 4{,}81)} = 10^{0{,}188} = 1{,}54$ cho A, và $10^{-0{,}4 \times (5{,}68 - 4{,}81)} = 10^{-0{,}348} = 0{,}45$ cho B. Tỉ số là $10^{0{,}4 \times 1{,}34} = 3{,}4$, bằng tỉ số các thông lượng biểu kiến, vì hai sao ở cùng một khoảng cách. A sáng hơn Mặt Trời một chút và B mờ hơn một chút. (d) Từ cặp sao, $M_V = -0{,}29 + 4{,}35 = 4{,}06$. Từ A và B, @eq:tel-sum cho
$$ M_V = -2.5 \log_{10} \left( 10^{-0.4 \times 4.34} + 10^{-0.4 \times 5.68} \right) = -2.5 \log_{10} (0.0183 + 0.0053) = 4.06 . $$
Hai cách khớp nhau, vì môđun cộng cùng một số vào mọi cấp sao của cặp sao.
:::

::: answer exr:dst-antares
(a) $\qty{170}{pc}$, giữa $\qty{145}{pc}$ và $\qty{204}{pc}$. (b) Không: $+35$ và $-25$ pc. (c) $M_V = -5{,}09$, giữa $-4{,}75$ và $-5{,}49$. (d) Quy tắc cho $\pm 0{,}37$; độ trải thật là $+0{,}34$ và $-0{,}40$.
:::

::: hint exr:dst-antares
(b) Đọc ba khoảng cách trên đường cong của @fig:dst-exr-antares. Đường cong đó có phải là đường thẳng không?
:::

::: solution exr:dst-antares
(a) $d = 1000/5{,}89 = \qty{169.8}{pc}$, $1000/6{,}89 = \qty{145.1}{pc}$ và $1000/4{,}89 = \qty{204.5}{pc}$. (b) Khoảng này trải $\qty{34.7}{pc}$ phía trên giá trị giữa và $\qty{24.7}{pc}$ phía dưới. Đường cong $d = 1/\varpi$ bị uốn, và nó dốc hơn ở các thị sai nhỏ, nên cùng một bước của $\varpi$ cho một bước lớn hơn của $d$ ở đó. (c) $M_V = 1{,}06 - 5 \log_{10} 16{,}98 = -5{,}09$; ở $\qty{145.1}{pc}$, $M_V = -4{,}75$; ở $\qty{204.5}{pc}$, $M_V = -5{,}49$. (d) $2{,}17 \times 1{,}00/5{,}89 = 0{,}37$, gần trung bình của $0{,}34$ và $0{,}40$. Quy tắc coi đường cong của @fig:dst-exr-antares là thẳng trên cả dải. Với sao Thiên Lang, sai số là 0,4 phần trăm của thị sai và dải hẹp; với Antares nó là 17 phần trăm, và độ uốn của đường cong lộ ra. Đây là lí do @sec:dst-gaia xử lí các sai số lớn cẩn thận hơn.
:::

::: answer exr:dst-dust
(a) $\qty{1000}{pc}$. (b) $\qty{631}{pc}$; đáp số (a) lớn quá 1,58 lần. (c) $\qty{718}{pc}$.
:::

::: hint exr:dst-dust
(b) Khi có bụi, $m_V - M_V = 5 \log_{10}(d/\qty{10}{pc}) + A_V$. (c) Thay $A_V = a\,d$ vào cùng phương trình đó. Thử $d = \qty{700}{pc}$ và $d = \qty{750}{pc}$, xem mỗi giá trị rơi về phía nào của 10, rồi chia đôi khoảng cách giữa chúng.
:::

::: solution exr:dst-dust
(a) $5 \log_{10}(d/\qty{10}{pc}) = 10{,}0$ cho $d = \qty{10}{pc} \times 10^2 = \qty{1000}{pc}$. (b) Bụi cộng $A_V$ vào cấp sao biểu kiến và do đó vào $m_V - M_V$:
$$ m_V - M_V = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V . $$
Khi đó $5 \log_{10}(d/\qty{10}{pc}) = 9{,}0$ và $d = \qty{10}{pc} \times 10^{1{,}8} = \qty{631}{pc}$. Đáp số của (a) lớn quá $10^{0{,}2} = 1{,}58$ lần. (c) Một quãng đường $d$ kiloparsec làm mờ ánh sáng $a\,d$ cấp sao, nên $A_V = a\,d$, và phương trình của (b) trở thành $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10{,}0$. Nó không có nghiệm dưới dạng đóng. Ở $\qty{700}{pc}$ vế trái là $9{,}226 + 0{,}700 = 9{,}93$, và ở $\qty{750}{pc}$ nó là $9{,}375 + 0{,}750 = 10{,}13$. Đáp số nằm giữa, ở khoảng $\qty{718}{pc}$, nơi $9{,}281 + 0{,}718 = 10{,}00$. Đây là chỗ đường cong đứt nét của @fig:dst-exr-dust cắt đường ngang. Đáp số của (a) lớn quá 1,39 lần.
:::

## Thí nghiệm: thị sai với một chiếc điện thoại

::: answer exr:dst-lab-calib
(a) $\qty{3.175e-4}{rad}$, $\qty{0.01819}{°}$ trên một điểm ảnh. (b) 3151 điểm ảnh trên một radian, nên $\theta_\mathrm{px} = \qty{3.173e-4}{rad}$, nhỏ hơn (a) 0,05 phần trăm. (c) $\qty{240}{m} \pm \qty{5}{m}$; phần hiệu chỉnh là 1 phần trăm. (d) $\qty{476}{m}$; thang góc ở mức 1× cho một nửa khoảng cách đó.
:::

::: solution exr:dst-lab-calib
(a) Theo @eq:dst-lab-scale
$$ \theta_\mathrm{px} = \frac{\qty{7.32}{m}}{\qty{22.0}{m} \times 1048} = \qty{3.175e-4}{rad} = \qty{0.01819}{°} . $$
(b) Các điểm nằm trên một đường thẳng qua gốc tọa độ, $n_\mathrm{c} = (\ell/d_\mathrm{c})/\theta_\mathrm{px}$, nên hệ số góc là $1/\theta_\mathrm{px}$, tức tiêu cự của máy ảnh tính bằng điểm ảnh. Đường khớp qua gốc tọa độ cho hệ số góc $\sum x n / \sum x^2 = 2314{,}9/0{,}73462 = 3151{,}2$ điểm ảnh trên một radian, với $x = \ell/d_\mathrm{c}$. Vậy $\theta_\mathrm{px} = 1/3151{,}2 = \qty{3.173e-4}{rad}$, nhỏ hơn (a) 0,05 phần trăm. Đường khớp dùng cả sáu bức ảnh, và một khoảng cách sai ở một ảnh hiện ra thành một điểm nằm ngoài đường thẳng. (c) Theo @eq:dst-lab-pixels
$$ d_0 = \frac{\qty{4.00}{m}}{\qty{3.173e-4}{rad} \times 52.0} = \qty{242.4}{m} , $$
với độ bất định do độ dịch $1{,}0/52{,}0 = 1{,}9$ phần trăm, tức $\qty{4.7}{m}$. Theo @eq:dst-lab-hill, $1/d = 1/\qty{242.4}{m} + 1/\qty{25000}{m}$ cho $d = \qty{240.1}{m}$. Phần hiệu chỉnh, 1 phần trăm, bằng một nửa độ bất định. Nó không tốn gì nên hãy làm, nhưng một sai số trong khoảng cách đến ngọn núi hầu như không ảnh hưởng. (d) Ở mức 2× mỗi điểm ảnh chắn một nửa góc, nên $d_0 = 2 \times \qty{242.4}{m} = \qty{484.8}{m}$ và $d = \qty{475.6}{m}$, khoảng $\qty{476}{m}$. Thang góc ở mức 1× coi mỗi điểm ảnh chắn gấp đôi góc thật của nó, nên cho một nửa khoảng cách.
:::

::: answer exr:dst-lab-baseline
(a) $\qty{30.7}{m}$. (b) $\qty{13.8}{m}$. (c) 30 cặp. (d) Không: riêng thang góc đã là 0,509 phần trăm.
:::

::: solution exr:dst-lab-baseline
(a) Độ dịch phải là $2{,}30/0{,}03 = 76{,}67$ điểm ảnh, tức góc $76{,}67 \times \qty{3.342e-4}{rad} = \qty{0.02562}{rad}$. Theo @eq:dst-lab-distance, $b = \qty{1200}{m} \times \qty{0.02562}{rad} = \qty{30.7}{m}$. (b) Giá trị trung bình của năm cặp phân tán $2{,}30/\sqrt{5} = 1{,}029$ điểm ảnh, nên độ dịch phải là $1{,}029/0{,}03 = 34{,}3$ điểm ảnh và $b = \qty{1200}{m} \times 34{,}3 \times \qty{3.342e-4}{rad} = \qty{13.8}{m}$. (c) Độ dịch là $\qty{20}{m}/(\qty{1200}{m} \times \qty{3.342e-4}{rad}) = 49{,}9$ điểm ảnh. Thang góc và đường đáy, 0,509 và 0,10 phần trăm, là chung cho mọi cặp và cho $\sqrt{0{,}509^2 + 0{,}10^2} = 0{,}519$ phần trăm, dù số cặp là bao nhiêu. Khi đó độ dịch trung bình chỉ được góp $\sqrt{1 - 0{,}519^2} = 0{,}855$ phần trăm, tức 0,426 điểm ảnh. Độ phân tán 2,30 điểm ảnh giảm xuống 0,426 điểm ảnh với $(2{,}30/0{,}426)^2 = 29{,}1$ cặp, nên cần 30 cặp. (d) Không. Phần chung 0,519 phần trăm vẫn còn, dù bạn chụp bao nhiêu cặp. Chỉ một phép hiệu chuẩn tốt hơn mới hạ được nó.
:::

::: answer exr:dst-lab-two-towers
(a) $d_1 = \qty{301}{m} \pm \qty{10}{m}$ và $d_2 = \qty{752}{m} \pm \qty{29}{m}$. (b) $2{,}500 \pm 0{,}067$. (c) $\qty{451}{m} \pm \qty{23}{m}$; nếu coi là độc lập, $\pm \qty{31}{m}$.
:::

::: hint exr:dst-lab-two-towers
Tách mỗi độ bất định tương đối thành phần của thang góc và đường đáy, như nhau cho cả hai tòa tháp, và phần của độ dịch, không như nhau. Một sai số tương đối chung làm cả hai khoảng cách, và hiệu của chúng, thay đổi cùng một tỉ lệ.
:::

::: solution exr:dst-lab-two-towers
(a) Theo @eq:dst-lab-pixels
$$ d_1 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 60.0} = \qty{300.8}{m} , \qquad d_2 = \frac{\qty{6.00}{m}}{\qty{3.325e-4}{rad} \times 24.0} = \qty{751.9}{m} . $$
Đường đáy góp 0,33 phần trăm và thang góc 3 phần trăm cho cả hai. Các độ dịch góp $0{,}6/60{,}0 = 1{,}0$ phần trăm và $0{,}6/24{,}0 = 2{,}5$ phần trăm. Cộng theo căn bậc hai của tổng bình phương, $d_1$ có 3,18 phần trăm, tức $\qty{9.6}{m}$, và $d_2$ có 3,92 phần trăm, tức $\qty{29.5}{m}$. (b) $d_2/d_1 = \Delta n_1/\Delta n_2 = 2{,}500$: thang góc và đường đáy triệt tiêu, cùng với sai số của chúng. Chỉ còn các độ dịch, $\sqrt{1{,}0^2 + 2{,}5^2} = 2{,}69$ phần trăm, nên tỉ số là $2{,}500 \pm 0{,}067$. (c) Hiệu là $\qty{451.1}{m}$. Phần chung, $\sqrt{0{,}33^2 + 3^2} = 3{,}02$ phần trăm, làm cả hai khoảng cách thay đổi cùng một tỉ lệ, nên làm hiệu thay đổi 3,02 phần trăm của chính nó, tức $\qty{13.6}{m}$. Các độ dịch độc lập với nhau và góp $\sqrt{(\qty{3.0}{m})^2 + (\qty{18.8}{m})^2} = \qty{19.0}{m}$. Gộp lại, $\sqrt{13{,}6^2 + 19{,}0^2} = 23{,}4$, nên $d_2 - d_1 = \qty{451}{m} \pm \qty{23}{m}$. Nếu coi là độc lập, $\sqrt{9{,}6^2 + 29{,}5^2} = 31{,}0$ cho $\pm\qty{31}{m}$, quá lớn: cách làm đó để sai số chung của thang góc đẩy $d_1$ và $d_2$ theo hai chiều ngược nhau, điều mà nó không thể làm.
:::
