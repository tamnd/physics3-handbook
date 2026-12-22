---
title: "Thực hành: hai con lắc liên kết"
source: content/M2-oscillations-and-waves/04-coupled-oscillators/06-cpl-coupled-pendulums.md
source_hash: "6a77629e"
translator: agent:e1ch02
reviewed_by: ""
---

Hai cái chai của phần mở đầu là các dao động tử liên kết rẻ nhất mà bạn có thể làm. Trong bài thực hành này, bạn treo hai chai nước vào một sợi dây chùng giữa hai chiếc ghế, quay phim chúng bằng điện thoại, và đo chu kì phách cho năm mức liên kết. Bạn thay đổi liên kết bằng cách dời hai sợi chỉ dọc theo sợi dây. Bạn cũng cho hệ dao động trong từng mode chuẩn, đo thời gian của nó, và so sánh chu kì phách với $2\pi/(\omega_2 - \omega_1)$ từ @eq:cpl-beat-period. Với một mô hình ngắn của sợi dây, chỉ cần một thước dây là tính được cả hai tần số của mode. Các bảng và các đồ thị của bài thực hành này cho thấy số đọc mô phỏng, không phải kết quả đo. @fig:cpl-lab-setup cho thấy cách bố trí.

::: figure fig:cpl-lab-setup {fig=m2-04-lab-setup width=1}
Cách bố trí, đúng tỉ lệ, cho lần đo với $d = \qty{0.50}{m}$. (a) Nhìn từ phía trước. Sợi dây được buộc vào hai chiếc ghế tại hai điểm cách nhau $D = \qty{1.20}{m}$, các nút buộc của hai sợi chỉ cách nhau $d$, và mỗi nút buộc thấp hơn đường nối hai chỗ buộc một đoạn $h$. Mỗi chai treo thấp hơn nút buộc của nó một đoạn $L$ và lắc về phía bạn và ra xa bạn. (b) Nhìn từ trên xuống. Điện thoại quay cả hai dao động từ một bên, nghiêng khoảng $45^\circ$ so với sợi dây.
:::

## Một mô hình của sợi dây

@sec:cpl-equations đã nói rằng sợi dây chùng tác dụng như một lò xo liên kết. Mục này tìm độ mạnh của liên kết cho một sợi dây. Khi một chai lắc, nó kéo nút buộc của nó sang bên, và sợi dây kéo nút buộc trở lại. Nút buộc gần như không có khối lượng, nên các lực tác dụng lên nó có tổng bằng không ở mỗi thời điểm.

::: derivation der:cpl-lab-cord (Các mode của hai cái chai trên một sợi dây)
Gọi $x_1$ và $x_2$ là độ dịch chuyển sang bên của hai chai, mỗi chai có khối lượng $m$, và $u_1$ và $u_2$ là độ dịch chuyển của hai nút buộc, vuông góc với mặt phẳng của sợi dây. Sợi chỉ của chai 1 có chiều dài $L$ và lực căng $mg$. Vậy nó kéo nút buộc của nó sang bên với lực $mg(x_1 - u_1)/L$, và kéo chai trở lại với cùng lực đó. Phần ngoài của sợi dây mang trọng lượng $mg$ tại nút buộc và hai đầu của nó chênh nhau một độ cao $h$. Nó kéo nút buộc trở lại với lực $mg\,u_1/h$, như một con lắc dài $h$. Phần giữa của sợi dây nằm ngang, với lực căng $H = mg(D - d)/(2h)$, và nó kéo nút buộc với lực $H(u_1 - u_2)/d$.

Trong mode 1, $u_1 = u_2$, và phần giữa không kéo. Điều kiện cân bằng của các lực lên nút buộc, $mg(x_1 - u_1)/L = mg\,u_1/h$, cho $u_1 = hx_1/(L + h)$. Khi đó lực lên chai là $-mg\,x_1/(L + h)$: chai lắc như một con lắc dài $L + h$. Trong mode 2, $u_1 = -u_2$, và phần giữa kéo với lực $2Hu_1/d$. Khi đó sợi dây kéo nút buộc trở lại với lực $mg\,u_1/h + mg\,u_1(D - d)/(hd) = mg\,u_1D/(hd)$. Nút buộc xử sự như một con lắc dài $hd/D$, và chai như một con lắc dài $L + hd/D$. Vậy
$$ \omega_1 = \sqrt{\frac{g}{L + h}}, \qquad \omega_2 = \sqrt{\frac{g}{L + hd/D}}, \qquad \varepsilon = \frac{\omega_2^2 - \omega_1^2}{2\omega_1^2} = \frac{(D - d)\,h}{2(LD + hd)} . $$ {#eq:cpl-lab-modes}
:::

Công thức cuối suy ra từ $k = m\omega_1^2$ và $k + 2k_\mathrm{c} = m\omega_2^2$. Khối lượng của các chai bị triệt tiêu: một chai nặng hơn kéo sợi dây căng hơn theo cùng một hệ số. [Độ chùng]{.idx key="độ chùng của sợi dây"} $h$ quyết định liên kết. Một sợi dây căng, với $h$ nhỏ, cho liên kết yếu, và một sợi dây không chùng thì không cho liên kết nào, vì các nút buộc của nó không thể chuyển động. Dời hai nút buộc ra xa nhau làm $D - d$ nhỏ đi, và trên một sợi dây có chiều dài cố định nó cũng làm $h$ nhỏ đi, nên liên kết giảm nhanh. Mô hình bỏ qua khối lượng của sợi dây, kích thước của các chai và lực cản của không khí. Các kí hiệu $u_1$, $u_2$, $H$, $D$, $d$, $h$ và $S$ chỉ dùng trong bài thực hành này.

Với một sợi dây không giãn, độ chùng suy ra từ các chiều dài. Gọi $S$ là chiều dài của sợi dây giữa hai chỗ buộc. Mỗi đoạn ngoài của sợi dây dài $(S - d)/2$ và trải ngang $(D - d)/2$, nên $h = \sqrt{((S - d)/2)^2 - ((D - d)/2)^2}$. Với lần đo của @fig:cpl-lab-setup, với $L = \qty{0.50}{m}$, $D = \qty{1.20}{m}$, $S = \qty{1.22}{m}$ và $d = \qty{0.50}{m}$, công thức này cho $h = \sqrt{0.36^2 - 0.35^2}\ \mathrm{m} = \qty{8.43}{cm}$. Với $g = \qty{9.81}{m/s^2}$, @eq:cpl-lab-modes khi đó cho $\omega_1 = \qty{4.098}{rad/s}$, $\omega_2 = \qty{4.282}{rad/s}$ và $\varepsilon = 0.046$. @eq:cpl-beat-period cho $T_\mathrm{b} = \qty{34.1}{s}$, khoảng 23 dao động.

::: lab lab:cpl-coupled-pendulums (Hai con lắc liên kết) {kind=home kit=phone}
*Mục tiêu.* Đo tần số của hai mode chuẩn và chu kì phách của hai cái chai trên một sợi dây, với năm khoảng cách $d$ giữa hai sợi chỉ. So sánh chu kì phách với $2\pi/(\omega_2 - \omega_1)$ từ các mode và với mô hình @eq:cpl-lab-modes.

*Dụng cụ.* Hai chai nhựa \qty{0.5}{L} có nắp, đổ đầy nước tới miệng để không có không khí chuyển động bên trong. Một [cân nhà bếp]{.idx}. Khoảng \qty{1.6}{m} dây bện chịu được \qty{20}{kg} trở lên, và \qty{1.5}{m} chỉ chắc hoặc dây câu cá. Hai chiếc ghế có lưng cao bằng nhau, gần \qty{1}{m}, và một chồng sách ít nhất \qty{5}{kg} cho mỗi mặt ghế. Một thước dây. Một cái thước hoặc một cái que dài khoảng \qty{60}{cm}. Một điện thoại quay phim 30 khung hình mỗi giây, và một cái giá hoặc một chồng sách để đặt nó. Chương trình miễn phí [Tracker]{.idx} trên máy tính, hoặc một trình xem video chạy được từng khung hình. Một túi \qty{5}{kg}, chẳng hạn túi gạo, để thử sợi dây.

*Bố trí.*

1. Cân hai cái chai. Thêm hoặc rót bớt nước cho đến khi khối lượng của chúng khác nhau không quá \qty{5}{g}, và vặn chặt nắp.
2. Đặt hai chiếc ghế quay lưng vào nhau, với thanh trên cùng của hai lưng ghế cách nhau \qty{1.20}{m}, và đặt sách lên mặt ghế. Sợi dây kéo mỗi ghế vào trong với lực tới \qty{26}{N}, bằng trọng lượng của \qty{2.6}{kg}.
3. Buộc sợi dây vào hai thanh trên cùng, sao cho đoạn dây giữa hai chỗ buộc dài hơn khoảng cách $D$ của chúng khoảng \qty{2}{cm}. Đo $D$ giữa hai nút buộc trên hai thanh.
4. Treo túi \qty{5}{kg} vào giữa sợi dây trong một phút, rồi kiểm tra các nút buộc và hai chiếc ghế. Tháo túi ra.
5. Buộc một sợi chỉ vào cổ mỗi chai. Buộc đầu kia vào sợi dây bằng [nút thuyền chài]{.idx}, một nút trượt dọc theo sợi dây khi bạn đẩy nó và giữ chắc dưới trọng lượng của chai.
6. Làm cho chiều dài $L$ từ sợi dây tới giữa mỗi chai bằng \qty{0.50}{m}. Hai chiều dài phải khác nhau không quá \qty{2}{mm}. Một chênh lệch \qty{1}{cm} làm hai chai lệch tần số 1 phần trăm, bằng liên kết yếu nhất, và khi đó năng lượng không còn truyền hết (@sec:cpl-examples).
7. Đặt điện thoại trên giá cách giữa sợi dây khoảng \qty{1.5}{m}, ở độ cao của các chai. Nó phải nhìn sợi dây nghiêng khoảng $45^\circ$ và thấy cả hai chai cạnh nhau, như trong @fig:cpl-lab-setup (b). Các thời gian không cần thang đo, nên góc nhìn không quan trọng.

*Các bước.*

1. Trượt các nút buộc tới $d = \qty{0.20}{m}$, cách đều điểm giữa. Chờ cho đến khi các chai treo yên. Đo độ cao so với sàn của mỗi chỗ buộc và mỗi nút buộc. Độ chùng $h$ là hiệu của chúng, lấy trung bình của hai nút buộc.
2. Mode 1. Bắt đầu quay phim. Giữ cái que ngang qua cả hai sợi chỉ, cao hơn các chai một chút, và kéo cả hai chai \qty{5}{cm} về phía bạn. Rút cái que xuống dưới và ra xa thật nhanh. Quay 25 dao động. Nếu một chai lắc ngày càng mạnh và chai kia ngày càng yếu, thì lúc thả hai chai chưa đều: hãy làm lại.
3. Mode 2. Kéo chai 1 về phía bạn và đẩy chai 2 ra xa bạn, mỗi chai \qty{5}{cm}, mỗi tay một chai, và thả cả hai cùng một lúc. Quay 25 dao động, và kiểm tra như ở bước 2.
4. Phách. Giữ chai 2 đứng yên. Kéo chai 1 \qty{8}{cm} về phía bạn rồi thả ra, sau đó thả chai 2 mà không đẩy. Quay cho đến khi chai 1 đã đứng yên ba lần, hoặc hai lần nếu chu kì phách dài hơn \qty{40}{s}.
5. Lặp lại các bước 1 đến 4 với $d = 0.35$, 0,50, 0,65 và \qty{0.80}{m}.
6. Trong Tracker, đánh dấu mỗi chai ở nắp của nó. Với mỗi mode thuần túy, đọc thời gian $t_{20}$ của 20 dao động trọn vẹn, từ một cực đại tới cực đại thứ hai mươi sau nó. Với phách, đọc các thời điểm chai 1 đứng yên, là điểm giữa của các khoảng nó gần như không lắc.

*Phân tích.*

1. Tìm $\omega_1 = 2\pi \cdot 20/t_{20}$ cho mode 1, và $\omega_2$ theo cùng cách cho mode 2.
2. Tìm $T_\mathrm{b}$ từ thời điểm đứng yên đầu tiên và cuối cùng của chai 1, chia cho số chu kì phách giữa chúng.
3. Tìm $2\pi/(\omega_2 - \omega_1)$, và các giá trị mô hình của $\omega_1$, $\omega_2$ và $T_\mathrm{b}$ từ @eq:cpl-lab-modes với $L$, $D$, $d$ và $h$ của bạn.
4. Vẽ $T_\mathrm{b}$ theo $d$ cùng với mô hình, và $T_\mathrm{b}$ theo $2\pi/(\omega_2 - \omega_1)$ cùng với đường thẳng mà trên đó hai giá trị bằng nhau.

::: safety
Chặn cả hai chiếc ghế bằng sách trước khi bạn buộc sợi dây, và thử sợi dây bằng túi gạo trước khi bạn treo các chai. Không đứng hoặc tựa lên ghế. Kiểm tra rằng các nắp đã vặn chặt, và giữ điện thoại và máy tính ngoài đường lắc của các chai và xa chỗ nước đổ. Một sợi dây ở độ cao ngang thắt lưng rất khó nhìn thấy: giữ người khác và vật nuôi tránh xa trong lúc đo, và tháo sợi dây xuống khi bạn làm xong.
:::
:::

## Các số đọc

*Số đọc mô phỏng.* Bảng cho các số đọc mô phỏng của năm lần đo, không phải kết quả đo. Chương trình của bộ dữ liệu `cpl-coupled-pendulums` tính chúng từ @eq:cpl-lab-modes, với $L = \qty{0.50}{m}$, $D = \qty{1.20}{m}$, $S = \qty{1.22}{m}$, $g = \qty{9.81}{m/s^2}$ và độ chùng của sợi dây không giãn, không làm tròn. Nó cộng thêm một [sai số ngẫu nhiên]{.idx key="sai số!ngẫu nhiên"} \qty{1.5}{mm} vào mỗi độ chùng, một sai số \qty{0.03}{s} vào mỗi thời gian của 20 dao động, và một sai số \qty{0.5}{s} vào mỗi thời điểm đứng yên. Số liệu của một lần đo thật cần thay thế chúng, và phần nghi vấn của chương đề nghị một lần đo như vậy. Hãy tự đo và dùng số liệu của chính bạn.

| $d$ (m) | $h$ (cm) | $t_{20}$, mode 1 (s) | $t_{20}$, mode 2 (s) | các thời điểm đứng yên của chai 1 (s) |
| --- | --- | --- | --- | --- |
| 0,20 | 10,1 | 31,10 | 28,83 | 10,1; 30,4; 50,0; 70,5 |
| 0,35 | 9,1 | 30,89 | 29,11 | 12,4; 38,2; 63,9; 89,6 |
| 0,50 | 8,5 | 30,73 | 29,38 | 16,3; 51,3; 85,0; 119,2 |
| 0,65 | 7,7 | 30,41 | 29,44 | 24,5; 72,9; 121,1 |
| 0,80 | 6,3 | 30,11 | 29,56 | 38,5; 116,1; 194,3 |

@fig:cpl-lab-frame cho thấy một khung hình của video phách với $d = \qty{0.50}{m}$, và @fig:cpl-lab-traces cho hai đường ghi của lần đo đó. Chai 1 đứng yên sau 16, 51, 85 và \qty{119}{s}, và giữa các thời điểm này nó lắc với biên độ lớn lên rồi nhỏ đi. Chai 2 đứng yên khi chai 1 lắc mạnh nhất.

::: figure fig:cpl-lab-frame {fig=m2-04-lab-frame width=0.8}
Một khung hình của video phách với $d = \qty{0.50}{m}$, vẽ từ lần đo mô phỏng, tại $t = \qty{4}{s}$. Điện thoại nhìn sợi dây nghiêng $45^\circ$, nên hai dao động được nhìn xiên. Các chấm phía sau mỗi nắp chai là vị trí của nó trong các khung hình trước, như Tracker hiển thị: chai 1 lắc theo một cung rộng, và chai 2 theo một cung hẹp.
:::

::: figure fig:cpl-lab-traces {fig=m2-04-lab-traces width=1}
Các đường ghi của phách với $d = \qty{0.50}{m}$: mô phỏng, không phải kết quả đo. (a) Chai 1. (b) Chai 2. Các vị trí tính theo đơn vị của ảnh, vì chỉ các thời gian được dùng. Các vạch trên trục thời gian là bốn thời điểm đứng yên của chai 1 trong bảng. Các dao động nhỏ đi một chút trong hai phút, vì không khí lấy đi năng lượng.
:::

## Phân tích

Phân tích cho bảng này. Các số trong ngoặc là độ bất định ở các chữ số cuối. Một thời gian của 20 dao động chính xác tới \qty{0.03}{s}, một khung hình của video, nên mỗi $\omega$ chính xác tới 0,1 phần trăm. Một thời điểm đứng yên chính xác tới khoảng \qty{0.5}{s}, một phần ba dao động, vì biên độ của chai 1 thay đổi chậm khi nó gần bằng không. Các giá trị mô hình có độ bất định do $h$, \qty{1.5}{mm}.

| $d$ (m) | $\omega_1$ (rad/s) | $\omega_2$ (rad/s) | $T_\mathrm{b}$ (s) | $2\pi/(\omega_2 - \omega_1)$ (s) | $T_\mathrm{b}$ mô hình (s) |
| --- | --- | --- | --- | --- | --- |
| 0,20 | 4,041 | 4,359 | 20,1(2) | 19,7(3) | 19,8(2) |
| 0,35 | 4,068 | 4,317 | 25,7(2) | 25,3(6) | 25,9(4) |
| 0,50 | 4,089 | 4,277 | 34,3(2) | 33,4(10) | 33,9(5) |
| 0,65 | 4,132 | 4,268 | 48,3(4) | 46,1(20) | 47,5(8) |
| 0,80 | 4,173 | 4,251 | 77,9(4) | 80,9(61) | 78,4(16) |

Giá trị đo của $\omega_1$ khớp với $\sqrt{g/(L + h)}$ trong phạm vi 0,2 phần trăm ở cả năm lần đo, nên mode 1 là một con lắc dài $L + h$. Ở mỗi lần đo, ba cột của chu kì phách khác nhau khoảng một [độ bất định tổng hợp]{.idx key="độ bất định!tổng hợp"} hoặc ít hơn (@fig:cpl-lab-results). Chu kì phách tăng từ \qty{20}{s} tới \qty{78}{s} khi các nút buộc dời ra xa nhau, và tỉ số liên kết của mô hình giảm từ 0,081 xuống 0,020. Mỗi lần đo đều cho thấy sự truyền trọn vẹn: chai 1 đứng yên mỗi lần, ngay cả với liên kết yếu nhất.

::: figure fig:cpl-lab-results {fig=m2-04-lab-results width=1}
Kết quả của các lần đo mô phỏng, không phải kết quả đo thật. (a) Chu kì phách theo khoảng cách $d$ giữa hai sợi chỉ. Đường liền là mô hình @eq:cpl-lab-modes cho sợi dây dài $S = \qty{1.22}{m}$. (b) Chu kì phách từ các thời điểm đứng yên theo $2\pi/(\omega_2 - \omega_1)$ từ hai mode thuần túy. Đường nét đứt đánh dấu các giá trị bằng nhau. Các thanh sai số của (b) lớn nhanh về bên phải.
:::

Hai phương pháp không có cùng độ chính xác. Các mode thuần túy cho $\omega_2 - \omega_1$ là hiệu của hai số gần nhau. Ở $d = \qty{0.80}{m}$ hai tần số khác nhau ít hơn 2 phần trăm, nên một sai số 0,1 phần trăm ở mỗi tần số trở thành một sai số 8 phần trăm ở hiệu. Phách đo trực tiếp hiệu đó, và liên kết càng yếu thì thời gian để đo nó càng dài. Vậy chu kì phách là phép đo tốt hơn cho một liên kết yếu. Đây cũng là lí do một nhạc công lên dây đàn bằng phách chứ không bằng cách so sánh hai cao độ (@ex:cpl-guitar).

## Độ bất định

Mô hình có ba sai số mà các số đọc mô phỏng không cho thấy. Một cái chai thật không phải là một điểm. Chiều cao khoảng \qty{20}{cm} của nó làm nó lắc như một con lắc dài hơn $L$ khoảng \qty{7}{mm}, nên cả hai tần số thấp hơn mô hình khoảng 0,6 phần trăm. Tỉ số $\varepsilon$ hầu như không đổi. Một sợi dây thật giãn ra khi bạn dời các nút buộc, nên hãy đo $h$ ở mỗi lần đo và đừng tính nó từ chiều dài của sợi dây. Hai sợi chỉ không bao giờ bằng nhau hoàn toàn. Nếu chai 1 không đứng yên hoàn toàn, hai chai lệch tần số: so sánh $\omega_1$ của mỗi chai khi giữ chai kia đứng yên, và làm ngắn sợi chỉ dài hơn.

*Bản ghi của bạn.* Lập hai bảng và vẽ hai đồ thị. Nếu $T_\mathrm{b}$ từ các thời điểm đứng yên và $2\pi/(\omega_2 - \omega_1)$ khác nhau nhiều hơn độ bất định của chúng, hãy kiểm tra cách bắt đầu các mode thuần túy. Nếu lúc bắt đầu còn lẫn mode kia, video cho thấy các biên độ thay đổi chậm, và khi đó thời gian của 20 dao động ở mỗi chai trộn lẫn hai tần số.

*Một điện thoại và không có máy tính.* Cho điện thoại vào một túi zip và treo nó thay cho chai 2. Thêm nước vào chai 1 hoặc rót bớt ra, cho đến khi chai và túi có điện thoại có cùng khối lượng. Ghi gia tốc bằng [phyphox]{.idx}. Độ lớn các dao động của điện thoại tăng và giảm trên đồ thị theo chu kì phách, và bạn đọc các thời điểm đứng yên của điện thoại từ đồ thị. Cho chai bắt đầu dao động, không phải điện thoại.
