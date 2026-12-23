---
title: Các ngôi sao chuyển động
source: content/A1-astronomy/06-distances-to-the-stars/04-dst-motions.md
source_hash: "9aa40082"
translator: agent:m1ch12
reviewed_by: ""
---

Các ngôi sao được gọi là định tinh, và trong một đời người hình dạng của các chòm sao không thay đổi, vậy mà mỗi ngôi sao đều chuyển động trong không gian. Từ Mặt Trời ta thấy hai phần của chuyển động đó, một phần ngang qua bầu trời và một phần dọc theo đường ngắm. Ghép lại, hai phần này cho vận tốc của ngôi sao. Chúng cho thấy các ngôi sao của cụm Hyades chuyển động như một khối, và cả Mặt Trời cũng chuyển động.

## Chuyển động riêng

Góc mà một ngôi sao dịch đi trên bầu trời trong một năm gọi là **chuyển động riêng** $\mu$ của nó. Nó được tính bằng giây cung hoặc mili giây cung trên năm, và Gaia đo nó cùng với thị sai (@sec:dst-gaia). Qua các năm, ngôi sao dịch theo một đường thẳng trên bầu trời, và thị sai thêm vào đường này một elip nhỏ mỗi năm một lần. Gaia cho hai thành phần của chuyển động riêng, về phía đông và về phía bắc. Khi đó $\mu$ là căn bậc hai của tổng bình phương của chúng.

Năm 1916, E. E. Barnard tìm thấy một ngôi sao mờ trong chòm Xà Phu có chuyển động riêng lớn [@barnard1916]. Trong Gaia DR3, sao Barnard dịch $-801{,}6$ mas mỗi năm về phía đông và $10\,362{,}4$ mas mỗi năm về phía bắc. Vậy $\mu = 10\,393$ mas/năm, tức $\qty{10.39}{″}$ mỗi năm [@vallenari2023]. Nó đi gần như thẳng về phía bắc, hơi lệch về phía tây. Trong 20 năm nó dịch $\qty{208}{″}$, @fig:dst-barnard, và nó đi hết bề rộng của Mặt Trăng tròn, khoảng $\qty{1800}{″}$, trong 173 năm. Thị sai của nó là 547,0 mas, nên nó ở cách ta $\qty{1.828}{pc}$.

::: figure fig:dst-barnard {fig=a1-06-barnard width=0.5}
Sao Barnard (màu nhấn) cứ 5 năm một lần từ 2006 đến 2026, trên nền các sao có $G < 18$ trong một trường vuông cạnh $\qty{6}{′}$, phía bắc ở trên và phía đông ở bên trái. Các vị trí được tính từ vị trí và chuyển động riêng của nó trong Gaia DR3 [@vallenari2023], dọc theo một đường thẳng. Elip hằng năm do thị sai của nó, $\qty{0.55}{″}$, quá nhỏ để thấy ở tỉ lệ này, và chuyển động của các sao khác cũng vậy.
:::

## Vận tốc tiếp tuyến

Chuyển động riêng là một góc trên năm, nên để đổi nó thành một tốc độ, ta cần khoảng cách. Tốc độ của một ngôi sao theo phương vuông góc với đường ngắm là **vận tốc tiếp tuyến** $v_\mathrm{t}$ của nó.

::: derivation der:dst-tangential (Hệ số 4,74)
Một ngôi sao ở khoảng cách $d$ chuyển động vuông góc với đường ngắm với tốc độ $v_\mathrm{t}$. Trong thời gian $t$ nó đi được $v_\mathrm{t} t$, và nhìn từ Mặt Trời bước dịch này tạo thành góc nhỏ $\mu t = v_\mathrm{t} t/d$ tính bằng radian. Bây giờ đo $d$ bằng parsec và $\mu$ bằng giây cung trên năm. Một parsec là khoảng cách mà ở đó 1 au chắn một góc $\qty{1}{″}$ (@eq:dst-parsec). Vậy một ngôi sao cách $d$ parsec đi được 1 au trong một năm có $\mu = 1/d$ giây cung trên năm, và tổng quát $v_\mathrm{t} = \mu d$ tính bằng au trên năm. Một au trong một năm Julius gồm $\qty{31557600}{s}$ là
$$ \frac{\const[full]{au}}{\qty{31557600}{s}} = \qty{4740.5}{m/s} = \qty{4.74}{km/s} . $$
Vậy
$$ v_\mathrm{t} = 4.74\,\mu d , $$ {#eq:dst-tangential}
với $\mu$ tính bằng giây cung trên năm, $d$ bằng parsec và $v_\mathrm{t}$ bằng kilômét trên giây. Với $d = 1/\varpi$, cùng quy tắc đó thành $v_\mathrm{t} = 4{,}74\,\mu/\varpi$, với $\mu$ tính bằng mas/năm và $\varpi$ bằng mas.
:::

::: example ex:dst-barnard-vt (Sao Barnard đi ngang bầu trời nhanh đến đâu)
Sao Barnard có $\mu = \qty{10.393}{″}$ mỗi năm và $d = \qty{1.828}{pc}$ trong Gaia DR3 [@vallenari2023]. Tìm vận tốc tiếp tuyến của nó.

Theo @eq:dst-tangential,
$$ v_\mathrm{t} = 4.74 \times 10.393 \times 1.828\ \mathrm{km/s} = \qty{90.1}{km/s} . $$
Con số này gấp ba tốc độ của Trái Đất trên quỹ đạo quanh Mặt Trời, $\qty{29.8}{km/s}$. Vậy mà ngôi sao chỉ dịch $\qty{10.4}{″}$ mỗi năm trên bầu trời, vì nó ở cách ta $\qty{377000}{au}$.
:::

## Vận tốc xuyên tâm

Chuyển động riêng chỉ cho thấy chuyển động ngang qua bầu trời. Chuyển động dọc theo đường ngắm, về phía Mặt Trời hay ra xa nó, là *vận tốc xuyên tâm* $v_\mathrm{r}$. Chương 5 đo nó từ dịch chuyển Doppler của các vạch trong phổ của ngôi sao. Nó dương với một ngôi sao đi ra xa và âm với một ngôi sao đi lại gần. Khác với vận tốc tiếp tuyến, nó không cần khoảng cách: độ dịch cho tốc độ bằng kilômét trên giây. Gaia DR3 cho vận tốc xuyên tâm của hơn 33 triệu ngôi sao [@vallenari2023]. Với sao Barnard, $v_\mathrm{r} = \qty{-110.47}{km/s}$, nên ngôi sao đang đi lại gần.

## Vận tốc không gian

Hai thành phần vuông góc với nhau, @fig:dst-velocity-triangle. Vận tốc của ngôi sao đối với Mặt Trời là **vận tốc không gian** $v$ của nó. Độ lớn của nó là
$$ v = \sqrt{v_\mathrm{r}^2 + v_\mathrm{t}^2} , $$ {#eq:dst-space-velocity}
và nó hợp với đường ngắm góc $\theta$, với $\tan\theta = v_\mathrm{t}/\lvert v_\mathrm{r}\rvert$. Với một ngôi sao đi ra xa, $\theta$ được đo từ đường ngắm theo hướng ra xa Mặt Trời. Với một ngôi sao đi lại gần, nó được đo theo hướng về phía Mặt Trời.

::: figure fig:dst-velocity-triangle {fig=a1-06-velocity-triangle width=0.8 interactive=dst-space-velocity}
Vận tốc của một ngôi sao ở khoảng cách $d$, hình phác không theo tỉ lệ. Vận tốc không gian $v$ (màu nhấn) tách thành vận tốc xuyên tâm $v_\mathrm{r}$ dọc theo đường ngắm và vận tốc tiếp tuyến $v_\mathrm{t}$ vuông góc với nó. Góc $\theta$ nằm giữa $v$ và đường ngắm. Trong một năm, nhìn từ Mặt Trời, ngôi sao dịch trên bầu trời một góc $\mu$.
:::

::: example ex:dst-space-velocity (Vận tốc không gian của sao Barnard)
Sao Barnard có $v_\mathrm{r} = \qty{-110.47}{km/s}$ và $v_\mathrm{t} = \qty{90.1}{km/s}$ (@ex:dst-barnard-vt). Tìm vận tốc không gian và hướng của nó.

Theo @eq:dst-space-velocity,
$$ v = \sqrt{(\qty{110.47}{km/s})^2 + (\qty{90.1}{km/s})^2} = \qty{142.6}{km/s} . $$
Góc so với đường ngắm là $\theta = \arctan(90{,}1/110{,}47) = \qty{39.2}{°}$, về phía Mặt Trời, vì $v_\mathrm{r}$ âm. Ngôi sao tiến về phía ta theo một đường xiên, và @exr:dst-barnard-close tìm xem nó đến gần ta đến đâu.
:::

## Một cụm sao chuyển động cùng nhau

Các ngôi sao của một cụm có gần như cùng một vận tốc không gian. Khi đó đường đi của chúng trong không gian song song với nhau, và các đường song song nhìn theo phối cảnh gặp nhau tại một điểm, như hai thanh ray của một đường sắt dài và thẳng. Trên bầu trời, chuyển động riêng của các thành viên đều hướng về điểm đó, *điểm hội tụ*, @fig:dst-hyades-sky. Hướng của nó là hướng của vận tốc của cụm.

Hãy xét 514 thành viên của cụm Hyades có thị sai trong Gaia DR3. Hướng gần nhất với mọi đường tròn lớn của chuyển động riêng của chúng ở xích kinh $\qty{97.3}{°}$ và xích vĩ $\qty{7.0}{°}$. Các đường tròn lớn của từng ngôi sao đi qua cách nó $\qty{0.9}{°}$ (căn quân phương). Gaia DR2 cho $\qty{97.5}{°}$ và $\qty{6.8}{°}$ [@babusiaux2018].

::: figure fig:dst-hyades-sky {fig=a1-06-hyades-sky width=1}
Cụm Hyades trên bầu trời theo Gaia DR3 [@babusiaux2018; @vallenari2023], phía bắc ở trên và phía đông ở bên trái, trên một bản đồ vẽ mọi đường tròn lớn thành đường thẳng. Các chấm là 514 thành viên có thị sai. Các mũi tên là đường đi của 63 thành viên sáng hơn $G = 8$ trong 80 000 năm với chuyển động riêng hiện nay của chúng. Các đường nét đứt kéo dài đường đi của 8 sao sáng nhất. Tất cả đều hướng về điểm hội tụ (dấu chữ thập), ở xích kinh $\qty{97.3}{°}$ và xích vĩ $\qty{7.0}{°}$. Thanh thước dài $\qty{5}{°}$ ở gần giữa bản đồ.
:::

Tâm của cụm cách điểm hội tụ $\qty{30.5}{°}$, nên vận tốc của cụm hợp với đường ngắm góc $\theta = \qty{30.5}{°}$. 334 thành viên có vận tốc xuyên tâm trong DR3 có trung bình $v_\mathrm{r} = \qty{39.42}{km/s}$, nên @fig:dst-velocity-triangle cho tốc độ của cụm:
$$ v = \frac{v_\mathrm{r}}{\cos\theta} = \frac{\qty{39.42}{km/s}}{\cos(\qty{30.5}{°})} = \qty{45.7}{km/s} . $$
Gaia DR2 tìm được $\qty{46.4}{km/s}$ từ vận tốc đầy đủ của các thành viên [@babusiaux2018]. Thành phần tiếp tuyến, $v_\mathrm{t} = v_\mathrm{r}\tan\theta = \qty{23.2}{km/s}$, cũng cho khoảng cách của từng ngôi sao từ chuyển động riêng của nó theo @eq:dst-tangential, hoàn toàn không cần thị sai. @exr:dst-moving-cluster làm điều này cho một ngôi sao.

## Mặt Trời cũng chuyển động

Mặt Trời có chuyển động riêng của nó giữa các ngôi sao ở gần. Năm 1783, William Herschel kết luận từ chuyển động riêng của các ngôi sao rằng Mặt Trời đi về phía chòm Vũ Tiên [@herschel1783]. Các ngôi sao phía trước Mặt Trời có vẻ tản ra khỏi điểm đó, và những ngôi sao phía sau có vẻ khép lại. Hàng cây hai bên đường cũng như thế đối với người lái xe.

Chuẩn nghỉ địa phương là một quỹ đạo tròn quanh tâm Thiên Hà tại vị trí của Mặt Trời. Schönrich, Binney và Dehnen cho chuyển động của Mặt Trời đối với chuẩn nghỉ này. Chuyển động đó là $\qty{11.1}{km/s}$ về phía tâm Thiên Hà, $\qty{12.24}{km/s}$ theo chiều quay của Thiên Hà và $\qty{7.25}{km/s}$ về phía cực bắc của nó [@schoenrich2010]. Gộp lại, chúng cho $\qty{18.0}{km/s}$ về phía kinh độ thiên hà $\qty{47.8}{°}$ và vĩ độ $\qty{23.7}{°}$. Đó là xích kinh $\qty{267}{°}$ và xích vĩ $\qty{23}{°}$, trong chòm Vũ Tiên, nơi Herschel đã đặt nó. Mọi vận tốc không gian ở đây đều đo đối với Mặt Trời, nên chúng chứa cả chuyển động của Mặt Trời lẫn chuyển động của ngôi sao.

::: check chk:dst-motions
1. Hai ngôi sao có cùng chuyển động riêng, và một ngôi sao ở xa gấp đôi ngôi sao kia. Vận tốc tiếp tuyến của chúng so với nhau thế nào?
2. Một ngôi sao có $v_\mathrm{r} = 0$. Nó có chuyển động đối với Mặt Trời không?
3. Vì sao vận tốc xuyên tâm không cần khoảng cách, còn vận tốc tiếp tuyến thì cần?
:::
