---
title: Tỉ số và tích
source: content/F2-measurement-and-uncertainty/07-correlation/04-cov-ratio.md
source_hash: "c675fce7"
translator: agent
reviewed_by: ""
---

Hãy cân hai vật trên cùng một cân nhà bếp chỉ cao hơn thực 1 phần trăm. Khi đó cả hai số đọc đều lớn quá 1 phần trăm, nhưng tỉ số của chúng vẫn đúng. Độ bất định của tỉ số có biết điều đó không? Tỉ số là tích các lũy thừa, giống như khối lượng riêng hay $g$ của con lắc. Chương 6 đã cho định luật của các mô hình như vậy ở dạng tương đối, với các đầu vào độc lập (@eq:prp-power). Hiệp phương sai thêm vào đó các số hạng chéo. Chính các số hạng chéo quyết định hiệu chuẩn chung có ích hay có hại.

## Dạng tương đối với hiệp phương sai

Xét $y = C\, x_1^{p_1} x_2^{p_2} \cdots x_N^{p_N}$ với hằng số đúng $C$. Khi đó hệ số độ nhạy của $x_i$ là $c_i = p_i\, y/x_i$. Đưa nó vào @eq:cov-law và chia cho $y^2$:
$$ u_\mathrm{r}^2(y) = \sum_{i=1}^{N} p_i^2\, u_\mathrm{r}^2(x_i) + 2 \sum_{i=1}^{N-1} \sum_{j=i+1}^{N} p_i p_j\, \frac{u(x_i, x_j)}{x_i x_j} . $$ {#eq:cov-power}
Phân số trong mỗi số hạng chéo là hiệp phương sai tương đối, $r(x_i, x_j)\, u_\mathrm{r}(x_i)\, u_\mathrm{r}(x_j)$. Định luật cần các điều kiện của @eq:cov-law, và mọi ước lượng phải xa không để mỗi độ bất định tương đối đều nhỏ.

Số hạng chéo đẩy kết quả về phía nào? Dấu của nó là dấu của $p_i p_j\, u(x_i, x_j)$. Xét hiệp phương sai dương. Hai đầu vào cùng phía gạch phân số, cùng nhân hoặc cùng chia, cho số hạng dương, và tương quan có hại. Một đầu vào ở trên gạch và một ở dưới cho số hạng âm, và tương quan có ích.

## Một hệ số hiệu chuẩn chung

Cân nhà bếp ở đầu mục là trường hợp dễ thấy nhất. Giả sử mọi đầu vào được đọc trên một dụng cụ có hệ số hiệu chuẩn $K$ mà bạn không biết chính xác: $x_i = K\, r_i$, trong đó $r_i$ là số đọc. Khi đó
$$ y = C\, K^{p_1 + p_2 + \dots + p_N}\, r_1^{p_1} r_2^{p_2} \cdots r_N^{p_N} . $$
Hệ số chỉ đi vào $y$ một lần, với lũy thừa $\sum_i p_i$, nên nó cộng $\lvert \sum_i p_i \rvert\, u_\mathrm{r}(K)$ vào $u_\mathrm{r}(y)$. Viết mô hình như vậy, với $K$ là một đầu vào riêng, thì không cần hiệp phương sai. Với tỉ số, $p_1 + p_2 = 1 - 1 = 0$, nên hệ số triệt tiêu dù lớn bao nhiêu. Với tích hai số đọc, nó đi vào hai lần.

Hai cách phải cho cùng kết quả, và quả thật là vậy. Viết theo $x_1$ và $x_2$, tỉ số có số hạng chéo $2 \times 1 \times (-1) \times u_\mathrm{r}^2(K)$, và số hạng này bớt đi hai bình phương $u_\mathrm{r}^2(K)$ mà các đầu vào mang theo. Viết theo $K$, hệ số không hề xuất hiện. @fig:cov-ratio cho thấy sự triệt tiêu với hai khối lượng trên một cái cân.

::: example ex:cov-ratio (Tỉ số của hai khối lượng trên một cái cân)
Một cân nhà bếp có màn hình hiện đến 0,1 g đọc được $m_1 = \qty{250.0}{g}$ và $m_2 = \qty{100.0}{g}$. Hiệu chuẩn của nó sai không quá 1 phần trăm so với giá trị thực. Tìm $u_\mathrm{r}$ của mỗi khối lượng và của tỉ số $m_1/m_2$.

*Ước lượng.* Mỗi khối lượng được biết đến khoảng $1/\sqrt{3}$ phần trăm, gần 0,6 phần trăm, do hiệu chuẩn. Tỉ số mất phần hiệu chuẩn và chỉ giữ phần màn hình, gần $0{,}05/100$, tức vài phần trăm của một phần trăm.

*Giải.* Hệ số hiệu chuẩn có $u_\mathrm{r}(K) = 0{,}01/\sqrt{3} = 0{,}57735$ phần trăm. Màn hình cộng $u = 0{,}05/\sqrt{3}\ \mathrm{g} = \qty{0.028868}{g}$ vào mỗi số đọc, một cách độc lập. Vậy $u_\mathrm{r}(m_1) = \sqrt{0{,}57735^2 + (100 \times 0{,}028868/250{,}0)^2}\ \% = 0{,}57747$ phần trăm, và $u_\mathrm{r}(m_2) = 0{,}57807$ phần trăm. Với tỉ số $m_1/m_2 = 2{,}5$, hệ số triệt tiêu, và
$$ u_\mathrm{r}\Bigl( \frac{m_1}{m_2} \Bigr) = \sqrt{ \Bigl( \frac{0.028868}{250.0} \Bigr)^2 + \Bigl( \frac{0.028868}{100.0} \Bigr)^2 } = 0.031091\ \% . $$
Nếu coi là độc lập, hai khối lượng sẽ cho 0,81709 phần trăm, lớn gấp 26 lần.

*Kiểm tra.* Hai khối lượng có $r(m_1, m_2) = 0{,}57735^2/(0{,}57747 \times 0{,}57807) = 0{,}99855$. Đưa nó vào @eq:cov-power với các lũy thừa 1 và $-1$: $0{,}57747^2 + 0{,}57807^2 - 2 \times 0{,}99855 \times 0{,}57747 \times 0{,}57807$ là $9{,}667 \times 10^{-4}$ tính bằng phần trăm bình phương, căn của nó là 0,03109 phần trăm.
:::

::: figure fig:cov-ratio {fig=f2-07-ratio width=1}
Tỉ số của hai khối lượng trên một cân nhà bếp. (a) Hai khối lượng, 250,0 g và 100,0 g, dưới dạng các cột, mỗi cột có dải độ bất định tương đối 0,58 phần trăm từ hiệu chuẩn của cân, vẽ rộng gấp mười lần. Cả hai cột cùng co giãn theo một hệ số chưa biết. (b) Độ bất định chuẩn tương đối của tỉ số theo hệ số tương quan của hai khối lượng, từ 0 đến 1, tính bằng phần trăm trên thang logarit. Nó giảm từ 0,817 phần trăm tại $r = 0$ xuống 0,031 phần trăm tại $r = 0{,}9986$, được đánh dấu.
:::

## Một độ lệch chung: khối lượng riêng của một đồng xu

Không phải sai số chung nào cũng triệt tiêu gọn như thế. Thước cặp có hai mỏ không khép về đúng không sẽ cộng cùng một chiều dài vào mọi số đọc. Độ lệch ấy lớn so với chiều dài ngắn và nhỏ so với chiều dài dài, nên nó không triệt tiêu như một hệ số. Trong khối lượng riêng của đồng xu, $\rho = 4m/(\pi D^2 H)$, cả $D$ và $H$ đều nằm ở mẫu. Vậy số hạng chéo của chúng dương, và độ lệch chung có hại.

::: example ex:cov-coin (Khối lượng riêng của một đồng xu)
Đồng xu của @ex:cov-caliper có $D = \qty{21.21}{mm}$ và $H = \qty{1.95}{mm}$, với $u(D) = u(H) = \qty{0.011902}{mm}$ và $u(D, H) = \qty{1.3333e-4}{mm^2}$. Một cân tiểu li cho $m = \qty{5.000}{g}$ với $u(m) = \qty{0.005}{g}$, độc lập với thước cặp. Tìm $\rho$ và $u(\rho)$, có và không có hiệp phương sai.

*Ước lượng.* Bề dày là đầu vào yếu: 0,012 mm trên 1,95 mm là 0,6 phần trăm. Đường kính cộng $2 \times 0{,}06$ phần trăm và khối lượng 0,1 phần trăm. Số hạng chéo sẽ cộng vài phần mười của một phần trăm bình phương.

*Giải.* $\rho = 4 \times \qty{5.000}{g} / (\pi \times 21{,}21^2 \times 1{,}95\ \mathrm{mm^3}) = 7{,}2571$ g/cm³. Các lũy thừa là $1$ với $m$, $-2$ với $D$ và $-1$ với $H$. Tính bằng phần trăm bình phương, các số hạng của @eq:cov-power là 0,01000 với $m$, $(2 \times 100 \times 0{,}011902/21{,}21)^2 = 0{,}01260$ với $D$, $(100 \times 0{,}011902/1{,}95)^2 = 0{,}37256$ với $H$, và số hạng chéo
$$ 2 \times (-2) \times (-1) \times \frac{\qty{1.3333e-4}{mm^2}}{\qty{21.21}{mm} \times \qty{1.95}{mm}} \times 10^4 = 0.12895 . $$
Không có nó, $u_\mathrm{r}(\rho) = \sqrt{0{,}39516}\ \% = 0{,}62862$ phần trăm. Có nó, $u_\mathrm{r}(\rho) = \sqrt{0{,}52411}\ \% = 0{,}72395$ phần trăm, tức lớn hơn 15 phần trăm. Vậy $\rho = 7{,}257$ g/cm³ với $u(\rho) = 0{,}053$ g/cm³, so với 0,046 g/cm³ khi không có hiệp phương sai.

*Kiểm tra.* Hãy coi độ lệch chung là một đầu vào riêng, $\delta_0$, với $D = D_\mathrm{read} - \delta_0$ và $H = H_\mathrm{read} - \delta_0$. Hệ số độ nhạy tương đối của nó là $2/D + 1/H = \qty{0.60712}{mm^{-1}}$, và nhân với $u_0 = \qty{0.011547}{mm}$ nó cho 0,70104 phần trăm. Màn hình cộng $2 \times 0{,}0028868/21{,}21$ và $0{,}0028868/1{,}95$, tức 0,02722 và 0,14804 phần trăm, và khối lượng 0,1 phần trăm. Tổng cầu phương của chúng lại là 0,72395 phần trăm. @fig:cov-coin cho thấy các số hạng.
:::

::: figure fig:cov-coin {fig=f2-07-coin width=1}
Khối lượng riêng của một đồng xu, $\rho = 4m/(\pi D^2 H)$. (a) Đồng xu như một hình trụ ngắn với khối lượng $m$, đường kính $D$ và bề dày $H$; một thước cặp đọc cả hai chiều dài. (b) Các số hạng của $u_\mathrm{r}^2(\rho)$ tính bằng phần trăm bình phương, dưới dạng các cột: 0,010 với $m$, 0,013 với $D$, 0,373 với $H$ và 0,129 với hiệp phương sai của $D$ và $H$. Không có cột cuối, $u_\mathrm{r}(\rho) = 0{,}629$ phần trăm; có nó, 0,724 phần trăm.
:::

## Khi nào tương quan có ích

Cái cân và đồng xu cho ta một quy tắc. Hiệp phương sai dương giữa hai đầu vào có ích khi mô hình lấy hiệu hay tỉ số của chúng. Nó có hại khi mô hình lấy tổng hay tích, còn hiệp phương sai âm thì ngược lại. Trường hợp nào cũng vậy, dấu của $p_i p_j\, u(x_i, x_j)$ trong @eq:cov-power, hay của $c_i c_j\, u(x_i, x_j)$ trong @eq:cov-law, quyết định điều đó. Người thiết kế cẩn thận tận dụng điều này. Những thứ cần so sánh được đọc trên cùng một dụng cụ. Những thứ cần nhân với nhau được đọc trên các dụng cụ có hiệu chuẩn riêng.

::: check chk:cov-ratio
1. Một công suất $P = V^2/R$ được tìm từ một điện áp và một điện trở đọc trên cùng một đồng hồ có hệ số hiệu chuẩn với $u_\mathrm{r}(K) = 0{,}2$ phần trăm. Hệ số này cộng bao nhiêu vào $u_\mathrm{r}(P)$?
2. Với đồng xu, hiệp phương sai của $D$ và $H$ sẽ có ích hay có hại nếu mô hình là $D/H$?
3. Tỉ số của hai khối lượng trên một cái cân là $m_1/m_2$. Sai số nào không triệt tiêu trong nó?
:::
