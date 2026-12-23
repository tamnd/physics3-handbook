---
title: Định luật Gutenberg-Richter
source: content/F1-estimation-scaling-and-dimensional-analysis/09-power-laws/03-pwl-gutenberg-richter.md
source_hash: "49569a6f"
translator: agent:f1
reviewed_by: ""
---

Động đất nhỏ thì thường gặp còn động đất lớn thì hiếm. Các nhà địa chấn học cần biết chúng hiếm đến mức nào, vì tần suất của động đất lớn quyết định mối nguy cho một thành phố. Các số đếm của @fig:pwl-opening theo một luật lũy thừa, và mục này khớp luật đó với năm năm động đất của thế giới.

## Độ lớn là một logarit

Kích thước của một trận động đất được cho bằng độ lớn $M$ của nó. Một bước một đơn vị độ lớn nghĩa là biên độ của sóng lớn hơn khoảng mười lần, và năng lượng lớn hơn khoảng 32 lần [@usgs2017comcat]. Vậy độ lớn là một logarit của năng lượng $E$ của trận động đất:
$$ \log_{10} E = 1.5 \, M + \text{const} , $$ {#eq:pwl-energy}
vì $10^{1.5} = 31.6$. Có nhiều loại độ lớn, mỗi loại được tìm từ những sóng khác nhau của trận động đất. Chúng khớp nhau trong vòng vài phần mười với các trận động đất cỡ vừa. Với các trận nhỏ nhất và lớn nhất, chúng có thể lệch nhau hơn một đơn vị [@usgs2017comcat]. Với các trận động đất lớn, danh mục ưu tiên độ lớn mômen $M_\text{w}$. Nó được tính từ diện tích của phần đứt gãy đã trượt và khoảng trượt trung bình [@usgs2017comcat].

Bộ dữ liệu `usgs-comcat` chứa năm năm của ComCat, danh mục động đất của thế giới do Cục Địa chất Hoa Kỳ (USGS) lập [@usgs2017comcat]. Nó có 76 783 trận động đất có độ lớn từ 4,0 trở lên từ 2019 đến 2023, và 8840 trận có độ lớn từ 5,0 trở lên. @fig:pwl-map cho thấy những trận lớn nhất trong số đó xảy ra ở đâu.

::: figure fig:pwl-map {fig=f1-09-map width=1}
697 trận động đất có độ lớn từ 6,0 trở lên của 2019 đến 2023 lấy từ `usgs-comcat`, đặt theo kinh độ và vĩ độ của chúng. Các chấm màu nhấn là những trận có độ lớn từ 7,0 trở lên. Không vẽ đường bờ biển.
:::

Các trận động đất không trải đều trên Trái Đất. Chúng nằm dọc theo những vành đai hẹp, mà vành đai lớn nhất chạy quanh Thái Bình Dương. Gutenberg và Richter đã vẽ bản đồ của chính các vành đai này năm 1949 [@gutenberg1949].

## Định luật

Làm sao kiểm tra một luật như vậy? Bạn cần nhiều trận động đất, nên cần một danh mục của cả thế giới qua nhiều năm.

::: experiment xp:pwl-gutenberg-richter (Phép đếm của Gutenberg và Richter)
Năm 1949 Gutenberg và Richter đếm các trận động đất lớn của thế giới từ năm 1904 trở đi. Họ khớp số trận mỗi năm trong mỗi khoảng một phần mười độ lớn bằng bình phương tối thiểu với một luật dạng $\log_{10} N = a - b M$. Với các trận động đất nông, họ được $b = 0.90 \pm 0.02$ [@gutenberg1949]. Ở miền nam California và ở New Zealand, luật này đúng ít nhất đến độ lớn 4.
:::

Luật mà họ tìm ra ngày nay được gọi là **định luật Gutenberg-Richter**.

::: law law:pwl-gutenberg-richter (Định luật Gutenberg-Richter) {evidence=xp:pwl-gutenberg-richter lean="none: an empirical law fitted to data"}
Trong một vùng và một khoảng thời gian, số trận động đất có độ lớn từ $M$ trở lên giảm đi một số lần không đổi $10^{b}$ với mỗi đơn vị của $M$. Giá trị $b$ gần bằng 1. Luật đúng ở trên độ lớn mà dưới đó danh mục bỏ sót động đất.
:::

Với số trận $N$ mỗi năm có độ lớn từ $M$ trở lên, định luật là
$$ \log_{10} N = a - b M . $$ {#eq:pwl-gr}
Hằng số $a$ phụ thuộc vào kích thước của vùng và vào mức hoạt động của nó. Giá trị $b$ mô tả tỉ lệ giữa các trận nhỏ và các trận lớn.

Vì sao đây là một luật lũy thừa? Theo @eq:pwl-energy, $M = (\log_{10} E)/1.5 + \text{const}$. Thay vào @eq:pwl-gr: số trận động đất có năng lượng từ $E$ trở lên là $N \propto E^{-b/1.5}$. Với $b = 1$ số mũ là $-2/3$. Một luật hàm mũ theo độ lớn là một luật lũy thừa theo năng lượng.

## Giá trị b của năm năm

@fig:pwl-gr-cumulative vẽ số trận động đất mỗi năm có độ lớn từ $M$ trở lên, từ các số đếm của `usgs-comcat`. Trên trục logarit, các chấm nằm trên một đường thẳng từ 5,5 trở lên. Dưới 5,3 chúng nằm trên phần nét đứt của đường thẳng, cao hơn nó tới 1,6 lần. Dưới 4,5 chúng còn thoải dần ra, vì danh mục bỏ sót nhiều trận động đất nhỏ, như ở @fig:pwl-opening.

::: figure fig:pwl-gr-cumulative {fig=f1-09-gr-cumulative width=0.8}
Số trận động đất có độ lớn từ $M$ trở lên trong một năm, trung bình của 2019 đến 2023 lấy từ `usgs-comcat`. Đường màu nhấn là phép khớp @eq:pwl-gr với các chấm đen, từ 5,5 đến 7,5. Ngoài khoảng đó nó được vẽ đứt nét.
:::

Phép khớp nên bắt đầu từ đâu? Không phải từ 4,5, nơi số đếm vẫn còn cong. Các chấm nằm trên đường nét đứt cho một lí do thứ hai để bắt đầu cao hơn. Từ 4,4 đến 5,2, mỗi khoảng một phần mười độ lớn ở @fig:pwl-opening có số trận động đất nhiều gấp 1,2 đến 2 lần số mà luật khớp từ 5,5 trở lên cho. Bộ dữ liệu chỉ cho loại của mỗi độ lớn từ 5,0 trở lên. Từ độ lớn 5,0 đến 5,4 chỉ 52 % số trận động đất có độ lớn mômen. Phần lớn các trận còn lại có độ lớn loại mb, tìm từ sóng khối. Từ 5,5 trở lên, 94 % có độ lớn mômen. Hai loại độ lớn trong một phép khớp cho một độ dốc không thuộc về loại nào. Dữ liệu không cho thấy các độ lớn mb gây ra phần dư này. Chúng chỉ cho thấy số đếm dưới 5,3 không theo luật của khoảng từ 5,5 trở lên. Vậy phép khớp bắt đầu từ 5,5, nơi gần như mọi độ lớn cùng một loại. Nó kết thúc ở 7,5, nơi chỉ còn 21 trận có độ lớn từ 7,5 trở lên.

::: example ex:pwl-b-value (Giá trị b của thế giới và các trận động đất độ lớn 8)
Khớp @eq:pwl-gr với số trận mỗi năm có độ lớn từ $M$ trở lên của `usgs-comcat`, ở 21 độ lớn 5,5, 5,6, và cứ thế đến 7,5. Rồi dự đoán số trận mỗi năm có độ lớn từ 8 trở lên.

*Dữ liệu.* Số trận mỗi năm đi từ 475,4 ở độ lớn 5,5 qua 139,4 ở 6,0 và 13,6 ở 7,0 đến 4,2 ở 7,5.

*Phép khớp.* Bình phương tối thiểu của $\log_{10} N$ theo $M$, như ở @sec:pwl-least-squares, cho $b = 1.030 \pm 0.007$ và $a = 8.324$.

*Dự đoán.* $N(8) = 10^{8.324 - 1.030 \times 8} = 10^{0.084} = 1.2$ trận mỗi năm.

*Kiểm tra.* Danh mục có 4 trận động đất có độ lớn từ 8,0 trở lên trong năm năm: 0,8 trận mỗi năm.

*Ý nghĩa.* Luật khớp dưới 7,5 dự đoán khoảng 6 trận động đất có độ lớn từ 8 trở lên trong năm năm, và đã có 4 trận. Một số đếm khoảng 6 tản mát khoảng $\sqrt{6} = 2.4$, nên hai giá trị phù hợp nhau. Giá trị $b$ bằng 1 nghĩa là số trận động đất ít đi mười lần với mỗi bước một đơn vị độ lớn.
:::

Giá trị $b$ của thế giới gần bằng 1, cao hơn một chút so với 0,90 của Gutenberg và Richter. Độ lớn của các trận động đất nông của họ thuộc một loại cũ hơn, tìm từ sóng mặt [@gutenberg1949].

## Độ bất định quá nhỏ

Phép khớp cho $b = 1.030 \pm 0.007$. Độ bất định này có đúng không? Hãy nhìn các điểm của phép khớp. Mỗi điểm đếm mọi trận động đất có độ lớn từ $M$ trở lên. Vậy điểm ở 6,0 chứa mọi trận động đất của điểm ở 6,1, cộng thêm 31 trận. Các điểm dùng chung dữ liệu của chúng, và độ tản mát của chúng không độc lập. Điều này vi phạm điều kiện 2 của @sec:pwl-least-squares.

Dữ liệu cho thấy hệ quả. Hãy khớp riêng từng năm của danh mục, từ 5,5 đến 7,0. Năm năm cho các giá trị $b$ từ 0,94 đến 1,13, và bình phương tối thiểu cho mỗi giá trị một độ bất định chỉ 0,01 đến 0,03. Năm giá trị có độ lệch chuẩn 0,08, khoảng năm lần độ bất định điển hình của một giá trị. Clauset, Shalizi và Newman cảnh báo rằng độ bất định của một phép khớp bình phương tối thiểu với một số đếm tích lũy thường nhỏ hơn thực tế rất nhiều [@clauset2009]. Một mục sau của chương này cho một phương pháp tốt hơn, phương pháp hợp lí cực đại, với một độ bất định đáng tin cậy.

## Chu kì lặp lại

Số trận mỗi năm của @eq:pwl-gr cho thời gian trung bình giữa hai trận động đất có độ lớn từ $M$ trở lên, gọi là *chu kì lặp lại* $T = 1/N$. Phép khớp cho 13,1 trận động đất có độ lớn từ 7 trở lên mỗi năm, nên chu kì lặp lại của chúng khoảng 4 tuần. Với độ lớn từ 8 trở lên nó khoảng 10 tháng, còn năm năm của danh mục cho 15 tháng.

Chu kì lặp lại là một giá trị trung bình trên nhiều trận động đất. Nó không cho biết khi nào trận tiếp theo đến. Định luật đếm các trận động đất; nó không dự báo chúng.

Các trận động đất chia nhau năng lượng như thế nào? Mỗi bước một đơn vị độ lớn chia số trận cho khoảng 10 và nhân năng lượng của mỗi trận với khoảng 32. Vậy các trận động đất của mỗi đơn vị độ lớn, gộp lại, giải phóng năng lượng gấp khoảng ba lần các trận của đơn vị bên dưới. Vài trận động đất lớn nhất giải phóng phần lớn năng lượng của mọi trận động đất.

::: check chk:pwl-gutenberg-richter
1. Trong một vùng, $b = 1$ và mỗi năm có 200 trận động đất có độ lớn từ 3 trở lên. Mỗi năm có bao nhiêu trận có độ lớn từ 5 trở lên?
2. Năng lượng của một trận động đất tăng bao nhiêu lần từ độ lớn 6 đến độ lớn 8?
3. Vì sao phép khớp định luật Gutenberg-Richter bắt đầu ở trên độ lớn nhỏ nhất của danh mục?
:::
