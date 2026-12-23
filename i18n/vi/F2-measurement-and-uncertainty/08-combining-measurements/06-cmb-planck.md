---
title: Hằng số Planck trước năm 2019
source: content/F2-measurement-and-uncertainty/08-combining-measurements/06-cmb-planck.md
source_hash: "65e6f4ef"
translator: agent
reviewed_by: ""
---

Năm 2019, giá trị của hằng số Planck trở thành chính xác, và kilôgam được định nghĩa từ nó (@sec:msr-kilogram). Con số được cố định phải là giá trị đo tốt nhất, để không khối lượng nào trên thế giới thay đổi vào ngày đó. Chương 1 đã kể tám kết quả năm 2017, từ các cân Kibble và các quả cầu silicon, dẫn đến con số ấy như thế nào. Các kết quả đó có khớp nhau không? Giờ đây các công cụ của chương này có thể trả lời. Bộ dữ liệu `planck-2017` chứa tám giá trị, và @fig:cmb-planck vẽ chúng.

## Trung bình có trọng số của tám giá trị

Theo đơn vị $10^{-34}$ J s, trung bình có trọng số của tám giá trị, coi là độc lập, là
$$ \bar{h}_\mathrm{w} = 6.626\,070\,157 , \qquad u(\bar{h}_\mathrm{w}) = 0.000\,000\,038 , $$
ứng với độ bất định chuẩn tương đối $5{,}7 \times 10^{-9}$. Khi bình phương bằng 23,4 với 7 bậc tự do, nên $R_\mathrm{B} = 1{,}83$. Với tám kết quả nhất quán, 95 phần trăm số bộ cho $R_\mathrm{B}$ dưới 1,42, và xác suất gặp khi bình phương từ 23,4 trở lên là 0,0015. Tám giá trị tản nhiều hơn mức độ bất định của chúng cho phép, ít tệ hơn các giá trị của $G$ nhưng vẫn vượt quá mức ngẫu nhiên.

Các phần dư chỉ ra độ tản nằm ở đâu. IAC-17 nằm cao hơn giá trị trung bình 3,26 lần $u$ của nó, còn NIST-17 thấp hơn 2,53 lần. NIST-15 thấp hơn 2,10 lần. Năm giá trị còn lại nằm trong khoảng 1,1.

::: figure fig:cmb-planck {fig=f2-08-planck width=1}
Tám giá trị của hằng số Planck trong `planck-2017`, theo đơn vị $10^{-34}$ J s, mỗi giá trị có một thanh dài một độ bất định chuẩn. Chấm đặc: bốn cân Kibble. Chấm rỗng: bốn quả cầu silicon. Hai dải tô màu là trung bình có trọng số của từng phương pháp, $6{,}626\,070\,064 \pm 0{,}000\,000\,049$ và $6{,}626\,070\,292 \pm 0{,}000\,000\,059$. Đường thẳng đứng là trung bình có trọng số của cả tám, $6{,}626\,070\,157$, và đường nét đứt là giá trị được cố định năm 2019, $6{,}626\,070\,15$. Hai đường gần như trùng nhau. Các quả cầu silicon nằm bên phải các cân Kibble.
:::

## Hai phương pháp

Sao lại phải so sánh hai phương pháp? Vì chúng hầu như không có gì chung. Cân Kibble cân một khối lượng với một lực điện từ, và đo lực đó qua các chuẩn điện lượng tử. Quả cầu silicon thì đếm nguyên tử. Vậy một sai số ảnh hưởng đến phương pháp này không nên ảnh hưởng đến phương pháp kia. Đó là lí do Ủy ban Tư vấn về Khối lượng yêu cầu kết quả từ cả hai [@ccm2013]. Vậy hãy chia tám giá trị theo phương pháp.

::: example ex:cmb-planck-methods (Cân Kibble đối với quả cầu silicon)
Gộp bốn cân Kibble, rồi gộp bốn quả cầu silicon, mỗi nhóm bằng trung bình có trọng số. Hai phương pháp có tương thích không?

*Ước lượng.* Trên @fig:cmb-planck, các chấm rỗng nằm lệch sang phải các chấm đặc khoảng 0,0000002, và các chấm tốt nhất có độ bất định gần 0,0000001. Hiệu nên bằng hai hoặc ba lần độ bất định của nó.

*Giải.* Theo đơn vị $10^{-34}$ J s, các cân Kibble cho $6{,}626\,070\,063\,6$ với $u = 0{,}000\,000\,048\,8$ và $R_\mathrm{B} = 1{,}60$. Các quả cầu silicon cho $6{,}626\,070\,292\,5$ với $u = 0{,}000\,000\,058\,9$ và $R_\mathrm{B} = 1{,}50$. Hiệu là $d = -0{,}000\,000\,228\,9$, và vì hai giá trị trung bình không có đầu vào chung,
$$ u(d) = \sqrt{0.000\,000\,048\,8^2 + 0.000\,000\,058\,9^2} = 0.000\,000\,076\,5 , $$
nên $\zeta = -2{,}99$.

*Kiểm tra.* Với bốn kết quả nhất quán, 95 phần trăm số bộ cho $R_\mathrm{B}$ dưới 1,61. Riêng từng phương pháp đều qua phép kiểm tra đó, dù sát nút. Hiệu bằng 3 lần độ bất định chuẩn thì không qua phép kiểm tra của @eq:cmb-compatible.

*Ý nghĩa.* Trong mỗi phương pháp, các giá trị gần như khớp nhau, nhưng hai phương pháp lệch nhau 35 phần $10^9$. Vậy ít nhất một phương pháp có một sai số chung mà chính các kết quả của nó không thể lộ ra. Phương pháp thứ hai có mặt chính là để làm việc đó. Lặp lại một phương pháp thì nó chỉ khớp với chính nó.
:::

Ví dụ trên coi bốn quả cầu là độc lập. Không phải quả nào cũng vậy: IAC-11 và IAC-15 đo cùng một quả cầu silicon, và có chung nhiều phần trong bảng tổng hợp độ bất định. Phép điều chỉnh của CODATA đã đưa hiệp phương sai đó vào, như @sec:cmb-correlated đòi hỏi [@newell2018]. Hiệp phương sai dương giữa hai kết quả làm giá trị trung bình của chúng kém chắc chắn hơn, nên $u$ của mục này có lẽ hơi nhỏ.

## CODATA đã làm gì

Cũng như với $G$, nhóm công tác của CODATA giữ mọi giá trị và mở rộng mọi độ bất định, theo hệ số 1,7 [@newell2018]. Với hệ số đó, mọi phần dư của tám giá trị ở đây đều xuống dưới 2: IAC-17, phần dư lớn nhất, xuống còn 1,92. Hệ số 1,7 nhân với $u(\bar{h}_\mathrm{w})$ của ta, chưa làm tròn là $0{,}000\,000\,037\,6$, cho $0{,}000\,000\,064$, gần độ bất định của CODATA là $0{,}000\,000\,069$. Giá trị của CODATA là
$$ h = 6.626\,070\,150(69) \times 10^{-34}\ \mathrm{J\,s} , $$
và giá trị trung bình của ta nằm cao hơn nó 0,18 lần $u$ của ta. Phép điều chỉnh xử lí đầy đủ các hiệp phương sai, nên các con số của nó hơi khác của ta.

CCM yêu cầu ba kết quả nhất quán, từ cả hai phương pháp, với độ bất định chuẩn tương đối từ $5 \times 10^{-8}$ trở xuống. Một trong số đó phải đạt $2 \times 10^{-8}$ trở xuống [@ccm2013]. Sáu trong tám giá trị đạt ngưỡng thứ nhất, và bốn giá trị đạt ngưỡng thứ hai. Với hệ số 1,7, tám giá trị là nhất quán theo nghĩa của @sec:cmb-consistency. Tháng 11 năm 2018, Hội nghị toàn thể về Cân đo cố định $h = 6{,}626\,070\,15 \times 10^{-34}$ J s một cách chính xác, kể từ ngày 20 tháng 5 năm 2019 [@bipm2019]. Giá trị được cố định là giá trị CODATA bỏ đi chữ số không cuối cùng.

Từ đó $h$ không còn độ bất định, và chính những cỗ máy ấy giờ quay sang đo khối lượng. Một cân Kibble không khớp với một quả cầu silicon nay cho thấy sự không khớp giữa hai cách thực hiện kilôgam. Các phép kiểm tra của chương này vẫn áp dụng cho chúng.

::: check chk:cmb-planck
1. Trung bình có trọng số của cả tám giá trị có $u = 0{,}000\,000\,037\,6$ theo đơn vị $10^{-34}$ J s. Nhân với hệ số 1,7 thì nó thành bao nhiêu?
2. Mỗi phương pháp đều qua phép kiểm tra $R_\mathrm{B}$, nhưng hai phương pháp không tương thích. Làm sao cả hai điều đều đúng?
3. Vì sao CCM yêu cầu kết quả từ hai phương pháp, mà không phải từ ba cân cùng một kiểu?
:::
