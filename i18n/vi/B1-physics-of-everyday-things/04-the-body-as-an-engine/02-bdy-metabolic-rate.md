---
title: Tốc độ chuyển hoá
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/02-bdy-metabolic-rate.md
source_hash: "8b7cefd0"
translator: agent
reviewed_by: ""
---

Cơ thể dùng năng lượng mọi lúc, cả khi nó không thực hiện công nào. Tim đập, phổi thở, não và gan làm việc, và mỗi tế bào duy trì các phản ứng hoá học của nó. Công suất mà cơ thể dùng là tốc độ chuyển hoá của nó, mà chúng ta viết là $P_\mathrm{m}$. Trong mục này chúng ta tìm nó khi nghỉ từ một công thức thực nghiệm, và khi hoạt động từ một bảng giá trị. Sau đó chúng ta hỏi nó thay đổi thế nào từ một con vật nhỏ tới một con vật lớn.

## Tốc độ chuyển hoá cơ bản

**Tốc độ chuyển hoá cơ bản** $P_\mathrm{B}$ là tốc độ chuyển hoá của một người thức nhưng nằm nghỉ, trong một căn phòng không ấm cũng không lạnh, vài giờ sau bữa ăn cuối. Trong các điều kiện này cơ thể không thực hiện công ra bên ngoài, không tiêu hoá, và không cần tự làm ấm hay tự làm mát. Vậy $P_\mathrm{B}$ là công suất ổn định nhỏ nhất của cơ thể khi thức. Một giá trị đo trong các điều kiện ít chặt chẽ hơn, chẳng hạn khi ngồi, được gọi là tốc độ chuyển hoá lúc nghỉ, và nó lớn hơn một chút.

Không thể đọc tốc độ cơ bản trên một cái cân hay một cây thước. Nó được đo từ lượng oxi mà cơ thể dùng, như chúng ta thấy trong @sec:bdy-heart-and-breath. Để tìm một công thức, các nhà nghiên cứu đo nhiều người và khớp kết quả với khối lượng, chiều cao, tuổi và giới tính của họ. Một công thức như vậy đến từ các phép đo trên 498 người lớn khoẻ mạnh, 247 nữ và 251 nam, từ 19 đến 78 tuổi, có cân nặng bình thường và béo phì [@mifflin1990]. Ở dạng làm tròn, nó là
$$ \frac{P_\mathrm{B}}{\unit{kcal/d}} = 10\,\frac{m}{\unit{kg}} + 6.25\,\frac{h}{\unit{cm}} - 5\,\frac{a}{\unit{yr}} + s , $$ {#eq:bdy-mifflin}
trong đó $m$ là khối lượng, $h$ là chiều cao, $a$ là tuổi, và $s = +5$ với nam và $s = -161$ với nữ. Công thức cho $P_\mathrm{B}$ theo kilôcalo mỗi ngày.

Công thức có các điều kiện của nó. Nó là một phép khớp với người lớn khoẻ mạnh trong phạm vi của nghiên cứu; với trẻ em, với người già ngoài phạm vi đó hay với người bệnh, nó có thể sai nhiều. Nó giải thích 71 phần trăm độ phân tán của các giá trị đo ($R^2 = 0{,}71$) [@mifflin1990]. Vậy hai người có cùng khối lượng, chiều cao, tuổi và giới tính có thể có tốc độ cơ bản khác nhau vài phần trăm. Một công thức cũ hơn, của năm 1919, cho các giá trị trung bình cao hơn 5 phần trăm so với các giá trị đo trong nghiên cứu [@mifflin1990].

::: figure fig:bdy-bmr-mass {fig=b1-04-bmr-mass width=0.85}
Tốc độ chuyển hoá cơ bản theo @eq:bdy-mifflin, tính bằng oát, theo khối lượng cơ thể, với nữ cao $\qty{1.65}{m}$ và nam cao $\qty{1.80}{m}$, ở tuổi 20 và 60. Chấm là người phụ nữ của @ex:bdy-bmr. Nghiên cứu cho ra công thức đã đo người lớn từ 19 đến 78 tuổi [@mifflin1990].
:::

@fig:bdy-bmr-mass cho thấy công thức theo oát. Mỗi kilôgam thêm vào cộng thêm $\qty{10}{kcal/d}$, hay $\qty{0.48}{W}$. Mỗi mười năm tuổi bớt đi $\qty{50}{kcal/d}$, hay $\qty{2.4}{W}$. Một người nam có tốc độ cao hơn $\qty{166}{kcal/d}$, hay $\qty{8.0}{W}$, so với một người nữ có cùng khối lượng, chiều cao và tuổi. Khối lượng không tính mỡ dự đoán tốc độ tốt hơn toàn bộ khối lượng [@mifflin1990], và với cùng khối lượng, nam giới trung bình có phần khối lượng này lớn hơn. Công thức không biết tỉ lệ mỡ.

::: example ex:bdy-bmr (Tốc độ cơ bản của một sinh viên)
Một phụ nữ 20 tuổi có khối lượng $\qty{60}{kg}$ và chiều cao $\qty{165}{cm}$. Hãy tìm tốc độ chuyển hoá cơ bản của người đó theo @eq:bdy-mifflin, theo kilôcalo mỗi ngày và theo oát. Rồi tìm nó cho một người nam có cùng số liệu.

*Ước lượng.* Tốc độ cơ bản của một người lớn hơi thấp hơn công suất $\qty{100}{W}$ của cả một ngày ở @sec:bdy-food-energy, vì ngày đó còn có hoạt động.

*Lời giải.* Theo @eq:bdy-mifflin,
$$ \frac{P_\mathrm{B}}{\unit{kcal/d}} = 10 \times 60 + 6.25 \times 165 - 5 \times 20 - 161 = 600 + 1031.25 - 100 - 161 = 1370 . $$
Theo oát,
$$ P_\mathrm{B} = \frac{1370 \times \qty{4184}{J}}{\qty{86400}{s}} = \qty{66.3}{W} . $$
Với người nam, $s = +5$ thay cho $-161$, nên $P_\mathrm{B}$ lớn hơn $\qty{166}{kcal/d}$: $\qty{1536}{kcal/d}$, hay $\qty{74.4}{W}$.

*Kiểm tra.* Chia cho khối lượng: $\qty{66.3}{W}/\qty{60}{kg} = \qty{1.11}{W/kg}$. Chúng ta sẽ thấy rằng giá trị này gần công suất của 1 MET.
:::

## Các hoạt động và MET

Khi cơ thể chuyển động, tốc độ chuyển hoá của nó tăng lên. Một bảng công suất của mọi hoạt động cho mọi người sẽ rất lớn. Thay vào đó, các bảng cho tỉ số của công suất của một hoạt động với một công suất lúc nghỉ. **Đương lượng chuyển hoá** của một hoạt động, hay giá trị MET $n$ của nó, là tỉ số này. Theo định nghĩa của Compendium các hoạt động thể chất cho người lớn năm 2024 (2024 Adult Compendium of Physical Activities), $1$ MET là mức dùng oxi $\qty{3.5}{mL}$ cho mỗi kilôgam khối lượng cơ thể mỗi phút, "approximately 1.0 kcal/kg/h" (khoảng 1,0 kcal/kg/h) [@herrmann2024]. Vậy công suất chuyển hoá của một hoạt động $n$ MET là
$$ P_\mathrm{m} = n \times \qty{1}{kcal/(kg h)} \times m = 1.162\,n\,m\ \unit{W/kg} . $$ {#eq:bdy-met}
Hệ số là $\qty{4184}{J}/\qty{3600}{s} = \qty{1.162}{W}$ cho mỗi kilôgam.

Hai dạng của 1 MET khớp nhau. Trong @sec:bdy-heart-and-breath chúng ta thấy rằng mỗi lít oxi cho khoảng $\qty{20.3}{kJ}$, một giá trị tính từ công thức của Weir [@weir1949]. Khi đó $\qty{3.5}{mL}$ cho mỗi kilôgam và mỗi phút cho $\qty{0.0035}{L} \times \qty{20300}{J/L}/\qty{60}{s} = \qty{1.18}{W}$ cho mỗi kilôgam, gần $\qty{1.162}{W/kg}$.

@eq:bdy-met đúng trong các điều kiện của nó. Các giá trị MET là giá trị trung bình trên nhiều người lớn từ 19 đến 59 tuổi [@herrmann2024], nên với một người cụ thể công suất có thể khác vài chục phần trăm. Công suất lúc nghỉ của một người thường không đúng bằng 1 MET: người phụ nữ của @ex:bdy-bmr có $\qty{1.11}{W/kg}$ khi nghỉ, hơi thấp hơn $\qty{1.162}{W/kg}$. Và một giá trị MET là cho một hoạt động ổn định, không phải cho những phút đầu của hoạt động.

::: figure fig:bdy-met-chart {fig=b1-04-met-chart width=0.85}
Các giá trị MET của 16 hoạt động, từ Compendium các hoạt động thể chất cho người lớn năm 2024 [@pacompendium2024]. Các đường nét đứt ở 3 và 6 MET là các ngưỡng của hoạt động vừa và của hoạt động mạnh theo Compendium [@herrmann2024].
:::

Compendium liệt kê 1114 hoạt động [@herrmann2024]. @fig:bdy-met-chart cho thấy một số hoạt động trong đó. Ngủ và ngồi yên có 1,0 MET, đi bộ với nhịp bình thường 3 đến 5 MET, và chạy ở $\qty{16.1}{km/h}$ 14,8 MET [@pacompendium2024]. Compendium gọi các hoạt động từ 1,0 đến 1,5 MET là tĩnh tại, từ 1,6 đến 2,9 là nhẹ, từ 3,0 đến 5,9 là vừa, và từ 6,0 trở lên là mạnh [@herrmann2024].

::: example ex:bdy-run-met (Năng lượng của một lần chạy)
Một người $\qty{70}{kg}$ chạy trong $\qty{30}{min}$. Compendium cho 9,3 MET với một lần chạy ở 6 đến 6,3 dặm một giờ, hay 9,7 đến $\qty{10.1}{km/h}$, và 10,5 MET ở 6,7 dặm một giờ, hay $\qty{10.8}{km/h}$ [@pacompendium2024]. Lấy $n = 10$, nằm giữa hai giá trị. Hãy tìm công suất chuyển hoá và năng lượng thức ăn của lần chạy, theo kilôjun và theo kilôcalo.

*Ước lượng.* Ở 1 MET người đó dùng khoảng $\qty{70}{kcal}$ trong một giờ, nên 10 MET trong nửa giờ là khoảng $10 \times \qty{35}{kcal} = \qty{350}{kcal}$.

*Lời giải.* Theo @eq:bdy-met,
$$ P_\mathrm{m} = 1.162 \times 10 \times \qty{70}{kg}\ \unit{W/kg} = \qty{813.4}{W} . $$
Trong $\qty{30}{min} = \qty{1800}{s}$ cơ thể dùng $E = \qty{813.4}{W} \times \qty{1800}{s} = \qty{1.464}{MJ}$, hay $\qty{1464}{kJ}/4{,}184 = \qty{350}{kcal}$.

*Kiểm tra.* Lần chạy dùng năng lượng thức ăn của $\qty{1464}{kJ}/\qty{5.44}{kJ/g} = \qty{269}{g}$ cơm. Khi nghỉ, gần 1 MET, cơ thể sẽ dùng một phần mười lượng này trong cùng nửa giờ.
:::

Một bảng các giá trị MET cho công suất của một hoạt động với một người cho trước. Nó không nói gì về nơi công suất đó đi tới. Trong một lần chạy, một phần của nó đưa cơ thể đi tới và phần còn lại trở thành nhiệt. Trong @sec:bdy-efficiency chúng ta tìm các phần này.

## Động vật lớn và nhỏ

Tốc độ cơ bản của một con chuột nhắt nhỏ hơn nhiều so với của một người, và của một con cá voi lớn hơn nhiều. Nhưng nó không tăng tỉ lệ với khối lượng. Năm 1932 Kleiber so sánh tốc độ cơ bản của 13 nhóm động vật, từ một con chim cu $\qty{0.150}{kg}$ tới một con bò đực thiến $\qty{679}{kg}$ [@kleiber1932]. Kleiber thấy rằng chúng tuân theo
$$ P_\mathrm{B} \propto m^{3/4} $$ {#eq:bdy-kleiber}
sát hơn so với khi tuân theo khối lượng hay diện tích bề mặt của cơ thể. Với hằng số trung bình trong bảng của Kleiber, $P_\mathrm{B} = \qty{71.8}{kcal/d} \times (m/\unit{kg})^{3/4}$ [@kleiber1932].

Quy tắc đúng với thú và chim khi nghỉ, trong phạm vi của dữ liệu. Nó là một phép khớp có độ phân tán. Trong bảng của Kleiber hằng số thay đổi khoảng 8 phần trăm từ nhóm này sang nhóm khác, so với 24 phần trăm với quy tắc $m^{2/3}$ và 80 phần trăm với một tốc độ tỉ lệ với khối lượng [@kleiber1932]. Tập F1 trở lại quy luật thay đổi của động vật theo kích thước.

::: figure fig:bdy-kleiber {fig=b1-04-kleiber width=0.8}
Tốc độ chuyển hoá cơ bản theo khối lượng cơ thể trên các trục logarit. Đường $m^{3/4}$ là quy tắc của Kleiber với hằng số $\qty{71.8}{kcal/d}$ [@kleiber1932]; dải tô bóng là phạm vi khối lượng trong dữ liệu của Kleiber. Các đường $m^{2/3}$ và $m^1$ được vẽ qua cùng một điểm để so sánh; chúng là các đường mô hình. Các chấm là người đàn ông và người phụ nữ trong bảng của Kleiber.
:::

Trên các trục logarit một hàm lũy thừa là một đường thẳng, và hệ số góc của nó là số mũ (@fig:bdy-kleiber). Trong phạm vi dữ liệu của Kleiber, một thừa số 4500 về khối lượng, các đường $m^{2/3}$ và $m^1$ đi ra xa khỏi $m^{3/4}$. Vậy dữ liệu có thể phân biệt ba quy tắc.

Với một người $\qty{70}{kg}$ quy tắc cho $71{,}8 \times 70^{3/4} = 71{,}8 \times 24{,}20 = \qty{1738}{kcal/d}$, hay $\qty{84.1}{W}$. Với quy tắc $m^{3/4}$, tốc độ cho mỗi kilôgam giảm theo $m^{-1/4}$. Một con chuột nhắt $\qty{30}{g}$ có khối lượng nhỏ hơn của một người $\qty{60}{kg}$ 2000 lần. Vậy theo quy tắc mỗi gam chuột dùng công suất gấp $2000^{1/4} = 6{,}69$ lần mỗi gam người. Vì thế, so với kích thước của nó, một con chuột nhắt cần nhiều thức ăn hơn một người rất nhiều.

::: check chk:bdy-metabolic-rate
1. Hãy tìm tốc độ chuyển hoá cơ bản của một người nam 40 tuổi, $\qty{80}{kg}$ và $\qty{180}{cm}$ theo @eq:bdy-mifflin, theo kilôcalo mỗi ngày và theo oát.
2. Đi bộ nhanh có 4,8 MET. Công suất chuyển hoá của một người $\qty{55}{kg}$ đi bộ nhanh là bao nhiêu?
3. Một con vật có khối lượng gấp 16 lần một con khác. Theo @eq:bdy-kleiber, tốc độ cơ bản của nó lớn hơn bao nhiêu lần?
:::
