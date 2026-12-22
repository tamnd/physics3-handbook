---
title: Một kilôgam từ hằng số Planck
source: content/F2-measurement-and-uncertainty/01-why-measure/04-msr-kilogram.md
source_hash: "2f95f5e2"
translator: agent
reviewed_by: ""
---

Từ năm 1889 đến năm 2019, kilôgam là khối lượng của một khối trụ bằng platin và iriđi, cao 39 mm và rộng 39 mm, giữ dưới ba chuông thủy tinh trong một két sắt ở BIPM. Mọi khối lượng trên thế giới đều truy về nó. Khoảng bốn mươi năm một lần, BIPM lấy nó ra, làm sạch theo một cách đã định, và so sánh nó trên một cái cân với các bản sao chính thức của nó và với các bản sao của các quốc gia thành viên. Các lần so sánh năm 1946 và năm 1989 đến 1992 cho thấy một sự trôi chậm. Phần lớn các bản sao đã tăng khối lượng so với vật chuẩn, trung bình khoảng 50 micrôgam trong một thế kỉ, với độ trải giữa các bản sao cỡ tương tự [@davis2016]. Một độ trôi 50 μg là 5 phần $10^8$ của một kilôgam. Không ai có thể nói các bản sao đã tăng khối lượng hay vật chuẩn đã mất khối lượng, vì vật chuẩn là kilôgam theo định nghĩa: khối lượng của nó đúng bằng 1 kg, dù kim loại của nó có ra sao (@fig:msr-kilogram-drift).

::: figure fig:msr-kilogram-drift {fig=f2-01-kilogram-drift width=0.9}
Một hình phác họa, không phải dữ liệu: khối lượng của một nhóm bản sao của kilôgam trừ khối lượng của vật chuẩn, ở các lần so sánh năm 1889, 1946 và 1991, với độ trải giữa các bản sao. Các hiệu tăng tới khoảng 50 μg trong một thế kỉ. Hình phác họa theo bản tóm tắt của @davis2016; nó không vẽ các giá trị đo được của từng bản sao.
:::

Cách chữa là định nghĩa kilôgam bằng một hằng số, như giây và mét đã được định nghĩa, và hằng số được chọn là hằng số Planck $h$ (@sec:msr-si). Tự bản thân định nghĩa không cân được gì. Hai loại máy biến nó thành một khối lượng mà một cái cân có thể so sánh với một quả cân thép: cân Kibble và quả cầu silicon.

## Cân Kibble

Một cân Kibble so sánh một công suất cơ với một công suất điện [@robinson2016]. Nó hoạt động ở hai chế độ với một cuộn dây trong một từ trường (@fig:msr-kibble).

Ở chế độ cân, một khối lượng $m$ nằm trên một đĩa treo vào cuộn dây. Một dòng điện $I$ trong cuộn dây, trong từ trường của một nam châm, cho một lực hướng lên $BLI$, trong đó $B$ là cảm ứng từ và $L$ là chiều dài của dây. Dòng điện được đặt sao cho lực cân bằng với trọng lượng: $mg = BLI$. Tích $BL$ khó đo tốt hơn một phần $10^4$, vì từ trường không như nhau ở mọi chỗ dọc theo dây.

Ở chế độ chuyển động, khối lượng được nhấc ra, và một động cơ đưa cuộn dây đi lên qua cùng từ trường đó với một tốc độ không đổi $v$. Giữa hai đầu dây đang chuyển động xuất hiện một hiệu điện thế cảm ứng $U = BLv$, với cùng thừa số $BL$.

Chia hai phương trình cho nhau, và thừa số $BL$ triệt tiêu:
$$ m g v = U I . $$ {#eq:msr-kibble}
Vế trái là một công suất cơ, một trọng lượng nhân với một tốc độ; vế phải là một công suất điện. Hiệu điện thế $U$ và dòng điện $I$ được đo bằng hai hiệu ứng lượng tử: hiệu ứng Josephson cho các hiệu điện thế theo đơn vị $h/2e$, và hiệu ứng Hall lượng tử cho các điện trở theo đơn vị $h/e^2$. Tích của chúng cho công suất $UI$ dưới dạng $h$ nhân với các tần số đã biết. Vậy $m = UI/(gv)$ là một khối lượng được đo theo $h$, một tần số, giá trị $g$ tại chỗ từ một trọng lực kế, và một tốc độ từ một laser. Phương trình đúng với hai điều kiện: thừa số $BL$ phải như nhau ở hai chế độ, và cuộn dây phải chuyển động thẳng lên trên, không lắc. Phần lớn công sức làm một cân Kibble dồn vào việc làm cho hai phát biểu đó đúng đến một phần $10^9$.

::: figure fig:msr-kibble {fig=f2-01-kibble width=1 interactive=kibble-balance}
Hai chế độ của một cân Kibble, vẽ dưới dạng sơ đồ. (a) Chế độ cân: một cuộn dây trong từ trường xuyên tâm $B$ của một nam châm mang dòng điện $I$, và lực $BLI$ lên cuộn dây cân bằng với trọng lượng $mg$ của khối lượng trên đĩa. (b) Chế độ chuyển động: khối lượng được nhấc ra, cuộn dây đi lên với tốc độ $v$, và hiệu điện thế $U = BLv$ xuất hiện giữa hai đầu của nó.
:::

::: example ex:msr-kibble-power (Công suất trong một cân Kibble)
Một cân Kibble cân một khối lượng $m = \qty{1.000}{kg}$ ở nơi có $g = \qty{9.801}{m/s^2}$. Ở chế độ chuyển động, cuộn dây đi với tốc độ $v = \qty{2.0}{mm/s}$ và hiệu điện thế là $U = \qty{0.50}{V}$. Tìm công suất cơ, thừa số $BL$ và dòng điện ở chế độ cân.

*Ước lượng.* $10\ \mathrm{N} \times 0{,}002\ \mathrm{m/s}$ là khoảng 0,02 W, nên một dòng điện vài chục miliampe ở nửa vôn.

*Công suất.* Công suất cơ của @eq:msr-kibble là
$$ P = m g v = \qty{19.6}{mW} . $$

*Thừa số.* Chế độ chuyển động cho $BL = U/v$, tức là $\qty{0.50}{V} / \qty{2.0}{mm/s} = \qty{250}{T m}$.

*Dòng điện.* Với @eq:msr-kibble,
$$ I = m g v / U = \qty{39.2}{mA} . $$

*Kiểm tra.* Lực lên cuộn dây, $BLI$, bằng $\qty{250}{T m} \times \qty{39.2}{mA} = \qty{9.80}{N}$, đúng trọng lượng của khối lượng. Các đơn vị phù hợp: tesla mét nhân ampe là niutơn, và vôn nhân ampe là oát, cũng như niutơn nhân mét trên giây. Một công suất 20 mW phải được đo đến một phần $10^8$, tức là 0,2 nW.
:::

## Quả cầu silicon

Phương pháp thứ hai đếm nguyên tử. Một quả cầu silicon, được làm giàu tới hơn 99,99 phần trăm đồng vị silicon-28, được đánh bóng tròn trong phạm vi vài chục nanômét (@fig:msr-silicon-sphere). Đường kính khoảng 93,6 mm của nó được đo bằng một giao thoa kế laser theo nhiều hướng, cho thể tích của nó. Một giao thoa kế tia X đo khoảng cách của mạng tinh thể silicon, khoảng 0,543 nm cho một ô lập phương chứa 8 nguyên tử. Thể tích chia cho thể tích của một ô, nhân với 8, cho số nguyên tử trong quả cầu, khoảng $2 \times 10^{25}$. Khối lượng mol của silicon, từ một khối phổ kế, khi đó cho hằng số Avogadro $N_\mathrm{A}$. Đây là phương pháp mật độ tinh thể tia X, gọi tắt là XRCD. Tích $N_\mathrm{A} h$ được biết từ vật lí nguyên tử tốt hơn nhiều so với từng thừa số, đến vài phần $10^{10}$, nên một giá trị của $N_\mathrm{A}$ cũng là một giá trị của $h$. Từ năm 2019, cũng quả cầu đó, dùng theo chiều ngược lại, thực hiện kilôgam từ giá trị cố định của $h$.

::: figure fig:msr-silicon-sphere {fig=f2-01-silicon-sphere width=0.9}
Phương pháp mật độ tinh thể tia X, vẽ dưới dạng sơ đồ. (a) Một quả cầu silicon-28 có đường kính khoảng 93,6 mm, đường kính được đo theo nhiều hướng. (b) Một ô lập phương của mạng tinh thể silicon, cạnh khoảng 0,543 nm, chứa 8 nguyên tử. Số nguyên tử trong quả cầu bằng 8 lần thể tích quả cầu chia cho thể tích của một ô.
:::

## Các giá trị đã cố định $h$

Đến tháng 7 năm 2017, tám kết quả cho $h$ đủ tốt để dùng. Bốn kết quả đến từ các cân Kibble ở NIST tại Hoa Kỳ, NRC tại Canada và LNE tại Pháp, và bốn kết quả đến từ các quả cầu silicon của Nhóm Phối hợp Avogadro Quốc tế và của NMIJ tại Nhật Bản [@newell2018]. Bộ dữ liệu `planck-2017` chứa chúng, với các giá trị của $N_\mathrm{A}$ được đổi thành các giá trị của $h$ bằng tích chính xác $N_\mathrm{A} h$ của thời đó. @fig:msr-planck-values vẽ chúng.

::: figure fig:msr-planck-values {fig=f2-01-planck-values width=1 interactive=planck-values}
Tám giá trị đo được của hằng số Planck trong `planck-2017`, dưới dạng hiệu so với giá trị cố định năm 2019, tính theo phần $10^9$, mỗi giá trị có một vạch dài một độ bất định chuẩn. Chấm đặc: các cân Kibble (NIST-15, NRC-17, NIST-17, LNE-17). Chấm rỗng: các quả cầu silicon (IAC-11, IAC-15, IAC-17, NMIJ-17). Đường thẳng đứng ở số không là giá trị cố định.
:::

Trước cuộc bỏ phiếu, Ủy ban Tư vấn về Khối lượng đã đặt ra các điều kiện vào năm 2013. Ít nhất ba kết quả độc lập, từ cả hai phương pháp, phải có độ bất định chuẩn tương đối không quá 50 phần $10^9$, và ít nhất một trong số đó không quá 20 phần $10^9$. Các kết quả cũng phải phù hợp với nhau. Dữ liệu năm 2017 đáp ứng hai điều kiện đầu một cách dư dả (@ex:msr-h-values). Sự phù hợp thì kém hơn. Hiệu giữa NIST-17 và IAC-17 bằng bốn lần độ bất định chuẩn của nó, lớn hơn giới hạn của @eq:msr-compatible. Nhóm công tác CODATA kết hợp mọi dữ liệu trong một phép điều chỉnh bình phương tối thiểu có trọng số và thấy chúng kém nhất quán hơn mức mà các độ bất định của chúng khẳng định. Nhóm nhân các độ bất định của tám giá trị với 1,7 trước khi kết hợp chúng, và cho $h = 6{,}626\,070\,150(69) \times 10^{-34}$ J s, một độ bất định chuẩn tương đối $1{,}0 \times 10^{-8}$. Giá trị cố định năm 2019 là giá trị đó bỏ đi chữ số cuối, một chữ số không. Chương 8 làm lại phép kết hợp chỉ với tám giá trị này, coi chúng là độc lập, và tìm được một thừa số gần 1,8; phép điều chỉnh của CODATA còn tính đến các sai số chung của IAC-11 và IAC-15, mà đoạn tiếp theo nêu tên. Chương 12 hỏi độ trải nói gì về các sai số hệ thống.

Hai trong tám giá trị không độc lập với nhau. IAC-11 và IAC-15 đo các quả cầu cắt từ cùng một tinh thể, với một phần phương pháp giống nhau, nên chúng có chung các sai số, và quy tắc @eq:msr-u-difference không đúng cho hiệu của chúng. Các cặp còn lại đến từ các dụng cụ khác nhau, và quy tắc đúng với chúng.

::: example ex:msr-h-values (Các giá trị của h tốt đến đâu?)
Lấy hai giá trị của `planck-2017`: NRC-17, với $h = \qty{6.626070133e-34}{J s}$ và độ bất định chuẩn $\qty{6.0e-42}{J s}$, và NIST-17, với $h = \qty{6.626069934e-34}{J s}$ và độ bất định chuẩn $\qty{8.8e-42}{J s}$. (a) Tìm độ bất định chuẩn tương đối $u_\mathrm{r} = u(h)/h$ của mỗi giá trị, và so sánh nó với các điều kiện của CCM. (b) Hai giá trị có tương thích không?

*Ước lượng.* NRC-17 có độ bất định 60 ở chữ số thứ chín và thứ mười, $6 \times 10^{-8}$ theo đơn vị $10^{-34}$ J s, so với một giá trị gần 6,6 theo cùng đơn vị. Vậy $u_\mathrm{r}$ gần $10^{-8}$.

*Các độ bất định tương đối.* Với NRC-17,
$$ u_\mathrm{r} = \frac{6.0 \times 10^{-42}}{6.626070133 \times 10^{-34}} = 9.1 \times 10^{-9} , $$
và với NIST-17,
$$ u_\mathrm{r} = \frac{8.8 \times 10^{-42}}{6.626069934 \times 10^{-34}} = 1.33 \times 10^{-8} . $$
Cả hai đều dưới 50 phần $10^9$, và NRC-17 và NIST-17 đều dưới 20 phần $10^9$. Với một khối lượng 1 kg, độ bất định của NRC-17 là 9,1 μg, khối lượng của một hạt cát mịn.

*Tính tương thích.* Hai cái cân là hai dụng cụ khác nhau ở hai nước khác nhau, nên @eq:msr-u-difference đúng. Hiệu của các giá trị là
$$ 6.626070133 \times 10^{-34} - 6.626069934 \times 10^{-34} = 1.99 \times 10^{-41} , $$
tính theo J s, và độ bất định chuẩn của nó là $\sqrt{6{,}0^2 + 8{,}8^2} \times 10^{-42} = 1{,}07 \times 10^{-41}$, tính theo J s. Hiệu bằng 1,87 lần độ bất định chuẩn của nó: tương thích, dù gần giới hạn.

*Kiểm tra.* Các độ bất định tương đối phù hợp với cột $u_\mathrm{r}$ trong bài báo, $9{,}1 \times 10^{-9}$ và $1{,}3 \times 10^{-8}$. Hiệu 30 phần $10^9$ thấy được trong @fig:msr-planck-values là khoảng cách giữa chấm đặc thứ hai và chấm đặc thứ ba.
:::

::: check chk:msr-kilogram
1. Trong một cân Kibble, vì sao thừa số $BL$ không xuất hiện trong kết quả cho khối lượng? Nêu một điều kiện phải đúng để nó triệt tiêu.
2. Một quả cầu silicon có đường kính 93,6 mm. Tìm thể tích của nó, và số ô lập phương cạnh 0,543 nm vừa trong nó.
3. Trước năm 2019, khối lượng của vật chuẩn đúng bằng 1 kg. Bây giờ độ bất định chuẩn của nó khoảng bao nhiêu, và độ bất định đó đến từ đâu?
:::
