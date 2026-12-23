---
title: "Cột mốc: các vạch Balmer so với NIST"
source: content/Q1-modern-physics/08-bohr-model/05-bhr-milestone.md
source_hash: "8bead1fd"
translator: agent
reviewed_by: ""
---

Câu hỏi của chương này là liệu ta có tính được các vạch của hiđrô tới bốn chữ số hay không. Giờ ta đã có đủ mọi mảnh: hằng số $R_\mathrm{H}$ với khối lượng rút gọn, công thức của Bohr cho các vạch, và một quy tắc cho ánh sáng trong không khí. Mục này tính bốn vạch nhìn thấy từ các hằng số rồi đặt chúng cạnh các vạch đo được. Đây là nửa sau của cột mốc của tập sách; nửa đầu là hằng số Planck ở Chương 4. Mẫu vượt qua phép thử, và khoảng chênh nhỏ còn lại có một nguyên nhân mà ta gọi được tên.

## Bốn vạch trong chân không

Bắt đầu từ các hằng số CODATA 2022 [@mohr2025] và giữ mọi chữ số tới cuối. Theo @eq:bhr-rm, $R_\mathrm{H} = R_\infty/(1 + m_\mathrm{e}/m_\mathrm{p}) = \qty{10967758.340}{m^{-1}}$. Các vạch Balmer kết thúc ở $n = 2$, nên theo @eq:bhr-lines bước sóng của chúng trong chân không là
$$
\lambda_\mathrm{vac} = \frac{1}{R_\mathrm{H}}\left(\frac{1}{4} - \frac{1}{n^2}\right)^{-1}.
$$ {#eq:bhr-balmer-vac}
Với $n = 3$, 4, 5 và 6, công thức cho $\qty{656.4696}{nm}$, $\qty{486.2738}{nm}$, $\qty{434.1730}{nm}$ và $\qty{410.2935}{nm}$. Độ bất định của $R_\infty$ là $1{,}1 \times 10^{-12}$, còn tỉ số $m_\mathrm{e}/m_\mathrm{p}$ được biết còn tốt hơn. Vì thế bốn con số này chắc chắn tới xa hơn nhiều so với các chữ số in ra. Mọi khoảng chênh so với các vạch đo được là của mẫu, không phải của các hằng số.

## Từ chân không sang không khí

Các vạch đo được cho trong không khí, nên trước hết phải chuyển các vạch tính được sang không khí. **Bước sóng trong không khí** của một vạch là bước sóng của nó trong không khí khô chuẩn, $\lambda_\mathrm{air} = \lambda_\mathrm{vac}/n_\mathrm{air}$. Không khí chuẩn có nhiệt độ $\qty{15}{°C}$, áp suất $\const{atm}$ và 0,03 phần trăm khí cacbonic. Chiết suất của nó thay đổi theo bước sóng, @fig:bhr-air-index. Bengt Edlén khớp nó bằng một công thức năm 1966 [@edlen1966]:
$$
(n_\mathrm{air} - 1) \times 10^8 = 8342.13 + \frac{2406030}{130 - \sigma^2} + \frac{15997}{38.9 - \sigma^2},
$$ {#eq:bhr-edlen}
trong đó $\sigma = 1/\lambda_\mathrm{vac}$ là số sóng tính bằng $\mathrm{\mu m}^{-1}$. Cơ sở dữ liệu NIST dùng một công thức khớp muộn hơn của Peck và Reeder [@peck1972]. Ở bốn vạch Balmer, hai công thức lệch nhau nhiều nhất 2 phần $10^9$.

::: figure fig:bhr-air-index {fig=q1-08-air-index width=1}
Chiết suất của không khí chuẩn theo @eq:bhr-edlen. (a) $n_\mathrm{air} - 1$ theo bước sóng trong chân không. (b) Hiệu $\lambda_\mathrm{vac} - \lambda_\mathrm{air}$, tăng gần tỉ lệ với $\lambda$. Các chấm: bốn vạch Balmer.
:::

::: example ex:bhr-halpha-air (H-alpha trong không khí từ giá trị trong chân không)
Chuyển H-alpha tính được, $\lambda_\mathrm{vac} = \qty{656.4696}{nm}$, sang không khí.

Số sóng là $\sigma = 1/(\qty{0.6564696}{\micro m}) = \qty{1.523299}{\micro m^{-1}}$, nên $\sigma^2 = \qty{2.32044}{\micro m^{-2}}$. Khi đó @eq:bhr-edlen cho $(n_\mathrm{air} - 1) \times 10^8 = 8342{,}13 + 18844{,}15 + 437{,}31 = 27623{,}6$. Vậy $n_\mathrm{air} = 1{,}000276236$, và $\lambda_\mathrm{air} = \qty{656.4696}{nm}/n_\mathrm{air} = \qty{656.2883}{nm}$. Không khí làm vạch ngắn đi $\qty{0.1813}{nm}$, ở chữ số thứ tư. Ở $\qty{20}{°C}$ chiết suất thấp hơn, và vạch sẽ dài hơn khoảng $\qty{0.003}{nm}$. Vì lí do này các bảng dùng không khí chuẩn.
:::

## Phép so sánh

::: lab lab:bhr-milestone (Bốn vạch Balmer so với NIST) {kind=data data=nist-h-lines}
*Mục tiêu.* So sánh bốn vạch nhìn thấy của mẫu Bohr, có khối lượng rút gọn, với các vạch đo được. Quyết định xem các khoảng chênh có lớn hơn sai số đo hay không.

*Dữ liệu.* Tệp `data/Q1/nist-h-lines/extract/h-lines.csv` cho bước sóng trong không khí quan sát được của các vạch Balmer cùng độ bất định chuẩn của chúng [@kramida2026]. Mẫu chỉ cần các hằng số trong `constants.yaml`.

*Phân tích.*

1. Tính bốn bước sóng trong chân không bằng @eq:bhr-balmer-vac, rồi chuyển chúng sang không khí bằng @eq:bhr-edlen.
2. Với mỗi vạch, lập độ lệch, tức giá trị tính trừ giá trị đo, chia cho bước sóng đo được.
3. Chia mỗi độ lệch cho độ bất định tương đối của vạch đo được. Các hằng số không góp gì vào độ bất định ấy.

*Kết quả.* @tbl:bhr-milestone cho bốn vạch, và @fig:bhr-milestone vẽ các độ lệch. Mỗi vạch tính được khớp với vạch đo trong phạm vi một đơn vị của chữ số có nghĩa thứ năm. Như vậy là tốt hơn bốn chữ số mà câu hỏi đặt ra. Nhưng cả bốn vạch tính được đều quá dài, từ 6 đến 14 phần triệu. Với H-gamma và H-delta, độ lệch gấp 6,3 và 7,2 lần độ bất định của phép đo.

*Những điểm cần nghi ngờ.* Bốn độ lệch cùng dấu, hai trong số đó nằm xa ngoài sai số, không thể do ngẫu nhiên. Vậy mẫu bỏ sót điều gì đó ở mức $10^{-5}$. Công thức cho không khí không thể là nguyên nhân, vì nó chính xác tới vài phần $10^9$. Các vạch đo được cũng không phải vạch đơn, như phần tiếp theo cho thấy. Vì thế phép so sánh đặt ra câu hỏi: một phép đo báo cáo điểm nào của một vạch rộng?
:::

| Vạch | $\lambda_\mathrm{vac}$, Bohr (nm) | $\lambda_\mathrm{air}$, Bohr (nm) | $\lambda_\mathrm{air}$, NIST (nm) | Độ lệch (phần triệu) | Độ bất định (phần triệu) |
| --- | --- | --- | --- | --- | --- |
| H-alpha | 656,4696 | 656,2883 | 656,279(3) | 14,2 | 4,6 |
| H-beta | 486,2738 | 486,1380 | 486,135(5) | 6,1 | 10,3 |
| H-gamma | 434,1730 | 434,0510 | 434,0472(6) | 8,7 | 1,4 |
| H-delta | 410,2935 | 410,1777 | 410,1734(6) | 10,6 | 1,5 |

: Cột mốc. Các vạch Balmer của mẫu Bohr có khối lượng rút gọn, trong chân không và trong không khí chuẩn. Chúng được so với các vạch quan sát của NIST [@kramida2026]. Độ lệch là giá trị tính trừ giá trị đo, tính bằng phần triệu của bước sóng. Cột cuối là độ bất định chuẩn của vạch đo được. {#tbl:bhr-milestone}

::: figure fig:bhr-milestone {fig=q1-08-milestone width=1}
Các độ lệch ở @tbl:bhr-milestone (chấm tròn), với thanh sai số của các vạch đo được. Hình vuông: cùng phép so sánh cho tâm của cấu trúc tinh tế của mỗi vạch. Các tâm được tính từ các mức NIST của hiđrô (bộ dữ liệu `nist-levels`) và cường độ của các thành phần.
:::

## Phần còn lại: cấu trúc tinh tế

Electron ở trạng thái cơ bản chuyển động với $v_1 = \alpha c$, cỡ $c/137$. Thuyết tương đối làm năng lượng của nó thay đổi một tỉ lệ cỡ $(v/c)^2 = \alpha^2$, khoảng $5 \times 10^{-5}$. Năm 1916 Arnold Sommerfeld đưa thuyết tương đối và quỹ đạo elip vào mẫu Bohr [@sommerfeld1916]. Mỗi mức $n$ tách thành vài mức nằm sát nhau, gọi là cấu trúc tinh tế. Năm 1947 Willis Lamb và Robert Retherford tìm ra thêm một độ dịch nhỏ, đòi hỏi điện động lực học lượng tử [@lamb1947]. Cơ sở dữ liệu NIST cho tất cả các mức này (bộ dữ liệu `nist-levels`).

Do đó H-alpha gồm bảy vạch, @fig:bhr-fine-structure. Chúng trải trên $\qty{0.020}{nm}$. Tất cả đều nằm ở bước sóng ngắn hơn vạch của Bohr. Mức $n = 2$ bị kéo xuống nhiều hơn mức $n = 3$, nên mỗi bước nhảy cho năng lượng lớn hơn một chút. Ở nhiệt độ phòng, chuyển động của các nguyên tử làm mỗi vạch nhoè ra cỡ $\qty{0.008}{nm}$. Khi đó bảy vạch hoà thành hai đỉnh cách nhau $\qty{0.014}{nm}$. Urey thấy vạch kép này trên các kính ảnh của mình với khoảng cách cỡ $\qty{0.016}{nm}$ [@urey1932].

::: figure fig:bhr-fine-structure {fig=q1-08-fine-structure width=1}
Bảy thành phần của H-alpha tính từ các mức NIST của hiđrô (bộ dữ liệu `nist-levels`). Cường độ tương đối của chúng lấy từ lí thuyết của Tập Q2, với các mức trên được lấp đầy theo tỉ lệ số trạng thái của chúng. Đường cong: tổng các thành phần, mỗi thành phần được nới rộng bởi chuyển động của các nguyên tử ở $\qty{300}{K}$. Vạch của Bohr với khối lượng rút gọn nằm ở 0. Vạch quan sát của NIST nằm ở $\qty{0.216}{cm^{-1}}$, gần tâm của đường cong.
:::

Bước sóng đo được của một vạch chồng như thế nằm gần tâm của nó, tức trung bình của các thành phần có trọng số là cường độ. Với H-alpha, tâm nằm ở $\qty{656.2795}{nm}$ trong không khí, ngắn hơn vạch của Bohr 13,4 phần triệu. Với ba vạch kia, độ dịch là 11,3; 10,7 và 10,4 phần triệu. Các tâm khớp với các vạch đo được trong phạm vi 1,5 lần độ bất định của chúng, như các hình vuông ở @fig:bhr-milestone cho thấy. Vậy ở mức này, cấu trúc tinh tế giải thích khoảng chênh của mẫu Bohr.

Sự trùng khớp này giải thích khoảng chênh, nhưng nó không phải một phép thử mới. Các mức NIST của hiđrô đến từ phương trình Dirac và điện động lực học lượng tử, được khớp với những vạch đo tốt nhất. Các cường độ giả định rằng các mức trên được lấp đầy theo tỉ lệ số trạng thái của chúng. Một ống phóng điện không nhất thiết như vậy. Tập Q2 suy ra cấu trúc tinh tế từ phương trình Schrödinger với các hiệu chỉnh tương đối tính.

::: check chk:bhr-milestone
1. Tính $\lambda_\mathrm{vac}$ của H-beta từ $R_\mathrm{H}$ bằng @eq:bhr-balmer-vac.
2. Chiết suất của không khí ở $\qty{486}{nm}$ là $1{,}000279$. Bước sóng trong không khí của vạch ở câu 1 là bao nhiêu?
3. Vì sao cả bốn độ lệch ở @tbl:bhr-milestone đều cùng dấu?
:::
