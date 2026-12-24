---
title: Khác khí lí tưởng bao xa
source: content/T1-thermal-physics/13-real-gases/01-rgs-virial.md
source_hash: "eee3def1"
translator: agent
reviewed_by: ""
---

Một chiếc xe chạy hiđrô mang nhiên liệu trong bình \qty{125}{L} ở \qty{700}{bar}. Theo phương trình khí lí tưởng, bình ấy chứa \qty{7.4}{kg} ở \qty{15}{°C}. Trạm nạp bơm vào được \qty{5.0}{kg} thì bình đầy. Một phần ba quãng đường của xe biến mất, và kẻ trộm duy nhất là phương trình của chất khí. Vậy ta cần một con số cho biết chất khí khác khí lí tưởng bao xa, và một cách tính con số đó.

## Một con số cho độ lệch

Mọi điều trong chương này đều tính cho một mol, nên ta dùng *thể tích mol* $V_\mathrm{m} = V/n$. Với khí lí tưởng, $pV_\mathrm{m} = RT$. Với khí thực, ta đo tỉ số của hai vế.

::: definition def:rgs-compressibility (Hệ số nén)
**Hệ số nén** của một chất khí là
$$ Z = \frac{pV_\mathrm{m}}{RT} . $$ {#eq:rgs-z}
Nó không có đơn vị, và bằng 1 với khí lí tưởng. Ở áp suất và nhiệt độ cho trước, chất khí chiếm thể tích gấp $Z$ lần khí lí tưởng.
:::

Cái tên này có từ lâu và hơi không may. $Z$ không cho biết chất khí dễ nén tới đâu, như hệ số nén đẳng nhiệt của Chương 11. Nó chỉ so sánh chất khí với khí lí tưởng. Hiđrô trong bình nói trên có $Z = 1{,}47$. Nó cần chỗ rộng gấp 1,47 lần so với phương trình đơn giản, nên bình chứa được ít hơn. @fig:rgs-z so sánh năm chất khí ở cùng một nhiệt độ.

::: figure fig:rgs-z {fig=t1-13-z width=1}
Hệ số nén của năm chất khí ở \qty{300}{K} theo áp suất [@lemmon2026]. (a) Tới \qty{600}{bar}. Đường của cacbon điôxit rơi thẳng xuống ở \qty{67}{bar}, nơi khí hoá lỏng. (b) Khoảng \qty{50}{bar} đầu tiên, vẽ với thang lớn hơn. Mọi đường đều xuất phát từ 1.
:::

Có hai kiểu diễn biến. Đường của heli và hiđrô đi lên ngay từ đầu. Đường của nitơ, metan và cacbon điôxit thoạt tiên đi xuống, rồi ở áp suất cao cũng đi lên. Hai nguyên nhân cùng tác động, theo hai chiều ngược nhau.

- *Lực hút.* Hai phân tử đi ngang qua nhau ở khoảng cách ngắn thì hút nhau. Các phân tử níu nhau lại một chút, nên chúng ép lên thành bình yếu hơn. Điều này làm $Z$ nhỏ đi.
- *Kích thước.* Một phân tử chiếm chỗ, và không phân tử nào khác vào được chỗ ấy. Khoảng trống còn lại nhỏ hơn thể tích của bình, nên các phân tử đập vào thành thường xuyên hơn. Điều này làm $Z$ lớn lên.

Khi khí loãng, cả hai tác động đều nhỏ, và ở đầu mỗi đường, tác động mạnh hơn thắng. Khi khí đặc, các phân tử nằm sát nhau, và kích thước luôn thắng.

## Khai triển virial

$Z$ phải phụ thuộc vào mật độ như thế nào? Một tác động cần hai phân tử ở gần nhau thì tăng theo số cặp gặp nhau. Với mỗi phân tử, khả năng có một phân tử khác ở gần tỉ lệ với mật độ $1/V_\mathrm{m}$. Ba phân tử ở gần nhau thì hiếm hơn, và khả năng đó đi theo $1/V_\mathrm{m}^2$. Vì thế ta viết $Z$ thành một chuỗi theo mật độ.

::: definition def:rgs-virial (Khai triển virial)
**Khai triển virial** của một chất khí là chuỗi
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{B}{V_\mathrm{m}} + \frac{C}{V_\mathrm{m}^2} + \cdots $$ {#eq:rgs-virial}
Các hệ số $B$, $C$ và tiếp theo phụ thuộc vào chất khí và nhiệt độ, nhưng không phụ thuộc vào mật độ. $B$ là *hệ số virial thứ hai*. Nó là một thể tích tính cho mỗi mol.
:::

Bạn đã gặp $B$ ở Chương 2, trong công thức $Z = 1 + Bp/(RT)$. Đó là bước đầu của cùng chuỗi này, vì khi khí loãng, $1/V_\mathrm{m}$ gần bằng $p/(RT)$. Nó cho $B$ một ý nghĩa rõ ràng. Nhân với $RT/p$, bước đầu trở thành
$$ V_\mathrm{m} \approx \frac{RT}{p} + B . $$ {#eq:rgs-shift}
Một mol khí loãng chiếm thể tích lí tưởng cộng thêm $B$. Phần thêm này không phụ thuộc vào áp suất.

::: example ex:rgs-mole-co2 (Một mol cacbon điôxit)
Ở \qty{300}{K}, cacbon điôxit có $B = \qty{-121}{cm^3/mol}$. Tìm thể tích của một mol ở \qty{1.00}{bar} và ở \qty{20.0}{bar}, cùng hệ số nén.

*Giải.* Ở \qty{1.00}{bar}, thể tích lí tưởng là $RT/p = 8{,}314 \times 300/10^5 = \qty{24.94}{L}$. Thêm $B$, ta được $24{,}94 - 0{,}12 = \qty{24.82}{L}$, và $Z = 24{,}82/24{,}94 = 0{,}995$. Ở \qty{20.0}{bar}, thể tích lí tưởng là \qty{1.247}{L}, còn phần thêm vẫn là \qty{-0.121}{L}. Vậy một mol chiếm \qty{1.126}{L}, và $Z = 0{,}903$.

*Kiểm tra.* Giá trị đo ở \qty{20.0}{bar} là $Z = 0{,}893$. Chỉ riêng bước đầu đã lệch 0,01. Ở \qty{50}{bar}, nó cho 0,76 thay vì giá trị đo 0,69, và ở đó cần tới số hạng có $C$ và các số hạng tiếp theo.
:::

## $B$ nói gì về các phân tử

@fig:rgs-virial vẽ hệ số virial thứ hai của năm chất khí. Cả năm đường có cùng một dạng. Khi lạnh, $B$ âm và rất khác không. Khi khí ấm lên, $B$ tăng, đi qua số không, rồi giữ gần một giá trị dương nhỏ.

::: figure fig:rgs-virial {fig=t1-13-virial width=0.9}
Hệ số virial thứ hai của năm chất khí theo nhiệt độ, tính từ mật độ đo được [@lemmon2026]. Các chấm đánh dấu nhiệt độ Boyle, nơi $B = 0$. Chấm của cacbon điôxit nằm ngoài đồ thị, ở trên \qty{700}{K}.
:::

Phân tử chậm ở gần nhau lâu hơn, và lực hút có thời gian để tác động. Đó là phía lạnh của đồ thị. Phân tử nhanh hầu như không để ý tới lực hút, nhưng chúng không thể chạy xuyên qua nhau. Đó là phía ấm. Ở giữa có một nhiệt độ mà hai tác động bù nhau.

::: definition def:rgs-boyle (Nhiệt độ Boyle)
*Nhiệt độ Boyle* $T_\mathrm{B}$ của một chất khí là nhiệt độ mà ở đó hệ số virial thứ hai của nó bằng không.
:::

Ở nhiệt độ Boyle, chất khí tuân theo phương trình khí lí tưởng tới tận những áp suất khá cao. Với nitơ, $T_\mathrm{B} = \qty{326}{K}$, không xa nhiệt độ căn phòng của bạn, và đó là điều may cho tất cả những ai cân đo không khí. Với heli, nó là \qty{24}{K}, còn với metan là \qty{509}{K}.

Đầu ấm của đồ thị đo kích thước của phân tử. Bước sau đây cho thấy vì sao.

::: derivation der:rgs-pair (Chỗ mà hai quả cầu lấy của nhau)
Hãy coi các phân tử là những quả cầu cứng bán kính $r$, thể tích $v_0 = \tfrac43\pi r^3$, không hút nhau (@fig:rgs-pair). Tâm của hai quả cầu không bao giờ lại gần nhau hơn $2r$. Vậy mỗi quả cầu giữ cho tâm của quả kia ở ngoài một mặt cầu bán kính $2r$. Hình cầu này có thể tích
$$ \tfrac43\pi(2r)^3 = 8v_0 . $$
Nó thuộc về cả hai quả cầu của cặp. Chia đều ra, mỗi phân tử chiếm mất của các phân tử khác $4v_0$. Với một mol, thể tích đó là
$$ b = 4N_\mathrm{A}v_0 . $$ {#eq:rgs-b}
Các tâm chỉ có thể chuyển động trong $V_\mathrm{m} - b$, nên áp suất là $p = RT/(V_\mathrm{m} - b)$, chừng nào khí còn loãng. Khi đó $V_\mathrm{m} = RT/p + b$. So với @eq:rgs-shift: với các quả cầu cứng, $B = b$.
:::

::: lean der:rgs-pair
Lean kiểm tra phần đại số của phép suy ra này. Quả cầu bị chiếm bởi một cặp có thể tích $8v_0$. Phần của một mol phân tử là $b = 4N_\mathrm{A}v_0$, và $p = RT/(V_\mathrm{m} - b)$ cho $V_\mathrm{m} = RT/p + b$. Việc cộng các thể tích bị chiếm của các cặp là giả thiết của mô hình.
:::

::: figure fig:rgs-pair {fig=t1-13-pair width=0.8}
Hai quả cầu cứng bán kính $r$ chạm nhau. Tâm của quả thứ hai không vào được hình cầu nét đứt bán kính $2r$, có thể tích gấp tám lần một quả cầu.
:::

Vậy cái bình trở nên quá chật bằng bốn lần thể tích của chính các phân tử. Với heli, đầu ấm của @fig:rgs-virial nằm gần \qty{12}{cm^3/mol}. Đặt vào @eq:rgs-b, ta được bán kính của nguyên tử heli là \qty{0.11}{nm}. Bạn vừa đo một nguyên tử bằng một cái bình và một áp kế.

Khai triển virial là chính xác chừng nào nó còn hội tụ, và các kĩ sư cùng nhà hoá học hiệu chỉnh chất khí của mình bằng các bảng số của $B$. Với câu hỏi của ta, nó có một điểm yếu. Nó đi từ chất khí loãng mà lên, nên không bao giờ nói được điều gì xảy ra khi khí hoá lỏng.

::: check chk:rgs-virial
1. Một chất khí có $Z = 0{,}80$ trong bình. Bình chứa nhiều hơn hay ít hơn so với phương trình khí lí tưởng?
2. Vì sao $Z$ của mọi chất khí đều vượt quá 1 ở áp suất đủ cao?
3. Metan có $B = \qty{-42}{cm^3/mol}$ ở \qty{300}{K}. Tìm $Z$ ở \qty{10}{bar}.
4. Một chất khí ở nhiệt độ Boyle của nó. Các phân tử của nó có hút nhau không?
5. Trong @fig:rgs-predict, chất khí nào trong ba chất có $B$ dương ở \qty{300}{K}?
:::
