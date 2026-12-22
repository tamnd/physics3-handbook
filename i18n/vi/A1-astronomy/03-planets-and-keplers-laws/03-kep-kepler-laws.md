---
title: Các định luật Kepler trên bầu trời
source: content/A1-astronomy/03-planets-and-keplers-laws/03-kep-kepler-laws.md
source_hash: "97d75f17"
translator: agent:m1ch08
reviewed_by: ""
---

Vì sao các đường tròn của Copernicus chưa đủ? Chúng đặt Sao Hỏa đúng chỗ với sai số vài độ. Nhưng Tycho Brahe đo Sao Hỏa chính xác đến 2 phút cung, và Kepler không chấp nhận mô hình lệch khỏi số liệu ấy đến 8 phút. Sau sáu năm làm việc với các vị trí của Sao Hỏa, ông tìm ra rằng quỹ đạo là một elip với Mặt Trời ở một tiêu điểm (M1, @xp:tycho-mars). Chương 12 của M1 phát biểu ba định luật mà ông rút ra từ số liệu và suy ra chúng từ định luật hấp dẫn của Newton. Mục này không suy ra chúng lần nữa. Thay vào đó, mục đọc chúng trên bầu trời, trước hết trong chuyển động của Mặt Trời qua một năm. Sau đó là chu kì của mọi vật đi quanh Mặt Trời, và quỹ đạo của các sao chổi.

## Nhắc lại ba định luật

Các định luật Kepler, cùng nơi chúng được phát biểu trong M1:

1. Mỗi hành tinh chuyển động trên một elip với Mặt Trời ở một tiêu điểm (M1, @law:kepler-first).
2. Đường nối Mặt Trời với một hành tinh quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau (M1, @law:kepler-second).
3. Bình phương của chu kì tỉ lệ với lập phương của bán trục lớn, với cùng một hằng số cho mọi hành tinh (M1, @law:kepler-third-circular). Với lực hấp dẫn của Newton, hằng số đó là $4\pi^2/G(M + m)$, @eq:kepler-third-law.

@fig:kepler-three-laws của M1 vẽ mỗi định luật một hình. Kepler tìm ra hai định luật đầu vào năm 1609 [@kepler1609] và định luật thứ ba vào năm 1619 [@kepler1619], chỉ từ số liệu. Newton giải thích chúng vào năm 1687. Trong M1, @lab:mars-orbit làm lại công việc của Kepler với các vị trí của Sao Hỏa từ JPL Horizons. Với một bảng tính, bạn đọc có thể tìm ra elip trong một buổi tối.

Nếu quỹ đạo là elip, vì sao các đường tròn lại dùng tốt đến thế? Quỹ đạo các hành tinh gần như tròn. Tâm sai $e$ của elip là khoảng cách từ tâm đến một tiêu điểm chia cho bán trục lớn $a$. Nó bằng 0,0167 với Trái Đất, 0,093 với Sao Hỏa và 0,206 với Sao Thủy, lớn nhất trong các hành tinh. Một elip có $e = 0{,}093$ vẽ bằng bút chì trông như đường tròn: trục ngắn chỉ ngắn hơn trục dài $1 - \sqrt{1 - e^2} = 0{,}4$ phần trăm. Điều nhìn thấy được là Mặt Trời lệch khỏi tâm một đoạn $ae$. Khoảng cách từ hành tinh đến Mặt Trời trải từ $a(1 - e)$ ở điểm cận nhật đến $a(1 + e)$ ở điểm viễn nhật. Điểm cận nhật là điểm gần Mặt Trời nhất, điểm viễn nhật là điểm xa nhất. Vì thế các đường tròn của @sec:kep-copernicus-scale đúng đến vài phần trăm. Độ tản mát của @fig:kep-quadrature-times và @fig:kep-mercury-elongations có cỡ bằng $e$.

## Định luật thứ hai trên bầu trời

Có thể thấy định luật thứ hai mà không cần kính thiên văn không? Có, trong chuyển động của Mặt Trời. Trái Đất gần Mặt Trời nhất vào đầu tháng 1 và xa nhất vào đầu tháng 7. Theo định luật thứ hai, nó chuyển động nhanh hơn khi ở gần Mặt Trời. Vì thế Mặt Trời, nhìn từ Trái Đất, đi dọc hoàng đạo nhanh hơn vào tháng 1 so với tháng 7 (@fig:kep-sun-speed).

::: figure fig:kep-sun-speed {fig=a1-03-sun-speed width=1}
Quãng đường Mặt Trời đi được trên hoàng đạo mỗi ngày trong năm 2025. Chuyển động nhanh nhất vào đầu tháng 1, khi Trái Đất ở điểm cận nhật. Nó chậm nhất vào đầu tháng 7, ở điểm viễn nhật. Đường nét đứt là giá trị trung bình, $\qty{360}{°}$ trong một năm. Phần được tô của năm, từ điểm xuân phân đến điểm thu phân, là phần dài hơn.
:::

Hiệu ứng này lớn đến đâu? Xét một khoảng thời gian nhỏ $\mathrm{d}t$. Đường nối Mặt Trời với Trái Đất quay một góc nhỏ $\mathrm{d}\lambda$ và quét một tam giác mảnh có diện tích $\tfrac12 r^2\,\mathrm{d}\lambda$. Ở đây $r$ là khoảng cách đến Mặt Trời. Định luật thứ hai nói rằng diện tích này như nhau trong mỗi ngày, nên góc đi được mỗi ngày tỉ lệ với $1/r^2$. Khi đó tỉ số giữa chuyển động hằng ngày nhanh nhất và chậm nhất là
$$ \frac{(1 + e)^2}{(1 - e)^2} = \left(\frac{1.0167}{0.9833}\right)^2 = 1.069 . $$
Mặt Trời đi $\qty{1.019}{°}$ vào ngày 3 tháng 1 năm 2025 và $\qty{0.953}{°}$ vào ngày 5 tháng 7 năm 2025, và $1{,}019/0{,}953 = 1{,}069$. Quỹ đạo Trái Đất tròn đến 1,4 phần $10^4$. Vậy mà Mặt Trời nằm lệch tâm, và điều đó làm tốc độ của Mặt Trời trên bầu trời thay đổi 7 phần trăm.

Các mùa cũng cho thấy điều đó. Mặt Trời đi qua xích đạo lên phía bắc ở điểm xuân phân và xuống phía nam ở điểm thu phân, nửa vòng hoàng đạo sau đó. Năm 2025 nửa vòng đầu, qua mùa hè ở bắc bán cầu, mất 186,4 ngày, và nửa vòng sau mất 178,8 ngày. Vào mùa hè ở bắc bán cầu Trái Đất ở xa Mặt Trời, chuyển động chậm hơn, và cần thêm một tuần cho cùng nửa vòng. Hipparchus đã biết các mùa dài ngắn khác nhau từ thế kỉ thứ hai trước Công nguyên. Ông giải thích chúng bằng một đường tròn có tâm lệch khỏi Trái Đất. Xét đến bậc một, đó cũng là ý tưởng của một elip có $e$ nhỏ.

## Định luật thứ ba cho cả Hệ Mặt Trời

Định luật thứ ba có đúng ra ngoài các hành tinh không? Với một vật nhẹ hơn Mặt Trời rất nhiều, $m \ll M_\odot$, @eq:kepler-third-law cho $T^2 = 4\pi^2 a^3/(GM_\odot)$. Viết nó cho Trái Đất, với $T = \qty{1}{yr}$ và $a = \qty{1}{au}$, rồi chia. Hằng số bị triệt tiêu:
$$ \frac{T}{\qty{1}{yr}} = \left(\frac{a}{\qty{1}{au}}\right)^{3/2} . $$ {#eq:kep-third-years}
Tính bằng năm và đơn vị thiên văn, định luật thứ ba không cần hằng số nào. Nó đúng cho mọi vật đi quanh Mặt Trời, không chỉ cho các hành tinh mà Kepler biết. @fig:kep-third-law cho thấy điều đó với tám hành tinh, các hành tinh lùn Ceres, Pluto và Eris, sao chổi Halley và thiên thể xa Sedna. Bán trục lớn của chúng trải qua một thừa số 1400, và chu kì của chúng qua một thừa số 50 000. Trên các trục logarit định luật là một đường thẳng có hệ số góc $3/2$ (math3:S18).

::: figure fig:kep-third-law {fig=a1-03-third-law width=1 interactive=third-law}
Chu kì theo bán trục lớn, trên các thang logarit, cho tám hành tinh, ba hành tinh lùn, sao chổi 1P/Halley và Sedna. Đường thẳng là @eq:kep-third-years, với hệ số góc $3/2$. Các hành tinh lấy từ các quỹ đạo trung bình của J2000 [@standish2026], các thiên thể khác từ Cơ sở dữ liệu Thiên thể nhỏ của JPL [@sbdb2026kep; @sbdb2026]. Với các thiên thể nhỏ, cơ sở dữ liệu cho chu kì của quỹ đạo hiện tại, nên các điểm của chúng kiểm tra các đơn vị, không kiểm tra định luật. M1 kiểm tra định luật trên các hành tinh, với độ lệch vài phần $10^4$ (M1, @fig:t2-a3-planets).
:::

::: example ex:kep-period-40au (Một vật ở 40 au)
Một vật đi quanh Mặt Trời trên một quỹ đạo có bán trục lớn $\qty{40}{au}$. Tìm chu kì của nó.

Theo @eq:kep-third-years, $T = 40^{3/2}\ \mathrm{yr} = 40 \times \sqrt{40}\ \mathrm{yr} = \qty{253}{yr}$. Pluto, với $a = \qty{39.59}{au}$, đi hết một vòng trong 249,1 năm. Nó được tìm ra năm 1930 và từ đó đến nay chưa đi hết một vòng quanh Mặt Trời.
:::

## Sao chổi

Còn những quỹ đạo khác xa đường tròn thì sao? Định luật thứ nhất cho phép mọi $e$ nhỏ hơn 1. Các hành tinh có tâm sai nhỏ, còn các sao chổi có tâm sai lớn. Sao chổi 1P/Halley có $a = \qty{17.93}{au}$ và $e = 0{,}968$ [@sbdb2026]. Điểm cận nhật của nó ở $q = a(1 - e) = \qty{0.575}{au}$, bên trong quỹ đạo Sao Kim, và điểm viễn nhật ở $Q = a(1 + e) = \qty{35.28}{au}$, bên ngoài quỹ đạo Sao Hải Vương (M1, @fig:halley). Chu kì của nó theo @eq:kep-third-years là $17{,}93^{3/2} = 75{,}9$ năm. Halley đã thấy sao chổi năm 1682 và nhận ra rằng các sao chổi năm 1531 và 1607 có quỹ đạo gần như giống hệt. Ông coi chúng là một sao chổi và dự đoán nó trở lại vào năm 1758, và nó đã trở lại vào cuối năm đó. Lần gần nhất nó ở gần Mặt Trời là năm 1986, và nó sẽ trở lại vào năm 2061. Thời gian giữa hai lần trở lại thay đổi một hai năm từ vòng này sang vòng khác, vì Sao Mộc và Sao Thổ kéo sao chổi.

Theo định luật thứ hai, sao chổi lao vút qua điểm cận nhật và bò chậm ở điểm viễn nhật. Nó đi nhanh đến đâu? Tốc độ ở khoảng cách $r$ đến Mặt Trời suy ra từ năng lượng của quỹ đạo, phương trình vis-viva của M1, @eq:vis-viva: $v^2 = GM_\odot(2/r - 1/a)$.

::: example ex:kep-halley-speed (Sao chổi Halley nhanh đến đâu?)
Tìm tốc độ của sao chổi Halley ở điểm cận nhật và ở điểm viễn nhật. Lấy $GM_\odot = \qty{1.327e20}{m^3/s^2}$, $\qty{1}{au} = \qty{1.496e11}{m}$, $a = \qty{17.93}{au}$, $q = \qty{0.575}{au}$ và $Q = \qty{35.28}{au}$.

Ở điểm cận nhật $r = q = \qty{8.602e10}{m}$ và $a = \qty{2.682e12}{m}$, nên
$$ \begin{aligned} v_q &= \sqrt{GM_\odot\left(\frac{2}{q} - \frac{1}{a}\right)} \\ &= \sqrt{\qty{1.327e20}{m^3/s^2} \times (\qty{2.325e-11}{1/m} - \qty{3.728e-13}{1/m})} = \qty{55.1}{km/s} . \end{aligned} $$
Ở điểm viễn nhật $r = Q = \qty{5.278e12}{m}$, $2/Q = \qty{3.789e-13}{1/m}$, và hai số hạng gần như triệt tiêu nhau: $v_Q = \qty{0.90}{km/s}$. Tỉ số $v_q/v_Q = 61$ là tỉ số $Q/q$, như định luật thứ hai đòi hỏi ở hai đầu của trục dài. Ở đó vận tốc vuông góc với đường nối tới Mặt Trời. Trái Đất chuyển động với tốc độ $\qty{29.8}{km/s}$, nên khi ở gần Mặt Trời sao chổi chuyển động nhanh gần gấp đôi Trái Đất.
:::

::: check chk:kep-kepler-laws
1. Định luật nào cho bạn biết rằng Mặt Trời đi dọc hoàng đạo nhanh hơn vào tháng 1 so với tháng 7?
2. Một vật có chu kì 8 năm. Bán trục lớn của quỹ đạo của nó bằng bao nhiêu?
3. Một quỹ đạo có $a = \qty{3.0}{au}$ và $e = 0{,}50$. Tìm khoảng cách nhỏ nhất và lớn nhất đến Mặt Trời.
4. Vì sao các điểm của các thiên thể nhỏ trong @fig:kep-third-law không kiểm tra định luật thứ ba?
:::
