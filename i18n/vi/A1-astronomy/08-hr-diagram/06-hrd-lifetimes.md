---
title: Thời gian sống và cụm sao
source: content/A1-astronomy/08-hr-diagram/06-hrd-lifetimes.md
source_hash: "cba41bdb"
translator: agent:m1ch12
reviewed_by: ""
---

Một ngôi sao nặng chứa nhiều nhiên liệu hơn một sao nhẹ, nhưng nó đốt nhiên liệu nhanh hơn rất nhiều. Hệ thức khối lượng - độ trưng cho biết nhanh hơn bao nhiêu, nên nó cho biết mỗi ngôi sao ở trên dãy chính bao lâu. Các cụm sao sinh ra cùng nhau kiểm chứng quy tắc này. Biểu đồ HR của chúng cho thấy những sao nào đã dùng hết nhiên liệu, và từ đó cho biết tuổi của mỗi cụm.

## Thời gian sống theo khối lượng

Chương 7 đã định nghĩa thời gian sống trên dãy chính là khoảng thời gian một ngôi sao đốt hiđrô ở tâm của nó (@sec:str-fusion). Nhiên liệu tăng theo khối lượng $M$ và được tiêu với tốc độ $L$, nên thời gian sống tỉ lệ với $M/L$. Mặt Trời sống khoảng mười tỉ năm (@ex:str-lifetime). Với $L \propto M^a$ từ @eq:hrd-mass-luminosity, thời gian sống tỉ lệ với $M^{1-a}$. Ta lấy $a = 3{,}5$:
$$ t_\mathrm{MS} \propto \frac{M}{L} \propto M^{-2.5} , \qquad t_\mathrm{MS} \approx \qty{1.0e10}{yr} \times \left( \frac{M}{M_\odot} \right)^{-2.5} . $$ {#eq:hrd-lifetime}
Một ngôi sao nặng gấp đôi Mặt Trời sống lâu bằng $2^{-2{,}5} = 0{,}18$ lần, và một ngôi sao nặng gấp mười lần sống lâu bằng $10^{-2{,}5} = 0{,}003$ lần.

Vì sao lấy 3,5, khi phép khớp của @lab:hrd-mass-luminosity cho 3,86? Quy tắc $t \propto M/L$ giả thiết rằng mọi ngôi sao đều đốt cùng một tỉ lệ hiđrô của nó như Mặt Trời, và điều này chỉ đúng gần đúng. Các mô hình sao theo dõi quá trình đốt một cách chi tiết. Thời gian sống mà chúng tính được giảm theo $M^{-2{,}5}$ từ 1,7 đến $40\,M_\odot$ [@fraknoi2022, Table 22.1], nên @eq:hrd-lifetime dùng giá trị tròn 3,5. @fig:hrd-lifetime so sánh hai cách.

::: figure fig:hrd-lifetime {fig=a1-08-lifetime width=0.8}
Thời gian sống trên dãy chính theo khối lượng, cả hai trên thang lôgarit. Đường thẳng là @eq:hrd-lifetime. Các chấm là thời gian sống trong sách OpenStax cho các sao loại O5 đến M0, tính bằng các mô hình sao [@fraknoi2022, Table 22.1]. Đường nét đứt là tuổi của Vũ trụ, 13,8 tỉ năm [@planck2020]. Hai hình vuông rỗng là các ngôi sao của @ex:hrd-lifetimes.
:::

Từ sao F0 có $1{,}7\,M_\odot$ đến sao O5 có $40\,M_\odot$, đường thẳng và các mô hình khớp nhau trong vòng 3 phần trăm. Dưới Mặt Trời thì chúng tách ra. Đường thẳng cho 18 tỉ năm với sao K0 có $0{,}8\,M_\odot$, so với 14 tỉ năm từ các mô hình. Với sao M0 có $0{,}4\,M_\odot$, nó cho 99 tỉ năm, so với 200 tỉ năm. Vậy @eq:hrd-lifetime là một quy tắc ước lượng, chính xác tới 15 phần trăm từ 1 đến $40\,M_\odot$ và tới một thừa số 2 ở dưới.

::: example ex:hrd-lifetimes (Một sao nặng và một sao nhẹ)
Hãy tìm thời gian sống trên dãy chính của các sao có $2\,M_\odot$ và $0{,}5\,M_\odot$ từ @eq:hrd-lifetime.

Với $2\,M_\odot$, $2^{-2{,}5} = 1/5{,}66 = 0{,}177$, nên $t_\mathrm{MS} = \qty{1.8e9}{yr}$, tức 1,8 tỉ năm. Với $0{,}5\,M_\odot$, $0{,}5^{-2{,}5} = 5{,}66$, nên $t_\mathrm{MS} = \qty{5.7e10}{yr}$, tức 57 tỉ năm.

Sao nhẹ sống lâu hơn 32 lần, dù nó chỉ có một phần tư lượng nhiên liệu. Thời gian sống của nó gấp bốn lần tuổi của Vũ trụ, 13,8 tỉ năm [@planck2020]. Vậy chưa có ngôi sao nào nặng nửa khối lượng Mặt Trời rời khỏi dãy chính. Sao $2\,M_\odot$ có nhiên liệu của hai Mặt Trời nhưng sáng như 11 Mặt Trời, theo @eq:hrd-mass-luminosity với $a = 3{,}5$.
:::

## Cụm sao

Một **cụm sao** là một nhóm sao sinh ra cùng nhau từ một đám mây khí, gần như cùng lúc và với cùng thành phần [@fraknoi2022, Section 22.2]. Các sao của nó cũng ở gần như cùng một khoảng cách tới chúng ta. Vì vậy một môđun khoảng cách đổi mọi cấp sao của chúng thành cấp sao tuyệt đối, và các sao khác nhau chủ yếu ở khối lượng. Một cụm sao là một thí nghiệm do tự nhiên dựng sẵn: các sao với nhiều khối lượng, tất cả cùng một tuổi.

Cụm sao có hai loại [@fraknoi2022, Table 22.3]. Các cụm sao mở nằm trong đĩa của Thiên Hà, và có hàng nghìn cụm như thế. Mỗi cụm có từ 50 đến một nghìn sao hoặc hơn, trong một vùng rộng chưa tới $\qty{9}{pc}$. Phần lớn có tuổi vài trăm triệu năm hoặc trẻ hơn. Các cụm sao cầu nằm trong quầng và trong phần phình trung tâm của Thiên Hà, và khoảng 150 cụm đã được biết. Mỗi cụm có $10^4$ đến $10^6$ sao, trong một khối cầu rộng 15 đến $\qty{140}{pc}$, và chúng có tuổi hàng tỉ năm. Chương 10 đặt cả hai loại vào trong Thiên Hà.

## Điểm rẽ

Trong một cụm có tuổi $t$, các sao có thời gian sống trên dãy chính ngắn hơn $t$ đã dùng hết hiđrô ở tâm của chúng. Các sao nặng nhất đi trước. Vì vậy dãy chính của một cụm kết thúc ở phía trên, tại khối lượng có thời gian sống bằng tuổi của cụm. **Điểm rẽ khỏi dãy chính** là điểm ở đỉnh dãy chính của một cụm, nơi các sao của nó bắt đầu rời khỏi dãy chính [@fraknoi2022, Section 22.3]. Cụm càng già thì điểm rẽ càng thấp. Giải @eq:hrd-lifetime để tìm khối lượng tại điểm rẽ:
$$ \frac{M_\mathrm{to}}{M_\odot} = \left( \frac{t}{\qty{1.0e10}{yr}} \right)^{-0.4} . $$ {#eq:hrd-turn-off-mass}

@fig:hrd-clusters cho thấy ba cụm sao mở từ Gaia DR3: Tua Rua, Hyades và M67. Các thành viên là của Gaia Collaboration, Babusiaux và cộng sự, và mỗi cấp sao tuyệt đối dùng môđun khoảng cách mà họ tìm được cho cụm [@babusiaux2018; @vallenari2023]. Ba biểu đồ có chung dãy chính ở phần dưới, nhưng phần đỉnh của chúng khác nhau.

::: figure fig:hrd-clusters {fig=a1-08-clusters width=1 interactive=hrd-cluster-age}
Biểu đồ HR của ba cụm sao mở, cấp sao tuyệt đối $M_G$ theo màu $G_\mathrm{BP} - G_\mathrm{RP}$ từ Gaia DR3 [@vallenari2023]. Các thành viên và các môđun khoảng cách 5,667 (Tua Rua), 3,389 (Hyades) và 9,726 (M67) là của Babusiaux và cộng sự [@babusiaux2018]. Không có hiệu chỉnh cho bụi, vốn làm Tua Rua và M67 đỏ hơn vài phần trăm cấp sao. Đường màu xám là dãy chính của các sao lùn trung bình [@pecaut2013]. Đường nét đứt là một phác họa của điểm rẽ. Độ trưng của nó suy ra từ tuổi của Babusiaux và cộng sự, theo @eq:hrd-turn-off-mass và @eq:hrd-mass-luminosity với $a = 3{,}5$. Nó được vẽ tại $M_G$ của một sao lùn trung bình có độ trưng ấy. Trong hình động, một thanh trượt đặt tuổi, và điểm rẽ di chuyển dọc theo dãy chính của cả ba cụm.
:::

Tua Rua trẻ nhất, khoảng 110 triệu năm tuổi [@babusiaux2018]. Dãy chính của nó chạy lên tới ngôi sao sáng nhất trong danh sách, Pleione, ở $M_G = -0{,}5$, và chưa có sao khổng lồ nào xuất hiện. Theo @eq:hrd-turn-off-mass, điểm rẽ nằm ở khoảng $6\,M_\odot$, cao hơn đỉnh của danh sách. Vậy các sao nặng hơn của cụm ở đâu? Sáu ngôi sao sáng nhất của cụm, Alcyone, Atlas, Electra, Maia, Merope và Taygeta, không nằm trong các thành viên của danh sách. Chúng sẽ kéo dài đỉnh của biểu đồ về phía điểm rẽ ấy.

Hyades, khoảng 790 triệu năm tuổi [@babusiaux2018], đã mất các sao nặng hơn của nó. Dãy chính của nó kết thúc gần $M_G = 0{,}8$ tại $G_\mathrm{BP} - G_\mathrm{RP} = 0{,}2$, giữa các sao A. Hai sao khổng lồ nằm ở phía trên bên phải, gần $M_G = 0$. M67 còn già hơn, khoảng 3,5 tỉ năm tuổi [@babusiaux2018]. Dãy chính của nó kết thúc gần $M_G = 3$, tại các sao chỉ nóng hơn Mặt Trời một chút. Phía trên điểm rẽ, một nhánh sao dẫn sang phải, về phía các sao khổng lồ.

::: example ex:hrd-cluster-age (Tuổi của M67 từ điểm rẽ)
Trong @fig:hrd-clusters, dãy chính của M67 kết thúc gần $M_G = 3{,}0$, tại $G_\mathrm{BP} - G_\mathrm{RP} = 0{,}7$. Hãy tìm tuổi của cụm.

Các sao ở điểm rẽ có màu gần như của Mặt Trời, nên có hiệu chỉnh toàn phần gần như nhau. Khi đó độ trưng của chúng suy ra từ hiệu $M_G$ với một sao G2 V, $M_G = 4{,}64$ [@pecaut2013]:
$$ \frac{L}{L_\odot} = 10^{-0.4\,(3.0 - 4.64)} = 10^{0.66} = 4.5 . $$
Theo @eq:hrd-mass-luminosity với $a = 3{,}5$, khối lượng là $4{,}5^{1/3{,}5}\,M_\odot = 1{,}54\,M_\odot$. Theo @eq:hrd-lifetime, $t_\mathrm{MS} = \qty{1.0e10}{yr} \times 1{,}54/4{,}5 = \qty{3.4e9}{yr}$. Các sao ở điểm rẽ đang kết thúc đời của chúng trên dãy chính lúc này, nên cụm có tuổi khoảng 3,4 tỉ năm.

Babusiaux và cộng sự khớp các mô hình sao với toàn bộ biểu đồ và tìm được 3,5 tỉ năm [@babusiaux2018], gần với giá trị của ta. Điểm rẽ khó đọc chính xác hơn 0,3 cấp sao. Điều đó làm $L$ thay đổi 30 phần trăm và tuổi thay đổi 20 phần trăm.
:::

Từ một điểm rẽ ở $M_G = 0{,}8$, cũng các bước ấy cho Hyades tuổi 0,8 tỉ năm. Điều này phù hợp với 790 triệu năm của Babusiaux và cộng sự. Các đường nét đứt của @fig:hrd-clusters chạy các bước theo chiều ngược lại, từ tuổi đến điểm rẽ. Với Hyades và M67, chúng rơi gần các đầu mút của dãy chính. Vậy @eq:hrd-lifetime đúng cho các tuổi từ 0,8 đến 3,5 tỉ năm.

Các cụm sao cầu còn già hơn nữa, và những cụm trẻ nhất trong số đó có tuổi khoảng 11 tỉ năm [@fraknoi2022, Section 22.3]. Theo @eq:hrd-turn-off-mass, các sao ở điểm rẽ của chúng có $0{,}96\,M_\odot$, nhỏ hơn Mặt Trời một chút. Các cụm này là một trong những vật thể già nhất trong Thiên Hà.

::: check chk:hrd-lifetimes
1. Sao P có khối lượng gấp 4 lần sao Q. Theo @eq:hrd-lifetime, Q ở trên dãy chính lâu hơn bao nhiêu lần?
2. Vì sao dãy chính của một cụm già kết thúc thấp hơn trên biểu đồ so với dãy chính của một cụm trẻ?
3. Một cụm có tuổi 1 tỉ năm. Hãy tìm khối lượng tại điểm rẽ của nó.
4. Vì sao các sao của một cụm là phép thử tốt hơn cho thời gian sống so với các sao gần Mặt Trời?
:::
