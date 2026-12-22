---
title: Thủy triều và ngày dài thêm
source: content/A1-astronomy/02-earth-moon-and-sun/05-ems-tides-and-day.md
source_hash: "ca0c87d7"
translator: agent:m1ch12
reviewed_by: ""
---

Vì sao nước biển lên xuống hai lần mỗi ngày? Mặt Trăng và Mặt Trời không chỉ tạo ra những cái bóng. Lực hút của chúng khác nhau từ phía này sang phía kia của Trái Đất, và sự chênh lệch đó tạo ra thủy triều. M1 suy ra gia tốc thủy triều và hai chỗ phình thủy triều của biển. Mục này nhắc lại các kết quả đó và theo dõi thủy triều qua các pha và các khoảng cách của năm 2027. Rồi nó quay ngược lại hàng trăm triệu năm, về thời mà ngày còn ngắn hơn.

## Thủy triều của Mặt Trăng và Mặt Trời

Vì sao Mặt Trăng nhỏ bé lại tạo ra thủy triều lớn hơn Mặt Trời? Gia tốc thủy triều của vật có khối lượng $M$ ở khoảng cách $d$ là một hiệu. Đó là lực hút tại một điểm của Trái Đất trừ đi lực hút tại tâm (M1, @eq:tidal-force). Trên đường thẳng hướng tới vật, ở bề mặt, gia tốc này bằng $2GMR/d^3$ (M1, @eq:tidal-acceleration). Nó giảm theo lập phương của khoảng cách. Mặt Trời hút Trái Đất mạnh gấp 180 lần Mặt Trăng, nhưng nó ở xa hơn khoảng 390 lần, đúng tỉ số của @sec:ems-moon-and-sun-distance. Vì vậy gia tốc thủy triều của nó chỉ bằng $1/2{,}18$ gia tốc thủy triều của Mặt Trăng (M1, @ex:moon-sun-tides).

Mỗi vật tạo ra hai chỗ phình thủy triều của biển, một chỗ hướng về phía nó và một chỗ ở phía bên kia (M1, @sec:two-bulges). Lấy một đại dương đi theo lực thủy triều ở từng thời điểm. Biên độ triều của nó từ nước lớn đến nước ròng là $\qty{0.538}{m}$ với Mặt Trăng và $\qty{0.247}{m}$ với Mặt Trời (M1, @eq:equilibrium-tide). Lúc trăng non và trăng tròn, các chỗ phình của hai vật thẳng hàng, và hai biên độ cộng lại thành $\qty{0.785}{m}$: đó là một lần triều cường. Lúc trăng thượng huyền và trăng hạ huyền, chúng vuông góc với nhau, và biên độ là hiệu, $\qty{0.291}{m}$: đó là một lần triều kém (M1, @fig:spring-neap). Như vậy các pha của @sec:ems-phases cũng là nhịp của thủy triều: hai lần triều cường và hai lần triều kém trong mỗi tháng giao hội.

## Thủy triều trong năm 2027

Thủy triều thay đổi bao nhiêu trong năm? Các con số của M1 dùng các khoảng cách trung bình. Khoảng cách thực thay đổi, và thủy triều thay đổi theo lập phương của chúng. Trong hai năm 2026 và 2027, khoảng cách tới Mặt Trăng thay đổi từ $\qty{356660}{km}$ đến $\qty{406600}{km}$, nên gia tốc thủy triều của nó thay đổi theo hệ số
$$ \left(\frac{\qty{406600}{km}}{\qty{356660}{km}}\right)^3 = 1.48 . $$
Khoảng cách tới Mặt Trời thay đổi 3,4 phần trăm trong một năm, và thủy triều của nó thay đổi 11 phần trăm.

Hai thủy triều cộng lại thế nào? Hai chỗ phình của mỗi vật có chu kì bằng nửa ngày Mặt Trăng và nửa ngày mặt trời. Thủy triều tổng là tổng của hai sóng có độ lệch pha $2E$, bằng hai lần góc ly giác của Mặt Trăng. Với các biên độ $h_M$ và $h_\odot$ của hai vật, biên độ của thủy triều tổng là
$$ h = \sqrt{h_M^2 + h_\odot^2 + 2h_Mh_\odot\cos 2E} , $$ {#eq:ems-tide-sum}
bằng $h_M + h_\odot$ lúc trăng non và trăng tròn, khi $E = 0$ hoặc $\qty{180}{°}$, và bằng $h_M - h_\odot$ lúc trăng thượng huyền và trăng hạ huyền. @fig:ems-tide-range áp dụng @eq:ems-tide-sum với các khoảng cách và các góc ly giác của năm 2027 lấy từ JPL Horizons, mỗi biên độ của M1 được nhân theo tỉ lệ $1/d^3$.

::: figure fig:ems-tide-range {fig=a1-02-tide-range width=1}
Biên độ của thủy triều cân bằng trong năm 2027, từ @eq:ems-tide-sum với các khoảng cách và góc ly giác của Mặt Trăng sau mỗi 6 giờ lấy từ JPL Horizons. Biên độ của Mặt Trăng và của Mặt Trời là các giá trị của M1, $\qty{0.538}{m}$ và $\qty{0.247}{m}$ ở các khoảng cách trung bình, nhân theo tỉ lệ $1/d^3$. Các dấu ở phía trên là các lần trăng non và trăng tròn, các dấu ở phía dưới là các lần Mặt Trăng ở điểm cận địa. Biên độ lớn nhất, $\qty{0.93}{m}$ vào ngày 22 tháng 1, rơi vào một lần trăng tròn khoảng 14 giờ sau một lần Mặt Trăng ở điểm cận địa; biên độ nhỏ nhất, $\qty{0.21}{m}$ vào ngày 6 tháng 11, rơi vào một lần trăng bán nguyệt gần điểm viễn địa. Mô hình đặt Mặt Trăng và Mặt Trời trên xích đạo và bỏ qua xích vĩ của chúng.
:::

Những lần triều cường lớn nhất đến khi trăng non hoặc trăng tròn rơi vào gần lúc Mặt Trăng ở điểm cận địa. Năm 2027, trăng tròn ngày 22 tháng 1 đến khoảng 14 giờ sau một lần điểm cận địa, khi Mặt Trăng đi qua cách Trái Đất $\qty{357300}{km}$. Nó cũng đến ba tuần sau khi Trái Đất qua điểm cận nhật. Khi đó biên độ của thủy triều cân bằng là $\qty{0.93}{m}$, lớn hơn 18 phần trăm so với triều cường trung bình của M1. Lần triều kém nhỏ nhất, ngày 6 tháng 11, có biên độ $\qty{0.21}{m}$. Ở các cảng thực, biên độ triều lớn hơn nhiều lần, và các đại dương đáp ứng với hai chu kì theo cách riêng (M1, @fig:tide-gauge-record). Nhưng nhịp của @fig:ems-tide-range, hai lần triều cường mỗi tháng và những lần lớn hơn ở gần điểm cận địa, chính là nhịp của các bảng thủy triều.

## Mặt Trăng lùi ra xa

Vì sao ngày đang dài thêm? Trái Đất tự quay nhanh hơn Mặt Trăng đi quanh nó. Vì thế ma sát của biển kéo các chỗ phình đi trước đường thẳng nối tới Mặt Trăng (M1, @fig:tidal-braking). Lực hút của Mặt Trăng lên chỗ phình phía gần làm chậm sự tự quay của Trái Đất. Lực hút của chỗ phình lên Mặt Trăng đẩy Mặt Trăng đi nhanh hơn trên quỹ đạo, và Mặt Trăng lùi ra xa. Phép đo khoảng cách Mặt Trăng bằng laser (@sec:ems-moon-and-sun-distance) đo được tốc độ này: $\qty{38.30}{mm}$ mỗi năm [@williams2016]. Do thủy triều, ngày dài thêm khoảng $\qty{2.3}{ms}$ mỗi thế kỉ. Khi cộng thêm các nguyên nhân khác, ngày dài thêm trung bình $\qty{1.8}{ms}$ mỗi thế kỉ kể từ năm 720 TCN, theo các ghi chép cổ về nhật thực và nguyệt thực (M1, @sec:length-of-the-day; [@stephenson2016]). Các lần thực của @sec:ems-eclipses có thêm một công dụng ở đây: nơi người xưa nhìn thấy một lần thực cho biết Trái Đất đã quay được bao xa.

## Ngày trong quá khứ

Vài miligiây mỗi thế kỉ, qua hàng trăm triệu năm, cộng lại thành một lượng lớn. Chúng ta có đo được độ dài ngày của quá khứ xa xôi không? Có hai loại đá ghi lại điều đó.

San hô tạo ra một lớp vôi mỏng mỗi ngày, và các lớp này dày lên rồi mỏng đi theo mùa. Năm 1963, John Wells đếm các vạch ngày trong các dải năm của san hô hóa thạch lấy từ New York và Ontario. Các san hô này thuộc kỉ Devon giữa, khoảng 390 triệu năm trước. San hô kỉ Devon cho từ 385 đến 410 vạch, "thường vào khoảng 400" [@wells1963].

Độ dài của năm tính bằng giờ phụ thuộc vào quỹ đạo của Trái Đất, và thủy triều không làm thay đổi quỹ đạo đó. Vậy nếu một năm dài $\qty{8766}{h}$ có 400 ngày, thì mỗi ngày dài
$$ T_\mathrm{day} = \frac{\qty{8766}{h}}{400} = \qty{21.9}{h} . $$
Với 385 và 410 ngày, độ dài ngày nằm giữa $\qty{21.4}{h}$ và $\qty{22.8}{h}$.

Bản ghi thứ hai đến từ nhịp trầm tích thủy triều, những lớp bùn và cát do thủy triều để lại gần một bờ biển cổ. Ở Elatina, bang Nam Úc, những lớp đá khoảng 620 triệu năm tuổi cho thấy triều cường và triều kém của mỗi tháng và chu kì của năm. Nhà địa chất George E. Williams đã nghiên cứu chúng trong nhiều thập kỉ và tìm ra ý nghĩa của chúng đối với quỹ đạo của Mặt Trăng [@williams2000]. Chúng cho $13{,}1 \pm 0{,}1$ tháng giao hội và $400 \pm 7$ ngày trong một năm, một ngày dài $21{,}9 \pm \qty{0.4}{h}$, và Mặt Trăng ở khoảng cách bằng $0{,}965 \pm 0{,}005$ khoảng cách hiện nay. Ngày nay một năm có $365{,}2422/29{,}5306 = 12{,}37$ tháng giao hội. @fig:ems-lod-history đặt hai bản ghi này cạnh tốc độ do thủy triều ngày nay.

::: figure fig:ems-lod-history {fig=a1-02-lod-history width=0.9}
Độ dài ngày trong 650 triệu năm qua. Điểm có thanh sai số ở khoảng 390 triệu năm trước là san hô kỉ Devon của Wells, 385 đến 410 ngày một năm [@wells1963]. Điểm còn lại, cũng có thanh sai số, là bản ghi của nhịp trầm tích thủy triều ở Elatina, $21{,}9 \pm \qty{0.4}{h}$ vào 620 triệu năm trước [@williams2000]. Đường liền nét đi ngược từ hôm nay với tốc độ do thủy triều $\qty{2.3}{ms}$ mỗi thế kỉ, giữ không đổi. Đường đứt nét là tốc độ trung bình từ thời Elatina đến nay, $\qty{1.22}{ms}$ mỗi thế kỉ.
:::

::: example ex:ems-day-rate (Tốc độ trung bình của ngày dài thêm)
Ngày dài $\qty{21.9}{h}$ vào 620 triệu năm trước. Tìm tốc độ trung bình mà ngày dài thêm kể từ đó, tính bằng miligiây mỗi thế kỉ, và so sánh với tốc độ do thủy triều ngày nay, $\qty{2.3}{ms}$ mỗi thế kỉ.

Ngày đã dài thêm $\qty{24}{h} - \qty{21.9}{h} = \qty{2.1}{h} = \qty{7560}{s}$ trong $6{,}2 \times 10^6$ thế kỉ, nên tốc độ trung bình là
$$ \frac{\qty{7560}{s}}{6.2 \times 10^6} = \qty{1.22e-3}{s} = \qty{1.22}{ms} . $$
Tức là $\qty{1.22}{ms}$ mỗi thế kỉ. Với tốc độ ngày nay, $\qty{2.3}{ms}$ mỗi thế kỉ, ngày sẽ dài thêm $\qty{14260}{s} = \qty{3.96}{h}$, và 620 triệu năm trước nó sẽ chỉ dài $\qty{20.0}{h}$. Đá cho $21{,}9 \pm \qty{0.4}{h}$. Vậy tính trung bình, ngày dài thêm với tốc độ chỉ bằng khoảng một nửa tốc độ hiện nay.
:::

Mặt Trăng cũng kể cùng câu chuyện đó. Giả sử 620 triệu năm trước Mặt Trăng ở khoảng cách bằng 0,965 khoảng cách hiện nay. Khi đó nó đã lùi ra thêm $0{,}035 \times \qty{384400}{km} = \qty{13500}{km}$, với tốc độ trung bình $\qty{2.2}{cm}$ mỗi năm, so với $\qty{3.83}{cm}$ ngày nay [@williams2000; @williams2016]. Thủy triều ngày nay hãm Trái Đất nhanh hơn mức trung bình của quá khứ. Vì sao? Một lí do có thể là các đại dương. Ma sát của thủy triều phụ thuộc vào hình dạng và độ sâu của các bồn đại dương, vốn thay đổi khi các lục địa di chuyển [@williams2000].

::: check chk:ems-tides-and-day
1. Vì sao thủy triều lớn nhất lúc trăng non và trăng tròn, chứ không phải lúc trăng thượng huyền và trăng hạ huyền?
2. Vào ngày trăng tròn, Mặt Trăng ở cách Trái Đất $\qty{360000}{km}$. Thủy triều của nó lớn gấp bao nhiêu lần so với khi ở khoảng cách trung bình, $\qty{384400}{km}$?
3. Một hóa thạch cho thấy 420 vạch ngày trong một năm. Khi đó một ngày dài bao lâu?
:::
