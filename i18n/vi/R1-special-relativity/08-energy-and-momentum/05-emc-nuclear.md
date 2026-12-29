---
title: Khối lượng trong các phản ứng hạt nhân
source: content/R1-special-relativity/08-energy-and-momentum/05-emc-nuclear.md
source_hash: "efb191ad"
translator: agent
reviewed_by: ""
---

@sec:emc-energy đã chỉ ra rằng một vật tỏa ra năng lượng $E$ thì mất khối lượng $E/c^2$. Trong một phản ứng hoá học, độ thay đổi này quá nhỏ để cân được. Trong một phản ứng hạt nhân, nó vào cỡ một phần nghìn khối lượng, và khối lượng của các nguyên tử trước và sau phản ứng cho năng lượng của phản ứng chính xác tới vài keV.

## Năng lượng của một phản ứng

::: derivation der:emc-q (Năng lượng của một phản ứng tính từ các khối lượng)
Các hạt có khối lượng $m_1, m_2, \ldots$ phản ứng với nhau và trở thành các hạt có khối lượng $m'_1, m'_2, \ldots$. Trong hệ quy chiếu phòng thí nghiệm, mỗi hạt có năng lượng $mc^2 + K$, theo @eq:emc-energy. Tổng năng lượng được bảo toàn (@sec:fvc-four-momentum), nên

$$
\sum m_i c^2 + \sum K_i = \sum m'_j c^2 + \sum K'_j .
$$

Động năng mà phản ứng giải phóng là phần tăng $\sum K'_j - \sum K_i$. Chuyển các khối lượng sang vế kia:

$$
Q = \sum K'_j - \sum K_i = \Big( \sum m_i - \sum m'_j \Big)\, c^2 .
$$ {#eq:emc-q}
:::

Một phản ứng có $Q > 0$ thì tỏa năng lượng, và các sản phẩm của nó có khối lượng nhỏ hơn các hạt ban đầu. Một phản ứng có $Q < 0$ cần lấy năng lượng từ động năng của các hạt tham gia. Quy tắc này đúng trong mọi hệ quy chiếu, vì các khối lượng là bất biến (@sec:emc-energy).

Các bảng cho khối lượng của nguyên tử trung hoà, không phải của hạt nhân trần. Nếu số proton ở hai vế của phản ứng bằng nhau, khối lượng của các electron triệt tiêu nhau. Năng lượng liên kết của các electron bị bỏ qua; chúng nhỏ hơn \qty{1}{MeV} ngay cả trong urani. Khối lượng được tính bằng đơn vị khối lượng nguyên tử u, bằng một phần mười hai khối lượng của một nguyên tử cacbon 12. Năng lượng nghỉ của nó là $m_\mathrm{u}c^2 = \qty{931.494}{MeV}$.

::: example ex:emc-dt (Đơteri và triti)
Một lò phản ứng nhiệt hạch sẽ ghép một hạt nhân đơteri, tức hiđrô 2, với một hạt nhân triti, tức hiđrô 3: $^2\mathrm{H} + {}^3\mathrm{H} \to {}^4\mathrm{He} + \mathrm{n}$. Bảng khối lượng nguyên tử năm 2020 cho các khối lượng $\qty{2.014101778}{u}$, $\qty{3.016049281}{u}$, $\qty{4.002603254}{u}$ và $\qty{1.008664916}{u}$ [@wang2021]. Tìm năng lượng của phản ứng, và cách hạt nhân heli và neutron chia nhau năng lượng đó.

*Lời giải.* Mỗi nguyên tử hiđrô có một proton và heli có hai, nên hai vế có cùng số proton và các electron triệt tiêu nhau. Khối lượng trước phản ứng là $2{,}014101778 + 3{,}016049281 = \qty{5.030151059}{u}$. Khối lượng sau phản ứng là $4{,}002603254 + 1{,}008664916 = \qty{5.011268170}{u}$. Hiệu số là $\qty{0.018882889}{u}$, và theo @eq:emc-q thì $Q = 0{,}018882889 \times \qty{931.494}{MeV} = \qty{17.589}{MeV}$. Các hạt nhân ban đầu gần như đứng yên, nên các sản phẩm bay ra với động lượng bằng nhau và ngược chiều. Động năng $p^2/2m$ của chúng nhỏ so với $mc^2$, nên chúng chia nhau $Q$ theo tỉ lệ nghịch với khối lượng. Neutron nhận $17{,}589 \times 4{,}0026/5{,}0113 = \qty{14.05}{MeV}$, còn heli nhận \qty{3.54}{MeV} còn lại.

*Kiểm tra.* Phản ứng mất $0{,}018882889/5{,}030151059 = 3{,}75 \times 10^{-3}$ khối lượng của nó, khoảng bốn phần nghìn.
:::

## Phân hạch

Một neutron chậm đi vào hạt nhân urani 235 có thể tách nó thành hai hạt nhân nhẹ hơn và vài neutron. Các mảnh thay đổi từ lần phân hạch này sang lần khác.

::: example ex:emc-fission (Sự phân hạch của urani 235)
Một cách tách là $\mathrm{n} + {}^{235}\mathrm{U} \to {}^{141}\mathrm{Ba} + {}^{92}\mathrm{Kr} + 3\,\mathrm{n}$. Các khối lượng là $\qty{235.043928}{u}$ của urani 235, $\qty{140.914404}{u}$ của bari 141, $\qty{91.926173}{u}$ của krypton 92 và $\qty{1.008665}{u}$ của neutron [@wang2021]. Tìm năng lượng của một lần phân hạch.

*Lời giải.* Bari có 56 proton và krypton có 36, mà $56 + 36 = 92$ là số proton của urani, nên các electron triệt tiêu nhau. Một neutron đi vào và ba neutron đi ra, nên vế sản phẩm còn dư hai neutron. Khối lượng trước phản ứng, trừ đi hai neutron này, là $235{,}043928 - 2 \times 1{,}008665 = \qty{233.026598}{u}$. Khối lượng sau phản ứng là $140{,}914404 + 91{,}926173 = \qty{232.840577}{u}$. Hiệu số là $\qty{0.186021}{u}$, và $Q = 0{,}186021 \times 931{,}494 = \qty{173.28}{MeV}$.

*Kiểm tra.* Phản ứng mất $0{,}186021/236{,}052593 = 7{,}88 \times 10^{-4}$ khối lượng của nó, khoảng tám phần mười nghìn, bằng một phần năm so với phản ứng nhiệt hạch của @ex:emc-dt.
:::

Nhà máy ở phần mở đầu tỏa ra $\qty{9.47e16}{J}$ nhiệt trong một năm và mất \qty{1.05}{kg} khối lượng. Nếu mỗi lần phân hạch cho \qty{173.28}{MeV}, tức $\qty{2.776e-11}{J}$, thì nhà máy phải tách $3{,}41 \times 10^{27}$ hạt nhân, tức \qty{1331}{kg} urani 235. Hai mảnh của một lần phân hạch là chất phóng xạ, và sự phân rã của chúng còn sinh thêm nhiệt về sau, nên khối lượng urani thực tế ít hơn một chút. Dù thế nào, khối lượng biến mất cũng vào cỡ một phần nghìn khối lượng urani bị phân hạch.

## Năng lượng liên kết

Một hạt nhân có $Z$ proton và $N$ neutron có khối lượng nhỏ hơn tổng khối lượng các thành phần của nó. Hiệu số đó nhân với $c^2$ là năng lượng cần để tách rời hạt nhân, gọi là năng lượng liên kết của nó:

$$
B = \big( Z\,m(^1\mathrm{H}) + N\,m_\mathrm{n} - m(A, Z) \big)\, c^2 .
$$ {#eq:emc-binding}

Ở đây $m(A, Z)$ là khối lượng của nguyên tử có $A = Z + N$, và $Z$ nguyên tử hiđrô mang theo $Z$ electron. Hiệu khối lượng trong ngoặc là độ hụt khối. Viết $Q$ của một phản ứng nhờ @eq:emc-binding. Nếu số proton và số neutron ở hai vế bằng nhau, khối lượng của các proton và neutron tự do triệt tiêu nhau, và

$$
Q = \sum B'_j - \sum B_i .
$$ {#eq:emc-q-binding}

Một phản ứng tỏa năng lượng khi các sản phẩm của nó liên kết chặt hơn các hạt ban đầu. @fig:emc-binding vẽ năng lượng liên kết riêng, tức năng lượng liên kết tính cho mỗi nucleon, $B/A$. Nó tăng từ \qty{1.11}{MeV} ở hiđrô 2 lên \qty{7.07}{MeV} ở heli 4, đạt đỉnh \qty{8.79}{MeV} gần sắt 56 và niken 62, rồi giảm chậm xuống \qty{7.59}{MeV} ở urani 235.

::: figure fig:emc-binding {fig=r1-08-binding width=1 interactive=emc-binding}
Năng lượng liên kết riêng theo số khối $A$, cho hạt nhân liên kết chặt nhất ứng với mỗi $A$ trong bảng khối lượng nguyên tử năm 2020. Các chấm lớn hơn đánh dấu các hạt nhân của hai phản ứng, cùng sắt 56 và niken 62 ở đỉnh. Các mũi tên chỉ hai phản ứng leo lên đường cong. Phản ứng nhiệt hạch ghép hiđrô 2 với hiđrô 3 thành heli 4 và cho \qty{17.59}{MeV}. Phản ứng phân hạch tách urani 235 thành bari 141 và krypton 92 và cho \qty{173.28}{MeV}.
:::

Cả hai cách đều leo về phía đỉnh của đường cong. Với phản ứng phân hạch, @eq:emc-q-binding cho $141 \times 8{,}3261 + 92 \times 8{,}5127 - 235 \times 7{,}5909 = \qty{173.3}{MeV}$: mỗi nucleon trong 235 nucleon của urani được thêm khoảng \qty{0.74}{MeV}. Với phản ứng nhiệt hạch, nó cho $28{,}2957 - 2{,}2246 - 8{,}4818 = \qty{17.589}{MeV}$, đúng kết quả của @ex:emc-dt. Các hạt nhân nhẹ leo dốc hơn, nên phản ứng nhiệt hạch cho nhiều năng lượng hơn trên mỗi nucleon. Gần đỉnh, đường cong gần như nằm ngang: hai hạt nhân gần sắt cần năng lượng để ghép với nhau, và một hạt nhân như thế cần năng lượng để tách ra.

## Mặt Trời

Mặt Trời ở phần mở đầu biến hiđrô thành heli. Bốn proton đi vào, và một hạt nhân heli 4, hai positron và hai neutrino đi ra. Hai positron gặp hai electron và biến thành ánh sáng. Hãy đếm các electron: bốn nguyên tử hiđrô mang theo bốn electron, nguyên tử heli giữ hai, và hai positron lấy đi hai electron còn lại. Vậy năng lượng tính từ khối lượng nguyên tử, $4\,m(^1\mathrm{H}) - m(^4\mathrm{He})$, đã gồm cả ánh sáng của các positron:

$$
Q = (4 \times 1.007825032 - 4.002603254) \times \qty{931.494}{MeV} = 0.028696874 \times \qty{931.494}{MeV} = \qty{26.731}{MeV} .
$$

Các neutrino mang một phần nhỏ của năng lượng đó ra khỏi Mặt Trời. Hiđrô mất $0{,}028696874/4{,}031300128 = 7{,}12 \times 10^{-3}$ khối lượng của nó. Mặt Trời mất $\qty{4.26e9}{kg}$ mỗi giây (@ex:emc-sun), nên mỗi giây nó đốt $\qty{4.26e9}{kg}/(7{,}12 \times 10^{-3}) = \qty{5.98e11}{kg}$ hiđrô, khoảng 600 triệu tấn.

## Hoá học

Một phản ứng hoá học cũng làm thay đổi khối lượng theo cùng quy tắc, nhưng ít hơn rất nhiều. Khi hiđrô cháy tạo thành một mol nước lỏng, \qty{18.015}{g}, nó tỏa ra $\qty{285.8}{kJ}$ [@cox1989]. Khối lượng mất đi là $\qty{285.8e3}{J}/c^2 = \qty{3.180e-12}{kg}$, bằng $1{,}77 \times 10^{-10}$ khối lượng. Một cái cân đo \qty{18}{g} chính xác tới một micrôgam đọc được một phần $1{,}8 \times 10^{7}$, nên độ thay đổi này nhỏ hơn khoảng 300 lần so với mức cân phát hiện được. @fig:emc-fractions so sánh phần khối lượng mà mỗi loại phản ứng giải phóng.

::: figure fig:emc-fractions {fig=r1-08-fractions width=0.9}
Phần khối lượng mà một phản ứng tỏa ra dưới dạng năng lượng, trên thang lũy thừa của mười. Hiđrô cháy thành nước cho $1{,}8 \times 10^{-10}$; sự phân hạch của urani 235 cho $7{,}9 \times 10^{-4}$; phản ứng nhiệt hạch đơteri và triti cho $3{,}8 \times 10^{-3}$; sự đốt hiđrô thành heli trong Mặt Trời cho $7{,}1 \times 10^{-3}$. Một electron và một positron hủy nhau cho toàn bộ khối lượng của chúng, tức 1.
:::

Quy mô của năng lượng hạt nhân bắt nguồn từ quy mô của liên kết hạt nhân. Một electron trong nguyên tử được liên kết bởi vài electronvôn, còn một nucleon trong hạt nhân bởi vài triệu electronvôn.

::: check chk:emc-nuclear
1. Vì sao khối lượng của các electron triệt tiêu nhau trong @ex:emc-fission?
2. Heli 4 có $B = \qty{28.296}{MeV}$. Tìm $B/A$, và phần khối lượng của các thành phần mà nó đã mất.
3. Một phản ứng có $Q < 0$. Năng lượng lấy từ đâu ra?
4. Vì sao hai hạt nhân sắt 56 cần năng lượng để ghép lại, và một hạt nhân sắt 56 cần năng lượng để tách ra?
:::
