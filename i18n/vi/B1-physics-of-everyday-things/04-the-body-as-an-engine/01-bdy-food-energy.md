---
title: Năng lượng thức ăn
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/01-bdy-food-energy.md
source_hash: "4c957348"
translator: agent
reviewed_by: ""
---

Một chiếc ô tô lấy năng lượng từ nhiên liệu của nó, và cơ thể lấy năng lượng từ thức ăn. Nhãn trên một gói thực phẩm ghi năng lượng này cho mỗi $\qty{100}{g}$, theo hai đơn vị, kilôjun và kilôcalo. Trong mục này chúng ta đọc một nhãn như vậy và tìm xem các con số của nó từ đâu ra. Sau đó chúng ta đổi năng lượng của một món ăn thành độ cao của một lần leo, và năng lượng của một ngày thành một công suất trung bình.

## Jun và calo

**Năng lượng thức ăn** của một món ăn là năng lượng mà cơ thể có thể lấy được từ nó. Nó nhỏ hơn nhiệt lượng mà món ăn toả ra khi cháy trong ngọn lửa, vì một phần của thức ăn rời khỏi cơ thể theo phân và nước tiểu mà không được dùng đến.

Đơn vị của năng lượng trong vật lí là jun. Các bảng thực phẩm và các nhãn cũng dùng kilôcalo, một đơn vị nhiệt cũ. Trong sách này chúng ta dùng kilôcalo nhiệt hoá học,
$$ \qty{1}{kcal} = \qty{4.184}{kJ} . $$
"Calorie" viết hoa chữ C trên nhiều nhãn ở Hoa Kỳ chính là kilôcalo này. Vậy một món ăn $\qty{100}{kcal}$ cho $\qty{418.4}{kJ}$. Khi bạn đọc một năng lượng thức ăn theo kilôcalo, hãy nhân với khoảng 4 để được kilôjun.

## Năng lượng từ các chất dinh dưỡng

Năng lượng thức ăn của một món ăn đến từ bốn nhóm chất dinh dưỡng: chất béo, cacbohiđrat, protein và cồn. Chất xơ cũng cho một ít năng lượng, vì vi khuẩn trong ruột phân giải một phần của nó. Với mỗi gam của một chất dinh dưỡng có một năng lượng trung bình, gọi là hệ số năng lượng $f_i$ của nó. Nếu một món ăn chứa khối lượng $m_i$ của chất dinh dưỡng $i$, năng lượng thức ăn của nó là
$$ E = \sum_i f_i m_i , $$ {#eq:bdy-food-energy}
trong đó tổng lấy qua chất béo, cacbohiđrat, protein, chất xơ và cồn.

Các quy định về nhãn thực phẩm của Liên minh châu Âu cố định các hệ số [@eu2011]. Chất béo cho $\qty{37}{kJ/g}$, hay $\qty{9}{kcal/g}$. Cacbohiđrat và protein mỗi loại cho $\qty{17}{kJ/g}$, hay $\qty{4}{kcal/g}$. Cồn cho $\qty{29}{kJ/g}$, hay $\qty{7}{kcal/g}$, và chất xơ cho $\qty{8}{kJ/g}$, hay $\qty{2}{kcal/g}$. Các hệ số theo kilôjun và theo kilôcalo được làm tròn riêng rẽ, nên chúng không giữ tỉ số 4,184: $17/4 = 4{,}25$ và $37/9 = 4{,}11$.

Các hệ số là giá trị trung bình cho mỗi nhóm chất dinh dưỡng. Một gam chất béo trong bơ và một gam chất béo trong hạnh nhân cho năng lượng gần bằng nhau, nhưng không đúng bằng nhau. Cơ thể không dùng protein của mọi thức ăn tốt như nhau, và nó không dùng hết chất xơ. Vậy @eq:bdy-food-energy cho năng lượng thức ăn chính xác đến vài phần trăm, không chính xác tuyệt đối. Nó đúng với các thức ăn của một chế độ ăn bình thường. Nó cần lượng cacbohiđrat không tính chất xơ, vì chất xơ có hệ số riêng, nhỏ hơn.

::: figure fig:bdy-food-label {fig=b1-04-food-label width=0.6}
Một nhãn mô hình của một thanh ngũ cốc, thuộc loại được in trên các gói thực phẩm ở châu Âu. Nó ghi năng lượng cho mỗi $\qty{100}{g}$ theo kilôjun và kilôcalo, rồi khối lượng của chất béo, cacbohiđrat, chất xơ và protein. Các giá trị là giá trị mô hình của sách này, không phải của một sản phẩm thật.
:::

::: example ex:bdy-label (Kiểm tra một nhãn)
@fig:bdy-food-label cho thấy một nhãn mô hình của một thanh ngũ cốc. Cho mỗi $\qty{100}{g}$ nó ghi $\qty{12}{g}$ chất béo, $\qty{55}{g}$ cacbohiđrat, $\qty{4.0}{g}$ chất xơ và $\qty{8.0}{g}$ protein. Hãy tìm năng lượng thức ăn từ các hệ số, theo kilôjun và theo kilôcalo, và so sánh nó với nhãn.

*Ước lượng.* Chất béo cho khoảng $\qty{40}{kJ/g}$ và các chất dinh dưỡng khác khoảng $\qty{20}{kJ/g}$. Vậy $(12 \times 40 + 67 \times 20)\,\unit{kJ} \approx \qty{1800}{kJ}$, hơi cao hơn nhãn, vì một phần của 67 gam là chất xơ.

*Lời giải.* Theo @eq:bdy-food-energy với các hệ số theo kilôjun,
$$ E = (37 \times 12 + 17 \times 55 + 8 \times 4.0 + 17 \times 8.0)\,\unit{kJ} = (444 + 935 + 32 + 136)\,\unit{kJ} = \qty{1547}{kJ} . $$
Với các hệ số theo kilôcalo,
$$ E = (9 \times 12 + 4 \times 55 + 2 \times 4.0 + 4 \times 8.0)\,\unit{kcal} = (108 + 220 + 8 + 32)\,\unit{kcal} = \qty{368}{kcal} . $$
Cả hai đều khớp với nhãn. Đường và chất béo bão hoà không cộng thêm gì, vì chúng là một phần của cacbohiđrat và của chất béo. Muối không cho năng lượng.

*Kiểm tra.* $\qty{368}{kcal}$ là $368 \times \qty{4.184}{kJ} = \qty{1540}{kJ}$, không phải $\qty{1547}{kJ}$. Hai cột của một nhãn không nhất thiết khớp nhau đến chữ số cuối cùng, vì các hệ số theo kilôcalo được làm tròn: $37/4{,}184 = 8{,}84$, không phải 9.
:::

Các bảng của một cơ quan thực phẩm không dùng các hệ số trung bình của quy định về nhãn. Chúng dùng các hệ số riêng cho từng loại thức ăn. Lấy ví dụ một quả chuối. Các bảng của Bộ Nông nghiệp Hoa Kỳ ghi, cho mỗi $\qty{100}{g}$, $\qty{22.8}{g}$ cacbohiđrat, trong đó $\qty{2.6}{g}$ là chất xơ, $\qty{1.09}{g}$ protein và $\qty{0.33}{g}$ chất béo [@usda2019sr]. Không tính chất xơ, cacbohiđrat là $\qty{20.2}{g}$. Với các hệ số trung bình,
$$ E = 17 \times 20.2 + 17 \times 1.09 + 37 \times 0.33 + 8 \times 2.6 = \qty{394.9}{kJ} , $$
nhưng bảng ghi $\qty{371}{kJ}$ [@usda2019sr]. Hai giá trị khác nhau 6 phần trăm. Đây là cỡ sai số của các hệ số trung bình đối với một món ăn.

## Thức ăn như một độ cao

Năng lượng và công có cùng đơn vị, nên chúng ta có thể hỏi năng lượng của một món ăn có thể nâng bạn lên cao bao nhiêu. Nếu bạn leo lên một độ cao $h$, trọng lực thực hiện công $-mgh$ lên bạn, theo @eq:work-gravity, và các cơ của bạn phải thực hiện công $mgh$. Các cơ chỉ biến một phần $\eta$ của năng lượng thức ăn thành công; chúng ta tìm $\eta$ trong @sec:bdy-efficiency. Với $\eta E = mgh$, một năng lượng thức ăn $E$ nâng một cơ thể khối lượng $m$ lên một độ cao
$$ h = \frac{\eta E}{m\const{g}} . $$ {#eq:bdy-climb}
Quy tắc này giả thiết rằng toàn bộ năng lượng thức ăn dành cho lần leo với hiệu suất $\eta$. Nó bỏ qua năng lượng mà cơ thể dùng khi nghỉ trong lúc leo, và công của tay và chân không nâng cơ thể lên. Vậy nó cho độ cao lớn nhất, không phải một độ cao điển hình.

::: example ex:bdy-banana (Một quả chuối đưa bạn lên cao bao nhiêu?)
Một người $\qty{60}{kg}$ ăn một quả chuối cỡ vừa $\qty{118}{g}$ và leo cầu thang của một toà nhà cao. Quả chuối có $\qty{371}{kJ}$ cho mỗi $\qty{100}{g}$ [@usda2019sr]. Lấy $\eta = 0{,}25$, một giá trị mô hình mà chúng ta kiểm tra trong @sec:bdy-efficiency. Người đó có thể leo cao bao nhiêu với năng lượng của quả chuối? Độ cao đó bằng bao nhiêu tầng cao $\qty{3}{m}$?

*Ước lượng.* Quả chuối có khoảng $\qty{400}{kJ}$, và một phần tư của nó, $\qty{100}{kJ}$, là công. Nâng $\qty{600}{N}$ lên $\qty{100}{m}$ cần $\qty{60}{kJ}$. Vậy độ cao nhỏ hơn $\qty{200}{m}$ một ít.

*Lời giải.* Quả chuối có
$$ E = 1.18 \times \qty{371}{kJ} = \qty{437.8}{kJ} , $$
hay $\qty{105}{kcal}$, vì $437{,}8/4{,}184 = 105$. Theo @eq:bdy-climb,
$$ h = \frac{0.25 \times \qty{437.8}{kJ}}{\qty{60}{kg} \times \const{g}} = \qty{186}{m} . $$
Đó là $\qty{186}{m}/\qty{3}{m} = 62$ tầng.

*Kiểm tra.* Một tầng cần công $\qty{60}{kg} \times \const{g} \times \qty{3}{m} = \qty{1766}{J}$, và năng lượng thức ăn $\qty{1766}{J}/0{,}25 = \qty{7.06}{kJ}$. Đây là 1,6 phần trăm năng lượng của quả chuối. Với câu hỏi Dự đoán, câu trả lời là "hàng chục tầng".
:::

@fig:bdy-food-climb cho thấy cùng phép tính này cho sáu món ăn. Các món có nhiều nước, như một quả táo hay cơm, cho cỡ một trăm mét cho mỗi $\qty{100}{g}$. Các món có nhiều chất béo, như hạnh nhân và bơ, cho hơn một kilômét. Hệ số năng lượng của chất béo lớn hơn gấp đôi hệ số của cacbohiđrat và protein, và các món này chứa ít nước.

::: figure fig:bdy-food-climb {fig=b1-04-food-climb width=0.85}
Năng lượng thức ăn trong $\qty{100}{g}$ của sáu món ăn, từ các bảng của Bộ Nông nghiệp Hoa Kỳ [@usda2019sr]. Số ở cuối mỗi thanh là độ cao mà một người $\qty{60}{kg}$ có thể leo với năng lượng này theo @eq:bdy-climb, với giá trị mô hình $\eta = 0{,}25$.
:::

Các độ cao này lớn, nên một lần leo dùng ít thức ăn. Một người leo mười tầng mỗi ngày, $\qty{30}{m}$, với $\qty{60}{kg}$ và $\eta = 0{,}25$ dùng $\qty{60}{kg} \times \const{g} \times \qty{30}{m}/0{,}25 = \qty{70.6}{kJ}$ năng lượng thức ăn. Đây là năng lượng trong $\qty{70.6}{kJ}/\qty{5.44}{kJ/g} = \qty{13.0}{g}$ cơm, cho cả mười tầng.

## Thức ăn của một ngày như một công suất

Năng lượng của thức ăn trong một khoảng thời gian $t$ cho một công suất trung bình
$$ \bar P = \frac{E}{t} . $$ {#eq:bdy-mean-power}
Đây là @eq:power cho giá trị trung bình trong một thời gian dài. Nó đúng với mọi năng lượng và mọi thời gian; nó không nói gì về cách công suất thay đổi trong khoảng thời gian đó.

Các nhãn ở Liên minh châu Âu dùng một lượng tham chiếu $\qty{8400}{kJ}$, hay $\qty{2000}{kcal}$, cho năng lượng một ngày của một người lớn [@eu2011]. Đó là một mốc tham chiếu cho nhãn, không phải nhu cầu của một người cụ thể.

Một ngày $\qty{2000}{kcal}$ là $2000 \times \qty{4.184}{kJ} = \qty{8.368}{MJ}$. Một ngày dài $\qty{86400}{s}$, nên theo @eq:bdy-mean-power
$$ \bar P = \frac{\qty{8.368}{MJ}}{\qty{86400}{s}} = \qty{96.9}{W} . $$
Một người ăn $\qty{2000}{kcal}$ mỗi ngày và giữ nguyên khối lượng tạo ra, tính trung bình, khoảng $\qty{100}{W}$, bằng công suất của một bóng đèn sợi đốt kiểu cũ. Cuối cùng toàn bộ công suất này rời khỏi cơ thể, gần như tất cả dưới dạng nhiệt. Một người trong một căn phòng là một lò sưởi $\qty{100}{W}$, và vì thế một giảng đường đầy người trở nên ấm.

Công suất không như nhau ở mọi thời điểm trong ngày. Nó nhỏ nhất khi ngủ, và nó tăng khi người đó đi bộ, leo hay chạy. @fig:bdy-day-power cho thấy một ngày mô hình. Mỗi thanh có bề rộng bằng thời gian của một hoạt động và chiều cao bằng công suất của hoạt động đó. Vậy diện tích của mỗi thanh là năng lượng của hoạt động, và tổng các diện tích là năng lượng của ngày. Đường nét đứt là công suất trung bình theo @eq:bdy-mean-power. Trong @sec:bdy-metabolic-rate chúng ta tìm công suất của mỗi hoạt động. Ngày mô hình có công suất trung bình $\qty{108}{W}$, hay $\qty{108}{W} \times \qty{86400}{s} = \qty{9.33}{MJ} = \qty{2230}{kcal}$ trong ngày. Giá trị này lớn hơn ngày tham chiếu của nhãn, vì ngày mô hình có một giờ đạp xe.

::: figure fig:bdy-day-power {fig=b1-04-day-power width=0.9 interactive=bdy-day-power}
Công suất chuyển hoá trong một ngày mô hình của một người $\qty{60}{kg}$. Mỗi thanh rộng bằng thời gian của một hoạt động và cao bằng công suất của hoạt động đó, từ các giá trị MET của @sec:bdy-metabolic-rate [@pacompendium2024]. Số giờ là các giá trị mô hình. Đường nét đứt là công suất trung bình của ngày, $\qty{108}{W}$.
:::

Cơ thể không đốt thức ăn ngay một lúc. Nó dự trữ năng lượng của một bữa ăn dưới dạng đường trong gan và các cơ và dưới dạng mỡ, và nó lấy dần từ các kho dự trữ này trong ngày. Vậy công suất của cơ thể đi theo hoạt động, không theo các bữa ăn. Nếu năng lượng thức ăn của nhiều ngày lớn hơn năng lượng mà cơ thể dùng, phần dư đi vào các kho dự trữ, và cơ thể tăng khối lượng. Đây là sự bảo toàn năng lượng, với cơ thể là hệ.

::: check chk:bdy-food-energy
1. Một hộp sữa chua có $\qty{4.0}{g}$ chất béo, $\qty{14}{g}$ cacbohiđrat và $\qty{4.5}{g}$ protein cho mỗi $\qty{100}{g}$, và không có chất xơ. Hãy tìm năng lượng thức ăn của nó cho mỗi $\qty{100}{g}$ theo kilôjun với các hệ số trung bình.
2. Theo @eq:bdy-climb, với cùng một lượng thức ăn, ai leo cao hơn, một người $\qty{50}{kg}$ hay một người $\qty{80}{kg}$? Cao hơn bao nhiêu lần?
3. Một người ăn $\qty{2500}{kcal}$ mỗi ngày và giữ nguyên khối lượng. Công suất trung bình của cơ thể là bao nhiêu?
:::
