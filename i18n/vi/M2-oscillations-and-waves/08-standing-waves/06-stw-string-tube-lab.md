---
title: "Thực hành: sóng dừng và tốc độ âm"
source: content/M2-oscillations-and-waves/08-standing-waves/06-stw-string-tube-lab.md
source_hash: "19e8cc67"
translator: agent:e1ch03
reviewed_by: ""
---

Bạn có thể nhìn thấy một sóng dừng trên sợi dây, và nghe thấy một sóng dừng trong ống. Bài thực hành này kiểm tra hai kết quả chính của chương bằng những đồ vật trong bếp. Trong phần một, một chiếc [loa nhỏ]{.idx key="loa"} làm rung một sợi dây được một chai nước kéo căng. Ở một số tần số nhất định, sợi dây dao động thành các múi, và các tần số đó cho tốc độ của sóng trên dây, mà bạn so sánh với $\sqrt{F_\mathrm{T}/\mu}$ của Chương 6. Trong phần hai, một ống trong suốt đứng trong một xô nước, và một âm đều vang lên ở miệng ống. Ở một số chiều dài nhất định của cột không khí, ống kêu to, và các chiều dài đó cho tốc độ âm. Bạn so sánh nó với tốc độ mà công thức của [Cramer]{.idx key="Cramer, Owen"} cho ở nhiệt độ phòng của bạn. Các bảng và đồ thị của bài thực hành này là số đọc mô phỏng, không phải một phép đo.

## Sợi dây và cái ống {#sec:stw-lab-models}

Sợi dây chạy từ một điểm cố định, qua một vòng nhỏ trên màng loa, đến một cây bút chì tròn ở mép bàn, rồi thõng xuống chai. Vòng chỉ chuyển động một phần nhỏ của milimét, nên nó gần là một nút, và cây bút chì là một nút. Giữa chúng, sợi dây là một dây có hai đầu cố định với chiều dài $L$, và @eq:stw-string-frequencies cho các mode của nó. Sợi dây dao động mạnh khi âm của loa ở đúng một trong các tần số đó, $f_n = nv/(2L)$. Mode $n$ có $n$ múi, nên bạn đếm được $n$ bằng mắt. Một đường thẳng qua các điểm $(n, f_n)$ có hệ số góc $f_1 = v/(2L)$, nên
$$ v = 2Lf_1 . $$ {#eq:stw-lab-string}
Lực căng là trọng lượng của chai, $F_\mathrm{T} = mg$, và một cân nhà bếp cho $m$ và khối lượng trên một đơn vị chiều dài $\mu$ của sợi dây. Vì thế bạn so sánh được $v$ từ các múi với $\sqrt{F_\mathrm{T}/\mu}$ từ cái cân.

Cái ống hở ở trên, và nước bịt nó ở dưới. Đó là một ống kín một đầu, như trong @eq:stw-closed-tube. Gọi $L_j$ là chiều dài của cột không khí từ mặt nước đến miệng ống, và $\Delta L$ là phần hiệu chỉnh đầu ống của @sec:stw-end-correction. Một âm tần số $f$ làm ống kêu to khi cột không khí cùng phần hiệu chỉnh của nó chứa một số lẻ phần tư bước sóng, $L_j + \Delta L = (2j - 1)\lambda/4$, với $j = 1, 2, 3, \dots$ và $\lambda = v/f$. Đặt $t_j = (2j - 1)/(4f)$, thời gian để âm đi qua $2j - 1$ phần tư bước sóng. Khi đó
$$ L_j = vt_j - \Delta L . $$ {#eq:stw-lab-tube}
Đồ thị của $L_j$ theo $t_j$ là một đường thẳng có hệ số góc $v$, và nó cắt trục $L_j$ tại $-\Delta L$. Hai chiều dài liền nhau ở cùng một âm khác nhau $\lambda/2$, và phần hiệu chỉnh đầu ống bị triệt tiêu trong hiệu của chúng.

::: lab lab:stw-string-tube (Các múi trên một sợi dây và tốc độ âm trong một ống) {kind=home kit=phone}
*Mục tiêu.* Phần một: tìm các tần số mà tại đó một sợi dây dao động thành $n = 1$ đến 6 múi, tìm $v$ từ chúng bằng @eq:stw-lab-string, và so sánh nó với $\sqrt{F_\mathrm{T}/\mu}$. Phần hai: tìm các chiều dài mà tại đó một ống trong nước kêu to với năm âm. Tìm tốc độ âm và phần hiệu chỉnh đầu ống từ chúng bằng @eq:stw-lab-tube, và so sánh tốc độ đó với bộ dữ liệu `speed-of-sound-air` ở nhiệt độ phòng.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí [phyphox]{.idx}, có [bộ phát âm]{.idx} đặt được tần số chính xác đến \qty{1}{Hz}. Một chiếc loa nhỏ có dây cắm, như loa máy tính, chạy bằng pin hay bằng sạc dự phòng, đã tháo lưới để chạm được tới màng loa. Một que bông tai, một cái kẹp giấy và băng dính. Một cuộn dây nylon mảnh, như dây cước xây dựng. Một chai nhựa \qty{1}{L} đựng nước. Một cân nhà bếp đọc đến \qty{1}{g}. Một thước dây. Một cái kẹp vít nhỏ, hai cây bút chì và một chồng sách. Một ống nhựa trong dài khoảng \qty{30}{cm} với đường kính trong khoảng \qty{2.5}{cm}, mua ở cửa hàng vật liệu xây dựng. Một cái xô chứa được ít nhất \qty{30}{cm} nước. Một nhiệt kế, hoặc bộ điều nhiệt của phòng. Một cái khăn và kính bảo vệ mắt.

*Phần một, lắp đặt.* @fig:stw-lab-string-setup cho thấy cách lắp đặt theo đúng tỉ lệ.

1. Đo \qty{20.0}{m} dây và cân nó. Khối lượng trên một đơn vị chiều dài $\mu$ là khối lượng chia cho chiều dài.
2. Đổ đầy nước vào chai, buộc một vòng dây quanh cổ chai, và cân chai cùng vòng dây. Gọi khối lượng đó là $m$.
3. Dán que bông tai thẳng đứng vào giữa màng loa, cắt còn khoảng \qty{3}{cm}. Uốn cái kẹp giấy thành một vòng nhỏ và dán nó lên đầu que.
4. Kẹp một cây bút chì thẳng đứng ở một đầu bàn, và đặt loa nằm ngửa cách nó \qty{5}{cm}. Đặt chồng sách ở mép bàn, với cây bút chì thứ hai dán dọc theo cạnh trên của nó.
5. Buộc sợi dây vào cây bút chì thẳng đứng, luồn nó qua vòng và vắt qua cây bút chì trên chồng sách, rồi treo chai vào. Chỉnh độ cao của nút buộc sao cho sợi dây chạy thẳng. Vòng không được đẩy sợi dây lên hay kéo nó xuống.
6. Đo $L$, từ vòng đến đỉnh cây bút chì trên chồng sách.

::: figure fig:stw-lab-string-setup {fig=m2-08-lab-string-setup width=1}
Sợi dây, cái loa và cái chai, vẽ đúng tỉ lệ nhìn từ bên cạnh, với sợi dây ở mode $n = 3$. Chiều cao của các múi được vẽ lớn gấp mười lần thực tế. Hãy dõi theo sợi dây từ nút buộc đến cái chai, và kiểm tra rằng nó chạy thẳng qua vòng trên loa.
:::

*Phần một, cách làm.*

1. Nối loa với điện thoại và bật một âm \qty{40}{Hz} ở âm lượng nhỏ.
2. Tăng tần số từ từ. Gần \qty{80}{Hz} sợi dây dao động thành một múi. Tìm tần số mà tại đó múi rộng nhất, và ghi nó lại là $f_1$.
3. Tiếp tục với hai, ba và đến sáu múi, và ghi lại từng tần số $f_n$. @fig:stw-lab-loops cho thấy cần tìm gì. Chỉ tăng âm lượng một chút nếu một mode quá yếu để nhìn thấy.
4. Đi ngược xuống qua sáu mode và đọc lại từng tần số. Dùng trung bình của hai lần đọc.

::: figure fig:stw-lab-loops {fig=m2-08-lab-loops width=0.9}
Sợi dây ở sáu mode đầu tiên, vẽ từ mô hình cho sợi dây của các số đọc mô phỏng, không phải ảnh chụp. Mỗi mode được vẽ ở hai vị trí biên của nó, với tần số đọc được ghi bên cạnh. Hãy đếm các nút giữa hai đầu của mỗi mode.
:::

*Phần một, phân tích.*

1. Tìm $\mu$ và $F_\mathrm{T} = mg$, rồi $\sqrt{F_\mathrm{T}/\mu}$ cùng độ bất định của nó do cái cân.
2. Vẽ $f_n$ theo $n$, và khớp một đường thẳng. Tung độ gốc phải bằng không trong phạm vi độ bất định của nó.
3. Tìm $v$ từ hệ số góc bằng @eq:stw-lab-string, cùng độ bất định của nó do phép khớp và do $L$.

*Phần một, số đọc mô phỏng.* Các con số dưới đây là số đọc mô phỏng cho một sợi dây giãn ra 0,2 phần trăm dưới tải, với sai số ngẫu nhiên \qty{1}{Hz} trên mỗi tần số. Chúng không phải một phép đo. Đoạn dây \qty{20.0}{m} có khối lượng \qty{24}{g}, nên $\mu = \qty{1.20}{g/m}$. Chai có $m = \qty{1.046}{kg}$, và $L = \qty{0.600}{m}$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $f_n$ (Hz) | 79 | 151 | 232 | 308 | 384 | 464 |

Lực căng là $F_\mathrm{T} = mg = (\qty{1.046}{kg})(\const{g}) = \qty{10.26}{N}$. Khi đó $\sqrt{F_\mathrm{T}/\mu} = \sqrt{(\qty{10.26}{N})/(\qty{1.20e-3}{kg/m})} = \qty{92.47}{m/s}$. Một cái cân đọc đến \qty{1}{g} cho \qty{24}{g} dây với sai số \qty{0.5}{g}, tức 2,1 phần trăm. Tốc độ tỉ lệ với $\mu^{-1/2}$, nên độ bất định của nó bằng một nửa, 1,0 phần trăm, và $\sqrt{F_\mathrm{T}/\mu} = \qty{92.5(10)}{m/s}$. Phép khớp một đường thẳng với sáu điểm của bảng cho hệ số góc $f_1 = \qty{77.14}{Hz}$ với độ bất định \qty{0.51}{Hz}, và tung độ gốc \qty{-0.3}{Hz} với độ bất định \qty{2.0}{Hz}. Vậy @eq:stw-lab-string cho $v = 2(\qty{0.600}{m})(\qty{77.14}{Hz}) = \qty{92.57}{m/s}$. Độ bất định của nó là 0,66 phần trăm do hệ số góc và 0,33 phần trăm do sai số \qty{2}{mm} trên $L$, tổng cộng 0,74 phần trăm, nên $v = \qty{92.6(7)}{m/s}$. @fig:stw-lab-string-fit cho thấy các điểm và đường thẳng.

::: figure fig:stw-lab-string-fit {fig=m2-08-lab-string-fit width=0.6}
Tần số của mỗi mode theo số múi, cho số đọc mô phỏng của phần một, không phải một phép đo. Đường thẳng là phép khớp. Hãy nhìn chỗ đường thẳng gặp trục $f_n$.
:::

Hai tốc độ khác nhau \qty{0.1}{m/s}, nhỏ hơn nhiều so với cả hai độ bất định. Các múi xác nhận $v = \sqrt{F_\mathrm{T}/\mu}$ với độ chính xác khoảng một phần trăm, và $f_n = nf_1$ cho sáu mode. Điểm yếu là cái cân. Một sợi dây giãn ra dưới tải thì nhẹ hơn một chút trên mỗi mét so với khi nằm trên cân, nên $v$ tìm được lớn hơn $\sqrt{F_\mathrm{T}/\mu}$ từ cái cân vài phần mười phần trăm. Mức đó nhỏ hơn độ bất định ở đây.

*Phần hai, lắp đặt.* @fig:stw-lab-tube-setup cho thấy cách lắp đặt theo đúng tỉ lệ.

1. Đổ nước vào xô đến cách miệng xô \qty{2}{cm}, và để nó trong phòng vài giờ. Không khí trong ống nằm trên mặt nước, nên nó có nhiệt độ của nước.
2. Dán một dải giấy dọc theo ống và đánh dấu mỗi xentimét tính từ miệng ống, hoặc dán thước dây vào ống. Đo đường kính trong của ống, và chia đôi để được $r$.
3. Dán cái loa của phần một vào miệng ống, lệch sang một bên miệng và hướng ngang qua nó, để nó di chuyển cùng ống. Đặt điện thoại trên bàn, cách xô ít nhất \qty{1}{m}.
4. Đọc nhiệt độ không khí gần cái xô, và ghi nó lại.

::: figure fig:stw-lab-tube-setup {fig=m2-08-lab-tube-setup width=1}
Cái ống trong xô, vẽ đúng tỉ lệ, ở chiều dài kêu to thứ hai với âm \qty{1400}{Hz}. Đường cong bên cạnh ống là độ dịch chuyển lớn nhất của không khí, với bụng của nó cách miệng ống một khoảng $\Delta L$ về phía trên. Điện thoại nằm trên bàn, xa nước. Hãy tìm các nút của độ dịch chuyển bên trong ống.
:::

*Phần hai, cách làm.*

1. Bật một âm \qty{1000}{Hz} ở âm lượng mà âm còn nhỏ khi ống ở ngoài nước.
2. Hạ ống vào nước cho đến khi chỉ còn \qty{3}{cm} nhô trên mặt nước. Nâng nó lên từ từ, và lắng nghe ở cách miệng ống khoảng \qty{30}{cm}. Ở một chiều dài nào đó âm trở nên to. Di chuyển ống lên xuống qua chiều dài đó, và đọc chiều dài $L_1$ mà tại đó âm to nhất.
3. Nâng ống lên nữa, tìm chiều dài kêu to tiếp theo $L_2$, và, nếu ống đủ dài, $L_3$.
4. Tìm mỗi chiều dài ba lần, một lần từ dưới lên và hai lần từ trên xuống, và dùng trung bình.
5. Lặp lại với các âm \qty{1200}{Hz}, \qty{1400}{Hz}, \qty{1600}{Hz} và \qty{1800}{Hz}.
6. Một điện thoại thứ hai với chức năng biên độ âm thanh của phyphox, giữ ở cùng một chỗ mỗi lần, có thể tìm chiều dài to nhất thay cho tai bạn.

*Phần hai, phân tích.*

1. Với mỗi chiều dài, tìm $t_j = (2j - 1)/(4f)$, và vẽ $L_j$ theo $t_j$.
2. Khớp một đường thẳng. Theo @eq:stw-lab-tube, hệ số góc của nó là $v$ và tung độ gốc của nó là $-\Delta L$.
3. Với mỗi âm, tìm thêm $v = 2f(L_2 - L_1)$ từ hai chiều dài đầu tiên, và so sánh năm giá trị đó với phép khớp.
4. Tra tốc độ âm ở nhiệt độ phòng trong tệp `extract/speed.csv` của bộ dữ liệu `speed-of-sound-air`, và so sánh.
5. So sánh $\Delta L$ với $0{,}6r$ của @eq:stw-end-correction.

*Phần hai, số đọc mô phỏng.* Đây là số đọc mô phỏng cho một ống có $r = \qty{13.0}{mm}$, không phải một phép đo. Chúng được tính từ @eq:stw-lab-tube với tốc độ của bộ dữ liệu ở \qty{22}{°C} và độ ẩm 50 phần trăm, \qty{345.24}{m/s}, và với $\Delta L = 0{,}61r$ [@levine1948]. Mỗi chiều dài có sai số ngẫu nhiên \qty{2}{mm}. Phòng ở \qty{22}{°C}, và ống dài \qty{30}{cm}, nên chiều dài kêu to thứ ba chỉ vừa với hai âm cao nhất.

| $f$ (Hz) | $L_1$ (mm) | $L_2$ (mm) | $L_3$ (mm) | $2f(L_2 - L_1)$ (m/s) |
| --- | --- | --- | --- | --- |
| 1000 | 76 | 253 | | 354,0 |
| 1200 | 64 | 206 | | 340,8 |
| 1400 | 55 | 176 | | 338,8 |
| 1600 | 45 | 156 | 262 | 355,2 |
| 1800 | 42 | 136 | 232 | 338,4 |

Năm tốc độ từ hai chiều dài đầu tiên phân tán từ \qty{338}{m/s} đến \qty{355}{m/s}. Một sai số \qty{2}{mm} trên mỗi chiều dài trong hai chiều dài gây ra sai số khoảng \qty{3}{mm} trên hiệu của chúng, tức 2 phần trăm của một hiệu \qty{140}{mm}. Trung bình của chúng là \qty{345.4}{m/s}, và độ phân tán cho nó độ bất định \qty{3.8}{m/s}. Phép khớp @eq:stw-lab-tube dùng cả mười hai chiều dài. Nó cho $v = \qty{345.5(20)}{m/s}$ và $\Delta L = \qty{7.9(10)}{mm}$. @fig:stw-lab-tube-fit cho thấy phép khớp và năm tốc độ.

::: figure fig:stw-lab-tube-fit {fig=m2-08-lab-tube-fit width=1}
Số đọc mô phỏng của phần hai, không phải một phép đo. (a) Các chiều dài kêu to theo $t_j$, với đường thẳng khớp; hình nhỏ cho thấy mỗi điểm nằm cách đường thẳng bao xa. (b) Tốc độ từ hai chiều dài đầu tiên ở mỗi âm, với thanh sai số của nó, và tốc độ từ phép khớp dưới dạng một dải xám. Hãy so sánh bề rộng của dải với các thanh sai số.
:::

Bộ dữ liệu, tính từ công thức của Cramer [@cramer1993], cho \qty{344.52}{m/s} trong không khí khô ở \qty{22}{°C}, \qty{345.24}{m/s} ở độ ẩm 50 phần trăm và \qty{345.95}{m/s} ở 100 phần trăm. Phép khớp phù hợp với cả ba, như @fig:stw-lab-sound-speed cho thấy. Toàn bộ khoảng độ ẩm chỉ trải \qty{1.4}{m/s}, nhỏ hơn độ bất định của phép khớp, nên cái ống không phân biệt được không khí khô với không khí ẩm. Nhiệt độ quan trọng hơn. Tốc độ tăng khoảng \qty{0.6}{m/s} cho mỗi độ gần \qty{22}{°C}, nên một nhiệt kế sai \qty{2}{°C} làm phép so sánh lệch khoảng \qty{1.2}{m/s}. Phần hiệu chỉnh đầu ống của phép khớp phù hợp với $0{,}6r = \qty{7.8}{mm}$.

::: figure fig:stw-lab-sound-speed {fig=m2-08-lab-sound-speed width=0.9}
Tốc độ âm trong không khí từ bộ dữ liệu `speed-of-sound-air`, tính bằng công thức của Cramer ở áp suất mực nước biển: không khí khô (màu mực), độ ẩm 50 phần trăm (màu xám) và độ ẩm 100 phần trăm (màu nhấn). Điểm với thanh sai số là phép khớp của phần hai ở \qty{22}{°C}, từ số đọc mô phỏng. Hãy so sánh thanh sai số với khoảng cách giữa các đường cong.
:::

*Ghi chép của bạn.* Lập hai bảng và ba đồ thị. Nếu tung độ gốc của phần một cách xa không, có thể bạn đã bỏ sót mode đầu tiên. Khi đó mỗi $n$ trong bảng của bạn nhỏ hơn một đơn vị, như @exr:stw-lab-loop-count cho thấy. Nếu các múi bị lệch, vòng trên loa đang đẩy sợi dây lên hoặc kéo nó xuống. Hãy chỉnh lại độ cao của nút buộc. Trong phần hai, chiều dài đầu tiên ở mỗi âm khó tìm nhất, vì phần lớn ống nằm dưới nước. Nếu phép khớp của phần hai cho một $\Delta L$ âm hay lớn hơn $r$, hãy kiểm tra điểm không của thang đo ở miệng ống.

::: safety
Đeo kính: một sợi dây chịu tải \qty{10}{N} có thể đứt và quật mạnh. Trải khăn trên sàn dưới cái chai, và giữ chân tránh xa nó. Để âm lượng của loa nhỏ và chỉ tăng lên khi thật cần. Giữ tai cách loa và miệng ống ít nhất \qty{30}{cm}, và dừng lại nếu một âm làm đau tai. Giữ điện thoại khô ráo. Nó nằm trên bàn, cách xô ít nhất \qty{1}{m}, và không cắm sạc. Chỉ cái loa trên dây cắm của nó được đến gần nước, và nó phải chạy bằng pin hay sạc dự phòng, không bao giờ bằng ổ cắm trên tường. Lau ngay nước đổ ra.
:::
:::
