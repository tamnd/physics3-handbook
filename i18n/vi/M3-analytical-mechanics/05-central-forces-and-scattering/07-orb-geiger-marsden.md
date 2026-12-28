---
title: "Dữ liệu: các số đếm năm 1913"
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/07-orb-geiger-marsden.md
source_hash: "1232f4fc"
translator: agent:m1ch12
reviewed_by: ""
---

@eq:orb-rutherford xác định hoàn toàn hình dạng của số đếm theo góc. Ở một năng lượng và với một lá, chỉ có hệ số tỉ lệ chung là tự do: $N(\Theta) = A/\sin^4(\Theta/2)$. Vì thế, một phép kiểm tra hình dạng cần khớp một số với dữ liệu, chứ không phải hai số. Mục này khớp số đó với các số đếm mà Geiger và Marsden công bố năm 1913. Sau đó nó xem xét phần còn dư, và hỏi phép khớp nói gì về kích thước của hạt nhân.

## Các số đếm

Geiger và Marsden đặt một nguồn hạt alpha, một lá mỏng và một màn huỳnh quang kẽm sunfua trong một hộp đã hút hết không khí (@fig:orb-opening a). Màn huỳnh quang quay quanh lá. Một người quan sát ở kính hiển vi đếm từng chớp sáng một, ở các góc từ $5^\circ$ đến $150^\circ$ [@geiger1913]. Họ trừ đi các chớp sáng thấy được khi không có lá. Họ cũng quy mọi số đếm về cùng một cường độ của nguồn, vì nguồn phân rã dần trong mỗi lần đo.

Bảng II của họ cho số đếm mỗi phút với một lá vàng và một lá bạc ở mười một góc. Bề dày được cho bằng xentimét không khí: lớp không khí làm chậm hạt alpha nhiều bằng lá kim loại. Lá vàng dày tương đương \qty{0.3}{cm} không khí và lá bạc \qty{0.45}{cm}. Bảng nằm trong bộ dữ liệu `geiger-marsden1913`, bộ mà Q1 cũng dùng, ở tệp `data/Q1/geiger-marsden1913/extract/table2-angle.csv`.

| $\Theta$ | $150^\circ$ | $135^\circ$ | $120^\circ$ | $105^\circ$ | $75^\circ$ | $60^\circ$ | $45^\circ$ | $37{,}5^\circ$ | $30^\circ$ | $22{,}5^\circ$ | $15^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| vàng | 33,1 | 43,0 | 51,9 | 69,5 | 211 | 477 | 1435 | 3300 | 7800 | 27300 | 132000 |
| bạc | 22,2 | 27,4 | 33,0 | 47,3 | 136 | 320 | 989 | 1760 | 5260 | 20300 | 105400 |

Các số đếm giảm 4000 lần từ $15^\circ$ đến $150^\circ$. Khớp một đường thẳng cho logarit của số đếm theo logarit của $1/\sin(\Theta/2)$ sẽ kiểm tra số mũ 4 trong @eq:orb-rutherford, và Q1 làm việc đó. Ở đây số mũ được giữ cố định bằng 4, và câu hỏi là liệu một hệ số $A$ duy nhất có khớp với mọi góc không.

## Phép khớp và các phần dư

Bài báo không cho biết số chớp sáng đứng sau mỗi số đếm, nên độ bất định của từng số đếm không được biết. Hãy lấy cùng một độ bất định tương đối cho mọi số đếm. Khi đó hãy khớp theo logarit, nơi mỗi điểm có cùng trọng số:

$$ \ln N_i = \ln A - 4\ln\sin\frac{\Theta_i}{2} + r_i , \qquad \ln A = \frac1m\sum_{i=1}^m \ln\left(N_i\sin^4\frac{\Theta_i}{2}\right) . $$ {#eq:orb-fit}

Phương pháp bình phương tối thiểu với một số tự do cho giá trị trung bình, và các phần dư $r_i$ có tổng bằng không (math3:P2, Chương 10). Độ tản $s$ của chúng ước lượng độ bất định của một điểm, và hệ số tỉ lệ có sai số chuẩn $s/\sqrt{m}$.

::: lab lab:orb-gm1913 (Khớp các số đếm năm 1913 bằng một số) {kind=data data=geiger-marsden1913}
*Mục tiêu.* Khớp $N = A/\sin^4(\Theta/2)$ với các số đếm trong Bảng II của Geiger và Marsden, với $A$ là số tự do duy nhất. Tìm vùng mà phép khớp đúng, và so sánh bạc với vàng.

*Dữ liệu.* Tệp `data/Q1/geiger-marsden1913/extract/table2-angle.csv`, loạt đo thứ nhất, như trong bảng trên [@geiger1913].

*Phân tích.*

1. Tự tính $1/\sin^4(\Theta/2)$ cho mỗi góc. Bài báo in các giá trị đã làm tròn, và một số khác với giá trị đúng: 1,38 thay cho 1,373 ở $135^\circ$, 7,25 thay cho 7,281 ở $75^\circ$.
2. Khớp $\ln A$ theo @eq:orb-fit với bảy điểm của vàng từ $45^\circ$ đến $150^\circ$. Tìm $A$, độ tản $s$ của các phần dư với $m - 1 = 6$ ở mẫu số, và sai số chuẩn của $A$.
3. Tính phần dư của cả mười một điểm, dưới dạng phần trăm $100(e^{r_i} - 1)$ và theo đơn vị $s$.
4. Làm tương tự với bạc.
5. Tỉ số $A_\mathrm{Ag}/A_\mathrm{Au}$ bằng $(Z_\mathrm{Ag}/Z_\mathrm{Au})^2$ nhân với tỉ số giữa số nguyên tử trên một đơn vị diện tích của hai lá. Theo một quy tắc thời đó, một nguyên tử làm chậm hạt alpha tỉ lệ với $\sqrt{M}$, trong đó $M$ là nguyên tử khối của nó. Vậy một lá có bề dày không khí $t$ chứa số nguyên tử tỉ lệ với $t/\sqrt{M}$. Tìm $Z_\mathrm{Ag}/Z_\mathrm{Au}$ từ các số đếm, với $M = 107{,}87$ và $196{,}97$.

*Kết quả.* Với vàng, $A = 29{,}5 \pm 0{,}5$ số đếm mỗi phút và $s = 0{,}043$. Bảy điểm tản ra 4,3 phần trăm quanh đường cong, và các phần dư lớn nhất là $-6{,}6$ và $+6{,}3$ phần trăm (@fig:orb-gm-fit). Bạc cho $A = 19{,}5 \pm 0{,}4$ với $s = 0{,}049$. Độ tản 4,3 phần trăm là mức mà khoảng 540 chớp sáng mỗi điểm sẽ cho do ngẫu nhiên, vì $1/\sqrt{540} = 0{,}043$. Dưới $45^\circ$, các số đếm nằm trên đường cong. Với vàng, chúng cao hơn 20, 19, 34 và 30 phần trăm ở $37{,}5^\circ$, $30^\circ$, $22{,}5^\circ$ và $15^\circ$, tức bốn đến bảy lần $s$. Tỉ số của các hệ số tỉ lệ là $A_\mathrm{Ag}/A_\mathrm{Au} = 0{,}661 \pm 0{,}016$, và

$$ \frac{Z_\mathrm{Ag}}{Z_\mathrm{Au}} = \left(0.661\times\frac{0.3}{0.45}\times\sqrt{\frac{107.87}{196.97}}\right)^{1/2} = 0.571 \pm 0.007 , $$

so với $47/79 = 0{,}595$ theo số hiệu nguyên tử.

*Những điểm cần nghi ngờ.* Phần tăng ở góc nhỏ không phải do ngẫu nhiên. Ở đó bề rộng của chùm hẹp hạt alpha không nhỏ so với góc, và các tác giả đã hiệu chỉnh số đếm tới 20 phần trăm vì bề rộng này. Một chùm rộng trộn lẫn các góc, và ở chỗ đường cong dốc, sự trộn lẫn đó làm tăng số đếm. Phần tăng có cùng cỡ với phần hiệu chỉnh đó, mà bản thân phần hiệu chỉnh cũng không chắc chắn. Tỉ số các điện tích dựa vào quy tắc về sự làm chậm của một nguyên tử và vào các bề dày cho tới một hoặc hai chữ số. Vì thế một khoảng chênh 4 phần trăm so với $47/79$ không có gì đáng ngạc nhiên. Tự bản thân phép khớp không nói gì về số mũ 4: số mũ 4,04, giá trị tốt nhất từ $45^\circ$, khớp bảy điểm này cũng tốt gần như vậy.

::: safety
Đây là bài thí nghiệm với dữ liệu đã công bố, không phải bài thí nghiệm tại nhà. Nguồn của họ là xạ khí radi và các sản phẩm phân rã của nó, một chất khí phóng xạ được hàn kín trong thủy tinh. Những nguồn như của họ chứa hàng chục milicuri. Chúng phát ra tia gamma cũng như hạt alpha, và khí rò rỉ ra sẽ bị hít vào. Việc dùng chúng cần giấy phép, che chắn bức xạ và một phòng thí nghiệm có giám sát. Đừng bao giờ mở một thiết bị báo khói để lấy nguồn americi của nó.
:::
:::

::: figure fig:orb-gm-fit {fig=m3-05-gm-fit width=1}
Các số đếm trong Bảng II của Geiger và Marsden (1913), loạt đo thứ nhất [@geiger1913]. (a) Số đếm mỗi phút theo góc, trên thang logarit, với vàng (chấm) và bạc (vòng tròn). Các đường cong là $A/\sin^4(\Theta/2)$, với $A$ khớp theo bảy điểm từ $45^\circ$ đến $150^\circ$ (vùng tô đậm). (b) Các phần dư tính bằng phần trăm. Dải là độ tản $\pm s$ của các điểm vàng; dưới $45^\circ$ phần lớn số đếm nằm cao hẳn trên đường cong.
:::

## Kích thước của hạt nhân

Công thức Rutherford coi hạt nhân là một điểm. Nó đúng chừng nào hạt alpha chưa chạm tới hạt nhân, và phép khớp cho thấy nó đúng tới $150^\circ$, góc lớn nhất của bảng. Nguồn phát ra hạt alpha có vài mức năng lượng; các hạt nhanh nhất, của radi C, có \qty{7.7}{MeV}. Theo @eq:orb-rmin-coulomb với $d = \qty{30.15}{fm}$ của @ex:orb-closest, một hạt alpha bị lệch $150^\circ$ đã tới cách

$$ r_\mathrm{min} = \frac{\qty{30.15}{fm}}{2}\left(1 + \frac{1}{\sin 75^\circ}\right) = \qty{30.7}{fm} $$

tâm hạt nhân vàng, và ở đó vẫn chịu lực đẩy của một điện tích điểm. Vậy bán kính của hạt nhân nhỏ hơn khoảng \qty{30}{fm}. Sự làm chậm trong lá hạ năng lượng xuống một chút và nâng cận này lên một chút. Nguyên tử vàng có bán kính khoảng \qty{0.14}{nm}, lớn hơn trên 4000 lần.

Giới hạn này là một cận trên. Các hạt alpha năm 1913 không đủ năng lượng để chạm tới hạt nhân, nên các số đếm không thể cho biết nó nhỏ hơn bao nhiêu. Các thí nghiệm sau này với những hạt nhanh hơn, và với electron, cho bán kính của vàng vào khoảng \qty{7}{fm}. Kích thước này lần đầu lộ ra khi các hạt alpha bắn vào những hạt nhân nhẹ, mà chúng chạm tới được, thôi tuân theo @eq:orb-rutherford ở góc lớn.

::: check chk:orb-gm1913
1. Vì sao khớp một số là đủ để kiểm tra hình dạng của công thức Rutherford?
2. Số đếm ở $150^\circ$ là 33,1 mỗi phút. Nếu một người quan sát đếm trong 15 phút, độ bất định tương đối do ngẫu nhiên là bao nhiêu?
3. Một lá bạc có cùng bề dày không khí như lá vàng sẽ cho tỉ số $A_\mathrm{Ag}/A_\mathrm{Au}$ bằng bao nhiêu, với các điện tích thật và quy tắc ở bước 5?
:::
