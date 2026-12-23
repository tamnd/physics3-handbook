---
title: Giờ sao và giờ mặt trời
source: content/A1-astronomy/01-the-sky-from-your-window/03-sky-time.md
source_hash: "012dd8f1"
translator: agent:m1ch12
reviewed_by: ""
---

Bầu trời là một chiếc đồng hồ. Kim của nó là kinh tuyến trời, còn các ngôi sao là những vạch trên mặt số. Nhưng nó chạy theo giờ riêng, nhanh hơn một chút so với đồng hồ đeo tay của ta. Vì sao nó chạy nhanh, và đọc nó thế nào?

## Hai loại ngày

Hãy dùng một chiếc đồng hồ tốt đo thời gian để một ngôi sao trở lại kinh tuyến trời. Từ một lần qua kinh tuyến trên đến lần tiếp theo, đồng hồ đếm được 23 giờ 56 phút 4,09 giây, tức $\qty{86164.09}{s}$. Đây là một vòng quay của Trái Đất đo so với các ngôi sao, gọi là **ngày sao**. Nó như nhau với mọi ngôi sao, vì các ngôi sao giữ nguyên vị trí của chúng trên thiên cầu.

Bây giờ hãy đo thời gian để Mặt Trời trở lại kinh tuyến trời, từ một buổi trưa đến buổi trưa hôm sau. Trung bình trong một năm, thời gian này đúng bằng 24 giờ, $\qty{86400}{s}$. Đây là **ngày mặt trời**, ngày của các đồng hồ chúng ta. Ngày mặt trời dài hơn ngày sao một lượng
$$ \qty{86400}{s} - \qty{86164.09}{s} = \qty{235.91}{s} , $$
tức 3 phút 56 giây. Đó là lí do các ngôi sao trở lại cùng một chỗ sớm hơn khoảng bốn phút mỗi đêm. @fig:sky-sidereal-solar cho thấy bốn phút này từ đâu mà có.

::: figure fig:sky-sidereal-solar {fig=a1-01-sidereal-solar width=1}
Vì sao ngày mặt trời dài hơn ngày sao, không theo tỉ lệ. Trái Đất E chuyển động trên quỹ đạo quanh Mặt Trời S khoảng $\qty{1}{°}$ mỗi ngày. Ở vị trí 1, Mặt Trời và một ngôi sao ở xa đều nằm trên kinh tuyến trời của người quan sát, là mũi tên. Ở vị trí 2, một ngày sao sau đó, Trái Đất đã quay trọn một vòng: mũi tên lại chỉ vào ngôi sao, nhưng chưa chỉ vào Mặt Trời. Trái Đất phải quay thêm khoảng $\qty{1}{°}$ nữa, mất khoảng 4 phút, trước khi Mặt Trời lại nằm trên kinh tuyến trời.
:::

Nguyên nhân nằm ở quỹ đạo của Trái Đất. Mỗi ngày, Trái Đất đi được khoảng $\qty{1}{°}$ trên quỹ đạo quanh Mặt Trời. Vì thế sau một vòng quay so với các ngôi sao, Mặt Trời không còn nằm trên kinh tuyến trời: nó đã dịch khoảng $\qty{1}{°}$ về phía đông giữa các ngôi sao. Trái Đất phải quay thêm một độ đó thì Mặt Trời mới trở lại kinh tuyến trời. Trái Đất quay $\qty{360}{°}$ trong một ngày sao, khoảng $\qty{0.25}{°}$ mỗi phút, nên một độ thêm đó mất khoảng 4 phút.

::: derivation der:sky-two-days (Ngày sao từ ngày mặt trời)
Gọi $T_\mathrm{sid}$ là ngày sao, $T_\mathrm{syn}$ là ngày mặt trời và $T_\mathrm{yr}$ là năm. Trái Đất quay với tốc độ góc $2\pi/T_\mathrm{sid}$ so với các ngôi sao. Mặt Trời dịch về phía đông giữa các ngôi sao với tốc độ $2\pi/T_\mathrm{yr}$, cùng chiều với sự quay của Trái Đất. Vì vậy so với Mặt Trời, Trái Đất quay với tốc độ bằng hiệu của hai tốc độ đó, và một vòng quay so với Mặt Trời là một ngày mặt trời:
$$ \frac{1}{T_\mathrm{syn}} = \frac{1}{T_\mathrm{sid}} - \frac{1}{T_\mathrm{yr}} . $$ {#eq:sky-two-days}
Với $T_\mathrm{syn} = \qty{1}{d}$ và $T_\mathrm{yr} = \qty{365.2422}{d}$, năm của các mùa,
$$ T_\mathrm{sid} = \frac{T_\mathrm{syn}T_\mathrm{yr}}{T_\mathrm{yr} + T_\mathrm{syn}} = \frac{\qty{1}{d} \times \qty{365.2422}{d}}{\qty{366.2422}{d}} = \qty{0.9972696}{d} = \qty{86164.09}{s} . $$
Trong một năm, Trái Đất quay 366,2422 vòng so với các ngôi sao, còn Mặt Trời chỉ đi qua kinh tuyến trời 365,2422 lần. Một vòng quay đã được dùng hết cho chuyến đi quanh Mặt Trời. Năm của các mùa được tính từ điểm xuân phân, điểm này trôi chậm giữa các ngôi sao (@sec:sky-moving-axis). Vì vậy, nói chặt chẽ, đây là vòng quay so với điểm xuân phân; vòng quay so với các ngôi sao dài hơn $\qty{0.008}{s}$.
:::

Chỉ số dưới của $T_\mathrm{syn}$ là viết tắt của synodic, tức giao hội: một chu kì giao hội được đo so với Mặt Trời, vốn dịch chuyển, chứ không phải so với các ngôi sao. Chương 3 dùng @eq:sky-two-days dưới cùng dạng này cho các hành tinh, mà chu kì giao hội của chúng là thời gian giữa hai lần trở lại cùng một vị trí so với Mặt Trời.

::: example ex:sky-orbit-speed (Bốn phút từ tốc độ của Trái Đất)
Trái Đất chuyển động trên quỹ đạo với tốc độ $v = \qty{29.78}{km/s}$, ở khoảng cách $r = \const[4]{au} = \qty{1.496e8}{km}$ tính từ Mặt Trời. Tốc độ góc của nó quanh Mặt Trời là
$$ \omega = \frac{v}{r} = \frac{\qty{29.78}{km/s}}{\qty{1.496e8}{km}} = \qty{1.991e-7}{rad/s} , $$
tức là $\omega\,\Delta t_\mathrm{d} = \qty{1.991e-7}{rad/s} \times \qty{86400}{s} = \qty{0.01720}{rad}$, hay $\qty{0.9854}{°}$, trong một ngày. Trái Đất quay $\qty{360}{°}$ trong $\qty{86164}{s}$, nên nó quay thêm góc này trong
$$ \Delta t = \frac{\qty{0.9854}{°}}{\qty{360}{°}} \times \qty{86164}{s} = \qty{235.9}{s} , $$
tức 3 phút 56 giây. Riêng tốc độ trên quỹ đạo đã cho ra hiệu của hai loại ngày.
:::

Bầu trời quay $\qty{360}{°}$ trong một ngày sao, nên nó quay $\qty{15.04}{°}$ trong một giờ của đồng hồ chúng ta. Một giờ sao, tức một phần 24 của ngày sao, dài 59 phút 50,17 giây, và đồng hồ của các vì sao đếm được 1,002738 giờ sao trong mỗi giờ của đồng hồ chúng ta. Trong một tháng, nó chạy nhanh hơn khoảng hai giờ, và trong một năm, nhanh hơn trọn một ngày.

## Giờ sao

Muốn đọc đồng hồ của các vì sao, ta cần theo dõi một điểm trên bầu trời. Hãy lấy điểm xuân phân, điểm quay cùng các ngôi sao, và xét góc giờ của nó. Đó là **giờ sao** $\theta_\mathrm{L}$ của địa điểm, tức giờ sao địa phương. Giờ sao bằng 0 h khi điểm xuân phân đi qua kinh tuyến trời, và tăng thêm 24 h trong một ngày sao. Theo @eq:sky-hour-angle, một ngôi sao đi qua kinh tuyến trời của bạn khi giờ sao địa phương bằng xích kinh của nó. Vì vậy chỉ cần biết giờ sao địa phương, bạn biết ngay những ngôi sao nào đang ở trên kinh tuyến trời: những sao có xích kinh bằng nó.

Hai nơi ở hai kinh độ khác nhau có kinh tuyến trời khác nhau, nên giờ sao của chúng khác nhau. Ở Greenwich, tại kinh độ 0, giờ sao là $\theta_\mathrm{G}$. Ở một nơi có kinh độ $\Lambda$ về phía đông Greenwich, kinh tuyến trời lệch về phía đông so với kinh tuyến trời của Greenwich một góc $\Lambda$, và điểm xuân phân tới đó sớm hơn, nên
$$ \theta_\mathrm{L} = \theta_\mathrm{G} + \Lambda , $$ {#eq:sky-lst}
với $\Lambda$ tính bằng giờ: $\qty{15}{°}$ kinh độ là một giờ.

$\theta_\mathrm{G}$ lấy ở đâu ra? Giờ sao Greenwich phụ thuộc vào ngày tháng và vào giờ quốc tế, UT, tức giờ mặt trời trung bình ở Greenwich. Các niên giám và chương trình `skychart` tính nó từ một công thức của Hiệp hội Thiên văn Quốc tế, mà Meeus cho dưới dạng dùng được với máy tính bỏ túi [@meeus1998, Chapter 12]. Lúc 0 h UT ngày 1 tháng 1 năm 2027, nó bằng 6,6948 h. Sau đó nó tăng thêm 1,002738 giờ sao trong mỗi giờ UT.

::: example ex:sky-lst-hanoi (Giờ sao địa phương ở Hà Nội)
Tìm giờ sao địa phương ở Hà Nội lúc 20:00 ngày 1 tháng 1 năm 2027. Hà Nội dùng giờ của múi giờ UTC+7, nên 20:00 ở đó là 13:00 UT. Giờ sao Greenwich lúc 0 h UT là $\theta_0 = \qty{6.6948}{h}$, và sau $t = \qty{13}{h}$ nó bằng
$$ \theta_\mathrm{G} = \theta_0 + 1.002738\,t = \qty{6.6948}{h} + \qty{13.0356}{h} = \qty{19.7304}{h} . $$
Hà Nội ở kinh độ $\qty{105.854}{°}$ Đ, tức $\Lambda = \qty{7.0569}{h}$. Theo @eq:sky-lst,
$$ \theta_\mathrm{L} = \qty{19.7304}{h} + \qty{7.0569}{h} = \qty{26.7873}{h} , $$
và bớt đi trọn một ngày 24 h, ta được $\theta_\mathrm{L} = \qty{2.7873}{h}$, tức 2 giờ 47 phút 14 giây. Những ngôi sao có xích kinh gần 2 giờ 47 phút đang ở trên kinh tuyến trời của Hà Nội: Mirfak, ở xích kinh 3 giờ 26 phút, đi qua kinh tuyến trời khoảng 39 phút sau đó, ở cao phía bắc.
:::

::: example ex:sky-sirius-transit (Khi nào Sirius đi qua kinh tuyến trời)
Trong cùng đêm đó, khi nào Sirius đi qua kinh tuyến trời của Hà Nội? Xích kinh tại ngày đó của nó là $\alpha = \qty{6.7727}{h}$. Lúc 20:00, giờ sao địa phương là $\qty{2.7873}{h}$, nên đồng hồ sao còn phải chạy thêm $\Delta\theta = \qty{6.7727}{h} - \qty{2.7873}{h} = \qty{3.9854}{h}$. Đồng hồ sao chạy nhanh gấp 1,002738 lần đồng hồ của chúng ta, nên việc này mất
$$ \Delta t = \frac{\Delta\theta}{1.002738} = \frac{\qty{3.9854}{h}}{1.002738} = \qty{3.9745}{h} , $$
tức 3 giờ 58,5 phút. Sirius đi qua kinh tuyến trời lúc 23:58:28, ngay trước nửa đêm, ở độ cao $\qty{52.22}{°}$ (@sec:sky-coordinates). Một tháng sau, nó đi qua sớm hơn khoảng hai giờ, vào khoảng 22:00.
:::

@fig:sky-transit-year theo dõi thời điểm Sirius qua kinh tuyến trời trong suốt một năm. Thời điểm đó sớm đi 3 phút 56 giây mỗi ngày và đi trọn một vòng đồng hồ trong một năm.

::: figure fig:sky-transit-year {fig=a1-01-transit-year width=0.9}
Thời điểm Sirius qua kinh tuyến trên ở Hà Nội, theo giờ của múi giờ UTC+7, cho mỗi ngày của năm 2027, từ `skychart`. Nó sớm hơn 3 phút 56 giây mỗi ngày. Các chấm đánh dấu những lần qua kinh tuyến xảy ra vào ban đêm, khi Mặt Trời ở dưới đường chân trời; từ khoảng ngày 1 tháng 4 đến đầu tháng 10, Sirius đi qua kinh tuyến trời vào ban ngày.
:::

## Múi giờ

Giờ mặt trời của một nơi là góc giờ của Mặt Trời cộng thêm 12 h, để ngày bắt đầu vào nửa đêm. Vậy mỗi kinh tuyến có giờ mặt trời riêng, và trước khi có đường sắt, mỗi thị trấn giữ giờ riêng của mình. Nhưng tàu hỏa không thể chạy theo một giờ khác ở mỗi thị trấn. Ngày nay mỗi quốc gia dùng giờ mặt trời trung bình của một kinh tuyến, cách Greenwich một số nguyên giờ. Việt Nam dùng UTC+7, giờ mặt trời trung bình của kinh tuyến $\qty{105}{°}$ Đ.

Một nơi ở phía đông kinh tuyến đó thấy Mặt Trời trung bình đi qua kinh tuyến của mình trước 12:00 trên đồng hồ, sớm 4 phút cho mỗi độ. Hà Nội ở phía đông $\qty{0.85}{°}$, nên giữa trưa trung bình của nó là lúc 11:56,6. Thành phố Hồ Chí Minh, ở $\qty{106.70}{°}$ Đ, có giữa trưa trung bình lúc 11:53,2, và Điện Biên Phủ, ở $\qty{103.02}{°}$ Đ, lúc 12:07,9. @fig:sky-time-zone cho thấy cả nước.

::: figure fig:sky-time-zone {fig=a1-01-time-zone width=0.8}
Thời điểm giữa trưa mặt trời trung bình trên đồng hồ của múi giờ UTC+7 theo kinh độ, cho sáu địa điểm ở Việt Nam. Đường thẳng có độ dốc 4 phút cho mỗi độ, và nó cắt mức 12:00 tại kinh tuyến $\qty{105}{°}$ Đ của múi giờ.
:::

## Phương trình thời gian

Đồng hồ mặt trời và đồng hồ thường không khớp nhau, vì Mặt Trời thật không đi qua kinh tuyến trời đúng lúc giữa trưa trung bình. Đồng hồ mặt trời chỉ giờ của Mặt Trời thật, tức giờ mặt trời thực, và nó chạy nhanh hoặc chậm tới một phần tư giờ so với đồng hồ thường. Hiệu số, giờ mặt trời thực trừ giờ mặt trời trung bình, là **phương trình thời gian** $E_t$, @fig:sky-eqtime. Chữ "phương trình" là một từ cũ và ở đây có nghĩa là số hiệu chính.

::: figure fig:sky-eqtime {fig=a1-01-eqtime width=1}
Phương trình thời gian trong năm 2027, giờ mặt trời thực trừ giờ mặt trời trung bình, từ `skychart` (đường đậm). Nó nhỏ nhất, $\qty{-14.2}{min}$, vào ngày 11 tháng 2 và lớn nhất, $\qty{16.4}{min}$, vào ngày 3 tháng 11, và nó bằng không bốn lần mỗi năm, vào khoảng ngày 15 tháng 4, 13 tháng 6, 1 tháng 9 và 25 tháng 12. Các đường mảnh là hai phần của nó: phần do quỹ đạo hình elip, với một chu kì trong một năm, và phần do trục nghiêng, với hai chu kì.
:::

Vì sao Mặt Trời thật lúc nhanh lúc chậm? @fig:sky-eqtime cho thấy phương trình thời gian trong năm 2027, và đường cong này có hai nguyên nhân.

- *Quỹ đạo là một elip.* Trái Đất chuyển động nhanh nhất ở điểm cận nhật vào đầu tháng 1, nên khi đó Mặt Trời dịch về phía đông giữa các ngôi sao nhanh nhất. Khi đó mỗi ngày mặt trời dài hơn giá trị trung bình một chút, và Mặt Trời tụt lại sau Mặt Trời trung bình. Nếu chỉ có phần này, nó sẽ dao động giữa khoảng $\pm\qty{7.7}{min}$ một lần mỗi năm.
- *Trục bị nghiêng.* Mặt Trời chuyển động dọc theo hoàng đạo (@sec:sky-sun-year), vốn nghiêng so với xích đạo trời, nhưng thời gian được đo bằng góc giờ, dọc theo xích đạo. Gần các điểm phân, chuyển động của Mặt Trời nghiêng so với xích đạo, nên phần được tính là chuyển động theo xích kinh ít hơn. Gần các điểm chí, nó chạy song song với xích đạo, trên một đường tròn nhỏ hơn của mặt cầu, nên phần được tính nhiều hơn. Nếu chỉ có phần này, nó sẽ dao động giữa khoảng $\pm\qty{9.9}{min}$ hai lần mỗi năm.

Cộng hai phần lại, ta được đường cong. Từ đó bạn tìm được giờ đồng hồ của giữa trưa thật ở một nơi: nó bằng giữa trưa trung bình của nơi đó trừ đi phương trình thời gian. Ở Hà Nội, giữa trưa thật là lúc 11:56,6 + 14,2 phút = 12:10,8 vào ngày 11 tháng 2, và lúc 11:56,6 − 16,4 phút = 11:40,2 vào ngày 3 tháng 11.

Nếu bạn chụp ảnh Mặt Trời vào cùng một giờ đồng hồ mỗi ngày trong một năm, các ảnh không đứng yên ở một chỗ. Chúng vẽ nên một hình số tám, gọi là [analemma]{.idx}, @fig:sky-analemma. Chiều cao của hình đến từ xích vĩ của Mặt Trời, thay đổi theo mùa (@sec:sky-sun-year). Chiều rộng của hình đến từ phương trình thời gian: một Mặt Trời đi trước 16 phút thì lệch về phía tây $\qty{4}{°}$ so với chỗ của Mặt Trời trung bình.

::: figure fig:sky-analemma {fig=a1-01-analemma width=0.6}
Analemma của Hà Nội: vị trí của Mặt Trời lúc 12:00 giờ trung bình địa phương vào mỗi ngày của năm 2027, từ `skychart`, với ngày đầu tiên của mỗi tháng được đánh dấu. Hướng bắc là phía thiên đỉnh; đỉnh của hình số tám ứng với tháng 6, gần thiên đỉnh, và đáy ứng với tháng 12, ở độ cao $\qty{45.5}{°}$. Hai vòng không đều nhau vì hai phần của phương trình thời gian có chu kì khác nhau. Góc theo hướng đông tây được kéo giãn khoảng năm lần.
:::

::: check chk:sky-time
1. Một ngôi sao mọc lúc 21:00 tối nay. Sau 30 ngày, nó mọc vào khoảng mấy giờ?
2. Giờ sao địa phương là 6 giờ 45 phút. Ngôi sao sáng nào của mục này đang ở trên kinh tuyến trời?
3. Vào ngày nào trong năm 2027, một đồng hồ mặt trời chạy nhanh nhất so với đồng hồ thường? Nhanh bao nhiêu?
:::
