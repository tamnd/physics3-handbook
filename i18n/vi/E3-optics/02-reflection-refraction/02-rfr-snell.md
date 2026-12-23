---
title: Định luật Snell
source: content/E3-optics/02-reflection-refraction/02-rfr-snell.md
source_hash: "166dc201"
translator: agent
reviewed_by: ""
---

Gương hắt ánh sáng trở lại. Nhưng tia sáng gặp nước hay thủy tinh chỉ bị phản xạ một phần, phần còn lại đi tiếp vào vật liệu mới. Phần đó đổi hướng ở mặt phân cách. Sự bẻ cong này là **sự khúc xạ ánh sáng**. Nó làm gãy ống hút ở @fig:rfr-opening, và nhờ nó thấu kính tạo được ảnh. Tia sáng bị bẻ cong bao nhiêu? Ta tìm quy tắc trước hết từ các phép đo, sau đó từ sóng.

## Bảng của Ptolemy

Những phép đo cẩn thận đầu tiên về sự bẻ cong này đã gần hai nghìn năm tuổi. Vào thế kỉ thứ hai, Ptolemy ở Alexandria dựng đứng một đĩa đồng chia độ trong một cái chậu, nửa đĩa ngập dưới nước. Ông đặt một vật đánh dấu ở nửa trên. Rồi ông dịch một vật đánh dấu ở nửa dưới cho tới khi nó thẳng hàng với tâm đĩa và vật thứ nhất. Sách quang học của ông cho các góc khúc xạ trong ba trường hợp. Đó là từ không khí vào nước, từ không khí vào thủy tinh và từ nước vào thủy tinh. Các góc tới đi từ $10^\circ$ tới $80^\circ$ [@smith1996].

Bảng cho các giá trị của ông khi ánh sáng đi từ không khí vào nước. Bảng cũng cho các giá trị theo định luật của mục này với $n = 1{,}333$.

| $\theta_1$ (độ) | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ptolemy, $\theta_2$ (độ) | 8 | 15,5 | 22,5 | 29 | 35 | 40,5 | 45,5 | 50 |
| Định luật Snell, $\theta_2$ (độ) | 7,49 | 14,87 | 22,03 | 28,83 | 35,08 | 40,52 | 44,83 | 47,63 |

Tới $60^\circ$, các góc của Ptolemy sai khác định luật không quá $0{,}7^\circ$ (@fig:rfr-ptolemy). Ở $80^\circ$, góc của ông lớn hơn $2{,}4^\circ$. Lí do nằm ở một quy luật trong các con số của ông, mà phép đo thực không có. Chúng tăng thêm $8$; $7{,}5$; $7$; $6{,}5$; $6$; $5{,}5$; $5$ và $4{,}5$ độ: mỗi bước nhỏ hơn bước trước nửa độ. Có vẻ Ptolemy đã đo một số góc rồi điền các góc còn lại bằng quy tắc này. Quy tắc kiểu này khớp tốt ở góc nhỏ nhưng kém ở góc lớn, nơi đường cong thực uốn xuống.

::: figure fig:rfr-ptolemy {fig=e3-02-ptolemy width=0.75}
Góc khúc xạ $\theta_2$ từ không khí vào nước theo góc tới $\theta_1$. Các điểm là bảng của Ptolemy [@smith1996], còn đường cong là định luật Snell với $n = 1{,}333$. Đường nét đứt là $\theta_2 = \theta_1$, đường đi của tia không bị bẻ cong. Các giá trị của Ptolemy bám theo định luật tới $60^\circ$ và nằm trên nó ở các góc lớn hơn.
:::

Ptolemy không tìm ra định luật đơn giản nào trong các góc của mình. Các học giả Ả Rập và châu Âu nối tiếp ông suốt nhiều thế kỉ cũng vậy. Định luật đúng là một định luật về sin. Ibn Sahl dùng nó cho thấu kính ở Baghdad vào khoảng năm 984. Willebrord Snell tìm lại nó ở Leiden năm 1621 nhưng không công bố, và Descartes công bố nó năm 1637.

## Định luật khúc xạ

::: definition def:rfr-snells-law (Định luật Snell)
Xét tia sáng đi từ môi trường chiết suất $n_1$ sang môi trường chiết suất $n_2$. Theo **định luật khúc xạ ánh sáng**, hay định luật Snell, tia vẫn nằm trong mặt phẳng chứa tia tới và pháp tuyến. Các góc của nó so với pháp tuyến thỏa mãn
$$ n_1 \sin\theta_1 = n_2 \sin\theta_2 . $$ {#eq:rfr-snell}
:::

Tia sáng bị bẻ cong về phía nào? Khi đi vào vật liệu có chiết suất lớn hơn, $\sin\theta_2 = (n_1/n_2)\sin\theta_1$ nhỏ hơn $\sin\theta_1$, nên tia bị bẻ lại gần pháp tuyến. Khi đi vào chiết suất nhỏ hơn, nó bị bẻ ra xa pháp tuyến. Tia đi dọc pháp tuyến hoàn toàn không bị bẻ cong. Định luật cũng đúng theo chiều ngược lại: tia đi ngược về theo tia khúc xạ sẽ ló ra theo tia tới. Mọi đường đi của tia sáng trong chương này đều đảo ngược được như vậy.

::: example ex:rfr-water-45 (Vào nước dưới góc 45 độ)
Tia nắng gặp mặt ao lặng dưới góc $45^\circ$ so với pháp tuyến. Nó đi tiếp trong nước dưới góc nào? Nó bị bẻ cong bao nhiêu?

*Ước lượng.* Chiết suất của nước khoảng $4/3$, nên sin của góc giảm đi một phần tư, từ $0{,}71$ xuống khoảng $0{,}53$. Tức là hơn $30^\circ$ một chút.

*Lời giải.* Theo @eq:rfr-snell với $n_1 = 1{,}000$ và $n_2 = 1{,}333$,
$$ \sin\theta_2 = \frac{\sin 45^\circ}{1.333} = \frac{0.7071}{1.333} = 0.5305 , $$
nên $\theta_2 = 32{,}0^\circ$. Tia bị bẻ lại gần pháp tuyến một góc $45^\circ - 32{,}0^\circ = 13{,}0^\circ$.

*Kiểm tra.* Góc nhỏ hơn $45^\circ$, đúng như phải thế với tia đi vào vật liệu chiết quang hơn. Với góc nhỏ, định luật cho $\theta_2 \approx \theta_1/n$, ở đây là $45/1{,}333 = 34^\circ$. Ở $45^\circ$, sin đã nhỏ hơn góc, nên góc thực nhỏ hơn một chút.
:::

Ánh sáng thường đi qua nhiều mặt phân cách, chẳng hạn qua kính bể cá rồi vào nước. Định luật Snell đúng ở mỗi mặt phân cách phẳng, nên tích $n\sin\theta$ như nhau trong mọi lớp. Vì vậy góc trong nước chỉ phụ thuộc góc trong không khí và chiết suất của nước. Lớp kính ở giữa không có mặt trong kết quả. Bạn dùng điều này trong @exr:rfr-layers.

## Các mặt sóng của Huygens

Các hàm sin đến từ sóng của Chương 1, qua một lập luận Huygens đưa ra năm 1690 [@huygens1690]. Mỗi điểm trên mặt sóng phát ra một sóng con nhỏ, và mặt sóng mới là mặt tiếp xúc với mọi sóng con. M2 đã dùng cách dựng này cho sự loe ra của sóng qua một khe.

Cho mặt sóng phẳng $AB$ gặp mặt phân cách dưới góc $\theta_1$, với đầu $A$ nằm trên mặt phân cách (@fig:rfr-huygens). Đầu $B$ còn phải đi quãng $BD = v_1 t$ trong vật liệu thứ nhất, với $v_1 = c/n_1$. Trong cùng thời gian $t$, sóng con từ $A$ lớn tới bán kính $AE = v_2 t$ trong vật liệu thứ hai. Mặt sóng mới là đường thẳng từ $D$ tiếp xúc với sóng con này tại $E$. Hai tam giác vuông $ABD$ và $AED$ có chung cạnh $AD$, nên
$$ \sin\theta_1 = \frac{v_1 t}{AD} , \qquad \sin\theta_2 = \frac{v_2 t}{AD} , \qquad \frac{\sin\theta_1}{v_1} = \frac{\sin\theta_2}{v_2} . $$ {#eq:rfr-huygens}
Với $v = c/n$, đây chính là định luật Snell. Vậy tia sáng bị bẻ cong vì sóng chậm hơn ở một phía của mặt phân cách. Chiết suất quy định tốc độ trong Chương 1 cũng quy định sự bẻ cong.

::: figure fig:rfr-huygens {fig=e3-02-huygens width=0.85 interactive=rfr-snell}
Cách dựng của Huygens tại mặt phân cách từ không khí vào nước. Đầu $B$ của mặt sóng $AB$ đi quãng $BD$ tới mặt phân cách. Trong cùng thời gian, sóng con từ $A$ lớn tới bán kính $AE = BD/n$. Mặt sóng mới $DE$ tiếp xúc với sóng con, và các tia (mũi tên) vuông góc với các mặt sóng. Góc $\theta_1$ giữa mặt sóng và mặt phân cách bằng góc giữa tia và pháp tuyến. Trong hình động, hãy đổi góc của tia tới. Các mặt sóng và tia khúc xạ chạy theo. Khi tia tới từ phía nước ở góc giới hạn phản xạ toàn phần, tia khúc xạ đi sát mặt nước.
:::

Hình này cũng cho biết bước sóng thay đổi thế nào. Trong vật liệu thứ hai, các đỉnh sóng cách nhau $\lambda/n$, như Chương 1 đã tìm ra (@eq:lit-lambda-n). Dọc mặt phân cách, các đỉnh sóng ở hai phía phải gặp nhau tại cùng các điểm. Vì vậy khoảng cách giữa các đỉnh dọc mặt phân cách như nhau ở cả hai phía:
$$ \frac{\lambda}{\sin\theta_1} = \frac{\lambda/n}{\sin\theta_2} . $$
Đây lại là định luật đó, nhìn theo một cách khác. Tần số giữ nguyên, sóng ngắn lại, và hướng thay đổi để các đỉnh sóng vẫn khớp nhau dọc mặt phân cách.

Newton đưa ra một lí do khác cho sự bẻ cong. Trong hình ảnh hạt của ông, nước kéo các hạt ánh sáng, nên ánh sáng phải đi nhanh hơn trong nước. Phép đo năm 1850 của Foucault lại thấy nó chậm hơn (@sec:lit-waves), đúng như sóng đòi hỏi.

## Ống hút bị gập

Giờ ta giải thích được ống hút bị gãy. Mỗi điểm của ống hút dưới nước gửi tia sáng đi mọi hướng. Các tia tới mắt rời nước theo hướng xiên và bị bẻ ra xa pháp tuyến ở mặt nước (@fig:rfr-straw). Mắt kéo dài chúng ngược lại theo đường thẳng, và chúng như đến từ một điểm cao hơn điểm thật. Mọi điểm của ống hút dưới nước đều bị nâng lên như vậy, và điểm càng sâu càng được nâng nhiều. Vì thế ống hút như gập lên ở mặt nước, và @sec:rfr-plates-prisms tìm xem nó gập bao nhiêu.

::: figure fig:rfr-straw {fig=e3-02-straw width=0.7}
Vì sao ống hút trông như bị gập. Các tia từ đầu $T$ của ống hút bị bẻ ra xa pháp tuyến ở chỗ chúng rời nước. Kéo dài ngược lại (nét đứt), chúng như đến từ $T'$, cao hơn $T$. Mắt thấy phần ống hút dưới nước nằm dọc đường từ mặt nước tới $T'$.
:::

::: check chk:rfr-snell
1. Tia sáng đi từ nước ($n = 1{,}333$) vào thủy tinh ($n = 1{,}52$) dưới góc $30^\circ$. Tìm góc trong thủy tinh. Tia bị bẻ lại gần hay ra xa pháp tuyến?
2. Tia sáng đi từ thủy tinh ra không khí dưới góc $30^\circ$. Tìm góc trong không khí.
3. Ánh sáng \qty{600}{nm} đi vào nước. Bước sóng trong nước là bao nhiêu, và các đỉnh sóng dọc mặt nước cách nhau bao nhiêu nếu nó tới dưới góc $60^\circ$?
4. Góc của Ptolemy ứng với $50^\circ$ là $35^\circ$. Hàng này cho chiết suất bằng bao nhiêu?
5. Ánh sáng đi từ không khí vào một bản thủy tinh rồi ra lại không khí. So sánh hướng của tia ló với hướng của tia tới.
:::
