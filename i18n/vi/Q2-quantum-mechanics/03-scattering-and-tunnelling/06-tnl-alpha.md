---
title: Phân rã alpha
source: content/Q2-quantum-mechanics/03-scattering-and-tunnelling/06-tnl-alpha.md
source_hash: "4bcf5d67"
translator: agent
reviewed_by: ""
---

Bây giờ ta có thể trở lại với mẩu thori trong ngăn kéo. Chu kì bán rã của nó là 14 tỉ năm, còn của poloni 212 là $\qty{0.3}{\micro s}$. Chỉ một tích phân giải thích được cả hai.

## Cái giếng có đồi bao quanh

Ở bên trong hạt nhân, hạt alpha bị giữ lại bởi lực mạnh giữa các nucleon. Ra khỏi mép hạt nhân một chút thì lực này hết tác dụng. Xa hơn nữa chỉ còn lực điện, và nó đẩy hạt alpha ra xa, vì cả hai điện tích đều dương. Vì thế thế năng là một cái giếng sâu có đồi bao quanh, @fig:tnl-alpha-hill.

::: figure fig:tnl-alpha-hill {fig=q2-03-alpha-hill width=1 interactive=tnl-alpha}
Thế năng của hạt alpha trong poloni 212 (a) và trong thori 232 (b), vẽ cùng tỉ lệ. Đường nét đứt là năng lượng $Q$ mà phân rã giải phóng. Phần đồi tô xám nằm trên mức ấy. Giếng thật sâu hơn trong hình nhiều. Trong hình động, hãy chọn một trong 82 hạt nhân và so sánh hai chu kì bán rã.
:::

Gọi $Z_\mathrm{d}$ là số hiệu nguyên tử của hạt nhân còn lại sau phân rã. Hạt alpha có điện tích $2e$. Ở bên ngoài, khi hai tâm cách nhau một khoảng $r$,
$$ U(r) = \frac{2Z_\mathrm{d}e^2}{4\pi\varepsilon_0 r} , \qquad \frac{e^2}{4\pi\varepsilon_0} = \qty{1.440}{MeV.fm} . $$ {#eq:tnl-coulomb-hill}

Đồi bắt đầu ở mép $r_1 \approx \qty{9}{fm}$. Với cả hai hạt nhân, ở đó nó cao khoảng $\qty{28}{MeV}$. Năng lượng mà phân rã giải phóng là $Q$ (@sec:dcy-energy): $\qty{4.08}{MeV}$ với thori và $\qty{8.95}{MeV}$ với poloni 212. Khi đã ra xa, đó là tổng động năng của hai phần. Một quả bóng ở trong giếng cần năng lượng gấp ba đến bảy lần như thế mới leo qua được đỉnh đồi.

Điểm quay lui thứ hai nằm ở nơi $U = Q$:
$$ r_2 = \frac{2Z_\mathrm{d}e^2}{4\pi\varepsilon_0 Q} . $$ {#eq:tnl-outer}
Công thức này cho $\qty{26}{fm}$ với poloni 212 và $\qty{62}{fm}$ với thori. Vậy so với mức năng lượng của hạt, đồi của thori cao hơn, và phần đồi phải chui qua rộng gấp ba.

Có hai điều cần nói trước khi tính. Hạt alpha có thể bay ra theo mọi hướng, chứ không chỉ dọc theo một đường thẳng. Nhưng nếu nó không có mômen động lượng thì hàm $r\psi(r)$ tuân theo đúng phương trình của sóng trên đường thẳng. Chương 8 sẽ chứng minh điều này. Ngoài ra, hạt nhân còn giật lùi một chút. Khối lượng rút gọn $\mu = m_\alpha m_\mathrm{d}/(m_\alpha + m_\mathrm{d})$ đã tính đến điều đó, như với hai vật ở M1.

## Diện tích dưới ngọn đồi

::: derivation der:tnl-gamow (Tích phân của đồi Coulomb)
Năng lượng là $Q$ và $U = Qr_2/r$, nên @eq:tnl-gamow trở thành
$$ G = \frac{2\sqrt{2\mu Q}}{\hbar}\int_{r_1}^{r_2}\sqrt{\frac{r_2}{r} - 1}\;\mathrm{d}r . $$
Đặt $r = r_2\cos^2\beta$. Căn thức thành $\tan\beta$, và $\mathrm{d}r = -2r_2\cos\beta\sin\beta\,\mathrm{d}\beta$. Tại $r_2$, góc bằng 0. Tại $r_1$, nó có giá trị $\beta_1$ với $\cos\beta_1 = \sqrt{r_1/r_2}$. Vậy tích phân bằng
$$ 2r_2\int_0^{\beta_1}\sin^2\beta\,\mathrm{d}\beta = r_2(\beta_1 - \sin\beta_1\cos\beta_1) . $$
:::

Số mũ của đồi hạt nhân là
$$ G = \frac{2r_2\sqrt{2\mu Q}}{\hbar}\,(\beta_1 - \sin\beta_1\cos\beta_1) , \qquad \cos\beta_1 = \sqrt{\frac{r_1}{r_2}} . $$ {#eq:tnl-gamow-hill}

::: definition def:tnl-gamow-factor (Hệ số Gamow)
**Hệ số Gamow** là $e^{-G}$ với số mũ của @eq:tnl-gamow-hill. Nó là xác suất để một hạt mang điện chui qua được ngọn đồi điện của hạt nhân trong một lần thử.
:::

Khi hạt nhân nhỏ hơn $r_2$ nhiều, công thức trở nên đơn giản. Khi đó góc $\beta_1$ gần bằng $\pi/2 - \sqrt{r_1/r_2}$, và tích $\sin\beta_1\cos\beta_1$ gần bằng $\sqrt{r_1/r_2}$. Thay các con số của hạt alpha vào, ta được
$$ G \approx 3.93\,\frac{Z_\mathrm{d}}{\sqrt{Q}} - 2.94\,\sqrt{Z_\mathrm{d}\,r_1} , $$ {#eq:tnl-gamow-short}
trong đó $Q$ tính bằng MeV và $r_1$ tính bằng fm. Với các hạt nhân trong @tbl:tnl-alpha, kết quả này nhỏ hơn giá trị đúng từ 2 đến 5. Đối với chu kì bán rã, thế là nhiều, nên ta vẫn tính bằng @eq:tnl-gamow-hill. Nhưng công thức ngắn cho thấy điều gì là quan trọng. Số hạng thứ hai gần như bằng nhau ở mọi hạt nhân nặng. Số hạng thứ nhất chứa $1/\sqrt Q$. Đó chính là quy luật Geiger-Nuttall trong @fig:dcy-geiger-nuttall.

## Nó gõ cửa bao nhiêu lần?

Hệ số Gamow ứng với một lần thử. Ta cần biết mỗi giây có bao nhiêu lần thử. Hãy hình dung hạt alpha chạy qua chạy lại trong hạt nhân với tốc độ $v$ ứng với $Q$. Trong bức tranh đơn giản này, đường sang bên kia rồi trở về bức tường cũ dài $2r_1$. Vậy mỗi giây nó gõ cửa $v/(2r_1)$ lần. Mỗi lần, nó ra được với xác suất $e^{-G}$. Tốc độ phân rã là tích của hai số ấy, và chu kì bán rã bằng $\ln 2$ chia cho tốc độ phân rã (@sec:dcy-decay-law):
$$ t_{1/2} = \ln 2\;\frac{2r_1}{v}\;e^{G} , \qquad v = \sqrt{\frac{2Q}{\mu}} . $$ {#eq:tnl-alpha-life}

::: example ex:tnl-thorium (Mẩu thori trong ngăn kéo)
Với thori 232, lấy $Q = \qty{4.082}{MeV}$, $Z_\mathrm{d} = 88$ và $r_1 = \qty{8.92}{fm}$. Hạt alpha gõ cửa thường xuyên đến mức nào, và chu kì bán rã dài bao nhiêu?

Khối lượng rút gọn là $\mu c^2 = \qty{3663}{MeV}$. Vậy $v/c = \sqrt{2 \times 4{,}082/3663} = 0{,}0472$, và $v = \qty{1.42e7}{m/s}$. Mỗi giây hạt gõ cửa $v/(2r_1) = 7{,}9 \times 10^{20}$ lần.

Điểm quay lui phía ngoài là $r_2 = 2 \times 88 \times 1{,}440/4{,}082 = \qty{62.1}{fm}$. Khi đó $\cos\beta_1 = \sqrt{8{,}92/62{,}1} = 0{,}379$, $\beta_1 = 1{,}1821$ và $\sin\beta_1\cos\beta_1 = 0{,}3507$. Với $\hbar c = \qty{197.3}{MeV.fm}$,
$$ \frac{2r_2\sqrt{2\mu c^2Q}}{\hbar c} = \frac{2 \times 62.09 \times 172.9}{197.3} = 108.82 , \qquad G = 108.82 \times 0.8314 \approx 90.5 . $$
Một lần thử thành công với xác suất $e^{-90{,}5} = 5 \times 10^{-40}$. Chu kì bán rã là $0{,}693 \times 1{,}26 \times 10^{-21} \times e^{90{,}5}$ giây, tức là khoảng $\qty{1.7e18}{s}$ hay 55 tỉ năm. Giá trị đo được là 14 tỉ năm.
:::

Kết quả dài gấp bốn lần giá trị thật. Thế là tốt hay xấu? Thừa số $e^{G}$ bằng $2 \times 10^{39}$. Trong 90 đơn vị của $G$, chỉ cần sai 1,4 là đủ giải thích toàn bộ chỗ lệch. @tbl:tnl-alpha cho năm hạt nhân.

| Hạt nhân | $Q$, tính bằng MeV | $r_2$, tính bằng fm | $G$ | $t_{1/2}$, tính được | $t_{1/2}$, đo được |
| --- | --- | --- | --- | --- | --- |
| thori 232 | 4,08 | 62,1 | 90,5 | $\qty{1.7e18}{s}$ | $\qty{4.4e17}{s}$ |
| urani 238 | 4,27 | 60,7 | 89,3 | $\qty{5.2e17}{s}$ | $\qty{1.4e17}{s}$ |
| radi 226 | 4,87 | 50,8 | 74,2 | $\qty{1.3e11}{s}$ | $\qty{5.0e10}{s}$ |
| poloni 210 | 5,41 | 43,7 | 62,7 | $\qty{1.3e6}{s}$ | $\qty{1.2e7}{s}$ |
| poloni 212 | 8,95 | 26,4 | 33,6 | $\qty{2.3e-7}{s}$ | $\qty{2.9e-7}{s}$ |

: Năm hạt nhân. Các giá trị đo lấy từ NUBASE2020 [@kondev2021], còn $Q$ tính từ khối lượng trong AME2020 [@wang2021]. {#tbl:tnl-alpha}

Đây là câu trả lời cho câu hỏi của chương. Từ poloni 212 đến thori, năng lượng giảm 2,2 lần. Số mũ thì tăng từ 33,6 lên 90,5. Chênh lệch 57 ấy nằm trong một hàm mũ, mà $e^{57}$ vào khoảng $10^{25}$.

## Một con số cho 81 hạt nhân

Khối lượng cho ta $Q$, và số hiệu nguyên tử thì đã biết. Chỉ còn mép $r_1$ là chưa rõ. Ta lấy $r_1 = r_0A_\mathrm{d}^{1/3}$, vì thể tích hạt nhân tăng theo số nucleon $A_\mathrm{d}$ của nó (@sec:rth-size). Hằng số $r_0$ phải giống nhau ở mọi hạt nhân. Ta chọn nó sao cho tính trung bình thì mô hình đúng, và được $r_0 = \qty{1.46}{fm}$. Kết quả có trong @fig:tnl-alpha-fit.

::: figure fig:tnl-alpha-fit {fig=q2-03-alpha-fit width=1}
Chu kì bán rã của 82 hạt nhân trong @fig:tnl-opening. (a) Các giá trị đo theo $Z_\mathrm{d}/\sqrt Q$, với $Q$ tính bằng MeV. Các chấm nằm sát một đường thẳng hơn so với hình đầu tiên. (b) Giá trị tính theo giá trị đo. Trên đường thẳng, hai giá trị bằng nhau. Hai chấm được đánh dấu là poloni 210 (Po) và hassi 264 (Hs).
:::

Các chu kì bán rã trải trên 25 bậc độ lớn. Mô hình chỉ có một con số được chỉnh cho khớp, và nó thường lệch khoảng 2,2 lần. Trong 81 hạt nhân được dùng để chỉnh, chỗ lệch lớn nhất là 10 lần, ở poloni 210.

Hạt nhân thứ 82 nằm rất xa đường thẳng. Với hassi 264, bảng số liệu ghi chu kì bán rã $\qty{0.7}{s}$, tức là $\qty{1.0}{s}$ nếu chỉ kể phân rã alpha. Mô hình thì cho $\qty{0.2}{ms}$. Không hạt nhân nào khác lệch quá 10 lần, mà hạt nhân này lệch đến 4000 lần. Nhóm đã thấy nguyên tử đầu tiên của nó phân rã, năm 1986, tìm được chu kì bán rã $\qty{76}{\micro s}$ [@thoennessen2013]. Vậy con số trong bảng có lẽ là một lỗi ghi, giây thay cho mili giây. Ta đã để hạt nhân này ra ngoài khi chỉnh $r_0$. Mỗi khi bỏ một điểm số liệu, bạn hãy nói rõ là đã bỏ, và nói vì sao.

## Những điều mô hình không biết

- *Hạt alpha không phải lúc nào cũng có sẵn.* Trước hết, hai proton và hai neutron phải gặp nhau bên trong hạt nhân. Vì vậy số lần thử thật sự nhỏ hơn $v/(2r_1)$. Giá trị $r_0$ đã chỉnh che mất điều này. Nó lớn hơn con số $\qty{1.2}{fm}$ của bán kính hạt nhân ở Q1, một phần cũng vì bản thân hạt alpha có kích thước.
- *Các lớp.* Poloni 210 có 126 neutron, tức là một lớp đã đầy của hạt nhân, giống như ở khí hiếm. Các nucleon của nó liên kết chặt hơn, và hạt alpha hình thành hiếm hơn. Hạt nhân này sống lâu gấp mười lần so với mô hình.
- *Số lẻ.* Mọi hạt nhân của ta đều có số proton chẵn và số neutron chẵn. Với urani 235, có số neutron lẻ, mô hình cho 11 triệu năm. Giá trị đo được là 704 triệu năm. Nucleon lẻ phải tìm một chỗ mới trong hạt nhân còn lại, và điều đó làm cho phân rã hiếm hơn.

Bên trong hạt nhân không có đồng hồ. Khả năng nó phân rã trong một giây tới, hôm nay cũng bằng bốn tỉ năm trước, vì mỗi lần thử đều bắt đầu lại từ đầu. Đó là định luật phóng xạ ở Q1, và ở đây bạn thấy lí do của nó.

Ngọn đồi chặn cả hai chiều. Trong Mặt Trời, hai proton phải chui hầm qua ngọn đồi của chúng mới gặp được nhau (@sec:str-fusion). Bạn sẽ tính điều này trong @exr:tnl-sun.

::: check chk:tnl-alpha
1. Năng lượng $Q$ của thori 232 được tăng thêm 1 %. Hãy dùng số hạng thứ nhất của @eq:tnl-gamow-short. Chu kì bán rã giảm bao nhiêu lần?
2. Trái Đất đã 4,5 tỉ tuổi. Từ đó đến nay, hạt alpha trong một hạt nhân thori đã gõ cửa bao nhiêu lần?
3. Nếu bạn để mẩu thori trong ngăn đá, nó có phân rã chậm hơn không? Hãy nêu lí do.
:::
