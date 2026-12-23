---
title: Thời gian sống của neutron
source: content/F2-measurement-and-uncertainty/12-systematic-errors/05-sys-neutron.md
source_hash: "58b35cf4"
translator: agent
reviewed_by: ""
---

Một neutron tự do phân rã thành một proton, một electron và một phản neutrino. Thời gian sống trung bình $\tau_\mathrm{n}$ của nó gần 15 phút. Giá trị này quyết định có bao nhiêu neutron còn lại để tạo thành heli trong những phút đầu tiên của vũ trụ. Cùng với độ bất đối xứng của phân rã, nó còn ấn định cường độ của tương tác yếu đối với các quark [@czarnecki2018]. Hai loại thí nghiệm đo $\tau_\mathrm{n}$, và ngày nay chúng lệch nhau khoảng 9 s. Chưa ai biết vì sao. Đây là phép thử thứ hai của @sec:sys-finding, một phương pháp thứ hai, do cả một ngành thực hiện trong ba mươi năm.

## Hai phương pháp

@fig:sys-neutron-methods cho thấy hai phương pháp đó. Một thí nghiệm bình chứa giữ các neutron siêu lạnh, vốn chuyển động với vài mét mỗi giây. Thành bình bằng vật liệu, trọng lực hoặc một từ trường có thể giữ chúng trong nhiều phút. Sau một thời gian lưu giữ $t$, thí nghiệm đếm số neutron còn sống, và lặp lại việc này với nhiều giá trị của $t$. Số của chúng giảm theo $\mathrm{e}^{-t/\tau}$. Nhưng mọi cách khác để mất một neutron đều làm bình rỗng nhanh hơn. Một neutron có thể bị hấp thụ ở thành bình, hoặc thoát ra qua một khe hở của từ trường. Vì vậy bình chứa đo tổng tốc độ mất mát, và các mất mát thêm phải được tìm ra và trừ đi. Một mất mát mà không ai tìm ra làm $\tau_\mathrm{n}$ quá ngắn.

::: figure fig:sys-neutron-methods {fig=f2-12-neutron-methods width=1}
Hai cách đo thời gian sống của neutron, dưới dạng sơ đồ, không theo tỉ lệ. (a) Một bình chứa giữ các neutron siêu lạnh trong một thời gian lưu giữ $t$, rồi các neutron còn sống được đếm. Mọi mất mát khác, chẳng hạn qua thành bình, làm bình rỗng nhanh hơn. (b) Một chùm neutron lạnh đi qua một bẫy thu các proton của các phân rã trong một đoạn chùm có chiều dài đã biết. Một đầu dò đếm các proton, và một bộ giám sát mỏng ở phía sau đếm các neutron.
:::

Một thí nghiệm chùm tia cho các neutron lạnh đi qua một bẫy proton. Nó đếm các proton từ các phân rã trong một đoạn chùm có chiều dài đã biết. Một bộ giám sát ở phía sau đếm các neutron đi qua, với hiệu suất tìm được bằng hiệu chuẩn. Thời gian sống là số neutron trong đoạn đó chia cho tốc độ phân rã trong đoạn đó. Một proton mà đầu dò bỏ sót làm $\tau_\mathrm{n}$ quá dài, và một bộ giám sát đếm thừa neutron cũng vậy. Hai phương pháp không chung một hiệu chính chính nào. Một hiệu ứng bị bỏ sót sẽ đẩy chúng ra xa nhau, bình chứa thấp và chùm tia cao.

## Các con số

Nhóm Dữ liệu Hạt (PDG) liệt kê 29 kết quả từ 1972 đến 2021 [@navas2024]. @fig:sys-neutron cho thấy những kết quả từ 1989 trở đi có $u$ dưới 6 s. PDG lấy trung bình tám kết quả bình chứa và in $\tau_\mathrm{n} = 878{,}4 \pm 0{,}5$ s với hệ số tỉ lệ 1,8. PDG để các kết quả chùm tia ra ngoài. Nếu gộp thêm kết quả chùm tia có độ bất định tương đương, giá trị trung bình sẽ là 878,6 s với $u = 0{,}6$ s và hệ số tỉ lệ 2,2.

::: figure fig:sys-neutron {fig=f2-12-neutron width=1}
Thời gian sống của neutron trong danh sách PDG năm 2024, lấy từ `neutron-lifetime` [@navas2024]. Đây là các kết quả từ 1989 trở đi có $u$ dưới 6 s và chưa bị rút lại. Chấm đặc là kết quả bình chứa, chấm rỗng là kết quả chùm tia. Tám kết quả bình chứa mà PDG lấy trung bình và các kết quả chùm tia năm 1996 và 2013 có màu; các kết quả đã bị thay thế và không được dùng có màu xám. Dải hẹp là giá trị trung bình có trọng số của tám bình chứa, dải rộng là của hai chùm tia, mỗi dải $\pm u$.
:::

Với mỗi kết quả, lấy $u$ là trung bình của độ bất định trên và dưới của nó, với phần thống kê và phần hệ thống cộng theo cầu phương. Giá trị trung bình có trọng số của tám bình chứa (@sec:cmb-weighted-mean) khi đó là 878,394 s với $u = 0{,}260$ s. Nhưng $\chi^2 = 23{,}76$ với 7 bậc tự do, nên tỉ số Birge là 1,84 (@sec:cmb-consistency). Một $\chi^2$ lớn như thế hoặc lớn hơn có xác suất 0,0013. Một kết quả, SEREBROV 18 tại 881,5 s [@serebrov2018], đóng góp 11,35 vào $\chi^2$. PDG nhân $u$ với hệ số tỉ lệ của mình, một dạng của tỉ số Birge, và $0{,}260 \times 1{,}84 = 0{,}48$ s, in thành 0,5.

::: example ex:sys-neutron-gap (Bình chứa so với chùm tia)
Hai kết quả chùm tia là YUE 13, $887{,}7 \pm 1{,}2 \pm 1{,}9$ s [@yue2013], và BYRNE 96, $889{,}2 \pm 4{,}8$ s. Chúng có tương thích với các bình chứa không?

Giá trị trung bình có trọng số của chúng là 887,966 s với $u = 2{,}038$ s, và $\chi^2 = 0{,}079$ với một bậc tự do, nên hai chùm tia khớp nhau. Bình chứa trừ chùm tia cho
$$ d = 878.394 - 887.966 = -9.572\ \mathrm{s}, \qquad u(d) = \sqrt{0.260^2 + 2.038^2} = 2.055\ \mathrm{s} . $$
Hai giá trị trung bình không chung đầu vào nào, nên $\zeta = d/u(d) = -4{,}66$ (@sec:cmb-two-results). Giả sử ta nhân độ bất định của bình chứa với tỉ số Birge của nó trước, thành $0{,}479$ s. Khi đó $u(d) = 2{,}094$ s và $\zeta = -4{,}57$. Hai phương pháp không thể cùng đúng trong phạm vi bảng ngân sách của chúng. Ít nhất một trong hai có một hiệu ứng mà bảng ngân sách của nó thiếu.
:::

## Sai số nằm ở đâu?

Mỗi bên đã truy tìm những nghi vấn của riêng mình. Nhóm chùm tia ở NIST đã đo trực tiếp hiệu suất của bộ giám sát neutron. Kết quả của họ chuyển từ 886,3 s năm 2005 sang 887,7 s năm 2013. Độ bất định hệ thống của nó giảm từ 3,2 xuống 1,9 s, và khoảng cách vẫn không khép lại [@yue2013]. Các nhóm bình chứa chuyển sang bẫy từ, nơi các neutron không bao giờ chạm vào thành. Một bẫy như thế cho 877,7 s năm 2018 và 877,75 s năm 2021 [@pattie2018; @gonzalez2021], khớp với các bình chứa bằng vật liệu.

Các kết quả bình chứa cũ hơn, màu xám, nằm cao hơn, gần 885 đến 888 s. Công trình về sau của cùng các nhóm đã kéo chúng xuống. PDG đánh dấu MAMPE 89 tại 887,6 s là đã bị STEYERL 12 tại 882,5 s thay thế. ARZUMANOV 00 tại 885,4 s nhường chỗ cho 881,6 s rồi 880,2 s. Chính giá trị của bình chứa đã dịch chuyển nhiều lần độ bất định cũ của nó, như các hằng số của @sec:sys-history.

Phép thử thứ ba so sánh với một đại lượng khác. Thời gian sống gắn với tỉ số giữa hằng số liên kết trục và hằng số liên kết vectơ của tương tác yếu, mà độ bất đối xứng của phân rã đo được. Czarnecki, Marciano và Sirlin nhận thấy độ bất đối xứng khớp với giá trị bình chứa chứ không khớp với chùm tia [@czarnecki2018]. Điều đó chỉ về phía chùm tia, nhưng không tìm ra hiệu ứng còn thiếu. Nếu khoảng cách là vật lí mới chứ không phải sai số, thì một chùm tia chỉ đếm proton phải bỏ sót những phân rã không tạo ra proton. Phần đó sẽ là $1 - 878{,}394/887{,}966$, tức 1,08 phần trăm mọi phân rã. Danh sách năm 2026 cho 878,3 s với $u = 0{,}4$ s, gần với danh sách năm 2024 [@takahashi2026]. PDG không lấy trung bình qua khoảng cách. Một giá trị trung bình sẽ che đi một vấn đề chưa ai giải được.

::: check chk:sys-neutron
1. Một bình chứa mất neutron qua thành bình cũng như do phân rã. Một mất mát không ai hiệu chính làm $\tau_\mathrm{n}$ đo được quá dài hay quá ngắn?
2. Vì sao một hiệu ứng bị bỏ sót lại đẩy hai phương pháp theo hai hướng ngược nhau?
3. Bỏ SEREBROV 18 ra. Khoảng cách giữa bình chứa và chùm tia có khép lại không?
:::
