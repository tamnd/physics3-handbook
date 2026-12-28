---
title: Năng lượng, công suất và đơn vị của chúng
source: content/B2-energy-and-environmental-physics/01-energy-in-numbers/01-enu-units.md
source_hash: "0c515f4a"
translator: agent
reviewed_by: ""
---

Thống kê năng lượng dùng rất nhiều đơn vị. Hoá đơn tiền điện tính bằng kilôoát giờ, nhãn thực phẩm bằng kilôcalo, còn báo cáo về cả thế giới bằng exajun hay tấn dầu. Tất cả đều đo cùng một đại lượng là năng lượng, và hệ số giữa chúng là những con số cố định. Mục này gom các hệ số đó lại, và đổi một năng lượng trải ra trong một ngày hay một năm thành một công suất.

## Năng lượng và công suất

Năng lượng là cái mà một lực truyền đi khi nó thực hiện công, hay cái truyền dưới dạng nhiệt từ vật nóng sang vật lạnh. Đơn vị của nó là jun. Công suất là tốc độ truyền năng lượng (M1, @def:power). Một lượng năng lượng $\Delta E$ truyền trong thời gian $\Delta t$ có công suất trung bình $P = \Delta E/\Delta t$ (S15, @eq:pwr-power), đo bằng oát, $\qty{1}{W} = \qty{1}{J/s}$.

Trong lời nói hằng ngày, hai đại lượng này dễ bị lẫn với nhau, còn thống kê thì tách bạch chúng. Một nhà máy điện có một công suất, chẳng hạn $\qty{1.0}{GW}$. Điện năng mà nó phát ra trong một năm là một năng lượng. Một nước có một năng lượng cho mỗi năm, và đó cũng là một công suất trung bình, bằng năng lượng chia cho số giờ của năm. Phần lớn chương này đi qua đi lại giữa hai đại lượng ấy.

## Các đơn vị của thống kê

Một jun là nhỏ: nó nâng một quả táo lên khoảng một mét. Vì thế hoá đơn tính năng lượng bằng kilôoát giờ, năng lượng của công suất $\qty{1}{kW}$ trong một giờ (S15, @eq:pwr-kwh):
$$ \qty{1}{kW h} = \qty{1000}{W} \times \qty{3600}{s} = \qty{3.6}{MJ} . $$ {#eq:enu-kwh}
Ở S15 bạn đã thấy một ấm đun nước $\qty{2.0}{kW}$ chạy trong $\qty{3.0}{min}$ tiêu thụ $\qty{0.10}{kW h}$, tức $\qty{0.36}{MJ}$ (@ex:pwr-kettle). Một nước đếm bằng teraoát giờ. Một teraoát giờ là một tỉ kilôoát giờ, $\qty{1}{TW h} = \qty{3.6}{PJ}$. Báo cáo về cả thế giới đếm bằng exajun, $\qty{1}{EJ} = \qty{1e18}{J} = \qty{277.8}{TW h}$.

Trước khi có điện, năng lượng của một nước phần lớn là than và dầu, và người ta đếm nó bằng số tấn nhiên liệu. Một tấn than chứa ít năng lượng hơn một tấn dầu, và than của mỏ này khác than của mỏ kia. Vì thế các cơ quan thống kê thống nhất với nhau một đơn vị cố định mang tên một nhiên liệu.

::: definition def:enu-toe (Tấn dầu tương đương)
**Tấn dầu tương đương** (toe) là đơn vị năng lượng
$$ \text{1 toe} = \qty{41.868}{GJ} = \qty{11.63}{MW h} . $$ {#eq:enu-toe}
Nó gần bằng nhiệt lượng mà một tấn dầu thô toả ra khi cháy, nhưng nó được cố định theo quy ước chứ không phải đo được. Một triệu toe là một triệu tấn dầu tương đương, Mtoe.
:::

Cơ quan Năng lượng Quốc tế đếm bằng toe, và các cân bằng năng lượng của Việt Nam cũng vậy. @tbl:enu-units gom các hệ số lại.

| Đơn vị | Tính bằng jun | Tính bằng kilôoát giờ | Gặp ở đâu |
| --- | --- | --- | --- |
| jun (J) | 1 | $2{,}778 \times 10^{-7}$ | vật lí |
| kilôcalo (kcal) | 4184 | $1{,}162 \times 10^{-3}$ | nhãn thực phẩm |
| megajun (MJ) | $10^{6}$ | 0,2778 | nhiên liệu, thức ăn |
| kilôoát giờ (kW h) | $3{,}6 \times 10^{6}$ | 1 | hoá đơn tiền điện |
| tấn dầu tương đương (toe) | $4{,}1868 \times 10^{10}$ | 11 630 | thống kê quốc gia |
| teraoát giờ (TW h) | $3{,}6 \times 10^{15}$ | $10^{9}$ | các nước |
| exajun (EJ) | $10^{18}$ | $2{,}778 \times 10^{11}$ | cả thế giới |

: Các đơn vị năng lượng trong thống kê, cùng các hệ số của chúng. Kilôcalo là đơn vị trên nhãn thực phẩm, bằng 4,184 kJ. {#tbl:enu-units}

::: example ex:enu-convert (Một nước theo ba đơn vị)
Năm 2025 Việt Nam dùng $\qty{1305}{TW h}$ năng lượng sơ cấp [@owid2026energy]. Hãy đổi nó ra exajun và ra triệu tấn dầu tương đương.

*Ước lượng.* Một exajun gần bằng $\qty{300}{TW h}$, nên năng lượng nhỉnh hơn 4 EJ một chút. Một toe gần bằng $\qty{12}{MW h}$, nên năng lượng vào khoảng $1300/12 \approx 110$ Mtoe.

*Lời giải.* Mỗi teraoát giờ là $\qty{3.6}{PJ}$, nên
$$ \qty{1305}{TW h} = 1305 \times \qty{3.6}{PJ} = \qty{4698}{PJ} = \qty{4.70}{EJ} . $$
Một toe là $\qty{11.63}{MW h}$, và $\qty{1305}{TW h}$ là $1305 \times 10^{6}$ MW h. Vậy năng lượng là $1305 \times 10^{6}/11{,}63 = 112{,}2 \times 10^{6}$ toe, tức 112 Mtoe.

*Kiểm tra.* Năm 2025 thế giới dùng khoảng 167 000 TW h, tức 600 EJ. Khi đó Việt Nam chiếm $4{,}70/600$, gần $0{,}8\,\%$ của thế giới, với $1{,}2\,\%$ dân số thế giới. Hai đơn vị cho cùng một tỉ số, đúng như phải thế.
:::

## Năng lượng mỗi ngày như một công suất

Một công suất duy trì liên tục truyền đi một lượng năng lượng mỗi ngày. Nhìn theo chiều ngược lại, một năng lượng mỗi ngày là một công suất trung bình. Năng lượng $\qty{1}{kW h}$ mỗi ngày, chia đều cho 24 giờ, là
$$ \qty{1}{kW h/d} = \frac{\qty{1000}{W h}}{\qty{24}{h}} = \qty{41.7}{W} . $$ {#eq:enu-kwh-day}
Vậy một hộ gia đình dùng $\qty{5}{kW h}$ điện mỗi ngày có công suất trung bình khoảng $\qty{210}{W}$. David MacKay viết cuốn sách về năng lượng của nước Anh bằng đơn vị kW h mỗi ngày cho mỗi người [@mackay2009]. Ông chọn đơn vị ấy vì người đọc hình dung được một kilôoát giờ. Chương này cho công suất của một người bằng oát, và phép đổi là @eq:enu-kwh-day.

Một năm có 8760 giờ, hay 8784 giờ trong năm nhuận. Công suất $\qty{1}{W}$ trong một năm là $\qty{8.76}{kW h}$, và một nhà máy điện $\qty{1.0}{GW}$ chạy suốt năm phát ra $\qty{8.76}{TW h}$. Cũng hệ số ấy đổi năng lượng của một nước trong một năm ra công suất trung bình của nó.

## Một thang năng lượng

Năng lượng trong đời sống hằng ngày và năng lượng của cả một nước cách nhau nhiều bậc luỹ thừa của mười. @fig:enu-scale đặt chúng trên cùng một trục, trong đó mỗi bậc của thang là một thừa số mười. Pin điện thoại chứa khoảng $\qty{15}{W h}$. Một ấm đun nước tiêu thụ $\qty{0.10}{kW h}$. Thức ăn của một ngày là $\qty{2.32}{kW h}$. Năm 2025 thế giới dùng khoảng $\qty{1.7e14}{kW h}$.

::: figure fig:enu-scale {fig=b2-01-scale width=1}
Các năng lượng từ một lần sạc điện thoại tới cả thế giới trong một năm, trên một trục logarit tính bằng kilôoát giờ. Pin điện thoại là một giá trị mô hình. Một người Việt Nam, Việt Nam và thế giới là năng lượng sơ cấp năm 2025 [@owid2026energy]. Nhà máy điện $\qty{1}{GW}$ chạy suốt 8760 giờ của một năm.
:::

Điện thoại và thế giới cách nhau 16 bậc luỹ thừa của mười. Giữa thức ăn của một ngày và năng lượng của một người Việt Nam trong một ngày là một thừa số 15. Thừa số đó là chủ đề của mục sau.

::: check chk:enu-units
1. Đổi $\qty{0.50}{EJ}$ ra teraoát giờ.
2. Một hộ gia đình dùng $\qty{150}{kW h}$ điện trong một tháng 30 ngày. Tìm công suất trung bình của nó tính bằng oát.
3. Đổi 1 Mtoe ra teraoát giờ.
4. Nói xem mỗi đại lượng sau là năng lượng hay công suất: một hoá đơn 300 kW h; một kilôoát giờ mỗi ngày; công suất phát của một nhà máy điện $\qty{1.0}{GW}$; lượng dùng của một nước trong một năm.
:::
