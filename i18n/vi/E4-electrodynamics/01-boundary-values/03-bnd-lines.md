---
title: Điện tích dây và hình trụ
source: content/E4-electrodynamics/01-boundary-values/03-bnd-lines.md
source_hash: "b80f7d80"
translator: agent
reviewed_by: ""
---

Nhiều vật dẫn dài và mảnh: hai sợi dây của một dây cáp, một sợi dây trên mặt bàn kim loại, các dây của đường dây tải điện phía trên mặt đất. Ở xa hai đầu, điện trường không thay đổi dọc theo chúng, và bài toán chỉ còn trong mặt phẳng vuông góc với chúng. Trong mặt phẳng đó, một đường thẳng dài mang điện tích $\lambda$ trên mỗi mét có điện trường $\lambda/(2\pi\varepsilon_0 s)$ ở khoảng cách $s$ (E1, @sec:gau-symmetry), và do đó có thế
$$ V = -\frac{\lambda}{2\pi\varepsilon_0}\ln\frac{s}{s_0} , $$
trong đó $s_0$ chọn mốc không. Hàm lôgarit không tiến về không ở xa, nên mốc không phải đặt ở đâu đó gần. Với hai đường mang $+\lambda$ và $-\lambda$, các độ dài tuỳ ý triệt tiêu nhau, và cặp này là khởi điểm của mọi điều trong mục này.

## Hai đường thẳng và các đường tròn Apollonius

Đặt $+\lambda$ tại $x = c$ và $-\lambda$ tại $x = -c$ trên trục $x$. Tại một điểm cách đường thứ nhất $r_+$ và cách đường thứ hai $r_-$, thế bằng
$$ V = \frac{\lambda}{2\pi\varepsilon_0}\ln\frac{r_-}{r_+} . $$ {#eq:bnd-line-pair}
Thế bằng không trên mặt phẳng $x = 0$, nơi $r_- = r_+$. Một đường đẳng thế là một đường cong trên đó tỉ số $k = r_-/r_+$ không đổi. Một phép tính ngắn, @exr:bnd-apollonius, cho thấy mỗi đường như vậy là một đường tròn, đường tròn Apollonius của hai điểm. Với $k > 1$, đường tròn bao quanh $+\lambda$, có tâm tại $x = h$ và bán kính $a$, trong đó
$$ h = c\,\frac{k^2 + 1}{k^2 - 1} , \qquad a = \frac{2ck}{k^2 - 1} , \qquad h^2 - a^2 = c^2 . $$ {#eq:bnd-apollonius}
Các đường sức cũng là đường tròn, tất cả đều đi qua hai đường điện tích, và chúng cắt các đường đẳng thế theo góc vuông (@fig:bnd-wires (a)). Hai đường điện tích nằm ở hai điểm đối xứng với nhau qua mọi đường tròn đẳng thế: $c$ và $h$ thoả mãn $(h - c)(h + c) = a^2$, chính là quy tắc $b = a^2/d$ của quả cầu, tính từ tâm đường tròn.

Vậy bất kì hình trụ kim loại nào trùng với một trong các đường tròn đều thay được cho đường điện tích bên trong nó, mà điện trường bên ngoài không đổi. Từ đó có ảnh của một đường điện tích qua một hình trụ. Một đường $\lambda$ cách trục của một hình trụ dẫn điện dài bán kính $a$ một khoảng $d$ có ảnh $-\lambda$ cách trục $a^2/d$, và hình trụ là một mặt đẳng thế. Khác với quả cầu, ảnh có độ lớn bằng đúng đường điện tích. Trong hai chiều, thế của một đường không tiến về không ở xa, nên một hình trụ nối đất tự nó không có nghĩa, và thay vào đó ta cho trước điện tích của hình trụ. Chỉ với ảnh, hình trụ mang $-\lambda$. Một đường điện tích ở trục thêm vào bất kì điện tích nào khác, như ảnh thứ hai đã làm với quả cầu cô lập.

::: figure fig:bnd-wires {fig=e4-01-wires width=1}
Hai dây dẫn dài. (a) Các đường đẳng thế của $+\lambda$ và $-\lambda$ (chấm) tại $x = \pm c$, là các đường tròn Apollonius (màu xám), và các đường sức, là các đường tròn đi qua hai chấm (màu mực). Hai trong số các đường đẳng thế được tô kín thành hai dây bán kính $a = 0{,}75\,c$ có tâm tại $h = 1{,}25\,c$; các đường điện tích nằm bên trong chúng, lệch khỏi tâm. (b) Điện dung trên mỗi mét của hai dây bán kính $a$ với khoảng cách $D$ giữa hai trục, theo $D/2a$, tính từ @eq:bnd-two-wires (màu mực) và từ dạng gần đúng cho dây mảnh $\pi\varepsilon_0/\ln(D/a)$ (nét đứt). Chấm là @ex:bnd-wires.
:::

## Hai dây dẫn, và một dây phía trên mặt đất

Hai dây song song bán kính $a$, khoảng cách giữa hai trục $D = 2h$, mang $+\lambda$ và $-\lambda$. Mỗi dây là một đường tròn của @eq:bnd-apollonius, nên điện trường bên ngoài là điện trường của hai đường điện tích tại $x = \pm c$ với $c = \sqrt{h^2 - a^2}$. Trên mặt dây bên phải $k = (h + c)/a$, và lôgarit của số đó bằng $\operatorname{arccosh}(h/a)$. Theo @eq:bnd-line-pair, hiệu điện thế giữa hai dây bằng $(\lambda/\pi\varepsilon_0)\operatorname{arccosh}(h/a)$, nên điện dung trên mỗi mét bằng
$$ C' = \frac{\pi\varepsilon_0}{\operatorname{arccosh}(D/2a)} \approx \frac{\pi\varepsilon_0}{\ln(D/a)} \quad (D \gg a) . $$ {#eq:bnd-two-wires}
Một dây bán kính $a$ có trục ở độ cao $h$ phía trên một mặt phẳng nối đất là một nửa của hình này, vì mặt phẳng $x = 0$ là mặt đẳng thế $V = 0$. Dây giữ cùng $\lambda$ với một nửa hiệu điện thế, nên
$$ C' = \frac{2\pi\varepsilon_0}{\operatorname{arccosh}(h/a)} . $$ {#eq:bnd-wire-ground}

::: example ex:bnd-wires (Hai dây song song)
Hai dây bán kính $a = \qty{1.0}{mm}$ chạy song song, khoảng cách giữa hai trục $D = \qty{10}{cm}$. Tìm điện dung trên mỗi mét của chúng, và vị trí các đường điện tích của @eq:bnd-apollonius.

*Ước lượng.* Một cáp đồng trục có khoảng \qty{100}{pF/m}, với hai lõi dẫn cách nhau vài milimét và lớp nhựa ở giữa. Các dây cách xa nhau trong không khí giữ ít điện tích hơn nhiều trên mỗi vôn, nên ta đoán vài picofara trên mét.

*Lời giải.* Với $D/2a = 50$, $\operatorname{arccosh}50 = 4{,}605$, và
$$ C' = \frac{\pi \times \qty{8.854e-12}{F/m}}{4.605} = \qty{6.04}{pF/m} . $$
Các đường điện tích nằm tại $c = \sqrt{h^2 - a^2} = \sqrt{(\qty{50}{mm})^2 - (\qty{1}{mm})^2}$, tức là gần điểm giữa hơn các trục \qty{10}{\micro m}.

*Kiểm tra.* Dạng gần đúng cho dây mảnh cho $\pi\varepsilon_0/\ln 100$, cũng \qty{6.04}{pF/m} tới ba chữ số, vì độ lệch \qty{10}{\micro m} rất nhỏ so với khoảng cách. Một dây cùng cỡ đặt cách mặt bàn kim loại \qty{5}{cm}, @eq:bnd-wire-ground, có điện dung gấp đôi, \qty{12.1}{pF/m}. Chương 7 dùng $C'$ để tìm tổng trở của đường dây hai sợi.
:::

Điện tích trên mỗi dây không phân bố đều. Nó dồn về phía đối diện với dây kia, vì đường điện tích nằm lệch khỏi tâm về phía đó. Với các dây mảnh ở xa nhau, sự dồn này nhỏ, còn với các dây gần chạm nhau thì nó lớn. Cũng nghiệm chính xác ấy cho lực giữa hai dây và điện trường ở mặt dây, đại lượng quyết định khi nào không khí giữa chúng bị đánh thủng (@exr:bnd-twin-spark).

## Điện trường dưới đường dây tải điện

Một đường dây \qty{400}{kV} có ba pha. Hiệu điện thế giữa hai pha bất kì bằng \qty{400}{kV} (hiệu dụng), nên mỗi pha có thế $400/\sqrt{3} = \qty{231}{kV}$ so với đất, và ba pha lệch nhau một phần ba chu kì. Lấy một thiết kế điển hình: ba pha nằm cạnh nhau, cách nhau \qty{8}{m}, ở độ cao $h = \qty{12}{m}$ tại giữa khoảng cột. Mỗi pha là một bó bốn dây, bó này tác động lên trường ở xa như một vật dẫn duy nhất có bán kính $r_\mathrm{eq} = \qty{0.21}{m}$. Ở \qty{50}{Hz}, mặt đất dẫn điện đủ tốt để coi là một mặt phẳng nối đất (@exr:bnd-ground-conductor), nên mỗi pha có ảnh ở độ sâu $h$.

Bắt đầu với một pha và không có pha nào khác. Theo @eq:bnd-wire-ground, pha đó giữ $\lambda = 2\pi\varepsilon_0V/\operatorname{arccosh}(h/r_\mathrm{eq}) = \qty{2.71}{\micro C/m}$. Ở mặt đất, điện trường của dây và của ảnh cộng lại, cả hai đều thẳng đứng, và ngay dưới dây
$$ E = \frac{2\lambda}{2\pi\varepsilon_0 h} = \qty{8.1}{kV/m} . $$
Với ba pha, điện tích của mỗi pha phụ thuộc vào điện áp của cả ba, thông qua các ảnh. Thế của vật dẫn $i$ bằng $\sum_j P_{ij}\lambda_j$, với $P_{ii} = \ln(2h/r_\mathrm{eq})/(2\pi\varepsilon_0)$ và $P_{ij} = \ln(\ell_{ij}'/\ell_{ij})/(2\pi\varepsilon_0)$, trong đó $\ell_{ij}$ là khoảng cách từ vật dẫn $i$ tới vật dẫn $j$ và $\ell_{ij}'$ là khoảng cách tới ảnh của nó. Đó là các hệ số thế của hệ vật dẫn. Giải ba phương trình, với các điện áp viết dưới dạng biên độ phức. Hai pha ngoài giữ \qty{3.35}{\micro C/m} và pha giữa giữ \qty{3.68}{\micro C/m}, nhiều hơn khi chỉ có một pha, vì hai pha kia trái dấu trong phần lớn mỗi chu kì.

Ở mặt đất, ba điện trường cộng lại như các biên độ phức, và các pha triệt tiêu nhau một phần. @fig:bnd-power-line vẽ kết quả. Dưới pha giữa, điện trường bằng \qty{2.73}{kV/m}, điện trường lớn nhất là \qty{5.47}{kV/m} ở cách \qty{10.2}{m} về mỗi bên, và ở \qty{30}{m} nó đã giảm còn \qty{1.18}{kV/m}. Ở xa, ba điện tích và các ảnh của chúng trông như một hệ có tổng bằng không, nên điện trường giảm nhanh hơn trường hợp một pha.

::: figure fig:bnd-power-line {fig=e4-01-power-line width=1}
Điện trường hiệu dụng ở mặt đất theo phương ngang qua một đường dây \qty{400}{kV}, ba pha ở độ cao \qty{12}{m} và cách nhau \qty{8}{m}, theo khoảng cách $x$ tới điểm giữa. Nét đứt: một pha \qty{231}{kV} đứng riêng, \qty{8.1}{kV/m} ngay dưới dây. Màu mực: ba pha, \qty{2.73}{kV/m} ở giữa và \qty{5.47}{kV/m} tại $x = \pm\qty{10.2}{m}$ (chấm). Đường mảnh là mức tham chiếu \qty{5}{kV/m} cho công chúng ở \qty{50}{Hz} [@icnirp2010]. Các vạch ở phía trên chỉ vị trí ba pha.
:::

Mức tham chiếu \qty{5}{kV/m} ở \qty{50}{Hz} là một giá trị mà dưới nó các giới hạn cho điện trường bên trong cơ thể được thoả mãn với một khoảng dự phòng [@icnirp2010]. Vượt quá mức này thì cần khảo sát kĩ hơn, chứ không phải báo động. Một người đứng dưới đường dây là một vật dẫn nối đất kéo các đường sức dồn về đỉnh đầu, nên điện trường ở đỉnh đầu lớn hơn điện trường ở mặt đất khi không có người. Dòng điện mà điện trường này đẩy qua cơ thể xuống đất vào cỡ mười micrôampe cho mỗi kilôvôn trên mét, như @exr:bnd-person-under-line ước lượng. Vì lí do đó, đường dây được dựng cao hơn khi đi qua đường sá và nhà cửa, vì điện trường ở mặt đất giảm khi dây ở cao hơn.

::: check chk:bnd-lines
1. Hai dây mang $+\lambda$ và $-\lambda$. Mặt đẳng thế $V = 0$ ở đâu?
2. Điện dung trong @ex:bnd-wires thay đổi bao nhiêu lần nếu hai dây được dời ra cách nhau \qty{20}{cm}?
3. Vì sao điện trường ở mặt đất dưới điểm giữa một đường dây ba pha nhỏ hơn dưới một pha đứng riêng?
:::
