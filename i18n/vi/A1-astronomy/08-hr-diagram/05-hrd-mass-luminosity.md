---
title: Khối lượng và độ trưng
source: content/A1-astronomy/08-hr-diagram/05-hrd-mass-luminosity.md
source_hash: "1aa4c74f"
translator: agent:m1ch12
reviewed_by: ""
---

@fig:hrd-mass-luminosity vẽ độ trưng của các ngôi sao trong @fig:hrd-mass-radius theo khối lượng của chúng, cả hai trên thang lôgarit. Các sao dãy chính nằm sát một đường thẳng. Một ngôi sao nặng gấp đôi một sao khác phát ra ánh sáng nhiều gấp khoảng 15 lần. Mục này tìm đường thẳng ấy, đọc dãy chính như một dãy các khối lượng, và đặt giới hạn cho khối lượng ở cả hai đầu.

## Hệ thức khối lượng - độ trưng

Các độ trưng của @fig:hrd-mass-luminosity không cần đến khoảng cách. Mỗi độ trưng đến từ bán kính của ngôi sao, đo được trong các lần che khuất, và nhiệt độ bề mặt của nó, đọc từ quang phổ, theo @eq:str-luminosity-radius. Một đường thẳng trên thang lôgarit là một luật lũy thừa (math3:S18). **Hệ thức khối lượng - độ trưng** nói rằng độ trưng của một sao dãy chính tăng theo một lũy thừa của khối lượng của nó:
$$ \frac{L}{L_\odot} = \left( \frac{M}{M_\odot} \right)^a . $$ {#eq:hrd-mass-luminosity}
Số mũ $a$ là hệ số góc của đường thẳng trên thang lôgarit. Nó không liên quan gì đến kích thước $a$ của một quỹ đạo trong @sec:hrd-binary-masses.

::: figure fig:hrd-mass-luminosity {fig=a1-08-mass-luminosity width=0.8}
Độ trưng theo khối lượng, cả hai trên thang lôgarit, cho các ngôi sao trong các sao đôi che khuất tách rời của Torres và cộng sự [@torres2010], kèm thanh sai số. Chấm đặc: 180 sao dãy chính. Vòng tròn rỗng, không đưa vào phép khớp: 4 sao có hấp dẫn bề mặt thấp đang rời dãy chính, và 6 sao vẫn đang co lại về phía dãy chính. Đường thẳng là phép khớp của @lab:hrd-mass-luminosity, với hệ số góc $a = 3{,}86$. Dấu chữ thập là Mặt Trời.
:::

Phép khớp của bài thực hành dưới đây cho $a = 3{,}86 \pm 0{,}03$ với 180 sao dãy chính. Nó khớp với giá trị 3,9 của sách OpenStax [@fraknoi2022, Section 18.2]. Đường thẳng đi qua khối lượng Mặt Trời ở $1{,}2\,L_\odot$, gần với chính Mặt Trời. Thêm một phần mười khối lượng Mặt Trời cho thêm khoảng 45 phần trăm ánh sáng, vì $1{,}1^{3{,}86} = 1{,}45$.

Các ngôi sao tản ra quanh đường thẳng theo một thừa số 1,45 về độ trưng, một độ lệch chuẩn. Độ trưng của chúng được đo với sai số khoảng 10 phần trăm, nên độ tản này là thật. Vì sao hai ngôi sao cùng khối lượng lại sáng khác nhau? Chúng khác nhau về tuổi và về thành phần. Một ngôi sao sáng dần lên chậm chạp khi nó đốt hiđrô ở tâm. Một ngôi sao có nhiều nguyên tố nặng hơn trong khí thì mờ hơn ở cùng khối lượng. Hệ thức chỉ đúng cho các sao dãy chính. Các sao trong @fig:hrd-mass-luminosity đang rời dãy chính nằm phía trên đường thẳng, còn Sirius B, với $1{,}018\,M_\odot$ và $0{,}024\,L_\odot$ [@bond2017], nằm thấp hơn rất xa.

Không một lũy thừa nào khớp với mọi khối lượng. Dưới $1{,}5\,M_\odot$, các sao trong danh sách cho hệ số góc 4,2, và trên $5\,M_\odot$ cho hệ số góc 3,2: đường thẳng bị uốn cong. Số mũ $a$ là một giá trị trung bình trên một khoảng khối lượng, nên một giá trị của $a$ cần đi kèm khoảng mà nó được khớp trên đó.

::: example ex:hrd-ten-solar (Một ngôi sao mười lần khối lượng Mặt Trời)
Hãy tìm độ trưng của một sao dãy chính có $M = 10\,M_\odot$ từ phép khớp của @lab:hrd-mass-luminosity, $\log_{10}(L/L_\odot) = 0{,}074 + 3{,}86 \log_{10}(M/M_\odot)$. Hãy so sánh nó với các sao trong danh sách và với số mũ $a = 3{,}5$.

Với $\log_{10} 10 = 1$, $\log_{10}(L/L_\odot) = 0{,}074 + 3{,}86 = 3{,}93$, nên $L = 10^{3{,}93}\,L_\odot = 8600\,L_\odot$. Hai sao trong danh sách có khối lượng gần bằng thế. V578 Monocerotis B có $10{,}3\,M_\odot$ và $\log_{10}(L/L_\odot) = 3{,}89$, còn DW Carinae B có $10{,}6\,M_\odot$ và 3,91 [@torres2010]. Cả hai đều phát ra khoảng $8000\,L_\odot$, gần với phép khớp.

Luật lũy thừa với $a = 3{,}5$ cho $L = 10^{3{,}5}\,L_\odot = 3200\,L_\odot$, thấp hơn 2,7 lần. Ở mười lần khối lượng Mặt Trời, thay đổi $a$ một lượng 0,4 làm $L$ thay đổi $10^{0{,}4} = 2{,}5$ lần, nên số mũ phải được biết rõ.
:::

## Dãy chính là một dãy khối lượng

@fig:hrd-ms-mass đặt các sao của danh sách lên biểu đồ HR, với khối lượng của một số sao ghi bên cạnh. Chúng nằm dọc theo dãy chính của các sao lùn trung bình trong @fig:hrd-radius-lines, theo thứ tự khối lượng. Các sao nhẹ nằm ở dưới bên phải, còn các sao nặng ở trên bên trái. Bảng cho các loại quang phổ của các sao trong danh sách ở mỗi khoảng khối lượng.

::: figure fig:hrd-ms-mass {fig=a1-08-ms-mass width=0.8}
180 sao dãy chính của @fig:hrd-mass-luminosity trên biểu đồ HR [@torres2010]. Độ trưng theo nhiệt độ hiệu dụng, cả hai trên thang lôgarit, với nhiệt độ tăng về bên trái. Các con số cho khối lượng của một số sao, tính bằng khối lượng Mặt Trời. Đường liền là dãy chính của các sao lùn trung bình [@pecaut2013].
:::

| Khối lượng ($M_\odot$) | Số sao trong danh sách | Loại quang phổ |
| --- | --- | --- |
| 0,2 đến 0,9 | 15 | M4 đến G7 |
| 0,9 đến 1,2 | 24 | K3 đến F3 |
| 1,2 đến 2 | 67 | K0 đến A0, phần lớn F và A |
| 2 đến 4 | 37 | F2 đến B6 |
| 4 đến 10 | 20 | B7 đến B1 |
| 10 đến 27 | 17 | B2 đến O7 |

Khối lượng quyết định vị trí của một ngôi sao trên dãy chính, còn tuổi và thành phần chỉ dời nó đi một chút. Dải dãy chính leo dốc đến đâu trên biểu đồ, so với các đường cùng bán kính? Cũng các sao ấy cho câu trả lời. Bán kính của chúng tăng theo $R \propto M^{0{,}67}$ (@sec:hrd-binary-masses) và độ trưng theo $L \propto M^{3{,}86}$. Theo @eq:str-luminosity-radius, $T_\mathrm{eff}^4 \propto L/R^2 \propto M^{3{,}86 - 1{,}34} = M^{2{,}52}$, nên $T_\mathrm{eff} \propto M^{0{,}63}$. Vậy dọc theo dãy chính, $L \propto T_\mathrm{eff}^{3{,}86/0{,}63} = T_\mathrm{eff}^{6{,}1}$. Dải của biểu đồ HR leo lên khoảng 6 đơn vị $\log_{10} L$ cho mỗi bước 1 đơn vị $\log_{10} T_\mathrm{eff}$. Các đường cùng bán kính chỉ leo 4.

## Từ 0,08 đến khoảng 150 lần khối lượng Mặt Trời

Một ngôi sao có một khối lượng nhỏ nhất. Một khối khí nhẹ hơn khoảng $1/12$ Mặt Trời, $0{,}08\,M_\odot$, co lại và nóng lên. Nhưng tâm của nó không bao giờ đủ nóng để tổng hợp các proton [@fraknoi2022, Section 18.2]. Một khối khí như thế không phải là một ngôi sao. Các sao nhẹ nhất trong danh sách, CM Draconis A và B, có 0,23 và $0{,}21\,M_\odot$ và chỉ sáng $0{,}005\,L_\odot$.

Các sao nặng nhất thì hiếm và khó cân. Figer đã đếm các sao của cụm Arches gần tâm Thiên Hà, một cụm trẻ có nhiều sao nặng [@figer2005]. Từ số lượng các sao nhẹ hơn, ông dự đoán có vài sao trên $130\,M_\odot$, nhưng không tìm thấy sao nào. Ông đặt một giới hạn trên gần $150\,M_\odot$. Sách OpenStax chấp nhận rằng một vài sao có thể đạt tới $250\,M_\odot$ [@fraknoi2022, Section 18.2]. Dù theo cách nào, khối lượng của các sao trải trên một thừa số khoảng 2000.

Độ trưng trải rộng hơn nhiều. Trong danh sách, từ CM Draconis B đến V3903 Sagittarii A, khối lượng tăng 130 lần. Độ trưng tăng 25 triệu lần, từ $0{,}0049\,L_\odot$ lên $1{,}2 \times 10^5\,L_\odot$. Các sao phổ biến nằm ở đầu nhẹ. Phần lớn các sao trong vòng $\qty{10}{pc}$ quanh Mặt Trời là sao lùn M (@sec:hrd-the-diagram). Một sao lùn M có khối lượng nhỏ hơn khoảng một nửa khối lượng Mặt Trời [@fraknoi2022, Table 22.1].

## Thực hành: hệ số góc từ dữ liệu

::: lab lab:hrd-mass-luminosity (Hệ số góc của hệ thức khối lượng - độ trưng) {kind=data data=eclipsing-binaries}
*Mục tiêu.* Tìm số mũ $a$ của @eq:hrd-mass-luminosity, cùng độ bất định của nó, từ các sao dãy chính trong các sao đôi che khuất tách rời.

*Dữ liệu.* Tệp `stars.csv` của bộ dữ liệu `eclipsing-binaries` chứa 190 ngôi sao của Torres, Andersen và Giménez [@torres2010]. Với mỗi sao, nó cho khối lượng, bán kính, nhiệt độ hiệu dụng, hấp dẫn bề mặt $\log_{10} g$ và $\log_{10}(L/L_\odot)$, mỗi đại lượng kèm sai số. Một cờ `pms` đánh dấu các sao vẫn đang co lại về phía dãy chính. Giữ lại 180 sao có $\log_{10} g \geq 3{,}5$ (theo cm/s², đơn vị của danh sách) và `pms` bằng 0. Việc này loại bỏ các sao khổng lồ, vốn có hấp dẫn bề mặt thấp, và các sao đang co lại. Script `fetch.py` tải lại bảng từ VizieR và đối chiếu nó với tệp đã lưu.

*Phương pháp.* (1) Với mỗi sao, tính $x_i = \log_{10}(M_i/M_\odot)$ và lấy $y_i = \log_{10}(L_i/L_\odot)$. (2) Khớp đường thẳng $y = b + a x$ bằng bình phương tối thiểu, phép khớp đường thẳng của Math 3.0 (math3:P2, Chương 10):
$$ a = \frac{\sum_i (x_i - \bar x)(y_i - \bar y)}{\sum_i (x_i - \bar x)^2} , \qquad b = \bar y - a \bar x . $$
(3) Tính độ tản của các điểm quanh đường thẳng, $s = \sqrt{\sum_i (y_i - b - a x_i)^2 / (N - 2)}$. (4) Độ bất định của hệ số góc là $s/\sqrt{\sum_i (x_i - \bar x)^2}$. (5) Vẽ các phần dư $y_i - b - a x_i$ theo $x_i$, và khớp riêng các sao dưới và trên $1{,}5\,M_\odot$.

*Phân tích.* 180 sao cho $a = 3{,}857$, $b = 0{,}074$ và $s = 0{,}161$. Với $\sum_i (x_i - \bar x)^2 = 25{,}99$, độ bất định của hệ số góc là $0{,}161/\sqrt{25{,}99} = 0{,}032$:
$$ a = 3.86 \pm 0.03 . $$
Độ tản $s$ gấp bốn lần sai số trung vị 0,04 của $\log_{10} L$, nên phần lớn nó đến từ những khác biệt thật giữa các sao. Vì vậy độ bất định dùng $s$, không dùng sai số của danh sách. Sai số của khối lượng, khoảng 1 phần trăm, dời $x$ đi 0,0043 và dời $y$ dọc theo đường thẳng $3{,}86 \times 0{,}0043 = 0{,}017$, nhỏ hơn $s$ rất nhiều.

Các phần dư không phẳng. 78 sao dưới $1{,}5\,M_\odot$ cho $a = 4{,}17 \pm 0{,}11$, còn 102 sao ở trên cho $a = 3{,}65 \pm 0{,}04$. Hai hệ số góc chênh nhau 0,52, hơn bốn lần độ bất định kết hợp 0,12 của chúng, nên đường thẳng thật sự bị uốn cong. Giá trị $3{,}86 \pm 0{,}03$ là lũy thừa đơn tốt nhất trên khoảng 0,2 đến $27\,M_\odot$, và độ bất định là của hệ số góc trung bình này.

*So sánh.* Sách OpenStax cho $L \propto M^{3{,}9}$ [@fraknoi2022, Section 18.2], nằm trong độ bất định của phép khớp. Với thời gian sống trong @sec:hrd-lifetimes, giá trị tròn $a = 3{,}5$ dùng tốt hơn, vì một lí do nêu ở đó.
:::

::: check chk:hrd-mass-luminosity
1. Sao P có khối lượng gấp đôi sao Q, và cả hai đều nằm trên dãy chính. Với $a = 3{,}9$, P sáng hơn bao nhiêu lần?
2. Một sao dãy chính phát ra $100\,L_\odot$. Hãy tìm khối lượng của nó với $a = 3{,}9$.
3. Vì sao hệ thức khối lượng - độ trưng không đúng cho Sirius B?
:::
