---
title: Tốc độ ánh sáng của Michelson
source: content/F2-measurement-and-uncertainty/12-systematic-errors/03-sys-michelson.md
source_hash: "35a60d43"
translator: agent
reviewed_by: ""
---

Tháng Sáu năm 1879, Albert Michelson, một giảng viên trẻ ở Học viện Hải quân tại Annapolis, đo tốc độ ánh sáng dọc theo bờ kè biển. Ông thực hiện 100 lần xác định trong bốn tuần. Kết quả của ông trong chân không là 299 944 km/s, với sai số giới hạn 51 km/s [@michelson1880]. Tốc độ ánh sáng là 299 792,458 km/s, chính xác từ năm 1983, khi mét được định nghĩa từ nó. Giá trị của Michelson cao quá 152 km/s, gấp ba lần sai số giới hạn của ông. Mục này đọc lại bảng số liệu của ông và hỏi sai số đã nêu bao quát được những gì.

## Gương quay

@fig:sys-michelson-setup cho thấy phương pháp, mà Michelson lấy từ Foucault và cải tiến. Ánh sáng từ một khe chiếu lên một gương quay khoảng 257 vòng mỗi giây. Gương gửi nó qua một thấu kính có tiêu cự 150 foot tới một gương cố định cách đó $\ell = 605{,}4$ m. Thấu kính tạo ảnh của khe trên gương cố định, và ánh sáng trở về theo đường cũ. Trong thời gian $2\ell/V$ của chuyến đi về, gương quay được góc $2\pi n \cdot 2\ell/V$, với $n$ là tốc độ quay của nó. Ánh sáng trở về bị lệch đi gấp đôi góc đó,
$$ \varphi = \frac{8\pi n \ell}{V} , \qquad \tan\varphi = \frac{d}{r} . $$ {#eq:sys-michelson}
Ở đây $d$ là khoảng cách từ ảnh trở về tới khe, đọc bằng một thước vi cấp, và $r$ là khoảng cách từ gương quay tới khe.

::: figure fig:sys-michelson-setup {fig=f2-12-michelson-setup width=1}
Bố trí của Michelson năm 1879 dưới dạng sơ đồ, không theo tỉ lệ. Ánh sáng từ một khe chiếu lên một gương quay, gương gửi nó qua một thấu kính tới một gương cố định cách 605 m. Một đường nét đứt đánh dấu ánh sáng trở về. Trong lúc ánh sáng đi, gương quay, nên ảnh trở về rơi cách khe một khoảng $d$. Góc $\varphi$ giữa hai tia và khoảng cách $r$ từ gương tới khe được đánh dấu.
:::

Bộ số đầu tiên của bảng cho thấy các độ lớn. Với $n = 257{,}36$ vòng mỗi giây, $r = 28{,}672$ foot, tức 8,739 m, và độ lệch khoảng 114 mm, góc là $\varphi = 0{,}0130$ rad. Khi đó @eq:sys-michelson cho $V \approx 3{,}0 \times 10^5$ km/s. Michelson đo khoảng cách giữa hai gương, tốc độ quay của gương và bán kính tới vài phần $10^5$. Ông đo tốc độ quay của gương so với một âm thoa, và so âm thoa đó với một âm thoa chuẩn.

## 100 giá trị

::: example ex:sys-michelson (Giá trị trung bình của Michelson và tốc độ ánh sáng)
Bảng của Michelson liệt kê 100 giá trị của $V$ trong không khí [@michelson1880, tr. 135 đến 138]. Tìm giá trị trung bình của chúng và độ bất định chuẩn của nó. Cộng hai hiệu chính của Michelson, và tìm khoảng cách từ kết quả tới $c$ tính theo đơn vị độ bất định đó.

*Ước lượng.* Các giá trị trải từ 299 620 km/s đến 300 070 km/s, nên $s$ cỡ 100 km/s. Khi đó trung bình của 100 giá trị có $u$ gần 10 km/s.

*Trung bình và độ bất định loại A.* Giá trị trung bình là $\bar{V} = \qty{299852.4}{km/s}$, với $s = \qty{79.0}{km/s}$. Vậy $u(\bar{V}) = 79{,}0/\sqrt{100}$ km/s $= \qty{7.9}{km/s}$.

*Hiệu chính.* Michelson cộng 12 km/s cho nhiệt độ của thang đo và vít, và 80 km/s vì ánh sáng đi chậm hơn trong không khí [@michelson1880, tr. 141]. Kết quả là 299 944,4 km/s trong chân không.

*Khoảng cách.* Kết quả nằm trên $c$ một khoảng $299\,944{,}4 - 299\,792{,}458 = \qty{151.9}{km/s}$. Đó là $151{,}9/7{,}9 = 19{,}2$ độ bất định chuẩn của trung bình.

*Ý nghĩa.* Một sai số chuẩn lớn tới 19 độ bất định chuẩn có xác suất nhỏ hơn $10^{-80}$. Vậy kết quả có một sai số mà độ tản của 100 giá trị không cho thấy, một sai số hệ thống khoảng 150 km/s.
:::

::: figure fig:sys-michelson-hist {fig=f2-12-michelson-hist width=1}
100 giá trị năm 1879 của Michelson, mỗi giá trị được cộng thêm các hiệu chính của ông, 12 km/s cho nhiệt độ và 80 km/s cho chân không, vẽ thành biểu đồ tần suất với các ô 50 km/s từ 299 700 đến 300 200 km/s. Đỉnh gồm 30 giá trị nằm giữa 299 900 và 299 950. Dưới biểu đồ tần suất, một thanh ngắn đánh dấu giá trị trung bình, 299 944,4, với $\pm 2$ độ bất định chuẩn của trung bình. Một thanh dài hơn đánh dấu kết quả của Michelson với sai số giới hạn $\pm 51$ km/s. Một đường nét đứt đánh dấu $c$, ở đuôi bên trái.
:::

Michelson không nêu một độ bất định chuẩn. Ông liệt kê sai số lớn nhất mà mỗi hằng số có thể có: khoảng cách, tần số của âm thoa, tốc độ quay của gương, vít của thước vi cấp và bán kính. Ông cộng chúng như thể tất cả cùng dấu, được 0,000 15 của kết quả. Ông cộng thêm sai số xác suất của giá trị trung bình, 0,000 02. Giá trị $\pm 51$ km/s của ông là một cận "trong trường hợp bất lợi nhất" [@michelson1880, tr. 141]. Như @fig:sys-michelson-hist cho thấy, ngay cả cận đó cũng không chứa $c$.

## Từng ngày

100 giá trị được lấy trong 18 ngày. @fig:sys-michelson-days vẽ chúng theo thứ tự của bảng, cùng giá trị trung bình của mỗi ngày. Các trung bình ngày trải từ 299 740 km/s đến 299 958 km/s. Trong một ngày, các giá trị tản với độ lệch chuẩn gộp 62,5 km/s. Nếu các ngày chỉ khác nhau do độ tản đó, các trung bình ngày sẽ tản khoảng 32 km/s. Chúng tản 58,6 km/s.

::: figure fig:sys-michelson-days {fig=f2-12-michelson-days width=1}
100 giá trị của Michelson trong không khí, như in trong bảng, tính bằng km/s từ 299 600 đến 300 100, theo số thứ tự của bộ số từ 1 đến 100. Một thanh ngắn trên các bộ số của mỗi ngày trong 18 ngày đánh dấu giá trị trung bình của ngày đó, từ 299 740 đến 299 958. Một đường nét đứt đánh dấu giá trị trung bình của cả 100 giá trị, 299 852,4.
:::

Vậy có điều gì đó thay đổi từ ngày này sang ngày khác, và 100 giá trị không độc lập. Thay vào đó, hãy coi mỗi ngày là một số đọc. 18 trung bình ngày cho $u = 58{,}6/\sqrt{18}$ km/s $= \qty{13.8}{km/s}$, gần gấp đôi giá trị của @ex:sys-michelson. Dù vậy, kết quả vẫn cách $c$ 11 lần độ bất định này.

Chính Michelson đã tìm những hiệu ứng như thế, bằng phép thử đầu tiên của @sec:sys-finding. Ông xếp các giá trị theo bán kính, tốc độ quay của gương, nhiệt độ và chất lượng của ảnh [@michelson1880, tr. 139]. 54 bộ số với bán kính 28,5 foot cho 299 873 km/s, và 46 bộ số với 33,3 foot cho 299 828 km/s. Hiệu là 45 km/s, gấp ba lần độ bất định chuẩn của nó. Nhưng bán kính thứ hai chỉ được dùng trong những ngày sau. Một thay đổi điều kiện trùng với một thay đổi ngày thì không thể tách khỏi nó.

## Hiệu chính mà ông bỏ sót

Năm 1891 Michelson báo cáo hai lỗi trong công trình năm 1879 của mình [@michelson1891, tr. 243]. Ông đã đo bán kính dọc theo cạnh huyền của một tam giác thay vì cạnh đáy của nó. Và hiệu chính 12 km/s cho nhiệt độ lẽ ra không được thực hiện. Gộp lại, chúng hạ kết quả của ông 34 km/s, xuống $299\,910 \pm 50$ km/s. Giá trị đó vẫn cao hơn $c$ 117,5 km/s, và gấp 2,35 lần cận của ông. MacKay và Oldford, những người đọc lại bài báo năm 2000, không tìm thấy trong đó lí do cho phần còn lại [@mackay2000].

Michelson là một nhà thực nghiệm cẩn thận, và ông còn đo $c$ thêm năm mươi năm nữa. Công trình năm 1879 của ông cho thấy giới hạn của mọi phép đo cẩn thận. Độ tản của các giá trị đo tốt các sai số ngẫu nhiên, và cận của ông cộng mọi sai số mà ông đã nghĩ tới. Sai số quan trọng là một sai số mà ông chưa nghĩ tới.

::: check chk:sys-michelson
1. Khi $V$ thay đổi 150 km/s thì $\varphi$ thay đổi một phần bao nhiêu? Thay đổi đó của một độ lệch 114 mm lớn bao nhiêu?
2. Vì sao $u = \qty{13.8}{km/s}$ tính từ các trung bình ngày lớn hơn 7,9 km/s tính từ cả 100 giá trị?
3. Cận $\pm 51$ km/s của Michelson được dự định là trường hợp xấu nhất. Hãy nêu hai giả định đã làm nó thất bại.
:::
