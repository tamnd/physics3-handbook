---
title: "Thí nghiệm: xung âm ngắn và khe hẹp"
source: content/Q1-modern-physics/12-wave-packets/07-wpk-tone-lab.md
source_hash: "68b4bc07"
translator: agent
reviewed_by: ""
---

Hệ thức giữa hai độ rộng ở Mục 2 là tính chất của mọi sóng, không riêng gì sóng vật chất. Trong thí nghiệm này, bạn đo nó hai lần ngay tại nhà. Một xung âm ngắn có phổ rộng, và một khe hẹp làm chùm laser loe ra. Trong cả hai trường hợp, tích của hai độ rộng giữ nguyên trong khi mỗi độ rộng thay đổi 40 lần hoặc 4 lần. Neutron của Shull ở Mục 6 tuân theo cùng quy tắc với ánh sáng.

## Hai sự đánh đổi

Một âm có tần số $f_0$ được bật trong thời gian $T$ rồi tắt là một xung có đường bao hình chữ nhật. Theo biến đổi của hàm chữ nhật trong M2 (@eq:fou-rect; @sec:fou-bursts), phổ công suất của nó là
$$
P(f) = P_0\left(\frac{\sin u}{u}\right)^2, \qquad u = \pi(f - f_0)T.
$$ {#eq:wpk-burst-spectrum}
Đây là dạng của @eq:wpk-slit-pattern, với $f - f_0$ thay cho $\theta$ và $T$ thay cho $a/\lambda$. Đỉnh có các điểm không đầu tiên tại $f_0 \pm 1/T$, và bề rộng toàn phần ở nửa chiều cao của nó là
$$
\Delta f = \frac{0.886}{T}.
$$ {#eq:wpk-burst-width}
Quy tắc này cần một xung gồm nhiều chu kì, $f_0T \gg 1$, và có mép sắc. Một xung $\qty{1000}{Hz}$ kéo dài $\qty{10}{ms}$ chứa 10 chu kì và có $\Delta f = \qty{89}{Hz}$. Một xung dài $\qty{200}{ms}$ có $\Delta f = \qty{4.4}{Hz}$.

Một xung ánh sáng cũng như vậy. Với $E = hf$, một xung dài $T$ chứa các photon có năng lượng trải ra $\Delta E = 0{,}886\,h/T$. Đây là hệ thức giữa năng lượng và thời gian đứng sau độ rộng tự nhiên của vạch phổ ở Mục 5 (@eq:wpk-linewidth), với một xung chữ nhật thay cho một quá trình phân rã.

Với khe, các chỗ tối trên một bức tường ở khoảng cách $L$ nằm tại $y_n = n\lambda L/a$ (@eq:dbw-hair-minima). Khoảng cách giữa hai chỗ tối bậc $-3$ và bậc $3$ là
$$
D_3 = \frac{6\lambda L}{a}
$$ {#eq:wpk-lab-d3}
Một photon tới chỗ tối đầu tiên có động lượng theo phương ngang $p_{y,1} = p\,y_1/L = h/a$, theo @eq:wpk-slit. Vì thế tích $a\,p_{y,1}/h = a D_3/(6\lambda L)$ phải bằng 1 với mọi khe. Có ba điều kiện, như trong @lab:dbw-hair-mesh: chùm rộng hơn khe, bức tường ở vùng xa, $L \gg a^2/\lambda$, và góc nhỏ. Một khe $\qty{0.40}{mm}$ trong ánh sáng đỏ có $a^2/\lambda = \qty{0.25}{m}$, còn bức tường cách xa $\qty{2}{m}$.

## Thí nghiệm

::: lab lab:wpk-tone-bursts (Xung âm ngắn và khe hẹp) {kind=home kit=phone}
*Mục tiêu.* Đo bề rộng phổ của các xung âm dài từ $\qty{5}{ms}$ đến $\qty{200}{ms}$, và độ loe của chùm laser sau các khe rộng từ $\qty{0.10}{mm}$ đến $\qty{0.40}{mm}$. Chứng tỏ rằng tích của hai độ rộng như nhau với mọi xung và với mọi khe.

*Dụng cụ.* Một điện thoại có ứng dụng ghi âm, hoặc có phyphox [@staacks2018]. Một máy tính có loa và chương trình xử lí âm thanh miễn phí Audacity. Một bút laser đỏ cấp 2, dưới $\qty{1}{mW}$, có ghi bước sóng trên nhãn, ở đây là $(650 \pm 10)\ \mathrm{nm}$. Hai lưỡi dao lam một lưỡi có sống kim loại. Một tấm bìa có lỗ cỡ $\qty{10}{mm}$ nhân $\qty{20}{mm}$, một ram giấy in $\qty{80}{g/m^2}$, băng dính, một sợi chun và một chồng sách. Một tờ giấy trắng dán trên tường, một thước kẻ $\qty{30}{cm}$, một thước dây và một bút chì nhọn.

*Lắp đặt.* Với phần âm thanh, dùng Audacity tạo một tệp gồm sáu xung hình sin $\qty{1000}{Hz}$, dài $\qty{5}{ms}$, 10, 20, 50, 100 và $\qty{200}{ms}$, sau mỗi xung là $\qty{3}{s}$ im lặng. Đặt điện thoại cách loa $\qty{30}{cm}$, @fig:wpk-lab-setup (a). Với phần ánh sáng, dùng thước đo bề dày của 100 tờ giấy, cỡ $\qty{10}{mm}$, vậy mỗi tờ dày cỡ $\qty{0.10}{mm}$. Đặt hai lưỡi dao lên tấm bìa, trùm qua lỗ, hai lưỡi quay vào nhau, mỗi đầu kẹp một dải cắt từ một tờ giấy. Dán chặt hai lưỡi dao rồi rút các dải giấy ra. Ta được một khe rộng $\qty{0.10}{mm}$. Làm thêm ba tấm bìa với 2, 3 và 4 tờ. Đặt bút laser lên chồng sách và đo $\qty{2.00}{m}$ từ khe đến tờ giấy, @fig:wpk-lab-setup (b).

::: figure fig:wpk-lab-setup {fig=q1-12-lab-setup width=1}
Bố trí thí nghiệm, không theo tỉ lệ. (a) Máy tính phát các xung âm, và điện thoại đặt cách đó $\qty{30}{cm}$ ghi lại. (b) Chùm laser đi qua một khe giữa hai lưỡi dao lam và loe ra trên bức tường ở $L = \qty{2.00}{m}$. Hình nhỏ cho thấy tấm bìa nhìn dọc theo chùm tia.
:::

*Các bước.*

1. Đóng cửa sổ và cửa ra vào, rồi bắt đầu ghi âm trên điện thoại. Phát tệp một lần với âm lượng vừa phải.
2. Chép bản ghi sang máy tính và mở nó bằng Audacity. Chọn $\qty{2}{s}$ của bản ghi sao cho một xung nằm ở giữa.
3. Mở Analyze, Plot Spectrum. Chọn cửa sổ Hann, kích thước 65 536 và trục tần số tuyến tính. Khi đó các ô tần số cách nhau $\qty{0.67}{Hz}$ ở tốc độ lấy mẫu 44 100 mẫu mỗi giây (@eq:fou-bin).
4. Đọc tần số của đỉnh và mức của nó theo đêxiben. Di con trỏ đến hai tần số mà tại đó mức thấp hơn đỉnh 3 dB, gọi chúng là THẤP và CAO. Mức thấp hơn 3 dB ứng với một nửa công suất.
5. Làm lại với năm xung còn lại.
6. Làm tối căn phòng. Đặt tấm bìa một tờ vào chùm tia và xoay nó cho đến khi hình ảnh trải ra vuông góc với các lưỡi dao.
7. Đánh dấu điểm giữa của các chỗ tối thứ ba ở hai bên vệt sáng giữa, và đọc chúng trên thước là TRÁI và PHẢI.
8. Làm lại với các tấm bìa 2, 3 và 4 tờ.

*Phân tích.* Với mỗi xung, $\Delta f = \text{CAO} - \text{THẤP}$. Theo @eq:wpk-burst-width, $\Delta f$ tỉ lệ với $1/T$. Khớp một đường thẳng qua gốc cho $\Delta f$ theo $1/T$ (math3:P2, Chương 10); hệ số góc của nó phải bằng 0,886. Với mỗi khe, $D_3 = \text{PHẢI} - \text{TRÁI}$. Lấy bề rộng danh định $a$ theo số tờ giấy và khớp một đường thẳng qua gốc cho $D_3$ theo $1/a$. Theo @eq:wpk-lab-d3, hệ số góc của nó là $6\lambda L$. Tính thêm $aD_3/(6\lambda L)$ cho mỗi khe.

*Một bộ số liệu mẫu.* Các số đọc trong @tbl:wpk-lab-bursts và @tbl:wpk-lab-slits là mô phỏng, không phải số đo. Mô hình cho âm thanh có các độ rộng theo @eq:wpk-burst-width và một sai số ngẫu nhiên trên mỗi số đọc bằng $\qty{0.3}{Hz}$ cộng 1 phần trăm của nửa độ rộng, đọc đến $\qty{1}{Hz}$. Mô hình cho ánh sáng có các bề rộng thật 0,104; 0,196; 0,305 và $\qty{0.394}{mm}$, vì các dải giấy không phải miếng chêm chính xác. Nó có $\lambda = \qty{650}{nm}$, $L = \qty{2.000}{m}$, điểm giữa của hình ảnh ở vạch $\qty{150.4}{mm}$ trên thước và một sai số ngẫu nhiên $\qty{0.6}{mm}$ trên mỗi dấu, đọc đến $\qty{1}{mm}$. Hãy tự đo và dùng số liệu của chính bạn.

| $T$ (ms) | THẤP (Hz) | CAO (Hz) | $\Delta f$ (Hz) | $T\,\Delta f$ |
| --- | --- | --- | --- | --- |
| 5 | 912 | 1089 | 177 | 0,885 |
| 10 | 955 | 1044 | 89 | 0,890 |
| 20 | 978 | 1023 | 45 | 0,900 |
| 50 | 991 | 1009 | 18 | 0,900 |
| 100 | 995 | 1005 | 10 | 1,000 |
| 200 | 998 | 1002 | 4 | 0,800 |

: Bộ số liệu mô phỏng của các xung âm: hai tần số thấp hơn đỉnh 3 dB và hiệu của chúng. Các số đọc lấy từ một mô hình, không phải từ một bộ dụng cụ thật. {#tbl:wpk-lab-bursts}

| Số tờ | $a$ (mm) | TRÁI (mm) | PHẢI (mm) | $D_3$ (mm) | $aD_3/(6\lambda L)$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,10 | 113 | 188 | 75 | 0,962 |
| 2 | 0,20 | 132 | 171 | 39 | 1,000 |
| 3 | 0,30 | 137 | 165 | 28 | 1,077 |
| 4 | 0,40 | 141 | 161 | 20 | 1,026 |

: Bộ số liệu mô phỏng của các khe: bề rộng danh định theo số tờ giấy và số đọc của các chỗ tối thứ ba ở hai bên. Các số đọc lấy từ một mô hình, không phải từ một bộ dụng cụ thật. {#tbl:wpk-lab-slits}

*Kết quả.* Phổ của ba trong số các xung ở @fig:wpk-lab-bursts cho thấy sự đánh đổi: dài gấp mười thì hẹp đi mười lần. Đường thẳng qua gốc cho âm thanh có hệ số góc $0{,}887 \pm 0{,}003$, @fig:wpk-lab-fits (a), trong đó sai số là sai số chuẩn tính từ độ tản mát. Một xung chữ nhật phải cho 0,886. Các tích $T\,\Delta f$ của hai xung dài nhất lệch xa nhất, vì đọc đến $\qty{1}{Hz}$ là một phần lớn của độ rộng 4 hay $\qty{10}{Hz}$. Phép khớp coi trọng nhất các phổ rộng, vốn được đọc với sai số tương đối nhỏ nhất.

::: figure fig:wpk-lab-bursts {fig=q1-12-lab-bursts width=1}
Các xung âm $\qty{1000}{Hz}$ mô phỏng và phổ của chúng, lấy từ một mô hình, không phải từ một bộ dụng cụ thật. (a) Các xung dài 10, 50 và $\qty{200}{ms}$, dao động được vẽ chậm hơn thực tế mười lần. (b) Phổ công suất của chúng, @eq:wpk-burst-spectrum, mỗi phổ được chia tỉ lệ để đỉnh bằng 1. Đường đứt nét ở nửa công suất đỉnh, thấp hơn đỉnh 3 dB, cắt mỗi đỉnh tại THẤP và CAO.
:::

Với ánh sáng, đường thẳng có hệ số góc $S = (7{,}64 \pm 0{,}15)\ \mathrm{mm^2}$, @fig:wpk-lab-fits (b). Khi đó $\lambda = S/(6L) = (637 \pm 13)\ \mathrm{nm}$, khớp với nhãn trong phạm vi hai sai số. Bốn tích $aD_3/(6\lambda L)$ tản mát cỡ 5 phần trăm. Các số đọc chỉ giải thích được một phần: 1 phần trăm với khe một tờ và 4 phần trăm với khe bốn tờ. Phần còn lại đến từ các dải giấy, chúng chỉ đặt được mỗi bề rộng chính xác cỡ 5 phần trăm. Giá trị trung bình của các tích là $1{,}016$ với sai số chuẩn $0{,}024$. Kể cả sai số 1,5 phần trăm của $\lambda$, chung cho cả bốn tích, ta có $a\,p_{y,1} = (1{,}02 \pm 0{,}03)\,h$.

::: figure fig:wpk-lab-fits {fig=q1-12-lab-fits width=1}
Các phép khớp với bộ số liệu mô phỏng, lấy từ một mô hình, không phải từ một bộ dụng cụ thật. (a) Bề rộng phổ theo $1/T$, với đường thẳng qua gốc có hệ số góc 0,887. (b) Khoảng cách giữa hai chỗ tối thứ ba theo $1/a$, với đường thẳng qua gốc có hệ số góc $\qty{7.64}{mm^2}$.
:::

*Những điều còn ngờ.* Loa không dừng ngay lập tức. Nó còn ngân cỡ một mili giây, làm xung ngắn nhất dài ra và phổ của nó hẹp lại. Tiếng vọng từ tường làm mọi xung dài ra, và chúng yếu hơn khi ở gần loa. Các xung dài nhất bị giới hạn bởi số đọc đến $\qty{1}{Hz}$ và bởi các ô tần số $\qty{0.67}{Hz}$. Với ánh sáng, các dải giấy dày mỏng khác nhau, và hai lưỡi dao có thể không song song. Mép lưỡi dao lam thẳng đến vài micrômét, tốt hơn nhiều so với mức cần. Nhãn của bút laser gây ra sai số chung lớn nhất.

*Số liệu của bạn.* Lập hai bảng và vẽ hai đồ thị với số đọc của chính bạn. Sau đó dùng công cụ đường bao của Audacity tạo một xung có độ to tăng rồi giảm theo dạng Gauss. Phổ của nó có đỉnh phụ không?

::: safety
Không bao giờ nhìn vào chùm laser, và không bao giờ chiếu nó vào người hay con vật. Lưỡi dao có thể phản xạ chùm tia: giữ mắt cao hơn chùm tia và chỉ nhìn lên tường. Dùng bút laser cấp 2, dưới $\qty{1}{mW}$. Chỉ cầm lưỡi dao lam ở sống kim loại, và cất chúng trong vỏ khi chưa dán lên bìa. Phát các xung với âm lượng vừa phải, không bao giờ dùng tai nghe.
:::
:::

::: check chk:wpk-tone-bursts
1. Một xung $\qty{1000}{Hz}$ kéo dài $\qty{25}{ms}$. Bạn dự đoán phổ của nó có bề rộng ở nửa chiều cao bằng bao nhiêu?
2. Vì sao phần phân tích khớp một đường thẳng qua gốc thay vì lấy trung bình các tích $T\,\Delta f$?
3. Một khe bốn tờ cho $D_3 = \qty{20}{mm}$. Bạn dự đoán gì với một khe tám tờ?
:::
